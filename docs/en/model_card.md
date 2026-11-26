# Model Card — SmokeAlert YOLO11n

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Model identity and intended use

ID `smokealert_yolo11n_best`; Ultralytics YOLO11n object detector, D-Fire training data, seed 42. Intended for image analysis and research demonstrations, **not** certified emergency alerts or automated evacuation decisions.

## Input/output contract

Default `.pt`: `models/smokealert_yolo11n_best.pt`; `imgsz=640`, conf 0.25, IoU 0.45; JPEG/PNG/WebP up to 10 MiB, maximum 10,000px side. EXIF orientation is corrected and input converted to RGB; Ultralytics handles model preprocessing. Output is object detection `class_id,label,confidence,box` with pixel xyxy coordinates, not segmentation. Exactly `0:smoke`, `1:fire`.

## Weights and integrity

- `.pt`: 5,480,410 bytes in GitHub tree, previously recorded SHA-256 `6BCE365DF4F915BA8BC8DA67B603A80CA157CC65D94BE119E62DEC099BB66A03`.
- `.onnx`: 10,483,020 bytes, previously recorded SHA-256 `4DC6D40B8AFC0B311DB60E793F91E5DB1196A2C6F9FD45B495802F5B130A4529`.
- Recompute both using `Get-FileHash` on a fresh clone: these hashes were **not freshly recalculated** in this audit. Verified model listing: `https://github.com/MENSTRUE/SmokeAlert/tree/main/models`. ONNX export success **does not** establish ONNX runtime parity.
- Upstream/pretrained weight redistribution license **unverified**; code MIT does not cover these automatically.

## Performance and risks

| Metrik / Metric | Validation | Held-out test |
|---|---:|---:|
| mAP@50 | 0.734261 | 0.736612 |
| mAP@50–95 | 0.420170 | 0.415028 |
| Mean precision | 0.748070 | 0.734853 |
| Mean recall | 0.663988 | 0.668199 |

Test bersih / cleaned held-out test: **4.244 images**. Smoke: AP@50 0.794456, AP@50–95 0.485083, P 0.791566, R 0.729694. Fire: AP@50 0.678769, AP@50–95 0.344972, P 0.678139, R 0.606705. Semua berasal dari `reports/heldout_test_metrics.json`.


Limitations: domain shift, thin smoke, steam/fog, night scenes, near-duplicates/site overlap unverified, uncalibrated confidence and unmeasured field false-alarms/hour.

## No-retraining verification

Run `scripts/START_BACKEND.ps1`, assert `/api/v1/ready` true and exact classes, then `scripts/SMOKE_REAL.ps1 -ImagePath <path>` for a real image. Compare visual output to annotations before claiming correctness.


[Documentation index](README.md) · [Bahasa Indonesia](../id/model_card.md)
