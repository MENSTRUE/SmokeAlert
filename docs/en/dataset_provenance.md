# Dataset provenance and registry

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Dataset identity and recovery

- Research dataset: **D-Fire**; upstream [DFireDataset](https://github.com/gaia-solutions-on-demand/DFireDataset). Used Kaggle mirror: `/kaggle/input/datasets/loliwibu/smokealert-dataset/DFire_Kaggle`; mirror name does **not** prove a release version.
- Recorded local path: `D:\porto\100 day\Environment_Datasets\Day43_SmokeAlert\DFire_Kaggle\data` (not included in Git). Independent second backup: **unverified**.
- Upstream dataset commit/version, initial access date, data license and redistribution rights: **unverified**; retain upstream LICENSE and official archive hashes.
- Structure `data/train|val|test/images` and `labels`; YOLO normalized xywh, `0=smoke,1=fire`. Missing/invalid labels must not be silently relabeled as negatives.

| Split | Original images | Clean images | Quarantined | Negative images | Smoke boxes | Fire boxes |
|---|---:|---:|---:|---:|---:|---:|
| Train | 14,122 | 13,898 | 224 | 6,458 | 7,538 | 9,073 |
| Validation | 3,099 | 3,045 | 54 | 1,375 | 1,692 | 2,017 |
| Test | 4,306 | 4,244 | 62 | 2,005 | 2,253 | 2,740 |
| **Total** | **21,527** | **21,187** | **340** | **9,838** | **11,483** | **13,830** |

The audit reports zero cross-split identical-hash groups, not freedom from near-duplicates or site/video overlap. Quarantined images with invalid labels are excluded from the cleaned evaluation.

## Data policy and leakage

The audit reports 340 quarantined images with invalid labels and zero exact-hash cross-split groups. It does not establish near-duplicate, camera/site or sequence independence. Never call the dataset 'leakage-free'.

## Recovery priority

1. Verify the recorded local copy, counts and hashes. 2. Inspect a separate backup (currently unverified). 3. Obtain the specified Kaggle mirror under its permissions, verify current availability and version. 4. Compare to `reports/clean_image_manifest.csv`, `reports/quarantine_manifest.csv` and split reports. A changed mirror cannot be assumed reproducible.

The 12 examples in `assets/examples/manual_test` are labeled test-split UI samples (three per annotation category), not a new independent held-out evaluation. Provenance is `sample_manifest.csv` and `sample_metadata.json`.


[Documentation index](README.md) · [Bahasa Indonesia](../id/dataset_provenance.md)
