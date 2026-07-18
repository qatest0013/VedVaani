from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def save_script(deity: str, script: str) -> str:
    output_dir = PROJECT_ROOT / "output" / "scripts"
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{deity}_{datetime.now():%Y%m%d_%H%M%S}.txt"
    filepath = output_dir / filename

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(script)

    return str(filepath)