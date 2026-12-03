
"""
ENOCH-29 — PHASE 33
LIBER PRIMUS SOURCE TRANSCRIPTION

Researcher: Tiffany J. Mathias Bowman
"""

import json
from pathlib import Path
from datetime import datetime, timezone

SOURCE_IMAGE_URL = "https://i.imgur.com/m4ZdcTq.jpeg"


def main():
    print("=" * 60)
    print("ENOCH-29 — PHASE 33")
    print("LIBER PRIMUS SOURCE TRANSCRIPTION")
    print("=" * 60)

    print("\nSOURCE IMAGE")
    print(SOURCE_IMAGE_URL)

    print("\nEnter verified transcription.")
    print("Leave blank if transcription is not verified.")

    transcription = input("Transcription: ").strip()
    notes = input("Source notes: ").strip()

    record = {
        "project": "ENOCH-29",
        "phase": 33,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_image": {
            "filename": "liberprimus_0.jpeg",
            "url": SOURCE_IMAGE_URL,
            "source_type": "Imgur-hosted image",
            "sha256": None,
            "authenticity_status": "Requires independent verification"
        },
        "transcription": transcription,
        "transcription_status": (
            "Entered - requires verification"
            if transcription
            else "Not yet transcribed"
        ),
        "source_notes": notes,
        "gematria_indices": None,
        "gematria_prime_values": None,
        "decryption_status": "Not tested",
        "historical_claim_verified": False
    }

    output = (
        Path(__file__).resolve().parent
        / "phase33_liber_primus_transcription.json"
    )

    with output.open("w", encoding="utf-8") as file:
        json.dump(record, file, indent=4, ensure_ascii=False)

    print("\nExported:", output.name)
    print("Source URL recorded successfully.")
    print("Phase 33 record complete.")


if __name__ == "__main__":
    main()
