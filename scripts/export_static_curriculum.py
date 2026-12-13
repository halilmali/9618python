"""Export topics and practical questions (including test scripts) to frontend/public/curriculum.json for static GitHub Pages hosting."""

import json
from pathlib import Path

from curriculum.questions import QUESTIONS
from curriculum.topics import TOPICS

ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT / "frontend" / "public" / "curriculum.json"


def export_curriculum() -> Path:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "topics": TOPICS,
        "questions": QUESTIONS,
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return OUT_PATH


if __name__ == "__main__":
    path = export_curriculum()
    print(f"Exported {len(TOPICS)} topics and {len(QUESTIONS)} questions to {path}")
