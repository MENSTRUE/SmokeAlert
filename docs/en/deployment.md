# Installation, deployment and security

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Verified local development

### Windows PowerShell execution

Prerequisites: Git, Python 3.11, Node.js/npm. Internet is needed for dependency installation. From repository root:

```powershell
git clone https://github.com/MENSTRUE/SmokeAlert.git
cd SmokeAlert
# Terminal 1: keep running
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\START_BACKEND.ps1
# Terminal 2, same repository root
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\START_FRONTEND.ps1
# Terminal 3: automated checks after dependencies are installed
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\TEST_ALL.ps1
Invoke-RestMethod http://127.0.0.1:8000/api/v1/ready
```

API docs: `http://127.0.0.1:8000/docs`; UI: `http://127.0.0.1:5173`. A **real** inference check requires `scripts/SMOKE_REAL.ps1 -ImagePath <image-path>` and inspection of HTTP response and bounding boxes. `/ready` alone is not prediction validation. The backend startup script installs requirements on each run; no Python lockfile exists.

Frontend dev server uses port 5173 and backend 8000. Screenshots from 26 Nov 2026 are available; local HTTP 200 does not prove public deployment.

## Configuration

Backend reads `MODEL_PATH`, `DETECTION_CONF` (default .25), `DETECTION_IOU` (.45), `MODEL_DEVICE` (CPU), `CORS_ORIGINS`. Frontend uses `VITE_API_BASE_URL`. Some root `.env.example` fields are not consumed; `backend/app/core/config.py` is the source of truth.

## Production readiness = NOT VERIFIED

Before public exposure, implement auth/access control, TLS proxy, edge body limits, rate limiting, resource containment, remove internal paths from readiness, sanitize logs, review privacy and licenses, test concurrency and operational reliability. Never market as certified emergency fire detection.


[Documentation index](README.md) · [Bahasa Indonesia](../id/deployment.md)
