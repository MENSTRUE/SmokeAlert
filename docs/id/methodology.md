# Metodologi penelitian

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Pipeline yang tercatat

1. Discovery D-Fire → 2. validasi pasangan image/YOLO label → 3. quarantine invalid labels (340) → 4. audit hash exact antarsplit → 5. split bersih yang mengikuti asal train/val/test → 6. baseline presence image-level terpisah → 7. fine-tune YOLO11n → 8. champion berdasarkan validation fitness → 9. evaluasi held-out → 10. ekspor PyTorch dan ONNX.

## Konfigurasi yang dapat ditelusuri

`reports/run_manifest.json`: seed 42; input 640; epochs requested 35; Python 3.13.16, Torch 2.11.0+cu130, Ultralytics 8.4.218. Detail optimizer/batch serta preprocessing augmentation harus dikonfirmasi pada notebook Kaggle asal: notebook tidak disertakan di repository.

API menggunakan Pillow untuk EXIF orientation dan RGB; runtime Ultralytics mengelola resizing/letterboxing; IoU 0.45, confidence 0.25, CPU default untuk app. Nilai inference bukan nilai training selection.

| Split | Gambar awal | Gambar bersih | Dikarantina | Gambar negatif | Smoke boxes | Fire boxes |
|---|---:|---:|---:|---:|---:|---:|
| Train | 14,122 | 13,898 | 224 | 6,458 | 7,538 | 9,073 |
| Validation | 3,099 | 3,045 | 54 | 1,375 | 1,692 | 2,017 |
| Test | 4,306 | 4,244 | 62 | 2,005 | 2,253 | 2,740 |
| **Total** | **21,527** | **21,187** | **340** | **9,838** | **11,483** | **13,830** |

Audit melaporkan nol grup hash identik lintas split, bukan jaminan bebas near-duplicate atau overlap site/video. Gambar yang dikarantina akibat invalid label tidak dimasukkan dalam evaluasi bersih.



[Lanjut: indeks dokumentasi](README.md) · [English](../en/methodology.md)
