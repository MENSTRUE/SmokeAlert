# Claim matrix and quality gate

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Audit at `main`, 26 Nov 2026

| Claim | Evidence | Status | Risk |
|---|---|---|---|
| A–K directory roots | GitHub tree | PASS (existence) | `.gitkeep` does not imply implementation |
| 21,187 cleaned images | `reports/dataset_quality_gate.json` | RECORDED | Raw dataset not re-audited |
| No exact cross-split duplicates | quality gate | RECORDED | Near duplicates/site untested |
| Held-out mAP@50 .736612 | `reports/heldout_test_metrics.json` | RECORDED | Clean D-Fire only |
| Model classes 0 smoke,1 fire | metadata/config/owner `/ready` log | LOCALLY VERIFIED | Real-image correctness is separate |
| `.pt` + `.onnx` committed | Git tree | PASS (existence) | Hash recheck required |
| ONNX runtime parity | No parity test | UNKNOWN | Do not claim equivalence |
| API pytest 3 passed | Owner log 26 Nov | LOCALLY REPORTED | Predict contract test uses mocks |
| Frontend HTTP 200 | Owner log/screenshots 26 Nov | LOCALLY REPORTED | Not a prediction check |
| Retraining `.ipynb` | Missing from tree | FAIL (absent) | Cannot reproduce training from repo alone |
| Pretrained/model dataset license | `inference_metadata.json` warning | UNKNOWN | Redistribution rights review |
| Second backup and clean-room restore | No evidence | UNKNOWN | Recovery unverified |

### Links and assets

Relative links in this patch are checked against GitHub tree and patch files. External upstream HTTP availability was **not** exhaustively checked in the user's environment. Local UI screenshots do not prove public deployment.


[Documentation index](README.md) · [Bahasa Indonesia](../id/quality_gate.md)
