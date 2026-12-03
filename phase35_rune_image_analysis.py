
"""
ENOCH-29 — PHASE 35
RUNE IMAGE ANALYSIS

Researcher: Tiffany J. Mathias Bowman

The original source image is never modified.
A separate grayscale research copy is created.
"""

import json
import hashlib

from pathlib import Path
from datetime import datetime, timezone
from PIL import Image, ImageOps

PROJECT_DIR = Path(__file__).resolve().parent

SOURCE_IMAGE = (
    PROJECT_DIR
    / "research_sources"
    / "liberprimus_0.jpeg"
)

OUTPUT_DIR = PROJECT_DIR / "research_sources"
GRAYSCALE_IMAGE = OUTPUT_DIR / "liberprimus_0_grayscale.png"

REPORT_FILE = PROJECT_DIR / "phase35_rune_image_analysis.json"


def calculate_sha256(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


def analyze_image():
    print("=" * 60)
    print("ENOCH-29 — PHASE 35")
    print("RUNE IMAGE ANALYSIS")
    print("=" * 60)

    if not SOURCE_IMAGE.exists():
        print("ERROR: Original image not found:")
        print(SOURCE_IMAGE)
        return

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with Image.open(SOURCE_IMAGE) as image:
        image.verify()

    with Image.open(SOURCE_IMAGE) as image:
        width, height = image.size
        image_format = image.format
        original_mode = image.mode
        file_size = SOURCE_IMAGE.stat().st_size

        grayscale = ImageOps.grayscale(image)
        grayscale.save(GRAYSCALE_IMAGE, format="PNG")

    original_hash = calculate_sha256(SOURCE_IMAGE)
    grayscale_hash = calculate_sha256(GRAYSCALE_IMAGE)

    report = {
        "project": "ENOCH-29",
        "phase": 35,
        "researcher": "Tiffany J. Mathias Bowman",
        "analysis_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "original_image": {
            "filename": SOURCE_IMAGE.name,
            "format": image_format,
            "width_pixels": width,
            "height_pixels": height,
            "mode": original_mode,
            "file_size_bytes": file_size,
            "sha256": original_hash
        },
        "grayscale_copy": {
            "filename": GRAYSCALE_IMAGE.name,
            "format": "PNG",
            "sha256": grayscale_hash,
            "original_preserved": True
        },
        "transcription_status": "Not yet performed",
        "rune_identification_status": "Requires manual verification",
        "historical_authenticity": "Not independently established"
    }

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nORIGINAL IMAGE")
    print("-" * 55)
    print("Filename:", SOURCE_IMAGE.name)
    print("Format:", image_format)
    print("Dimensions:", width, "x", height)
    print("Image mode:", original_mode)
    print("File size:", file_size, "bytes")
    print("SHA-256:", original_hash)

    print("\nGRAYSCALE RESEARCH COPY")
    print("-" * 55)
    print("Filename:", GRAYSCALE_IMAGE.name)
    print("SHA-256:", grayscale_hash)
    print("Original image preserved: True")

    print("\nEXPORTS")
    print("-" * 55)
    print("Created:", GRAYSCALE_IMAGE.name)
    print("Created:", REPORT_FILE.name)

    print("\nPhase 35 image analysis complete.")
    print("=" * 60)


if __name__ == "__main__":
    analyze_image()
