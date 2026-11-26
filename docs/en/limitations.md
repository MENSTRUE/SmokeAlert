# Limitations and claim boundaries

> **Claim boundary:** SmokeAlert is a research image object detector, **not** a certified fire alarm, safety notification system, or field reliability assurance. Model confidence is not calibrated risk probability.

**Evidence:** `reports/run_manifest.json`, `reports/dataset_quality_gate.json`, `reports/validation_metrics.json`, `reports/heldout_test_metrics.json`, `backend/app/`, and the GitHub `main` inventory inspected on 26 November 2026. Owner-supplied local test logs do not constitute a fresh CI run.

## Research

- Results rely on cleaned D-Fire split. Independent source-video/site groups and near-duplicate absence were not demonstrated; no external domain benchmark.
- Confidence is uncalibrated and not a safety-risk probability. Steam, fog, bright sunlight, darkness and small flame performance not broken down.
- Image-presence baseline and box detection mAP are incomparable. No field false-alarms/hour testing.

## Software and operations

- Single-image upload only; no live video/webcam, continuous monitoring, notifications or certified fire alarm functionality.
- Local UI evidence exists, but no public deployment CI, clean-room restore, ONNX runtime parity or stress tests.
- No authentication or rate limiting, and `/ready` leaks internal paths. Public service would require security hardening.
- Dataset and pretrained model license rights and separate backup remain unverified.

**Do not claim:** production-ready, real-time fire alarm, independent benchmark, guaranteed safe scenes, or ONNX parity PASS without evidence.


[Documentation index](README.md) · [Bahasa Indonesia](../id/limitations.md)
