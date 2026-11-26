# Research methodology

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Recorded pipeline

1. D-Fire discovery → 2. image/YOLO-label validation → 3. quarantine 340 invalid annotations → 4. exact cross-split hashing → 5. retain cleaned source train/val/test → 6. separate image-level presence baseline → 7. YOLO11n fine-tuning → 8. choose checkpoint by validation fitness → 9. final held-out evaluation → 10. PyTorch and ONNX export.

## Traceable configuration

`reports/run_manifest.json`: seed 42, input 640, requested 35 epochs, Python 3.13.16, Torch 2.11.0+cu130, Ultralytics 8.4.218. Exact batch/optimizer/augmentation must be recovered from the original Kaggle notebook, which is absent from GitHub.

At API inference, Pillow applies EXIF transpose and RGB conversion; Ultralytics handles resize/letterboxing. App conf 0.25, IoU 0.45, default CPU. These are application inference settings, not validation-selection claims.

| Split | Original images | Clean images | Quarantined | Negative images | Smoke boxes | Fire boxes |
|---|---:|---:|---:|---:|---:|---:|
| Train | 14,122 | 13,898 | 224 | 6,458 | 7,538 | 9,073 |
| Validation | 3,099 | 3,045 | 54 | 1,375 | 1,692 | 2,017 |
| Test | 4,306 | 4,244 | 62 | 2,005 | 2,253 | 2,740 |
| **Total** | **21,527** | **21,187** | **340** | **9,838** | **11,483** | **13,830** |

The audit reports zero cross-split identical-hash groups, not freedom from near-duplicates or site/video overlap. Quarantined images with invalid labels are excluded from the cleaned evaluation.



[Documentation index](README.md) · [Bahasa Indonesia](../id/methodology.md)
