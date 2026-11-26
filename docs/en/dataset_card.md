# Dataset Card — D-Fire

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Identity and source

Name: D-Fire; provider: upstream DFireDataset project; used Kaggle mirror: `loliwibu/smokealert-dataset`. Upstream: https://github.com/gaia-solutions-on-demand/DFireDataset. Exact dataset version and original LICENSE: **unverified**.

## Unit, annotations, scope

Observation: image and object annotations for smoke/fire bounding boxes. Intended only for research visual inspection, not an exhaustive representation of real incidents.

| Split | Original images | Clean images | Quarantined | Negative images | Smoke boxes | Fire boxes |
|---|---:|---:|---:|---:|---:|---:|
| Train | 14,122 | 13,898 | 224 | 6,458 | 7,538 | 9,073 |
| Validation | 3,099 | 3,045 | 54 | 1,375 | 1,692 | 2,017 |
| Test | 4,306 | 4,244 | 62 | 2,005 | 2,253 | 2,740 |
| **Total** | **21,527** | **21,187** | **340** | **9,838** | **11,483** | **13,830** |

The audit reports zero cross-split identical-hash groups, not freedom from near-duplicates or site/video overlap. Quarantined images with invalid labels are excluded from the cleaned evaluation.


## Cleaning and leakage

340 invalid-label images were quarantined and no exact cross-split hash groups were reported. Acquisition group independence was not verified; do not reuse these held-out examples for training.

## Risks and permissions

Camera, scene and environmental shifts, mist/steam false positives and dataset-specific bias need new evaluation. Redistribution rights are unverified: review source license before re-uploading bulk data or examples.


[Documentation index](README.md) · [Bahasa Indonesia](../id/dataset_card.md)
