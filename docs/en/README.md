# Technical Documentation — English

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

Dokumentasi berdasarkan kode dan laporan yang tersedia pada `main` (26 November 2026). Semua file `docs/en` memiliki pasangan setara pada `docs/id`.

- [Dataset provenance and registry](dataset_provenance.md)
- [Dataset Card — D-Fire](dataset_card.md)
- [Research methodology](methodology.md)
- [Experiments and champion selection](experiments.md)
- [Model Card — SmokeAlert YOLO11n](model_card.md)
- [Evaluation and error analysis](evaluation.md)
- [System architecture and API](architecture.md)
- [Reproducibility: with and without retraining](reproducibility.md)
- [Installation, deployment and security](deployment.md)
- [Troubleshooting](troubleshooting.md)
- [Limitations and claim boundaries](limitations.md)
- [Backup and disaster recovery](disaster_recovery.md)
- [Claim matrix and quality gate](quality_gate.md)

[Root README](../../README.md) · [Other language](../id/README.md)
