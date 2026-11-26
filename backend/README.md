# Backend — FastAPI / Ultralytics

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Struktur dan tanggung jawab

`app/main.py`: FastAPI lifespan + CORS; `app/core/config.py`: environment and limits; `app/inference/engine.py`: `.pt` load dan inference mutex; `app/api/routes/system.py`: health/ready/model; `prediction.py`: POST image; `app/schemas/prediction.py`: Pydantic output. `app/services/` kosong `.gitkeep`, bukan modul runtime aktif.

| Endpoint | Contract | Evidence |
|---|---|---|
| `GET /api/v1/health` | `status`, `service`, `version` | `backend/app/api/routes/system.py` |
| `GET /api/v1/ready` | `ready`, `model_loaded`, `model_path`, `error`, `classes` | `system.py` |
| `GET /api/v1/model` | model, task, class mapping, configuration, held-out summary if JSON readable | `system.py` |
| `POST /api/v1/predict` | `multipart/form-data` field `file` (JPG/PNG/WebP ≤10 MiB) → dimensions, `detections`, `counts`, flags, runtime, disclaimer | `prediction.py` |

`detections[].box` = `[x1,y1,x2,y2]` pixel coordinates on EXIF-corrected RGB input, not normalized coordinates. Empty detections indicate no boxes above threshold, **not proof of no fire**. `config.py`: confidence 0.25, IoU 0.45, `imgsz=640`, default CPU, maximum image side 10,000. HTTP 415 invalid format, 422 invalid/empty decode, 413 oversized file/dimensions, 503 unready model, 500 inference failure.

## Model, testing, security

Model dimuat saat startup; kelas harus `0 smoke`, `1 fire`. Model load bukan uji akurasi. `backend/tests/test_api.py` mempunyai tiga tes: health/ready/info, simulated unavailable, invalid/contract dengan predict mock. `3 passed` sebelumnya merupakan bukti lokal, belum rerun di sesi ini. Periksa `python -m pytest -q` dari `backend/`; lalu real-image smoke test terpisah.

### Menjalankan aplikasi Windows PowerShell

Prasyarat: Git, Python 3.11, Node.js/npm; koneksi internet hanya untuk pemasangan dependency. Dari folder repository:

```powershell
git clone https://github.com/MENSTRUE/SmokeAlert.git
cd SmokeAlert
# Terminal 1 (menyala terus)
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\START_BACKEND.ps1
# Terminal 2, di root repo yang sama
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\START_FRONTEND.ps1
# Terminal 3: tes otomatis, membutuhkan dependency terpasang
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\TEST_ALL.ps1
Invoke-RestMethod http://127.0.0.1:8000/api/v1/ready
```

API docs: `http://127.0.0.1:8000/docs`; UI: `http://127.0.0.1:5173`. Untuk uji inferensi **nyata**, jalankan `scripts/SMOKE_REAL.ps1 -ImagePath <path-gambar>`; periksa status HTTP dan hasil kotak, bukan hanya output `ready`. Skrip start backend menjalankan `pip install -r requirements.txt` setiap start dan tidak menggunakan dependency lock Python.

CORS hanya untuk origin dev secara default; belum ada auth/rate limiting, jadi jangan ekspos port API publik. `MODEL_PATH` dapat override checkpoint tepercaya. Lihat [arsitektur](../docs/id/architecture.md), [pemulihan](../docs/id/disaster_recovery.md).
