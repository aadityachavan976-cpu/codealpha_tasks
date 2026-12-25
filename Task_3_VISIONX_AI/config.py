
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
MODELS_DIR = ASSETS_DIR / "models"
OUTPUT_DIR = MODELS_DIR / "output"

# Application settings
APP_TITLE = "VISIONX AI"
APP_SUBTITLE = "Advanced Object Detection & Tracking System"

# Detection settings
DEFAULT_MODEL = "yolo11n.pt"
CONFIDENCE_THRESHOLD = 0.35
IOU_THRESHOLD = 0.45

# Supported image formats
SUPPORTED_IMAGE_TYPES = ["jpg", "jpeg", "png", "webp"]

# Supported video formats
SUPPORTED_VIDEO_TYPES = ["mp4", "avi", "mov", "mkv"]

# Ensure required folders exist
MODELS_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
