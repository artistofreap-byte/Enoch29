
"""
============================================================
ENOCH-29 — PHASE 46
SYMBOL DECISION RECORD 005
============================================================

Researcher: Tiffany J. Mathias Bowman

Symbol: Red Symbol 6
Original observation: F
Second visual review: M
User-approved provisional label: M

All previous decisions and observations are preserved.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_DIR = Path(__file__).resolve().parent

PHASE41_FILE = PROJECT_DIR / "phase41_review_data.json"
PHASE45_FILE = PROJECT_DIR / "phase45_symbol_decisions.json"

JSON_OUTPUT = PROJECT_DIR / "phase46_symbol_decisions.json"
TEXT_OUTPUT = PROJECT_DIR / "phase46_symbol_decisions.txt"


def load_json(path):

    if not path.exists():
        raise FileNotFoundError(
            f"Required file not found: {path.name}"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():

    phase41 = load_json(PHASE41_FILE)
    phase45 = load_json(PHASE45_FILE)

    red_records = phase41.get("red_records", [])

    matches = [
        item for item in red_records
        if item.get("position") == 6
        and item.get("first_observation") == "F"
        and item.get("second_observation") == "M"
    ]

    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one Red Symbol 6 record "
            "with observations F and M. "
            f"Found: {len(matches)}"
        )

    previous_decisions = phase45.get("decisions", [])

    expected_symbols = {
        "RED_SYMBOL_02": "H",
        "RED_SYMBOL_03": "E",
        "RED_SYMBOL_04": "O",
        "RED_SYMBOL_05": "G"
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

    if any(
        item.get("symbol_id") == "RED_SYMBOL_06"
        for item in previous_decisions
    ):
        raise ValueError(
            "Red Symbol 6 already has a decision record."
        )

    decision = {
        "symbol_id": "RED_SYMBOL_06",
        "section": "RED",
        "position": 6,
        "original_observation": "F",
        "second_visual_review": "M",
        "provisional_label": "M",
        "decision": "USER APPROVED",
        "verification_status": "NOT INDEPENDENTLY VERIFIED",
        "original_observations_preserved": True,
        "notes": (
            "User selected M as the provisional label. "
            "Both earlier observations are retained."
        )
    }

    all_decisions = previous_decisions + [decision]

    results = {
        "project": "ENOCH-29",
        "phase": 46,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_files": [
            PHASE41_FILE.name,
            PHASE45_FILE.name
        ],

        "decisions": all_decisions,

        "summary": {
            "cumulative_decisions": len(all_decisions),
            "new_decisions_this_phase": 1,
            "red_symbol_2": "H",
            "red_symbol_3": "E",
            "red_symbol_4": "O",
            "red_symbol_5": "G",
            "red_symbol_6": "M",
            "remaining_phase41_records": 12,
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
        "ENOCH-29 — PHASE 46",
        "SYMBOL DECISION RECORD 005",
        "=" * 60,
        "",
        "Symbol: RED SYMBOL 6",
        "Original observation: F",
        "Second visual review: M",
        "User-approved provisional label: M",
        "Decision: USER APPROVED",
        "Independent verification: PENDING",
        "Original observations preserved: YES",
        "",
        "CUMULATIVE DECISIONS",
        "Red Symbol 2: H",
        "Red Symbol 3: E",
        "Red Symbol 4: O",
        "Red Symbol 5: G",
        "Red Symbol 6: M",
        "",
        f"Total decisions recorded: {len(all_decisions)}",
        "Remaining Phase 41 records: 12",
        "Automatic corrections: NONE",
        "Translation: NOT ATTEMPTED",
        "Decryption: NOT TESTED",
        "",
        JSON_OUTPUT.name,
        TEXT_OUTPUT.name,
        "",
        "PHASE 46 COMPLETE",
        "=" * 60
    ]

    TEXT_OUTPUT.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\n".join(report))


if __name__ == "__main__":
    main()
