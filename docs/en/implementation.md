# SmokeAlert application implementation — Day 43

**Status:** backend/frontend source and automated tests are provided, but real inference and Windows execution remain **unverified** until run. D-Fire experiment `reports/run_manifest.json` records 21,187 clean images; train 13,898, validation 3,045, test 4,244; 340 quarantined. No exact image hash overlap reported; independent video/site groups unverified.

YOLO11n classes `0: smoke`, `1: fire`; test mAP@50 0.736612, mAP@50–95 0.415028, mean precision 0.734853, mean recall 0.668199. Detection metrics are NOT image-level accuracy.

## Setup
Run `scripts/START_BACKEND.ps1` and `scripts/START_FRONTEND.ps1` from separate PowerShell terminals. Run `scripts/TEST_ALL.ps1` for pytest plus frontend build. Run `scripts/SMOKE_REAL.ps1 -ImagePath 'C:\path\photo.jpg'` against a running backend for actual inference. ONNX export is archived, not the default backend runtime.

## Safety and limitations
No certified alarm, camera stream, persistent upload storage, notifications, authentication, rate limiting, field validation or production security hardening. Do not rely on this app for emergency decisions.
