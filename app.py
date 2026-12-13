"""FastAPI backend for Cambridge 9618 Paper 4 Mastery Studio."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Dict, List, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from curriculum.questions import QUESTIONS
from curriculum.topics import TOPICS

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIST = BASE_DIR / "frontend" / "dist"
QUESTIONS_BY_ID = {q["id"]: q for q in QUESTIONS}

app = FastAPI(title="Cambridge 9618 Paper 4 Mastery Studio API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class RunRequest(BaseModel):
    code: str
    stdin: str = ""
    questionId: Optional[str] = None
    files: Dict[str, str] = {}


class GradeRequest(BaseModel):
    questionId: str
    code: str
    files: Dict[str, str] = {}


def _safe_write_files(tmpdir: Path, file_map: Dict[str, str]) -> None:
    """Safely write text workspace files inside tmpdir, preventing path traversal."""
    root = tmpdir.resolve()
    for name, content in file_map.items():
        clean_name = Path(name).name
        if not clean_name or clean_name in {"solution.py", "_test_runner.py"}:
            continue
        target = (root / clean_name).resolve()
        if target.parent != root:
            continue
        target.write_text(content, encoding="utf-8")


def _snapshot_workspace_files(tmpdir: Path) -> Dict[str, str]:
    """Read back created/updated files in tmpdir for the UI file inspector."""
    result: Dict[str, str] = {}
    for entry in sorted(tmpdir.iterdir()):
        if not entry.is_file():
            continue
        if entry.name in {"solution.py", "_test_runner.py"}:
            continue
        raw = entry.read_bytes()
        if len(raw) > 65536:
            result[entry.name] = f"[File truncated: {len(raw)} bytes]"
            continue
        try:
            result[entry.name] = raw.decode("utf-8")
        except UnicodeDecodeError:
            preview = " ".join(f"{b:02X}" for b in raw[:64])
            suffix = " ..." if len(raw) > 64 else ""
            result[entry.name] = f"[Binary file: {len(raw)} bytes]\nHex preview: {preview}{suffix}"
    return result


@app.get("/api/health")
def health():
    return {"status": "ok", "python": sys.version.split()[0]}


@app.get("/api/curriculum")
def get_curriculum():
    sanitized_questions = []
    for q in QUESTIONS:
        q_copy = {k: v for k, v in q.items() if k != "tests"}
        q_copy["tests"] = [{"name": t["name"], "marks": t["marks"]} for t in q.get("tests", [])]
        sanitized_questions.append(q_copy)
    return {"topics": TOPICS, "questions": sanitized_questions}


@app.post("/api/run")
def run_code(req: RunRequest):
    merged_files: Dict[str, str] = {}
    if req.questionId and req.questionId in QUESTIONS_BY_ID:
        merged_files.update(QUESTIONS_BY_ID[req.questionId].get("files", {}))
    merged_files.update(req.files or {})

    with tempfile.TemporaryDirectory(prefix="9618_run_") as td:
        tmpdir = Path(td)
        _safe_write_files(tmpdir, merged_files)
        (tmpdir / "solution.py").write_text(req.code, encoding="utf-8")

        start = time.perf_counter()
        timed_out = False
        try:
            proc = subprocess.run(
                [sys.executable, "-u", "solution.py"],
                input=req.stdin,
                text=True,
                capture_output=True,
                cwd=str(tmpdir),
                timeout=5,
            )
            stdout = proc.stdout
            stderr = proc.stderr
            exit_code = proc.returncode
        except subprocess.TimeoutExpired as exc:
            timed_out = True
            stdout = exc.stdout.decode("utf-8", errors="replace") if isinstance(exc.stdout, bytes) else (exc.stdout or "")
            stderr = "Execution timed out after 5 seconds (check for infinite loops or missing recursion base case)."
            exit_code = -1

        duration_ms = round((time.perf_counter() - start) * 1000, 1)
        workspace_files = _snapshot_workspace_files(tmpdir)

    return {
        "stdout": stdout,
        "stderr": stderr,
        "exitCode": exit_code,
        "timedOut": timed_out,
        "durationMs": duration_ms,
        "workspaceFiles": workspace_files,
    }


@app.post("/api/grade")
def grade_code(req: GradeRequest):
    question = QUESTIONS_BY_ID.get(req.questionId)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    merged_files: Dict[str, str] = {}
    merged_files.update(question.get("files", {}))
    merged_files.update(req.files or {})

    results: List[dict] = []
    earned_marks = 0
    total_marks = question["marks"]

    for test in question.get("tests", []):
        with tempfile.TemporaryDirectory(prefix="9618_grade_") as td:
            tmpdir = Path(td)
            _safe_write_files(tmpdir, merged_files)
            (tmpdir / "solution.py").write_text(req.code, encoding="utf-8")
            (tmpdir / "_test_runner.py").write_text(test["script"], encoding="utf-8")

            try:
                proc = subprocess.run(
                    [sys.executable, "-u", "_test_runner.py"],
                    input="\n" * 50,
                    text=True,
                    capture_output=True,
                    cwd=str(tmpdir),
                    timeout=5,
                )
                passed = proc.returncode == 0
                error_msg = "" if passed else (proc.stderr.strip() or proc.stdout.strip() or "Test assertion failed")
            except subprocess.TimeoutExpired:
                passed = False
                error_msg = "Test timed out after 5 seconds (infinite loop or infinite recursion)."

            test_marks = test["marks"]
            awarded = test_marks if passed else 0
            earned_marks += awarded
            results.append(
                {
                    "name": test["name"],
                    "marks": test_marks,
                    "earned": awarded,
                    "passed": passed,
                    "error": error_msg,
                }
            )

    return {
        "questionId": req.questionId,
        "earnedMarks": earned_marks,
        "totalMarks": total_marks,
        "allPassed": earned_marks == total_marks,
        "results": results,
    }


if FRONTEND_DIST.exists():
    assets_dir = FRONTEND_DIST / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=str(assets_dir)), name="assets")

    @app.get("/{full_path:path}")
    def serve_spa(full_path: str):
        candidate = (FRONTEND_DIST / full_path).resolve()
        if full_path and candidate.is_file() and FRONTEND_DIST.resolve() in candidate.parents:
            return FileResponse(str(candidate))
        return FileResponse(str(FRONTEND_DIST / "index.html"))


if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", "8000"))
    print(f"Starting Cambridge 9618 Paper 4 Mastery Studio at http://localhost:{port}")
    uvicorn.run(app, host="127.0.0.1", port=port)
