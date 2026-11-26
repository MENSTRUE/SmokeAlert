# Reproduksibilitas, tanpa dan dengan retraining

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Jalur A — inference tanpa retraining (rekomendasi)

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

Pastikan file `.pt` benar-benar ada dan kelas `0/1` sesuai.

```powershell
Get-FileHash .\models\smokealert_yolo11n_best.pt -Algorithm SHA256
Get-FileHash .\models\smokealert_yolo11n_best.onnx -Algorithm SHA256
Invoke-RestMethod http://127.0.0.1:8000/api/v1/ready
$img = Resolve-Path .\assets\examples\manual_test\02_fire_only\AoF07810.jpg
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\SMOKE_REAL.ps1 -ImagePath $img
```

Hash referensi sementara tercatat di [model card](model_card.md); bila mismatch jangan load/execute bobot sampai sumber diverifikasi.

## Jalur B — retraining (BELUM direproduksi)

Unduh/restore D-Fire sesuai [dataset card](dataset_card.md); cocokkan `reports/clean_image_manifest.csv`, label, split, seed 42. Recovery notebook asli **belum tersedia di GitHub**. Perlu mengekspor notebook Kaggle yang dipakai, mengunci dependencies dan mendokumentasikan batch/optimizer/augmentasi sebelum mengklaim reproduce. Setelah training pilih champion di validation, lakukan test sekali, ekspor `.pt` dan `.onnx`, bandingkan metrik dengan toleransi yang ditetapkan.

## Dependency dan hardware

Train manifest: Python 3.13.16, Torch 2.11.0+cu130, Ultralytics 8.4.218, seed 42. Runtime lokal yang pemilik laporkan: Python 3.11 virtualenv, Torch 2.15.0+cpu, Ultralytics 8.4.219; ini **bukan** environment training identik. Gunakan `pip freeze` dalam laporan instalasi baru untuk traceability.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/reproducibility.md)
