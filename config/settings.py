from pathlib import Path

# ==========================================================
# VedVaani Configuration
# ==========================================================

# ----------------------------------------------------------
# Project Paths
# ----------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

ASSETS_DIR = PROJECT_ROOT / "assets"

IMAGE_DIR = ASSETS_DIR / "images"
AUDIO_DIR = ASSETS_DIR / "audio"
VIDEO_DIR = ASSETS_DIR / "videos"
MUSIC_DIR = ASSETS_DIR / "music"

CONFIG_DIR = PROJECT_ROOT / "config"

# ----------------------------------------------------------
# Video Settings
# ----------------------------------------------------------

VIDEO_WIDTH = 1080
VIDEO_HEIGHT = 1920

FPS = 24

# ----------------------------------------------------------
# AI Models
# ----------------------------------------------------------

OLLAMA_MODEL = "qwen3:8b"

# ----------------------------------------------------------
# Development
# ----------------------------------------------------------

DEVELOPMENT_MODE = False
MAX_SCENES = 9999

# ----------------------------------------------------------
# ComfyUI
# ----------------------------------------------------------

COMFYUI_URL = "http://127.0.0.1:8188"

WORKFLOW_FILE = CONFIG_DIR / "flux_api.json"

COMFYUI_OUTPUT_DIR = Path(
    r"C:\AI\ComfyUI\output"
)

NODE_IDS = {
    "FLUX_TEXT_ENCODER": "41",
    "KSAMPLER": "31",
}

# ----------------------------------------------------------
# Chatterbox
# ----------------------------------------------------------

CHATTERBOX_ROOT = Path(r"C:\AI\Chatterbox")

CHATTERBOX_PYTHON = (
    CHATTERBOX_ROOT
    / ".venv"
    / "Scripts"
    / "python.exe"
)

CHATTERBOX_SCRIPT = (
    CHATTERBOX_ROOT
    / "generate_voice.py"
)