# Dokumentasi Teknis — Bahasa Indonesia

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

Dokumentasi berdasarkan kode dan laporan yang tersedia pada `main` (26 November 2026). Semua file `docs/id` memiliki pasangan setara pada `docs/en`.

- [Asal dataset dan registri](dataset_provenance.md)
- [Dataset Card — D-Fire](dataset_card.md)
- [Metodologi penelitian](methodology.md)
- [Eksperimen dan pemilihan champion](experiments.md)
- [Model Card — SmokeAlert YOLO11n](model_card.md)
- [Evaluasi dan analisis kesalahan](evaluation.md)
- [Arsitektur sistem dan API](architecture.md)
- [Reproduksibilitas, tanpa dan dengan retraining](reproducibility.md)
- [Instalasi, deployment dan keamanan](deployment.md)
- [Troubleshooting](troubleshooting.md)
- [Keterbatasan dan batas klaim](limitations.md)
- [Backup dan disaster recovery](disaster_recovery.md)
- [Matriks klaim dan quality gate](quality_gate.md)

[Root README](../../README.md) · [Other language](../en/README.md)
