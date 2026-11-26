# Backup dan disaster recovery

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## RPO/RTO dan prioritas

Belum ada RPO/RTO teruji. Sasaran prosedural: memulihkan **inference tanpa retraining** lebih dahulu. Folder kerja lokal bukan backup; simpan salinan terenkripsi di drive/host kedua sesuai izin lisensi. Jangan memasukkan secret ke backup publik.

### Inventaris wajib backup

1. Source + Git SHA (`git rev-parse HEAD`), `README`, `docs`, `scripts`. 2. `models/*.pt` + `.onnx` dan checksum SHA-256. 3. `reports/*` dan notebook Kaggle **bila berhasil diekspor**. 4. Dataset resmi/metadata lisensi/manifest di penyimpanan terpisah bila hak mengizinkan. 5. `pip freeze`, `node --version`, lock frontend. Jangan backup `.venv`/`node_modules` sebagai satu-satunya environment.

### Backup copy dengan verifikasi (PowerShell)

```powershell
$root = 'D:\porto\100 day\day 43'
$backup = 'E:\SmokeAlert_Backup' # GANTI dengan drive kedua yang memang ada
if (!(Test-Path 'E:\')) { throw 'Drive backup kedua tidak tersedia' }
New-Item -ItemType Directory -Force -Path $backup | Out-Null
robocopy $root $backup /E /XD .git .venv node_modules dist /XF .env /R:2 /W:2
if ($LASTEXITCODE -ge 8) { throw "Robocopy gagal: $LASTEXITCODE" }
Get-FileHash (Join-Path $root 'models\smokealert_yolo11n_best.pt') -Algorithm SHA256
Get-FileHash (Join-Path $backup 'models\smokealert_yolo11n_best.pt') -Algorithm SHA256
```

### Restore di lingkungan baru

1. Clone repo GitHub ke direktori baru atau gunakan salinan offline Git; verifikasi commit. 2. Recover bobot `.pt` dari repo/backup, cek hash dengan registry. 3. Instal Python 3.11/Node, dependency dan jalankan `TEST_ALL.ps1`. 4. Start API/frontend; cek health **dan** ready. 5. Jalankan `SMOKE_REAL.ps1` dengan foto dari `assets/examples/manual_test` dan simpan output + screenshot. 6. Bandingkan model hash, class mapping, response contract dan log. 7. Bila perlu retraining, pemulihan notebook/data harus dilakukan terpisah; saat ini notebook asli belum ada di repo.

### Pengujian disaster recovery

Status: **BELUM TERUJI** pada clean-room. Catat tanggal, operator, commit, salinan backup, checksum, waktu restore, dan artefak tes. Jangan menandai recovery PASS hanya karena file ZIP dapat diekstrak.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/disaster_recovery.md)
