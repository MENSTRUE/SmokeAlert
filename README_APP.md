# SmokeAlert — Visual Detection Lab

Day 43 / 100 Days of Projects. Research prototype for image-level bounding-box detection of smoke/fire using **YOLO11n + FastAPI + React/Vite**.

## Verified evidence from experiment reports
- D-Fire clean training/validation/test images: 13,898 / 3,045 / 4,244 (see `reports/run_manifest.json`).
- Held-out test mAP@50 **73.66%**, mAP@50–95 **41.50%**, precision **73.49%**, recall **66.82%** (`reports/heldout_test_metrics.json`).
- Site/video-disjointness, false alarm rate and real-world deployment performance remain **unverified**.

## Running the application (Windows PowerShell)

```powershell
cd 'D:\porto@ day\day 43'
powershell -ExecutionPolicy Bypass -File .\scripts\START_BACKEND.ps1
# second PowerShell window:
powershell -ExecutionPolicy Bypass -File .\scripts\START_FRONTEND.ps1
# third PowerShell window:
powershell -ExecutionPolicy Bypass -File .\scripts\TEST_ALL.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\SMOKE_REAL.ps1 -ImagePath 'C:\path\image.jpg'
```

Backend `http://127.0.0.1:8000/docs`, frontend `http://127.0.0.1:5173`. Model file `models/smokealert_yolo11n_best.pt` is required; missing/wrong model returns readiness false and HTTP 503 for predictions. The browser draws boxes with image coordinates from the real API, not static examples.

**Scope boundary:** This application is **not a fire detection alarm**, cannot certify absence/presence of dangerous conditions and must not replace smoke alarms, fire services or emergency procedures. No background monitoring or notification service is included.
