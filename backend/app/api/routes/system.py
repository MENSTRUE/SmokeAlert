from fastapi import APIRouter
from app.core import config
from app.inference.engine import engine
import json

router = APIRouter(prefix='/api/v1')

@router.get('/health')
def health():
    return {'status': 'ok', 'service': 'SmokeAlert', 'version': '1.0.0'}

@router.get('/ready')
def ready():
    return {'ready': engine.model is not None, 'model_loaded': engine.model is not None,
            'model_path': str(engine.model_path), 'error': engine.error,
            'classes': engine.names or config.EXPECTED_CLASSES}

@router.get('/model')
def model_info():
    path = config.ROOT / 'reports' / 'heldout_test_metrics.json'
    metrics = None
    if path.is_file():
        try:
            raw = json.loads(path.read_text(encoding='utf-8-sig'))
            metrics = {key: raw.get(key) for key in ('test_images_clean', 'test_map50', 'test_map50_95', 'test_precision_mean', 'test_recall_mean')}
        except (OSError, ValueError):
            pass
    return {'name': 'YOLO11n', 'task': 'object detection', 'classes': config.EXPECTED_CLASSES,
            'image_size': config.IMAGE_SIZE, 'metrics': metrics,
            'source': 'reports/heldout_test_metrics.json',
            'disclaimer': 'Research prototype, not a certified smoke or fire alarm.'}
