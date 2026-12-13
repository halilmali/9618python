/* Pyodide Web Worker for in-browser Python 3 execution & 9618 Paper 4 auto-grading */

let pyodideReadyPromise = null;
let pyodide = null;

async function ensurePyodide() {
  if (pyodide) return pyodide;
  if (!pyodideReadyPromise) {
    pyodideReadyPromise = (async () => {
      importScripts('https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js');
      pyodide = await loadPyodide();
      await pyodide.runPythonAsync(`
import importlib, io, os, runpy, sys, traceback

def _cie_run(workdir, stdin_text):
    os.chdir(workdir)
    sys.path = [workdir] + [p for p in sys.path if not p.startswith("/workspace_")]
    sys.modules.pop("solution", None)
    importlib.invalidate_caches()
    old_stdin, old_stdout, old_stderr = sys.stdin, sys.stdout, sys.stderr
    sys.stdin = io.StringIO(stdin_text or "")
    out_buf = io.StringIO()
    err_buf = io.StringIO()
    sys.stdout = out_buf
    sys.stderr = err_buf
    exit_code = 0
    try:
        runpy.run_path(os.path.join(workdir, "solution.py"), run_name="__main__")
    except SystemExit as e:
        code = e.code
        exit_code = code if isinstance(code, int) else (0 if code is None else 1)
    except Exception:
        exit_code = 1
        traceback.print_exc(file=err_buf)
    finally:
        sys.stdin, sys.stdout, sys.stderr = old_stdin, old_stdout, old_stderr
    return {
        "stdout": out_buf.getvalue(),
        "stderr": err_buf.getvalue(),
        "exitCode": exit_code,
    }

def _cie_grade_one(workdir, test_script):
    os.chdir(workdir)
    sys.path = [workdir] + [p for p in sys.path if not p.startswith("/workspace_")]
    sys.modules.pop("solution", None)
    importlib.invalidate_caches()
    old_stdin, old_stdout, old_stderr = sys.stdin, sys.stdout, sys.stderr
    sys.stdin = io.StringIO("\\n" * 50)
    out_buf = io.StringIO()
    err_buf = io.StringIO()
    sys.stdout = out_buf
    sys.stderr = err_buf
    passed = True
    error_msg = ""
    try:
        ns = {"__name__": "__main__", "__file__": os.path.join(workdir, "_test_runner.py")}
        exec(compile(test_script, "_test_runner.py", "exec"), ns)
    except Exception:
        passed = False
        error_msg = traceback.format_exc()
    finally:
        sys.stdin, sys.stdout, sys.stderr = old_stdin, old_stdout, old_stderr
    return {"passed": passed, "error": error_msg.strip()}
      `);
      return pyodide;
    })();
  }
  return pyodideReadyPromise;
}

function safeName(name) {
  const parts = String(name || '').split(/[/\\]/);
  return parts[parts.length - 1];
}

function writeWorkspace(py, workdir, files, code) {
  py.FS.mkdirTree(workdir);
  for (const [rawName, content] of Object.entries(files || {})) {
    const clean = safeName(rawName);
    if (!clean || clean === 'solution.py' || clean === '_test_runner.py') continue;
    py.FS.writeFile(`${workdir}/${clean}`, content ?? '', { encoding: 'utf8' });
  }
  py.FS.writeFile(`${workdir}/solution.py`, code ?? '', { encoding: 'utf8' });
}

function snapshotWorkspace(py, workdir) {
  const result = {};
  const entries = py.FS.readdir(workdir);
  const decoder = new TextDecoder('utf-8', { fatal: true });
  for (const name of entries) {
    if (name === '.' || name === '..' || name === 'solution.py' || name === '_test_runner.py' || name === '__pycache__') {
      continue;
    }
    const fullPath = `${workdir}/${name}`;
    const stat = py.FS.stat(fullPath);
    if (!py.FS.isFile(stat.mode)) continue;
    const raw = py.FS.readFile(fullPath);
    if (raw.length > 65536) {
      result[name] = `[File truncated: ${raw.length} bytes]`;
      continue;
    }
    try {
      result[name] = decoder.decode(raw);
    } catch {
      const preview = Array.from(raw.slice(0, 64))
        .map((b) => b.toString(16).padStart(2, '0').toUpperCase())
        .join(' ');
      const suffix = raw.length > 64 ? ' ...' : '';
      result[name] = `[Binary file: ${raw.length} bytes]\nHex preview: ${preview}${suffix}`;
    }
  }
  return result;
}

function cleanupWorkspace(py, workdir) {
  try {
    const entries = py.FS.readdir(workdir);
    for (const name of entries) {
      if (name === '.' || name === '..') continue;
      const p = `${workdir}/${name}`;
      const stat = py.FS.stat(p);
      if (py.FS.isDir(stat.mode)) {
        cleanupWorkspace(py, p);
      } else {
        py.FS.unlink(p);
      }
    }
    py.FS.rmdir(workdir);
  } catch {
    // ignore cleanup errors
  }
}

self.onmessage = async (event) => {
  const msg = event.data;
  try {
    if (msg.type === 'init') {
      await ensurePyodide();
      self.postMessage({ id: msg.id, type: 'ready' });
      return;
    }

    const py = await ensurePyodide();

    if (msg.type === 'run') {
      const workdir = `/workspace_${msg.id}`;
      writeWorkspace(py, workdir, msg.files, msg.code);
      const t0 = performance.now();
      const fn = py.globals.get('_cie_run');
      const pyRes = fn(workdir, msg.stdin || '');
      const jsRes = pyRes.toJs({ dict_converter: Object.fromEntries });
      pyRes.destroy();
      const workspaceFiles = snapshotWorkspace(py, workdir);
      cleanupWorkspace(py, workdir);
      const durationMs = Math.round((performance.now() - t0) * 10) / 10;
      self.postMessage({
        id: msg.id,
        type: 'result',
        data: {
          stdout: jsRes.stdout,
          stderr: jsRes.stderr,
          exitCode: jsRes.exitCode,
          timedOut: false,
          durationMs,
          workspaceFiles,
        },
      });
    } else if (msg.type === 'grade') {
      const results = [];
      let earnedMarks = 0;
      const fn = py.globals.get('_cie_grade_one');
      for (let i = 0; i < (msg.tests || []).length; i++) {
        const t = msg.tests[i];
        const workdir = `/workspace_${msg.id}_${i}`;
        writeWorkspace(py, workdir, msg.files, msg.code);
        const pyRes = fn(workdir, t.script);
        const jsRes = pyRes.toJs({ dict_converter: Object.fromEntries });
        pyRes.destroy();
        cleanupWorkspace(py, workdir);
        const awarded = jsRes.passed ? t.marks : 0;
        earnedMarks += awarded;
        results.push({
          name: t.name,
          marks: t.marks,
          earned: awarded,
          passed: jsRes.passed,
          error: jsRes.error,
        });
      }
      const totalMarks = (msg.tests || []).reduce((acc, t) => acc + t.marks, 0);
      self.postMessage({
        id: msg.id,
        type: 'result',
        data: {
          questionId: msg.questionId,
          earnedMarks,
          totalMarks,
          allPassed: earnedMarks === totalMarks,
          results,
        },
      });
    }
  } catch (err) {
    self.postMessage({
      id: msg.id,
      type: 'error',
      error: err?.message || String(err),
    });
  }
};
