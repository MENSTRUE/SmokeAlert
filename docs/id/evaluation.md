# Evaluasi dan analisis kesalahan

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Desain validasi

Pemilihan `best.pt` menggunakan validation fitness, bukan held-out. Test final ialah 4.244 gambar bersih dari 4.306 sumber test. Jangan menggabungkan metrik validation dan test atau menganggap 12 sampel galeri sebagai external test.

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

### Batas error analysis

Per-class AP dan contoh prediksi tersedia; false-positive categories, false-negative breakdown, false alarms per hour, interval kepercayaan, uji site-disjoint dan temuan per-cuaca belum dibuktikan. Metrik `image_presence_baseline.json` bukan detection baseline; hindari perbandingan langsung.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/evaluation.md)
