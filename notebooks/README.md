# Notebooks — experiment lineage

## Current state

No `.ipynb` notebook appears in the GitHub `main` tree inspected on 26 Nov 2026. This directory is retained by the fixed 100 Days standard; no empty notebook has been fabricated. The experiment reports indicate Kaggle-side execution, but source notebook code and full configuration cannot be reproduced from the repository alone.

## Recovery checklist

1. Export the exact Kaggle notebook used for D-Fire / YOLO11n (do not reconstruct post-hoc as if original).
2. Record Kaggle notebook URL/version, attached dataset version, environment image, Python/Torch/Ultralytics versions and seed 42.
3. Keep source notebook under `notebooks/`, audit its data cleaning, validation selection, held-out isolation, model export and artifact provenance.
4. Execute from clean Kaggle session; compare manifest counts and metrics with `reports/`; avoid false reproducibility claims.

See [reproducibility](../docs/id/reproducibility.md) and [experiments](../docs/id/experiments.md).
