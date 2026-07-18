from pathlib import Path

# Project root (C:\VedVaani)
PROJECT_ROOT = Path(__file__).resolve().parents[2]


def get_knowledge_file(deity: str, topic: str) -> str:
    return str(PROJECT_ROOT / "knowledge" / deity / f"{topic}.txt")