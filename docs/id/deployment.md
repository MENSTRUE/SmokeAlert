# Instalasi, deployment dan keamanan

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Local dev yang teruji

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

Frontend dev server berjalan pada 5173 dan backend pada 8000. Screenshot 26 November 2026 tersedia; test HTTP 200 lokal bukan deployment publik.

## Konfigurasi

Backend `MODEL_PATH`, `DETECTION_CONF` (default 0.25), `DETECTION_IOU` (0.45), `MODEL_DEVICE` (`cpu`), `CORS_ORIGINS`. Frontend `VITE_API_BASE_URL` perlu mengarah ke API yang benar. `.env.example` root berisi variabel yang tidak semuanya dipakai aplikasi—`backend/app/core/config.py` adalah source of truth.

## Production readiness = BELUM

Sebelum publikasi perlu autentikasi/otorisasi, TLS reverse proxy, pembatasan upload/body pada edge, rate limiting, DoS/resource containment, penghapusan path internal dari readiness, log sanitization, audit privacy, lisensi model/data, serta pengujian concurrency dan kalibrasi reliability. Jangan mengiklankan sebagai alarm kebakaran.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/deployment.md)
