from __future__ import annotations
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DEFAULT_MODEL = ROOT / 'models' / 'smokealert_yolo11n_best.pt'
MODEL_PATH = Path(os.getenv('MODEL_PATH', str(DEFAULT_MODEL))).expanduser()
if not MODEL_PATH.is_absolute():
    MODEL_PATH = ROOT / MODEL_PATH
MAX_UPLOAD_BYTES = 10 * 1024 * 1024
MAX_IMAGE_SIDE = 10000
CONFIDENCE = float(os.getenv('DETECTION_CONF', '0.25'))
IOU = float(os.getenv('DETECTION_IOU', '0.45'))
DEVICE = os.getenv('MODEL_DEVICE', 'cpu')
IMAGE_SIZE = 640
EXPECTED_CLASSES = {0: 'smoke', 1: 'fire'}
ALLOWED_ORIGINS = [s.strip() for s in os.getenv('CORS_ORIGINS', 'http://127.0.0.1:5173,http://localhost:5173').split(',') if s.strip()]
