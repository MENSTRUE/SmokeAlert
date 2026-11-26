# Implementasi aplikasi SmokeAlert — Day 43

**Status:** kode backend/frontend dan automated tests tersedia dalam patch. Hasil tes pada Windows pengguna dan inferensi gambar nyata **belum diverifikasi** sampai perintah dijalankan. Dataset D-Fire: `reports/run_manifest.json`, 21.187 gambar bersih; train 13.898, validation 3.045, test 4.244, dengan 340 gambar dikarantina. Exact hash split overlap dilaporkan nol; independensi lokasi/video tidak terbukti.

Model YOLO11n, 2 kelas (`smoke`, `fire`). Test mAP@50 0,736612, mAP@50–95 0,415028, mean precision 0,734853 dan mean recall 0,668199. Metrik tersebut **object detection, bukan accuracy image classification**. Jangan gunakan untuk keputusan keselamatan.

## Instalasi
1. Pastikan bobot `.pt` di `models/` dan laporan asli tetap ada. Jalankan `scripts/START_BACKEND.ps1`, lalu `scripts/START_FRONTEND.ps1` dari terminal berbeda.
2. Jalankan `scripts/TEST_ALL.ps1` untuk pytest dan build frontend.
3. Panggil `scripts/SMOKE_REAL.ps1 -ImagePath 'C:\path	o\photo.jpg'` untuk uji API dengan gambar nyata; tidak otomatis membuktikan prediksi benar.
4. Repo menggunakan struktur tetap A–K, tanpa folder `datasets/` baru. Model ONNX disimpan sebagai artefak sekunder dan belum diuji dengan pembandingan parity.

## Batasan
Tidak ada video realtime, sirene, SMS/push, login, monitoring, atau deteksi kebakaran tersertifikasi. Belum ada evaluasi false alarms per jam, suhu/steam/haze, scene-disjoint atau uji lapangan. API hanya bind localhost. Belum ada pengujian keamanan produksi atau load testing.
