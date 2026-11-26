from __future__ import annotations
import threading
from pathlib import Path
from typing import Any
from time import perf_counter
from PIL import Image
from app.core import config

class DetectionEngine:
    def __init__(self) -> None:
        self.model: Any = None
        self.error: str | None = None
        self.lock = threading.Lock()
        self.model_path: Path = config.MODEL_PATH
        self.names: dict[int, str] = {}

    def load(self) -> None:
        with self.lock:
            if self.model is not None:
                return
            self.error = None
            if not self.model_path.is_file():
                self.error = f'Model file not found: {self.model_path}'
                return
            try:
                from ultralytics import YOLO
                candidate = YOLO(str(self.model_path), task='detect')
                names = {int(k): str(v).lower() for k, v in dict(candidate.names).items()}
                if names != config.EXPECTED_CLASSES:
                    raise ValueError(f'Unexpected model classes: {names}. Expected {config.EXPECTED_CLASSES}')
                self.model = candidate
                self.names = names
            except Exception as exc:
                self.model = None
                self.error = f'{type(exc).__name__}: {exc}'

    def predict(self, image: Image.Image) -> tuple[list[dict], float]:
        if self.model is None:
            raise RuntimeError(self.error or 'Model not loaded')
        t0 = perf_counter()
        with self.lock:
            outputs = self.model.predict(
                source=image, imgsz=config.IMAGE_SIZE,
                conf=config.CONFIDENCE, iou=config.IOU,
                device=config.DEVICE, verbose=False, save=False,
            )
        elapsed_ms = round((perf_counter() - t0) * 1000, 2)
        result = outputs[0]
        detections: list[dict] = []
        for box in result.boxes:
            cid = int(box.cls[0].item())
            score = float(box.conf[0].item())
            xyxy = [round(float(v), 2) for v in box.xyxy[0].tolist()]
            detections.append({'class_id': cid, 'label': self.names[cid], 'confidence': round(score, 5), 'box': xyxy})
        return sorted(detections, key=lambda d: d['confidence'], reverse=True), elapsed_ms

engine = DetectionEngine()
