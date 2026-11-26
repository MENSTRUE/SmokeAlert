# SmokeAlert FastAPI backend

- Entry: `app.main:app` (FastAPI).
- `GET /api/v1/health`: process status; no checkpoint guarantee.
- `GET /api/v1/ready`: whether the trained model was loaded with verified class mapping.
- `GET /api/v1/model`: fixed model configuration and held-out metrics from JSON if present.
- `POST /api/v1/predict`: multipart `file` image/jpeg, image/png or image/webp, up to 10 MiB. Returns pixel xyxy bounding boxes, per-class counts, inference time and safety disclaimer. No file persistence or fake fallback.

## Run on Windows
From repository root: `powershell -ExecutionPolicy Bypass -File scripts/START_BACKEND.ps1`. Requires Python 3.11 and `models/smokealert_yolo11n_best.pt` trusted checkpoint. Endpoint: `http://127.0.0.1:8000/docs`.

## Test
`backend/.venv/Scripts/python.exe -m pytest -q` from `backend/`. Tests include mock response contract and invalid uploads; real image inference must be verified separately using `scripts/SMOKE_REAL.ps1`.

## Limitations
No video, persistence, streaming, notifications, authentication, rate limiting or certified safety detection. Keep loopback-only. Class map must be exactly `0:smoke`, `1:fire`. ONNX asset is not used by default. PyTorch checkpoint remains the inference source. Uploaded images are processed in memory, although underlying server logging behavior depends on environment.
