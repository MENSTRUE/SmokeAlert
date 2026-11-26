# System architecture and API

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Diagram

```mermaid
flowchart LR
 U[Browser: React/Vite] -->|POST image| A[FastAPI /api/v1/predict]
 A --> V[Pillow format, size, EXIF validation]
 V --> Y[Ultralytics YOLO11n .pt]
 Y --> B[xyxy boxes + confidence + counts]
 B --> U
 R[reports/heldout_test_metrics.json] --> M[GET /api/v1/model]
 M --> U
```


## Implemented components

`backend/app/main.py` FastAPI lifespan loads the `.pt` YOLO; `inference/engine.py` predicts under mutex; `routes/prediction.py` validates uploads and returns pixel boxes; `routes/system.py` serves health/readiness/metadata. React 19/Vite/TypeScript UI in `frontend/src/App.tsx` supports upload, overlay and research metrics from the API. Empty `frontend/src/components` / hooks / pages directories are `.gitkeep` placeholders, not separate production modules.

| Endpoint | Contract | Evidence |
|---|---|---|
| `GET /api/v1/health` | `status`, `service`, `version` | `backend/app/api/routes/system.py` |
| `GET /api/v1/ready` | `ready`, `model_loaded`, `model_path`, `error`, `classes` | `system.py` |
| `GET /api/v1/model` | model, task, class mapping, configuration, held-out summary if JSON readable | `system.py` |
| `POST /api/v1/predict` | `multipart/form-data` field `file` (JPG/PNG/WebP ≤10 MiB) → dimensions, `detections`, `counts`, flags, runtime, disclaimer | `prediction.py` |

`detections[].box` = `[x1,y1,x2,y2]` pixel coordinates on EXIF-corrected RGB input, not normalized coordinates. Empty detections indicate no boxes above threshold, **not proof of no fire**. `config.py`: confidence 0.25, IoU 0.45, `imgsz=640`, default CPU, maximum image side 10,000. HTTP 415 invalid format, 422 invalid/empty decode, 413 oversized file/dimensions, 503 unready model, 500 inference failure.


## Integration and failure modes

Frontend API origin uses `VITE_API_BASE_URL` (see `frontend/.env.example`). Backend CORS defaults to two loopback origins; change `CORS_ORIGINS` explicitly for another host. `/ready` true is not inference correctness. Exposed model paths and load errors should be removed or protected before public deployment.


[Documentation index](README.md) · [Bahasa Indonesia](../id/architecture.md)
