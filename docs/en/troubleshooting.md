# Troubleshooting

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Symptom → cause → verification

| Symptom | Possible cause | Check/action |
|---|---|---|
| `/health` OK but `/ready` false | Missing/corrupt model or class mismatch | Inspect `.pt`, hash, backend logs and `MODEL_PATH` |
| Upload 415 | MIME or image signature rejected | Use genuine JPG/PNG/WebP |
| Upload 413 | >10 MiB or side >10,000 px | Resize a copy without modifying originals |
| Upload 422 | Empty/corrupt image | Verify Pillow decoder independently |
| API 503 | Model not loaded | Check `/api/v1/ready` and server logs |
| Frontend fetch error | Backend down, wrong API base URL, CORS | Check port 8000, `VITE_API_BASE_URL`, `CORS_ORIGINS` |
| npm unavailable | Node missing or PATH issue | `node --version`; `npm.cmd --version` |
| Slow pip | Start script reinstalls requirements check | Observe output, keep local venv |
| ONNX not in use | Default engine loads `.pt` | Requires implementation and parity tests |
| No boxes on real image | threshold, domain shift or false negative | Save response and inspect labels; never infer safety |

**QA:** `scripts/TEST_ALL.ps1` runs pytest and Vite build. The pytest positive predict case mocks inference, so it is not a substitute for real-image golden regression.


[Documentation index](README.md) · [Bahasa Indonesia](../id/troubleshooting.md)
