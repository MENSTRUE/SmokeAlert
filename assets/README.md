# Assets — visual and manual evidence

## Actual inventory

- `plots/confusion_matrix.png` and `confusion_matrix_normalized.png`: experiment detector confusion matrices, not image-level baseline.
- `plots/test_prediction_gallery.png`: existing inference gallery; do **not** crop it with equal grid slices and pass the fragments as original test images.
- `examples/annotation_preview.png` and `examples/results.png`: existing examples whose provenance must be maintained.
- `screenshots/Screenshot 2026-11-26 084700.png` and three other timestamps: local UI evidence, not a public deployment check.
- `examples/manual_test/`: 12 original image/YOLO label pairs, grouped smoke-only, fire-only, both, negative, with `sample_manifest.csv` and `sample_metadata.json`. Subset of existing test split; not independent holdout.
- `diagrams/`: empty tracked directory; architecture is documented with Mermaid in `docs/`.

## Policy

Never modify visual results or present illustration as a real prediction. Keep relative links in README working. Check image source and licensing before redistribution. See [evaluation](../docs/id/evaluation.md), [dataset card](../docs/id/dataset_card.md).
