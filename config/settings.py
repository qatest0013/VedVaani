from pathlib import Path

# ---------------------------------
# Project Paths
# ---------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CONFIG_DIR = PROJECT_ROOT / "config"
ASSETS_DIR = PROJECT_ROOT / "assets"
IMAGE_DIR = ASSETS_DIR / "images"

# ---------------------------------
# ComfyUI
# ---------------------------------

COMFYUI_URL = "http://127.0.0.1:8188"

COMFYUI_OUTPUT_DIR = Path(
    r"C:\AI\ComfyUI\output"
)

WORKFLOW_FILE = CONFIG_DIR / "flux_api.json"

# ---------------------------------
# Workflow Node IDs
# ---------------------------------

NODE_IDS = {
    "PROMPT": "41",
    "SAMPLER": "31",
}

# ---------------------------------
# Development
# ---------------------------------

DEVELOPMENT_MODE = True

# Number of scenes to generate while testing
MAX_SCENES = 2

# ---------------------------------
# Video
# ---------------------------------

VIDEO_WIDTH = 1080
VIDEO_HEIGHT = 1920
FPS = 24