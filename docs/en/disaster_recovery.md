# Backup and disaster recovery

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Recovery target

No tested RPO/RTO has been established. First restore **inference without retraining**. A local working folder is not an independent backup; maintain an encrypted second copy consistent with upstream license rights. Do not publish secrets.

### Essential backup inventory

1. Source and Git SHA, docs and scripts. 2. `.pt`/`.onnx` plus SHA-256. 3. Experiment reports and Kaggle notebook **once exported**. 4. Authorized original dataset, license and manifests on a second drive. 5. `pip freeze`, Node version and frontend lockfile. `.venv`/`node_modules` alone are not reproducible backups.

### Verified-copy procedure (PowerShell)

```powershell
$root = 'D:\porto\100 day\day 43'
$backup = 'E:\SmokeAlert_Backup' # CHANGE to a real second drive
if (!(Test-Path 'E:\')) { throw 'Backup drive is unavailable' }
New-Item -ItemType Directory -Force -Path $backup | Out-Null
robocopy $root $backup /E /XD .git .venv node_modules dist /XF .env /R:2 /W:2
if ($LASTEXITCODE -ge 8) { throw "Robocopy failed: $LASTEXITCODE" }
Get-FileHash (Join-Path $root 'models\smokealert_yolo11n_best.pt') -Algorithm SHA256
Get-FileHash (Join-Path $backup 'models\smokealert_yolo11n_best.pt') -Algorithm SHA256
```

### Clean restore path

1. Clone GitHub at a recorded commit or restore offline source. 2. Recover `.pt`, check SHA-256. 3. Install Python 3.11/Node, dependencies; run `TEST_ALL.ps1`. 4. Start API/UI; check health **and** ready. 5. Run `SMOKE_REAL.ps1` using a real `assets/examples/manual_test` image and archive response/screenshots. 6. Compare class map, hashes and contract. 7. Full retraining needs dataset/notebook recovery separately; original notebook absent from GitHub.

### Recovery drill

Status **NOT VERIFIED** in clean-room. Record date, operator, commit, second-copy location, checksums, restore duration and test outputs before declaring PASS. ZIP extractability alone does not prove recovery.


[Documentation index](README.md) · [Bahasa Indonesia](../id/disaster_recovery.md)
