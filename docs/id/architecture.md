# Arsitektur sistem dan API

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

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


## Komponen nyata

`backend/app/main.py` FastAPI + lifespan memuat YOLO `.pt`; `inference/engine.py` melakukan inferensi dengan mutex; `routes/prediction.py` memvalidasi upload dan mengembalikan koordinat; `routes/system.py` health, readiness, metadata. React 19/Vite/TypeScript tersedia pada `frontend/src/App.tsx`, menampilkan upload, overlay box dan riset metrik dari API. `frontend/src/components`, hooks, pages dll hanya placeholder `.gitkeep`, bukan bukti pemecahan modul UI.

| Endpoint | Contract | Evidence |
|---|---|---|
| `GET /api/v1/health` | `status`, `service`, `version` | `backend/app/api/routes/system.py` |
| `GET /api/v1/ready` | `ready`, `model_loaded`, `model_path`, `error`, `classes` | `system.py` |
| `GET /api/v1/model` | model, task, class mapping, configuration, held-out summary if JSON readable | `system.py` |
| `POST /api/v1/predict` | `multipart/form-data` field `file` (JPG/PNG/WebP ≤10 MiB) → dimensions, `detections`, `counts`, flags, runtime, disclaimer | `prediction.py` |

`detections[].box` = `[x1,y1,x2,y2]` pixel coordinates on EXIF-corrected RGB input, not normalized coordinates. Empty detections indicate no boxes above threshold, **not proof of no fire**. `config.py`: confidence 0.25, IoU 0.45, `imgsz=640`, default CPU, maximum image side 10,000. HTTP 415 invalid format, 422 invalid/empty decode, 413 oversized file/dimensions, 503 unready model, 500 inference failure.


## Kontrak, integrasi, failure modes

Frontend API origin via `VITE_API_BASE_URL` (cek `frontend/.env.example`). Backend default CORS dua origin lokal; jika origin berubah, sesuaikan `CORS_ORIGINS`. `/ready` true bukan pemeriksaan inferensi semua data. Endpoint mengembalikan path model dan pesan error pada readiness, berisiko kebocoran lingkungan jika dipublikasikan.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/architecture.md)
