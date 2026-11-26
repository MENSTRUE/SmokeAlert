# SmokeAlert — Day 43 | 100 Days of Projects

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Executive summary

SmokeAlert mempelajari deteksi **bounding box** asap dan api pada gambar untuk membantu inspeksi visual dalam konteks riset. Sasaran: peneliti ML, pembelajar computer vision, dan pengembang prototipe inspeksi. Model YOLO11n hasil eksperimen D-Fire dijalankan melalui FastAPI dan UI React. **Bukan** alat yang menjamin deteksi kebakaran; tidak ada alarm, deteksi video real-time, atau jaminan false-alarm lapangan.

**Pertanyaan riset:** seberapa baik detector ringan ini memetakan kotak asap/api pada split D-Fire yang dibersihkan, dan bagaimana menghubungkan checkpoint asli dengan UI teruji tanpa menciptakan hasil palsu?

## Before → Now → Next

- **Before:** audit D-Fire, karantina label, training dan pemilihan checkpoint validasi; hasil disimpan di `reports/`.
- **Now:** model `.pt` tersedia; FastAPI dan React tersedia; pemilik telah menunjukkan `3 passed` pytest, `/ready` dengan model_loaded true dan HTTP 200 lokal. Verifikasi end-to-end per-file belum dilampirkan sebagai log CI.
- **Next:** audit near-duplicate dan source-site leakage, tes prediksi E2E terarsip, ONNX parity, backup/restore bersih, verifikasi lisensi upstream dan deployment security.

## Status fitur

| Fitur | Status | Batas bukti |
|---|---|---|
| Upload JPG/PNG/WebP + prediksi bounding box | Kode tersedia | Belum ada golden-image regression |
| Model `.pt` dengan mapping `0 smoke`, `1 fire` | Teruji dimuat lokal | Bukan verifikasi semua gambar |
| API health/ready/model | Teruji HTTP lokal | Health saja tidak memuat model |
| React + halaman analyzer/metrics | Berjalan lokal | Build log lengkap tidak terarsip di repo |
| ONNX export | Artefak & laporan ada | ONNX Runtime parity BELUM diuji |
| Video/live alerts, production monitoring | Tidak diimplementasikan | Tidak boleh diklaim |

## Arsitektur dan alur

```mermaid
flowchart LR
 U[Browser: React/Vite] -->|POST image| A[FastAPI /api/v1/predict]
 A --> V[Pillow format, size, EXIF validation]
 V --> Y[Ultralytics YOLO11n .pt]
 Y --> B[xyxy boxes + confidence + counts]
 B --> U
 R[reports/heldout_test_metrics.json] --> M[GET /api/v1/model]
 M --> U
```

| Endpoint | Contract | Evidence |
|---|---|---|
| `GET /api/v1/health` | `status`, `service`, `version` | `backend/app/api/routes/system.py` |
| `GET /api/v1/ready` | `ready`, `model_loaded`, `model_path`, `error`, `classes` | `system.py` |
| `GET /api/v1/model` | model, task, class mapping, configuration, held-out summary if JSON readable | `system.py` |
| `POST /api/v1/predict` | `multipart/form-data` field `file` (JPG/PNG/WebP ≤10 MiB) → dimensions, `detections`, `counts`, flags, runtime, disclaimer | `prediction.py` |

`detections[].box` = `[x1,y1,x2,y2]` pixel coordinates on EXIF-corrected RGB input, not normalized coordinates. Empty detections indicate no boxes above threshold, **not proof of no fire**. `config.py`: confidence 0.25, IoU 0.45, `imgsz=640`, default CPU, maximum image side 10,000. HTTP 415 invalid format, 422 invalid/empty decode, 413 oversized file/dimensions, 503 unready model, 500 inference failure.

## Dataset dan provenance

Sumber riset: [DFireDataset upstream](https://github.com/gaia-solutions-on-demand/DFireDataset). Input eksperimen tercatat sebagai `/kaggle/input/datasets/loliwibu/smokealert-dataset/DFire_Kaggle`. Salinan yang digunakan lokal pembuat tercatat di `D:\porto\100 day\Environment_Datasets\Day43_SmokeAlert\DFire_Kaggle`, tetapi **tidak ikut di-clone sebagai dataset penuh**. Versi resmi, lisensi data, dan hak redistribusi perlu diaudit upstream. Gambar contoh yang masuk repo merupakan subset test untuk inspeksi manual, bukan independent external test.

| Split | Gambar awal | Gambar bersih | Dikarantina | Gambar negatif | Smoke boxes | Fire boxes |
|---|---:|---:|---:|---:|---:|---:|
| Train | 14,122 | 13,898 | 224 | 6,458 | 7,538 | 9,073 |
| Validation | 3,099 | 3,045 | 54 | 1,375 | 1,692 | 2,017 |
| Test | 4,306 | 4,244 | 62 | 2,005 | 2,253 | 2,740 |
| **Total** | **21,527** | **21,187** | **340** | **9,838** | **11,483** | **13,830** |

Audit melaporkan nol grup hash identik lintas split, bukan jaminan bebas near-duplicate atau overlap site/video. Gambar yang dikarantina akibat invalid label tidak dimasukkan dalam evaluasi bersih.

**Class IDs:** `0=smoke`, `1=fire`, format anotasi YOLO `[class, x_center, y_center, width, height]` ternormalisasi. Train/validation/test sudah tersedia dari sumber; tidak ada bukti group/site-disjointness. Audit belum menyingkirkan seluruh near duplicates.

## Arsitektur model, eksperimen dan pemilihan champion

YOLO11n, Ultralytics; image size 640, training seed 42, epochs requested 35, Python 3.13.16/Torch 2.11.0+cu130/Ultralytics 8.4.218 (Kaggle log). Pemilihan `best.pt` menggunakan **training-time validation fitness**; held-out dievaluasi sesudah pemilihan. Baseline `image_presence_baseline.json` adalah klasifikasi image-level majority dan **tidak boleh** dibandingkan langsung dengan mAP deteksi. Tidak ada pembuktian banyak kandidat model dalam repo; jangan mengklaim perbandingan arsitektur luas.

| Metrik / Metric | Validation | Held-out test |
|---|---:|---:|
| mAP@50 | 0.734261 | 0.736612 |
| mAP@50–95 | 0.420170 | 0.415028 |
| Mean precision | 0.748070 | 0.734853 |
| Mean recall | 0.663988 | 0.668199 |

Test bersih / cleaned held-out test: **4.244 images**. Smoke: AP@50 0.794456, AP@50–95 0.485083, P 0.791566, R 0.729694. Fire: AP@50 0.678769, AP@50–95 0.344972, P 0.678139, R 0.606705. Semua berasal dari `reports/heldout_test_metrics.json`.

![Confusion matrix](assets/plots/confusion_matrix.png)

*Confusion matrix eksperimen; interpretasi bergantung pada konfigurasi evaluasi asal, bukan matriks klasifikasi image-level.*

![Normalized confusion matrix](assets/plots/confusion_matrix_normalized.png)

*Normalisasi confusion matrix dari eksperimen yang tersedia.*

![Held-out prediction gallery](assets/plots/test_prediction_gallery.png)

*Galeri prediksi yang sudah ada, bukan pengganti foto asli atau test set independen.*

![Screenshot aplikasi](assets/screenshots/Screenshot%202026-11-26%20084700.png)

*Screenshot UI lokal pada 26 November 2026; bukan bukti deployment publik.*

## Artefak dan kontrak inference

- `models/smokealert_yolo11n_best.pt` (5,480,410 bytes dalam tree GitHub): runtime default.
- `models/smokealert_yolo11n_best.onnx` (10,483,020 bytes): artefak ekspor, runtime aplikasi **tidak** menggunakan ONNX.
- Hash tercatat di [Model registry](models/README.md), tetapi periksa ulang lokal dengan `Get-FileHash`. Upstream weights/data license belum dipastikan.
- Ultralytics melakukan preprocessing pada `model.predict`, termasuk penyesuaian ukuran masukan. Tidak ada preprocessing manual tersendiri pada server selain EXIF transpose + convert RGB.

## Instalasi, pengujian, pemulihan

### Menjalankan aplikasi Windows PowerShell

Prasyarat: Git, Python 3.11, Node.js/npm; koneksi internet hanya untuk pemasangan dependency. Dari folder repository:

```powershell
git clone https://github.com/MENSTRUE/SmokeAlert.git
cd SmokeAlert
# Terminal 1 (menyala terus)
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\START_BACKEND.ps1
# Terminal 2, di root repo yang sama
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\START_FRONTEND.ps1
# Terminal 3: tes otomatis, membutuhkan dependency terpasang
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\TEST_ALL.ps1
Invoke-RestMethod http://127.0.0.1:8000/api/v1/ready
```

API docs: `http://127.0.0.1:8000/docs`; UI: `http://127.0.0.1:5173`. Untuk uji inferensi **nyata**, jalankan `scripts/SMOKE_REAL.ps1 -ImagePath <path-gambar>`; periksa status HTTP dan hasil kotak, bukan hanya output `ready`. Skrip start backend menjalankan `pip install -r requirements.txt` setiap start dan tidak menggunakan dependency lock Python.

Sebelum menjalankan di host baru, periksa `LICENSE` dan izin bobot; jangan memakai `git pull` sebagai satu-satunya backup. Jalur tanpa training, pemulihan, dan retraining ada di [reproducibility](docs/id/reproducibility.md) dan [disaster recovery](docs/id/disaster_recovery.md).

## Risiko, keamanan, privacy, batasan

Input dibatasi tipe MIME/tanda tangan, 10 MiB, sisi 10.000 px; tetap ada risiko decompression/DoS yang membutuhkan pembatasan upstream. CORS lokal dibatasi melalui `CORS_ORIGINS`. Tidak tersedia auth, rate-limits, observability, retention policy formal, HTTPS termination, dan deployment production. Endpoint `/ready` mengembalikan path filesystem dan pesan kesalahan model; jangan mengeksposnya secara publik tanpa hardening. Tidak ada persistensi gambar eksplisit dalam kode API.

Generalitas terhadap kabut/uap, perubahan domain, video kamera tertentu, objek kecil dan false positive lapangan **belum dievaluasi secara memadai**. mAP pada test terbersihkan tidak sama dengan sensitivitas alarm tersertifikasi.

## Roadmap dan acceptance criteria

1. **P0:** lisensi upstream dan checkpoint ditinjau; bukti/izin dicatat.
2. **P0:** 12 contoh manual diberi hasil inferensi nyata & pemeriksaan kotak (bukan evaluasi baru).
3. **P1:** restore di direktori baru, hash checkpoint sama, API/model/frontend tes pass.
4. **P1:** audit camera/video/site-disjoint dan near-duplicate; laporkan perubahan hasil bila ada.
5. **P2:** benchmark ONNX parity, latency CPU/GPU, kalibrasi false alarms dan robustness; hardening sebelum deployment.

## FAQ

**Apakah API hidup berarti model benar?** Tidak. `/health` menunjukkan proses API, `/ready` memeriksa bobot/kelas; prediksi memerlukan `/predict`.

**Apakah ONNX sudah dipakai?** Tidak, runtime default memakai `.pt`.

**Apakah angka test bisa dianggap kinerja dunia nyata?** Tidak. Evaluasi hanya split bersih D-Fire dan punya risiko domain shift.

**Lisensi?** `LICENSE` MIT untuk kode orisinal; lisensi dataset dan pretrained weights harus diperiksa terpisah.

## Dokumentasi & referensi

- [Dataset provenance](docs/id/dataset_provenance.md) · [Dataset card](docs/id/dataset_card.md) · [Metodologi](docs/id/methodology.md) · [Eksperimen](docs/id/experiments.md)
- [Model card](docs/id/model_card.md) · [Evaluasi](docs/id/evaluation.md) · [Arsitektur](docs/id/architecture.md)
- [Reproduksibilitas](docs/id/reproducibility.md) · [Deployment](docs/id/deployment.md) · [Troubleshooting](docs/id/troubleshooting.md) · [Pemulihan](docs/id/disaster_recovery.md) · [Batasan](docs/id/limitations.md)
- [Audit klaim dan QA](docs/id/quality_gate.md) · [English docs](docs/en/README.md)

Rujukan primer: [DFireDataset upstream](https://github.com/gaia-solutions-on-demand/DFireDataset), [Ultralytics](https://docs.ultralytics.com/), [FastAPI](https://fastapi.tiangolo.com/), [Vite](https://vite.dev/).
