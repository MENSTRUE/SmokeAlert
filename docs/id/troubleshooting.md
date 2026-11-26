# Troubleshooting

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Gejala → penyebab → pemeriksaan

| Gejala | Penyebab yang mungkin | Periksa dan tindakan |
|---|---|---|
| `/health` OK namun `/ready` false | Bobot tidak ditemukan atau kelas tidak cocok | `Get-Item models\smokealert_yolo11n_best.pt`; `Get-FileHash`; log backend; periksa `MODEL_PATH` |
| Upload 415 | MIME / tanda tangan gambar ditolak | Gunakan JPG, PNG atau WebP asli |
| Upload 413 | >10 MiB atau sisi >10.000px | Kurangi dimensi pada salinan (jangan ubah sumber asli) |
| Upload 422 | Gambar kosong/rusak | Verifikasi decoder Pillow di luar API |
| API 503 | Model tidak ready | `GET /api/v1/ready`, lihat log server |
| Frontend gagal `fetch` | Backend mati, API URL salah, CORS | Periksa port 8000, `VITE_API_BASE_URL`, `CORS_ORIGINS` |
| `npm` tidak tersedia | Node tidak terpasang/PATH | `node --version`; `npm.cmd --version` |
| `pip` lama | Start script memasang requirements saat dijalankan | Pantau output; gunakan environment lokal yang tersimpan |
| ONNX tidak digunakan | Default engine memuat `.pt` | Butuh implementasi + parity test sebelum mengganti runtime |
| Tidak ada prediksi pada gambar nyata | threshold/domain shift/false negative | Simpan gambar dan response; periksa label; jangan simpulkan gambar aman |

**QA:** `scripts/TEST_ALL.ps1` menjalankan pytest + Vite build; tes pytest memakai mock pada response prediksi dan tidak menggantikan golden-image inference.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/troubleshooting.md)
