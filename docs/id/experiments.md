# Eksperimen dan pemilihan champion

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Rangkaian yang tercatat

Champion `YOLO11n`, checkpoint `best.pt`, dipilih berdasarkan **training-time validation fitness** (lihat `reports/validation_metrics.json`). Test bersih baru dievaluasi setelah pemilihan. Epoch requested 35; file `reports/results.csv` tersedia untuk audit kurva; belum ada notebook di `notebooks/`, sehingga tidak ada bukti reproduksi training dari awal di GitHub.

Baseline `reports/image_presence_baseline.json`: strategi majority constant image-level; val macro-F1 0, exact-match accuracy 0.45156. **Tidak sebanding langsung dengan detection mAP.** Tidak ada bukti benchmark multi-arsitektur yang dapat diklaim.

| Metrik / Metric | Validation | Held-out test |
|---|---:|---:|
| mAP@50 | 0.734261 | 0.736612 |
| mAP@50–95 | 0.420170 | 0.415028 |
| Mean precision | 0.748070 | 0.734853 |
| Mean recall | 0.663988 | 0.668199 |

Test bersih / cleaned held-out test: **4.244 images**. Smoke: AP@50 0.794456, AP@50–95 0.485083, P 0.791566, R 0.729694. Fire: AP@50 0.678769, AP@50–95 0.344972, P 0.678139, R 0.606705. Semua berasal dari `reports/heldout_test_metrics.json`.


Batasan: seluruh metrik berasal dari clean split D-Fire; jangan memindahkan angka ke independent external data.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/experiments.md)
