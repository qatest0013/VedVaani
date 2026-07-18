from pathlib import Path
from datetime import datetime
from scipy.io.wavfile import write

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def save_audio(deity: str, audio, sample_rate=24000) -> str:
    output_dir = PROJECT_ROOT / "output" / "audio"
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{deity}_{datetime.now():%Y%m%d_%H%M%S}.wav"
    filepath = output_dir / filename

    write(filepath, sample_rate, audio)

    return str(filepath)