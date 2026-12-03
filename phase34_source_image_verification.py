
"""
ENOCH-29 — PHASE 34
SOURCE IMAGE VERIFICATION

Researcher: Tiffany J. Mathias Bowman

Downloads and fingerprints the Imgur-hosted source image.
"""

import json
import hashlib
import urllib.request
import urllib.error
import struct

from pathlib import Path
from datetime import datetime, timezone

SOURCE_URL = "https://i.imgur.com/m4ZdcTq.jpeg"

PROJECT_DIR = Path(__file__).resolve().parent
SOURCE_DIR = PROJECT_DIR / "research_sources"

IMAGE_PATH = SOURCE_DIR / "liberprimus_0.jpeg"
REPORT_PATH = PROJECT_DIR / "phase34_source_verification.json"


def calculate_sha256(data):
    return hashlib.sha256(data).hexdigest()


def identify_image(data):
    """Identify common image formats and dimensions."""

    if data.startswith(b"\xff\xd8\xff"):
        image_format = "JPEG"

        try:
            from PIL import Image
            import io

            with Image.open(io.BytesIO(data)) as image:
                width, height = image.size

        except ImportError:
            width, height = None, None

        return image_format, width, height

    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        width, height = struct.unpack(">II", data[16:24])
        return "PNG", width, height

    if data.startswith((b"GIF87a", b"GIF89a")):
        width, height = struct.unpack("<HH", data[6:10])
        return "GIF", width, height

    return "UNKNOWN", None, None


def download_image():
    print("Connecting to Imgur...")

    request = urllib.request.Request(
        SOURCE_URL,
        headers={
            "User-Agent": "ENOCH-29 Research/1.0"
        }
    )

    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = response.read()
            content_type = response.headers.get(
                "Content-Type", "Unknown"
            )

            status_code = response.status

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        print("DOWNLOAD FAILED:", error)
        return None

    if status_code != 200:
        print("Unexpected HTTP status:", status_code)
        return None

    if not data:
        print("ERROR: Empty download.")
        return None

    if data.lstrip().startswith(b"<"):
        print("ERROR: Server returned webpage content, not an image.")
        return None

    SOURCE_DIR.mkdir(parents=True, exist_ok=True)

    image_format, width, height = identify_image(data)

    if image_format == "UNKNOWN":
        print("ERROR: Downloaded file is not a recognized image.")
        return None

    IMAGE_PATH.write_bytes(data)

    return {
        "url": SOURCE_URL,
        "filename": IMAGE_PATH.name,
        "format": image_format,
        "content_type": content_type,
        "http_status": status_code,
        "file_size_bytes": len(data),
        "width_pixels": width,
        "height_pixels": height,
        "sha256": calculate_sha256(data),
        "local_copy": str(IMAGE_PATH),
        "downloaded_utc": datetime.now(
            timezone.utc
        ).isoformat()
    }


def main():
    print("=" * 60)
    print("ENOCH-29 — PHASE 34")
    print("SOURCE IMAGE VERIFICATION")
    print("=" * 60)

    result = download_image()

    if result is None:
        print("\nPhase 34 could not verify the image.")
        print("Check the URL or internet connection.")
        return

    print("\nIMAGE INFORMATION")
    print("-" * 60)

    for key, value in result.items():
        print(f"{key}: {value}")

    report = {
        "project": "ENOCH-29",
        "phase": 34,
        "researcher": "Tiffany J. Mathias Bowman",
        "source_verification": result,
        "source_authenticity": "Not independently established",
        "historical_connection_verified": False
    }

    with REPORT_PATH.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print("\nEXPORTS")
    print("-" * 60)
    print("Image:", IMAGE_PATH.name)
    print("Report:", REPORT_PATH.name)
    print("\nPhase 34 completed successfully.")
    print("=" * 60)


if __name__ == "__main__":
    main()
