# Model registry — Day 43

Checkpoint: `models/smokealert_yolo11n_best.pt` (YOLO11n D-Fire object detection, classes in exact order `0: smoke`, `1: fire`). ONNX export: `models/smokealert_yolo11n_best.onnx` (export report present). Runtime default uses `.pt` through Ultralytics, input `imgsz=640`, `conf=0.25`, `iou=0.45`; the preprocessing is handled by Ultralytics. Checkpoint provenance is recorded in `reports/inference_metadata.json` and `reports/run_manifest.json`. A successful ONNX export report is not proof of ONNX runtime parity; runtime tests remain pending.

Recorded local hashes in prior PowerShell check (recompute before trusting):
- `.pt` SHA256 `6BCE365DF4F915BA8BC8DA67B603A80CA157CC65D94BE119E62DEC099BB66A03`
- `.onnx` SHA256 `4DC6D40B8AFC0B311DB60E793F91E5DB1196A2C6F9FD45B495802F5B130A4529`

`GET /api/v1/ready` verifies model load and classes, not prediction correctness. Dataset/source weight redistribution licensing remains to be reviewed. Never treat this prototype as an emergency alarm.
