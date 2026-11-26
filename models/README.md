# Model registry — YOLO11n SmokeAlert

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.


[Model card Indonesia](../docs/id/model_card.md) · [English](../docs/en/model_card.md)

## Artifact registry

| File | GitHub size | Role | Runtime |
|---|---:|---|---|
| `smokealert_yolo11n_best.pt` | 5,480,410 bytes | Selected checkpoint | Default FastAPI |
| `smokealert_yolo11n_best.onnx` | 10,483,020 bytes | Exported model | Not used by default |

Reported SHA-256 (recalculate in fresh clone): `.pt` `6BCE365DF4F915BA8BC8DA67B603A80CA157CC65D94BE119E62DEC099BB66A03`, `.onnx` `4DC6D40B8AFC0B311DB60E793F91E5DB1196A2C6F9FD45B495802F5B130A4529`.

**Input:** RGB image, Ultralytics 640px pipeline, `conf=.25`, `iou=.45`. **Classes:** `0 smoke`, `1 fire`. **Output:** bounding boxes pixel xyxy, class, confidence.

| Metrik / Metric | Validation | Held-out test |
|---|---:|---:|
| mAP@50 | 0.734261 | 0.736612 |
| mAP@50–95 | 0.420170 | 0.415028 |
| Mean precision | 0.748070 | 0.734853 |
| Mean recall | 0.663988 | 0.668199 |

Test bersih / cleaned held-out test: **4.244 images**. Smoke: AP@50 0.794456, AP@50–95 0.485083, P 0.791566, R 0.729694. Fire: AP@50 0.678769, AP@50–95 0.344972, P 0.678139, R 0.606705. Semua berasal dari `reports/heldout_test_metrics.json`.


Source: `reports/inference_metadata.json`, `run_manifest.json`, `validation_metrics.json`, `heldout_test_metrics.json`, `onnx_export_status.json`. Rerun `.pt` image inference before declaring functional; ONNX runtime parity not verified. GitHub listing: https://github.com/MENSTRUE/SmokeAlert/tree/main/models. **License review upstream pending**; MIT only covers original code.
