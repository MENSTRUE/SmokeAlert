# Matriks klaim dan quality gate

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Hasil audit terhadap commit `main` 26 November 2026

| Klaim | Bukti | Status | Risiko |
|---|---|---|---|
| Struktur A–K tersedia | GitHub tree | PASS (keberadaan) | `.gitkeep` bukan implementasi |
| Dataset cleaned 21.187 | `reports/dataset_quality_gate.json` | RECORDED | Bukan audit ulang raw data |
| Nol cross-split identical hashes | quality gate | RECORDED | Near-duplicate/site belum diuji |
| Held-out mAP@50 0.736612 | `reports/heldout_test_metrics.json` | RECORDED | Cleaned D-Fire only |
| Kelas model 0 smoke,1 fire | inference metadata, config, owner `/ready` log | LOCALLY VERIFIED | Real-image correctness terpisah |
| Model `.pt` + `.onnx` tersimpan | Git tree | PASS (existence) | hash perlu verifikasi ulang |
| ONNX parity runtime | Tidak ada parity test | UNKNOWN | Jangan klaim ekuivalensi |
| API pytest 3 passed | Log user 26 Nov | LOCALLY REPORTED | mock predict, bukan E2E inferensi |
| Frontend HTTP 200 | Log user 26 Nov & screenshots | LOCALLY REPORTED | tidak membuktikan hasil deteksi |
| Notebook `.ipynb` retraining | Tidak ada dalam tree | FAIL (absent) | Tidak reproducible from repo only |
| Lisensi pretrained model/dataset | `inference_metadata.json` warns | UNKNOWN | Legal redistribution review |
| Backup kedua dan clean-room restore | Tidak ada bukti | UNKNOWN | Disaster recovery unverified |

### Status link dan artefak

Semua tautan relatif di paket patch diperiksa terhadap file pada GitHub tree atau patch. Link eksternal upstream **belum dicek HTTP end-to-end** dalam lingkungan pengguna. Browser screenshot tidak menyatakan status aplikasi server publik.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/quality_gate.md)
