# Experiments and champion selection

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Recorded experiments

Champion: YOLO11n `best.pt` selected using **training-time validation fitness** (`reports/validation_metrics.json`), with held-out test inspected after selection. Requested epochs 35; `reports/results.csv` exists, but no `.ipynb` is committed, so end-to-end fresh training reproducibility cannot yet be demonstrated.

`reports/image_presence_baseline.json` is an image-level majority-constant baseline with val macro-F1 0 and exact-match accuracy 0.45156. **Do not compare it directly against object detection mAP.** No evidence of multiple detection architecture comparisons is available.

| Metrik / Metric | Validation | Held-out test |
|---|---:|---:|
| mAP@50 | 0.734261 | 0.736612 |
| mAP@50–95 | 0.420170 | 0.415028 |
| Mean precision | 0.748070 | 0.734853 |
| Mean recall | 0.663988 | 0.668199 |

Test bersih / cleaned held-out test: **4.244 images**. Smoke: AP@50 0.794456, AP@50–95 0.485083, P 0.791566, R 0.729694. Fire: AP@50 0.678769, AP@50–95 0.344972, P 0.678139, R 0.606705. Semua berasal dari `reports/heldout_test_metrics.json`.


All scores belong to cleaned D-Fire split, not an external independent dataset.


[Documentation index](README.md) · [Bahasa Indonesia](../id/experiments.md)
