# Reproducibility: with and without retraining

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Path A — inference without retraining (recommended)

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

Verify local `.pt` and exact class map.

```powershell
Get-FileHash .\models\smokealert_yolo11n_best.pt -Algorithm SHA256
Get-FileHash .\models\smokealert_yolo11n_best.onnx -Algorithm SHA256
Invoke-RestMethod http://127.0.0.1:8000/api/v1/ready
$img = Resolve-Path .\assets\examples\manual_test\02_fire_only\AoF07810.jpg
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\SMOKE_REAL.ps1 -ImagePath $img
```

Reference hashes are recorded in [model card](model_card.md); stop on mismatches and investigate provenance before executing untrusted weights.

## Path B — retraining (NOT reproduced)

Recover D-Fire per [dataset card](dataset_card.md); match `reports/clean_image_manifest.csv`, labels, splits and seed 42. The original Kaggle notebook is **absent from GitHub**. It must be exported and exact batch/optimizer/augmentation as well as locked dependencies recorded before claiming reproducibility. Select by validation, run held-out test only after selection, export `.pt` and `.onnx`, compare metrics with a documented tolerance.

## Environment

Training manifest: Python 3.13.16, Torch 2.11.0+cu130, Ultralytics 8.4.218, seed 42. Owner-reported local CPU runtime: Python 3.11, Torch 2.15.0+cpu, Ultralytics 8.4.219. These environments differ. Capture `pip freeze` for each validated runtime.


[Documentation index](README.md) · [Bahasa Indonesia](../id/reproducibility.md)
