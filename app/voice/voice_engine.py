import torch
import torchaudio as ta

from config.settings import ASSETS_DIR
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

AUDIO_DIR = ASSETS_DIR / "audio"
AUDIO_DIR.mkdir(parents=True, exist_ok=True)


def _get_device():
    if torch.cuda.is_available():
        return "cuda"

    if torch.backends.mps.is_available():
        return "mps"

    return "cpu"


DEVICE = _get_device()

print(f"Loading Chatterbox on {DEVICE}...")

MODEL = ChatterboxMultilingualTTS.from_pretrained(
    device=DEVICE,
)

print("✓ Chatterbox loaded successfully")


def generate_voice(
    text: str,
    filename: str,
    language: str = "hi",
):
    """
    Generate narration and save it as a WAV file.

    Returns:
        Path to generated audio.
    """

    output_file = AUDIO_DIR / f"{filename}.wav"

    wav = MODEL.generate(
        text=text,
        language_id=language,
    )

    ta.save(
        str(output_file),
        wav,
        MODEL.sr,
    )

    return output_file


if __name__ == "__main__":

    sample = (
        "जब पृथ्वी पर अधर्म बढ़ने लगा और धर्म कमजोर पड़ने लगा, "
        "तब भगवान विष्णु ने श्रीकृष्ण के रूप में अवतार लिया।"
    )

    output = generate_voice(
        text=sample,
        filename="scene_001",
    )

    print(output)