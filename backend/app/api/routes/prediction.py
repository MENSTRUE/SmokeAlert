from __future__ import annotations
import io
from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import Image, ImageOps, UnidentifiedImageError
from app.core import config
from app.inference.engine import engine
from app.schemas.prediction import PredictionResponse

router = APIRouter(prefix='/api/v1')

@router.post('/predict', response_model=PredictionResponse)
async def predict(file: UploadFile = File(...)):
    if engine.model is None:
        raise HTTPException(status_code=503, detail={'code': 'MODEL_NOT_READY', 'message': engine.error or 'Model not loaded'})
    if file.content_type not in {'image/jpeg', 'image/png', 'image/webp'}:
        raise HTTPException(status_code=415, detail='Only JPEG, PNG, WebP supported')
    body = await file.read(config.MAX_UPLOAD_BYTES + 1)
    if not body:
        raise HTTPException(status_code=422, detail='Empty image')
    if len(body) > config.MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail='Maximum image size is 10 MiB')
    try:
        with Image.open(io.BytesIO(body)) as src:
            if src.format not in {'JPEG', 'PNG', 'WEBP'}:
                raise HTTPException(status_code=415, detail='File signature does not match supported format')
            if max(src.size) > config.MAX_IMAGE_SIDE or src.width < 1 or src.height < 1:
                raise HTTPException(status_code=413, detail='Image dimensions exceed allowed limit')
            image = ImageOps.exif_transpose(src).convert('RGB')
            image.load()
    except HTTPException:
        raise
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError) as exc:
        raise HTTPException(status_code=422, detail='Unable to decode image') from exc
    try:
        detections, elapsed = engine.predict(image)
    except Exception as exc:
        # Do not expose internal paths and arbitrary exception text to upload clients
        raise HTTPException(status_code=500, detail='Inference failed; inspect server logs') from exc
    counts = {c: sum(d['label'] == c for d in detections) for c in ('smoke', 'fire')}
    return {'filename': file.filename or 'image', 'width': image.width, 'height': image.height,
            'detections': detections, 'counts': counts,
            'has_smoke': counts['smoke'] > 0, 'has_fire': counts['fire'] > 0,
            'model': 'YOLO11n', 'inference_ms': elapsed,
            'disclaimer': 'Experimental image detector only. Do not rely on this application for emergency warnings.'}
