# Scripts — Windows PowerShell and dataset examples

## Existing entry points

| Script | Usage | Side effects |
|---|---|---|
| `START_BACKEND.ps1` | Start FastAPI 8000 | Creates .venv if needed, installs requirements |
| `START_FRONTEND.ps1` | Start Vite 5173 | `npm install`, opens dev process |
| `TEST_ALL.ps1` | Backend pytest + frontend production build | Generates build outputs |
| `SMOKE_REAL.ps1 -ImagePath <path>` | Sends true file to `/predict` | Needs running backend |
| `PREPARE_TEST_IMAGES.py` | Select 12 labeled D-Fire test examples | Previously backed up prior manual_test and wrote examples |

## Boundaries

Scripts operate locally; no production deployment is implemented. `TEST_ALL` includes mocked inference and requires separate real-image validation. Do not invoke PREPARE_TEST_IMAGES automatically on every run or overwrite established samples. Do not commit secrets. See [troubleshooting](../docs/id/troubleshooting.md).
