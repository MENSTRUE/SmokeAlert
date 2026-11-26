# Evaluation and error analysis

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Evaluation protocol

Validation fitness selected `best.pt`; the held-out test was evaluated afterward. Final test uses 4,244 cleaned images of 4,306 source test images. Do not mix validation/test values or treat 12 UI gallery samples as external validation.

| Metrik / Metric | Validation | Held-out test |
|---|---:|---:|
| mAP@50 | 0.734261 | 0.736612 |
| mAP@50–95 | 0.420170 | 0.415028 |
| Mean precision | 0.748070 | 0.734853 |
| Mean recall | 0.663988 | 0.668199 |

Test bersih / cleaned held-out test: **4.244 images**. Smoke: AP@50 0.794456, AP@50–95 0.485083, P 0.791566, R 0.729694. Fire: AP@50 0.678769, AP@50–95 0.344972, P 0.678139, R 0.606705. Semua berasal dari `reports/heldout_test_metrics.json`.


![Confusion matrix](../../assets/plots/confusion_matrix.png)
![Normalized confusion matrix](../../assets/plots/confusion_matrix_normalized.png)
![Prediction examples](../../assets/plots/test_prediction_gallery.png)

### Error analysis boundaries

Per-class AP and prediction examples exist, but false-positive types, false negatives by condition, field false alarms/hour, uncertainty intervals, site-disjoint tests and weather subgroup metrics remain unverified. The image-presence majority baseline is not a comparable object detection baseline.


[Documentation index](README.md) · [Bahasa Indonesia](../id/evaluation.md)
