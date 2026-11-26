# AGENTS.md — SmokeAlert operational engineering contract

## Objective and source of truth

Maintain an evidence-based D-Fire smoke/fire image detection research prototype. Priority: actual source code/tests → recorded experiment artifacts in `reports/` → original dataset manifests → model checkpoint metadata → documentation. Never make code match a narrative by fabricating evidence.

## Structure invariants

Fixed roots: `notebooks`, `models`, `reports`, `assets`, `backend`, `frontend`, `docs/id`, `docs/en`, `scripts`; preserve existing files, no `datasets/` root. Do not fill empty directories with nonfunctional source. Notebook absent: do not invent original research history.

## Before → Now → Next

Before: clean D-Fire subset + YOLO11n training and held-out test. Now: `.pt` inference backend, React frontend, local owner logs and artifacts. Next: confirm licenses, reproduce Kaggle notebook, independent leakage audit, real-image E2E, clean-room recovery, ONNX parity.

## Code change protocol

Before editing inspect Git status and diff; changes must be minimal and scoped. Never overwrite checkpoint/report/test metrics. Model map exactly `{0:'smoke',1:'fire'}`; preserve `imgsz=640` unless change explicitly measured. Restrict uploads and validate content, record errors without leaking internals. Frontend must call real API, not mock response.

## Dataset and scientific integrity

Retain train/val/test isolation; validation selects champion; held-out not used to tune. Exact-hash audit is not near-duplicate/site disjoint verification. Never compare image-level baseline against detection mAP; don't call model 'fire alarm'. Preserve dataset license and source before redistribution. Model `.pt` is the runtime; `.onnx` parity unverified.

## Security and tests

Before merging: run Python pytest, frontend build, `/health`, `/ready`, and `SMOKE_REAL.ps1` on valid real image; log result with git SHA and model hash. Protect secrets, avoid public exposure until auth/rate limits/TLS/privacy are reviewed. Never commit `.env`, `.venv`, `node_modules`.

## Documentation and evidence

Keep docs/id and docs/en coverage equivalent. Update README + component READMEs when applicable. Images must link to real assets via relative paths; screenshots cannot imply field deployment. All metric values cite experiment files.

## Definition of Done

1. Scoped diff reviewed. 2. Tests with recorded outcomes. 3. Artifact hashes and provenance checked. 4. Claim matrix updated. 5. Links checked. 6. Unverified areas stated explicitly. 7. Professional commit, never force push casually.

## Prohibited

Invented test numbers, dummy inference presented as real, moving files to satisfy a template, training over existing champion without reason, leaking user data, deleting recovery artifacts, claiming certified safety or ONNX parity without tests.
