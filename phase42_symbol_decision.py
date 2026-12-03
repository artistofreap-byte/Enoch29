
"""
============================================================
ENOCH-29 — PHASE 42
SYMBOL DECISION RECORD 001
============================================================

Researcher: Tiffany J. Mathias Bowman

Symbol: Red Symbol 2
Original observation: N
Second visual review: H
User-approved provisional label: H

All earlier observations are preserved.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_DIR = Path(__file__).resolve().parent

INPUT_FILE = PROJECT_DIR / "phase41_review_data.json"

JSON_OUTPUT = PROJECT_DIR / "phase42_symbol_decisions.json"
TEXT_OUTPUT = PROJECT_DIR / "phase42_symbol_decisions.txt"


def main():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(INPUT_FILE.name)

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        phase41 = json.load(file)

    red_records = phase41.get("red_records", [])

    matches = [
        item for item in red_records
        if item.get("position") == 2
        and item.get("first_observation") == "N"
        and item.get("second_observation") == "H"
    ]

    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one Red Symbol 2 record "
            "with observations N and H. "
            f"Found: {len(matches)}"
        )

    decision = {
        "symbol_id": "RED_SYMBOL_02",
        "section": "RED",
        "position": 2,
        "original_observation": "N",
        "second_visual_review": "H",
        "provisional_label": "H",
        "decision": "USER APPROVED",
        "verification_status": "NOT INDEPENDENTLY VERIFIED",
        "original_observations_preserved": True,
        "notes": (
            "User selected H as the provisional label. "
            "Both earlier observations are retained."
        )
    }

    results = {
        "project": "ENOCH-29",
        "phase": 42,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "source_file": INPUT_FILE.name,
        "decisions": [decision],
        "summary": {
            "decisions_recorded": 1,
            "provisional_label": "H",
            "remaining_phase41_records": 16,
            "automatic_corrections": 0
        },
        "translation_status": "NOT ATTEMPTED",
        "decryption_status": "NOT TESTED"
    }

    with JSON_OUTPUT.open("w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    report = [
        "=" * 60,
        "ENOCH-29 — PHASE 42",
        "SYMBOL DECISION RECORD 001",
        "=" * 60,
        "",
        "Symbol: RED SYMBOL 2",
        "Original observation: N",
        "Second visual review: H",
        "User-approved provisional label: H",
        "Decision: USER APPROVED",
        "Independent verification: PENDING",
        "Original observations preserved: YES",
        "",
        "Remaining Phase 41 records: 16",
        "Automatic corrections: NONE",
        "Translation: NOT ATTEMPTED",
        "Decryption: NOT TESTED",
        "",
        JSON_OUTPUT.name,
        TEXT_OUTPUT.name,
        "",
        "PHASE 42 COMPLETE",
        "=" * 60
    ]

    TEXT_OUTPUT.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\n".join(report))


if __name__ == "__main__":
    main()
