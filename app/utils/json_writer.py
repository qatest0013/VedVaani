import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def save_json(deity: str, topic: str, data: dict) -> str:
    output_dir = PROJECT_ROOT / "output" / "scenes"
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{deity}_{topic}_{datetime.now():%Y%m%d_%H%M%S}.json"
    filepath = output_dir / filename

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    return str(filepath)