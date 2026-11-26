# Frontend — React 19, TypeScript, Vite

> **Batas klaim:** SmokeAlert adalah prototipe riset pendeteksi objek pada gambar, **bukan** alarm kebakaran, sistem notifikasi keselamatan, atau perangkat tersertifikasi. Tingkat keyakinan model bukan probabilitas risiko yang terkalibrasi.

**Sumber bukti:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, kode pada `backend/app/`, dan pemeriksaan repo `main` 26 November 2026. Status lokal yang diberikan pembuat tidak sama dengan tes CI baru.

## Implementasi dan navigasi

`src/App.tsx` saat audit menyimpan UI utama, state upload/hasil, readiness dan overlay; `src/styles.css` tema dark responsif; `src/main.tsx` bootstrap; `index.html` entry. `src/components`, hooks, pages, services, types, styles dibuat sebagai direktori standar tetapi belum berisi modul aktif. Jangan menyatakan aplikasi multi-route hanya dari menu UI.

## API dan UX

Browser mengirim `multipart/form-data` field `file` ke FastAPI. Backend mengembalikan pixel-coordinate xyxy; overlay harus diskalakan terhadap dimensi gambar yang benar. Ada loading/empty/error states pada UI, tetapi accessibility, E2E visual regression, dan unit UI belum diverifikasi secara otomatis. Tidak ada live camera/video atau simulated predictions.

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


Lakukan `npm.cmd ci` bila lockfile kompatibel; `npm.cmd run build` wajib PASS sebelum rilis. Set `VITE_API_BASE_URL` agar cocok dengan endpoint backend dan `CORS_ORIGINS`. Jangan mengasumsikan HTTP 200 membuktikan inferensi. Lihat [kontrak API](../docs/id/architecture.md) dan [troubleshooting](../docs/id/troubleshooting.md).
