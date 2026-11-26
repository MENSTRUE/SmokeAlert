# Asal dataset dan registri

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Identitas dan pengambilan ulang

- Dataset riset: **D-Fire**; sumber upstream [DFireDataset](https://github.com/gaia-solutions-on-demand/DFireDataset). Mirror/derivasi yang dipakai: `/kaggle/input/datasets/loliwibu/smokealert-dataset/DFire_Kaggle`. Nama mirror **bukan** bukti versi resmi.
- Lokasi lokal tercatat: `D:\porto\100 day\Environment_Datasets\Day43_SmokeAlert\DFire_Kaggle\data`. Folder tersebut bukan bagian repository Git. Backup kedua: **belum terverifikasi**.
- Versi/commit dataset upstream, tanggal akses awal, lisensi dataset dan izin redistribusi: **belum terverifikasi**; kumpulkan metadata upstream, salinan LICENSE dan hash archive.
- Format data: `data/train|val|test/images` dan `labels`, anotasi YOLO normalized xywh dengan `0=smoke,1=fire`. File tanpa anotasi yang valid tidak otomatis dianggap negative.

| Split | Gambar awal | Gambar bersih | Dikarantina | Gambar negatif | Smoke boxes | Fire boxes |
|---|---:|---:|---:|---:|---:|---:|
| Train | 14,122 | 13,898 | 224 | 6,458 | 7,538 | 9,073 |
| Validation | 3,099 | 3,045 | 54 | 1,375 | 1,692 | 2,017 |
| Test | 4,306 | 4,244 | 62 | 2,005 | 2,253 | 2,740 |
| **Total** | **21,527** | **21,187** | **340** | **9,838** | **11,483** | **13,830** |

Audit melaporkan nol grup hash identik lintas split, bukan jaminan bebas near-duplicate atau overlap site/video. Gambar yang dikarantina akibat invalid label tidak dimasukkan dalam evaluasi bersih.

## Kebijakan data dan leakage

Audit mencatat 340 sampel karantina invalid label dan 0 exact-hash cross-split groups. Belum terbukti near-duplicate disjoint, camera/site/sequence disjoint atau independensi dataset eksternal. Karena itu hindari klaim 'leakage-free'.

## Jalur akses ulang

1. Cek salinan lokal di atas, pastikan count dan hash manifest. 2. Cek backup kedua (belum dibuktikan). 3. Jika tidak ada, ambil dari mirror Kaggle yang tertulis, cek akses/policy dan versi yang tersedia. 4. Bandingkan file/kelas/split dengan `reports/clean_image_manifest.csv`, `reports/quarantine_manifest.csv`, serta count report. Jika tidak identik, jangan otomatis menganggap hasil eksperimen direproduksi.

12 gambar contoh pada `assets/examples/manual_test` adalah sampel test (3 untuk tiap kategori berdasarkan label) untuk UI manual saja; `sample_manifest.csv` dan `sample_metadata.json` mencatat provenance. Tidak dijadikan held-out baru.


[Lanjut: indeks dokumentasi](README.md) · [English](../en/dataset_provenance.md)
