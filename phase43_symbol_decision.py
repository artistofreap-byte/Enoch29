
"""
============================================================
ENOCH-29 — PHASE 43
SYMBOL DECISION RECORD 002
============================================================

Researcher: Tiffany J. Mathias Bowman

Symbol: Red Symbol 3
Original observation: M
Second visual review: E
User-approved provisional label: E

Phase 42 decision is preserved.
No original observations are overwritten.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_DIR = Path(__file__).resolve().parent

PHASE41_FILE = PROJECT_DIR / "phase41_review_data.json"
PHASE42_FILE = PROJECT_DIR / "phase42_symbol_decisions.json"

JSON_OUTPUT = PROJECT_DIR / "phase43_symbol_decisions.json"
TEXT_OUTPUT = PROJECT_DIR / "phase43_symbol_decisions.txt"


def load_json(path):

    if not path.exists():
        raise FileNotFoundError(
            f"Required file not found: {path.name}"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():

    phase41 = load_json(PHASE41_FILE)
    phase42 = load_json(PHASE42_FILE)

    red_records = phase41.get("red_records", [])

    matches = [
        item for item in red_records
        if item.get("position") == 3
        and item.get("first_observation") == "M"
        and item.get("second_observation") == "E"
    ]

    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one Red Symbol 3 record "
            "with observations M and E. "
            f"Found: {len(matches)}"
        )

    phase42_decisions = phase42.get("decisions", [])

    if not any(
        item.get("symbol_id") == "RED_SYMBOL_02"
        for item in phase42_decisions
    ):
        raise ValueError(
            "Phase 42 Red Symbol 2 decision not found."
        )

    decision = {
        "symbol_id": "RED_SYMBOL_03",
        "section": "RED",
        "position": 3,
        "original_observation": "M",
        "second_visual_review": "E",
        "provisional_label": "E",
        "decision": "USER APPROVED",
        "verification_status": "NOT INDEPENDENTLY VERIFIED",
        "original_observations_preserved": True,
        "notes": (
            "User selected E as the provisional label. "
            "Both earlier observations are retained."
        )
    }

    all_decisions = phase42_decisions + [decision]

    results = {
        "project": "ENOCH-29",
        "phase": 43,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "source_files": [
            PHASE41_FILE.name,
            PHASE42_FILE.name
        ],
        "decisions": all_decisions,
        "summary": {
            "decisions_recorded": len(all_decisions),
            "new_decisions_this_phase": 1,
            "red_symbol_2": "H",
            "red_symbol_3": "E",
            "remaining_phase41_records": 15,
            "automatic_corrections": 0
        },
        "original_observations_preserved": True,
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
        "ENOCH-29 — PHASE 43",
        "SYMBOL DECISION RECORD 002",
        "=" * 60,
        "",
        "Symbol: RED SYMBOL 3",
        "Original observation: M",
        "Second visual review: E",
        "User-approved provisional label: E",
        "Decision: USER APPROVED",
        "Independent verification: PENDING",
        "Original observations preserved: YES",
        "",
        "CUMULATIVE DECISIONS",
        "Red Symbol 2: H",
        "Red Symbol 3: E",
        "",
        "Total decisions recorded: 2",
        "Remaining Phase 41 records: 15",
        "Automatic corrections: NONE",
        "Translation: NOT ATTEMPTED",
        "Decryption: NOT TESTED",
        "",
        JSON_OUTPUT.name,
        TEXT_OUTPUT.name,
        "",
        "PHASE 43 COMPLETE",
        "=" * 60
    ]

    TEXT_OUTPUT.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\n".join(report))


if __name__ == "__main__":
    main()
