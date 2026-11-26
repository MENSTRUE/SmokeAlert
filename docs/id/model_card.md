# Model Card — SmokeAlert YOLO11n

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Identitas, kegunaan dan larangan

**ID:** smokealert_yolo11n_best; arsitektur Ultralytics YOLO11n, task object detection, dataset D-Fire, seed 42. Dimaksudkan untuk analisis citra dan demonstrasi prototipe. **Tidak** untuk alarm kebakaran, keputusan evakuasi otomatis atau klaim keselamatan.

## Kontrak input-output

`.pt` default: `models/smokealert_yolo11n_best.pt`; `imgsz=640`, confidence 0.25, IoU 0.45; upload JPG/PNG/WebP maksimal 10 MiB, sisi ≤10.000 px, EXIF transpose dan RGB. Preprocessing YOLO ditangani Ultralytics. Output: satu daftar `class_id,label,confidence,box` xyxy **dalam piksel input**, bukan segmentasi. Urutan kelas tetap `0:smoke`, `1:fire`.

## Bobot dan integritas

- `.pt`: 5,480,410 byte pada tree GitHub; SHA-256 sebelumnya tercatat `6BCE365DF4F915BA8BC8DA67B603A80CA157CC65D94BE119E62DEC099BB66A03`.
- `.onnx`: 10,483,020 byte; hash sebelumnya `4DC6D40B8AFC0B311DB60E793F91E5DB1196A2C6F9FD45B495802F5B130A4529`.
- Kedua hash **perlu dicek ulang** dengan `Get-FileHash` pada clone baru; tidak diukur ulang pada sesi ini. URL model yang dapat diverifikasi: `https://github.com/MENSTRUE/SmokeAlert/tree/main/models`. ONNX export report `ok=true` **tidak** membuktikan parity inference.
- Lisensi redistribusi bobot upstream/pretrained YOLO11: **belum terverifikasi**, jangan samakan dengan MIT code.

## Kinerja

| Metrik / Metric | Validation | Held-out test |
|---|---:|---:|
| mAP@50 | 0.734261 | 0.736612 |
| mAP@50–95 | 0.420170 | 0.415028 |
| Mean precision | 0.748070 | 0.734853 |
| Mean recall | 0.663988 | 0.668199 |

Test bersih / cleaned held-out test: **4.244 images**. Smoke: AP@50 0.794456, AP@50–95 0.485083, P 0.791566, R 0.729694. Fire: AP@50 0.678769, AP@50–95 0.344972, P 0.678139, R 0.606705. Semua berasal dari `reports/heldout_test_metrics.json`.


Bias dan risiko: domain shift (kamera/pegunungan, uap, kabut, asap tipis, malam), near-duplicate dan site leakage belum tuntas; confidence belum dikalibrasi; field false alarm per hour belum diuji.

## Verifikasi tanpa training

Jalankan `scripts/START_BACKEND.ps1`; `GET /api/v1/ready` harus true dan mapping cocok. Jalankan `scripts/SMOKE_REAL.ps1 -ImagePath <path>` untuk contoh test nyata. Periksa hasil visual dan anotasi sebelum membuat klaim.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/model_card.md)
