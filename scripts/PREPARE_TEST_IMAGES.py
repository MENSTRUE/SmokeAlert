from pathlib import Path
from PIL import Image, ImageOps
import random
import shutil
import hashlib
import csv
import json
from datetime import datetime

ROOT = Path(r"D:\porto\100 day\day 43")
DATA = Path(
    r"D:\porto\100 day\Environment_Datasets"
    r"\Day43_SmokeAlert\DFire_Kaggle\data\test"
)

IMAGES = DATA / "images"
LABELS = DATA / "labels"

OUT = ROOT / "assets" / "examples" / "manual_test"
BACKUPS = ROOT.parent / "SmokeAlert_Sample_Backups"

CATEGORIES = {
    "01_smoke_only": [],
    "02_fire_only": [],
    "03_smoke_and_fire": [],
    "04_negative": [],
}

TARGET_PER_CATEGORY = 3
SEED = 43

random.seed(SEED)

if not IMAGES.is_dir():
    raise RuntimeError(f"Test images missing: {IMAGES}")

if not LABELS.is_dir():
    raise RuntimeError(f"Test labels missing: {LABELS}")

# Backup old generated folder before replacing.
if OUT.exists():
    BACKUPS.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = BACKUPS / f"manual_test_backup_{stamp}"

    if backup.exists():
        raise RuntimeError(f"Backup already exists: {backup}")

    shutil.move(str(OUT), str(backup))
    print("[BACKUP]", backup)

OUT.mkdir(parents=True, exist_ok=False)

for category in CATEGORIES:
    (OUT / category).mkdir(parents=True)

def read_yolo_labels(path):
    """
    Return class IDs for valid YOLO annotations.
    Missing labels are not treated as confirmed negatives.
    """
    if not path.is_file():
        return None

    classes = set()

    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()

        for line in lines:
            if not line.strip():
                continue

            values = line.split()
            if len(values) != 5:
                return None

            cls_float = float(values[0])
            cls = int(cls_float)

            if cls_float != cls or cls not in (0, 1):
                return None

            box = [float(v) for v in values[1:]]

            if not all(0 <= v <= 1 for v in box):
                return None

            if box[2] <= 0 or box[3] <= 0:
                return None

            classes.add(cls)

        return classes

    except (ValueError, UnicodeError, OSError):
        return None


def dhash(image):
    """64-bit difference hash for approximate visual similarity."""
    gray = ImageOps.exif_transpose(image).convert("L")
    gray = gray.resize((9, 8))

    pixels = list(gray.getdata())
    bits = 0

    for y in range(8):
        for x in range(8):
            left = pixels[y * 9 + x]
            right = pixels[y * 9 + x + 1]
            bits = (bits << 1) | int(left > right)

    return bits


def image_signature(path):
    try:
        with Image.open(path) as image:
            image.load()
            if image.width < 128 or image.height < 128:
                return None
            return dhash(image)
    except Exception:
        return None


# Scan only original held-out test images.
all_images = sorted(
    p for p in IMAGES.iterdir()
    if p.is_file()
    and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
)

stats = {
    "images_seen": len(all_images),
    "missing_or_invalid_label": 0,
    "invalid_image": 0,
}

for image_path in all_images:
    label_path = LABELS / (image_path.stem + ".txt")
    classes = read_yolo_labels(label_path)

    if classes is None:
        stats["missing_or_invalid_label"] += 1
        continue

    if classes == {0}:
        group = "01_smoke_only"
    elif classes == {1}:
        group = "02_fire_only"
    elif classes == {0, 1}:
        group = "03_smoke_and_fire"
    else:
        group = "04_negative"

    CATEGORIES[group].append((image_path, label_path))

# Selection across all categories, with duplicate rejection.
selected_hashes = []
selected_names = set()
rows = []

for category, candidates in CATEGORIES.items():
    random.shuffle(candidates)

    selected = 0

    # First pass: stronger visual diversity.
    # Second pass: allow moderate similarity if needed.
    for min_distance in (14, 8):
        if selected >= TARGET_PER_CATEGORY:
            break

        for image_path, label_path in candidates:
            if selected >= TARGET_PER_CATEGORY:
                break

            if image_path.name in selected_names:
                continue

            signature = image_signature(image_path)

            if signature is None:
                stats["invalid_image"] += 1
                continue

            if any(
                (signature ^ existing).bit_count() < min_distance
                for existing in selected_hashes
            ):
                continue

            target_dir = OUT / category
            image_target = target_dir / image_path.name
            label_target = target_dir / label_path.name

            if image_target.exists():
                continue

            # Preserve original image bytes and labels.
            shutil.copy2(image_path, image_target)
            shutil.copy2(label_path, label_target)

            sha = hashlib.sha256(
                image_target.read_bytes()
            ).hexdigest()

            rows.append({
                "category": category,
                "image": image_target.relative_to(OUT).as_posix(),
                "label": label_target.relative_to(OUT).as_posix(),
                "source_image": str(image_path),
                "source_label": str(label_path),
                "sha256": sha,
                "split": "original_test",
                "purpose": "manual_ui_and_inference_check",
            })

            selected_hashes.append(signature)
            selected_names.add(image_path.name)
            selected += 1

            print(f"[SELECTED] {category}: {image_path.name}")

    if selected < TARGET_PER_CATEGORY:
        print(
            f"[WARNING] {category}: only {selected}/"
            f"{TARGET_PER_CATEGORY} sufficiently diverse samples"
        )

# Write provenance manifest.
manifest = OUT / "sample_manifest.csv"

with manifest.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "category", "image", "label",
            "source_image", "source_label",
            "sha256", "split", "purpose"
        ]
    )

    writer.writeheader()
    writer.writerows(rows)

metadata = {
    "source": str(DATA),
    "split": "test",
    "classes": {"0": "smoke", "1": "fire"},
    "selection_seed": SEED,
    "target_per_category": TARGET_PER_CATEGORY,
    "selected_count": len(rows),
    "category_candidates": {
        name: len(items)
        for name, items in CATEGORIES.items()
    },
    "scan_statistics": stats,
    "notes": [
        "Original image bytes preserved.",
        "Labels copied from existing YOLO annotations.",
        "Missing labels are not classified as negatives.",
        "Visual diversity is approximate, not site independence.",
        "Manual UI samples are not new independent test data.",
        "No training or evaluation metric was generated."
    ],
}

(OUT / "sample_metadata.json").write_text(
    json.dumps(metadata, indent=2),
    encoding="utf-8"
)

print("\n============================================")
print("SMOKEALERT ORIGINAL TEST IMAGE SET")
print("============================================")
print("Total selected:", len(rows))

for category in CATEGORIES:
    count = sum(r["category"] == category for r in rows)
    print(f"{category}: {count}")

print("\nSource:", DATA)
print("Output:", OUT)
print("Backup:", BACKUPS)
print("Manifest:", manifest)
print("============================================")
