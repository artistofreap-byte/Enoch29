
"""
============================================================
ENOCH-29 — PHASE 44
SYMBOL DECISION RECORD 003
============================================================

Researcher: Tiffany J. Mathias Bowman

Symbol: Red Symbol 4
Original observation: F
Second visual review: O
User-approved provisional label: O

Previous decisions are preserved.
No original observations are overwritten.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_DIR = Path(__file__).resolve().parent

PHASE41_FILE = PROJECT_DIR / "phase41_review_data.json"
PHASE43_FILE = PROJECT_DIR / "phase43_symbol_decisions.json"

JSON_OUTPUT = PROJECT_DIR / "phase44_symbol_decisions.json"
TEXT_OUTPUT = PROJECT_DIR / "phase44_symbol_decisions.txt"


def load_json(path):

    if not path.exists():
        raise FileNotFoundError(
            f"Required file not found: {path.name}"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():

    phase41 = load_json(PHASE41_FILE)
    phase43 = load_json(PHASE43_FILE)

    red_records = phase41.get("red_records", [])

    matches = [
        item for item in red_records
        if item.get("position") == 4
        and item.get("first_observation") == "F"
        and item.get("second_observation") == "O"
    ]

    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one Red Symbol 4 record "
            "with observations F and O. "
            f"Found: {len(matches)}"
        )

    previous_decisions = phase43.get("decisions", [])

    expected_symbols = {
        "RED_SYMBOL_02": "H",
        "RED_SYMBOL_03": "E"
    }

    for symbol_id, label in expected_symbols.items():

        if not any(
            item.get("symbol_id") == symbol_id
            and item.get("provisional_label") == label
            for item in previous_decisions
        ):
            raise ValueError(
                f"Previous decision missing or inconsistent: "
                f"{symbol_id}"
            )

    decision = {
        "symbol_id": "RED_SYMBOL_04",
        "section": "RED",
        "position": 4,
        "original_observation": "F",
        "second_visual_review": "O",
        "provisional_label": "O",
        "decision": "USER APPROVED",
        "verification_status": "NOT INDEPENDENTLY VERIFIED",
        "original_observations_preserved": True,
        "notes": (
            "User selected O as the provisional label. "
            "Both earlier observations are retained."
        )
    }

    all_decisions = previous_decisions + [decision]

    results = {
        "project": "ENOCH-29",
        "phase": 44,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_files": [
            PHASE41_FILE.name,
            PHASE43_FILE.name
        ],

        "decisions": all_decisions,

        "summary": {
            "cumulative_decisions": len(all_decisions),
            "new_decisions_this_phase": 1,
            "red_symbol_2": "H",
            "red_symbol_3": "E",
            "red_symbol_4": "O",
            "remaining_phase41_records": 14,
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
        "ENOCH-29 — PHASE 44",
        "SYMBOL DECISION RECORD 003",
        "=" * 60,
        "",
        "Symbol: RED SYMBOL 4",
        "Original observation: F",
        "Second visual review: O",
        "User-approved provisional label: O",
        "Decision: USER APPROVED",
        "Independent verification: PENDING",
        "Original observations preserved: YES",
        "",
        "CUMULATIVE DECISIONS",
        "Red Symbol 2: H",
        "Red Symbol 3: E",
        "Red Symbol 4: O",
        "",
        f"Total decisions recorded: {len(all_decisions)}",
        "Remaining Phase 41 records: 14",
        "Automatic corrections: NONE",
        "Translation: NOT ATTEMPTED",
        "Decryption: NOT TESTED",
        "",
        JSON_OUTPUT.name,
        TEXT_OUTPUT.name,
        "",
        "PHASE 44 COMPLETE",
        "=" * 60
    ]

    TEXT_OUTPUT.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\n".join(report))


if __name__ == "__main__":
    main()
