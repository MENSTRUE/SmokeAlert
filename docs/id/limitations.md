# Keterbatasan dan batas klaim

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Penelitian

- Train/test bergantung pada D-Fire cleaned split; true independence antar source-video/site dan near-duplicate tidak dibuktikan. Tidak ada external domain benchmark.
- Model belum dikalibrasi; confidence tidak sama dengan risiko keselamatan. Kesalahan smoke vs fog, steam, backlight, malam dan api kecil belum dikuantifikasi.
- Baseline image-level tidak sebanding langsung dengan mAP bounding-box. Evaluasi threshold sensitif; no false alarms/hour benchmark.

## Software dan operasi

- Aplikasi hanya upload gambar, bukan video/webcam, monitoring realtime, push notification, atau certified alarms.
- Frontend sudah ditampilkan lokal, tetapi belum ada CI public deploy, restore clean-room, ONNX parity atau load/performance stress test.
- FastAPI tidak punya auth/rate limit. `/ready` mengungkap path internal. Ukuran upload dibatasi; public service perlu hardening lagi.
- Pembatasan lisensi bobot pretrained dan dataset belum dipastikan. README lama belum menjamin backup dataset terpisah.

**Dilarang menyatakan:** production-ready, real-time fire alarm, independent benchmark, 100% safe/no fire, ONNX parity PASS tanpa bukti.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/limitations.md)
