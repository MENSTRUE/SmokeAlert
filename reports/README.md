# Reports — actual experimental evidence

## Files and meaning

- `dataset_quality_gate.json`: class IDs, 21,527 raw images, 21,187 clean, 340 quarantined; zero exact cross-split hash groups.
- `run_manifest.json`: training environment, split counts, seed 42, 35 requested epochs.
- `clean_image_manifest.csv`, `quarantine_manifest.csv`: audit lineage; verify individual rows before new use.
- `image_presence_baseline.json`: image-level majority baseline, **not comparable** with detector mAP.
- `results.csv`: model training history (raw CSV; preserve).
- `validation_metrics.json`: checkpoint selected on validation fitness.
- `heldout_test_metrics.json`: held-out box detection on 4,244 cleaned test images.
- `inference_metadata.json`: model IDs/source/license warning.
- `onnx_export_status.json`: exporter status only, **not** ONNX parity.

## Scientific integrity

Metrics must be cited to their JSON source. Do not derive per-scene false alarm rate or site-independent accuracy from these files. Never overwrite archived experiment results while updating docs.

See [evaluation](../docs/id/evaluation.md), [methodology](../docs/id/methodology.md), [QA](../docs/id/quality_gate.md).
