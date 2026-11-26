# Dataset Card — D-Fire

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Dataset identity / sumber

Nama: D-Fire; penyedia: proyek upstream DFireDataset; mirror yang digunakan: `loliwibu/smokealert-dataset` pada Kaggle. URL upstream: https://github.com/gaia-solutions-on-demand/DFireDataset. Versi pasti serta LICENSE upstream: **belum terverifikasi**.

## Observasi, label, populasi

Unit observasi: gambar + anotasi objek; target ialah kotak asap/api. Kelompok penggunaan: inspeksi citra eksperimen; bukan data kejadian kebakaran dunia nyata yang direpresentasikan secara sempurna.

| Split | Gambar awal | Gambar bersih | Dikarantina | Gambar negatif | Smoke boxes | Fire boxes |
|---|---:|---:|---:|---:|---:|---:|
| Train | 14,122 | 13,898 | 224 | 6,458 | 7,538 | 9,073 |
| Validation | 3,099 | 3,045 | 54 | 1,375 | 1,692 | 2,017 |
| Test | 4,306 | 4,244 | 62 | 2,005 | 2,253 | 2,740 |
| **Total** | **21,527** | **21,187** | **340** | **9,838** | **11,483** | **13,830** |

Audit melaporkan nol grup hash identik lintas split, bukan jaminan bebas near-duplicate atau overlap site/video. Gambar yang dikarantina akibat invalid label tidak dimasukkan dalam evaluasi bersih.


## Cleaning dan penggunaan

340 gambar beranotasi bermasalah dikarantina; exact-hash antar split tidak ditemukan pada audit. Independent acquisition groups tidak diverifikasi. Data contoh test tidak boleh digabung ke train.

## Risiko dan izin

Risiko ketidakseimbangan konteks kamera, bias scene, domain shift, cuaca, kabut dan uap. Izin redistribusi dataset belum diaudit; jangan mengunggah salinan penuh atau menambahkan contoh baru sebelum meninjau syarat sumber.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/dataset_card.md)
