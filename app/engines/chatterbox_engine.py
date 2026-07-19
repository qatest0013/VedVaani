from pathlib import Path
import subprocess

from config.settings import ASSETS_DIR

# --------------------------------------------------------------------
# Configuration
# --------------------------------------------------------------------

CHATTERBOX_ROOT = Path(r"C:\AI\Chatterbox")
CHATTERBOX_PYTHON = CHATTERBOX_ROOT / ".venv" / "Scripts" / "python.exe"
CHATTERBOX_SCRIPT = CHATTERBOX_ROOT / "generate_voice.py"

AUDIO_DIR = ASSETS_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)


def generate_voice(
    text: str,
    filename: str,
    language: str = "hi",
):
    """
    Generate narration using the external Chatterbox engine.

    Returns:
        Path to generated WAV file.
    """

    output_file = AUDIO_DIR / f"{filename}.wav"

    command = [
        str(CHATTERBOX_PYTHON),
        str(CHATTERBOX_SCRIPT),
        "--text",
        text,
        "--lang",
        language,
        "--output",
        str(output_file),
    ]

    print("Starting Chatterbox...")

    subprocess.run(
        command,
        check=True,
    )

    print(f"✓ Audio generated: {output_file.name}")

    return output_file