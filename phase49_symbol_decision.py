
"""
============================================================
ENOCH-29 — PHASE 49
SYMBOL DECISION RECORD 008
============================================================

Researcher: Tiffany J. Mathias Bowman

Symbol: Red Symbol 9
Original observation: M
Second visual review: S/Z
User-approved provisional label: S/Z

All previous decisions and observations are preserved.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_DIR = Path(__file__).resolve().parent

PHASE41_FILE = PROJECT_DIR / "phase41_review_data.json"
PHASE48_FILE = PROJECT_DIR / "phase48_symbol_decisions.json"

JSON_OUTPUT = PROJECT_DIR / "phase49_symbol_decisions.json"
TEXT_OUTPUT = PROJECT_DIR / "phase49_symbol_decisions.txt"


def load_json(path):
    if not path.exists():
        raise FileNotFoundError(
            f"Required file not found: {path.name}"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():

    phase41 = load_json(PHASE41_FILE)
    phase48 = load_json(PHASE48_FILE)

    red_records = phase41.get("red_records", [])

    matches = [
        item for item in red_records
        if item.get("position") == 9
        and item.get("first_observation") == "M"
        and item.get("second_observation") == "S/Z"
    ]

    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one Red Symbol 9 record "
            "with observations M and S/Z. "
            f"Found: {len(matches)}"
        )

    previous_decisions = phase48.get("decisions", [])

    expected_symbols = {
        "RED_SYMBOL_02": "H",
        "RED_SYMBOL_03": "E",
        "RED_SYMBOL_04": "O",
        "RED_SYMBOL_05": "G",
        "RED_SYMBOL_06": "M",
        "RED_SYMBOL_07": "IA/IO",
        "RED_SYMBOL_08": "F"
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
        item.get("symbol_id") == "RED_SYMBOL_09"
        for item in previous_decisions
    ):
        raise ValueError(
            "Red Symbol 9 already has a decision record."
        )

    decision = {
        "symbol_id": "RED_SYMBOL_09",
        "section": "RED",
        "position": 9,
        "original_observation": "M",
        "second_visual_review": "S/Z",
        "provisional_label": "S/Z",
        "decision": "USER APPROVED",
        "verification_status": "NOT INDEPENDENTLY VERIFIED",
        "original_observations_preserved": True,
        "notes": (
            "User selected S/Z as the provisional label. "
            "Both earlier observations are retained. "
            "S/Z remains an unresolved transcription variant."
        )
    }

    all_decisions = previous_decisions + [decision]

    results = {
        "project": "ENOCH-29",
        "phase": 49,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_files": [
            PHASE41_FILE.name,
            PHASE48_FILE.name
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
            "red_symbol_7": "IA/IO",
            "red_symbol_8": "F",
            "red_symbol_9": "S/Z",
            "remaining_phase41_records": 9,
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
        "ENOCH-29 — PHASE 49",
        "SYMBOL DECISION RECORD 008",
        "=" * 60,
        "",
        "Symbol: RED SYMBOL 9",
        "Original observation: M",
        "Second visual review: S/Z",
        "User-approved provisional label: S/Z",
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
        "Red Symbol 7: IA/IO",
        "Red Symbol 8: F",
        "Red Symbol 9: S/Z",
        "",
        f"Total decisions recorded: {len(all_decisions)}",
        "Remaining Phase 41 records: 9",
        "Automatic corrections: NONE",
        "Translation: NOT ATTEMPTED",
        "Decryption: NOT TESTED",
        "",
        JSON_OUTPUT.name,
        TEXT_OUTPUT.name,
        "",
        "PHASE 49 COMPLETE",
        "=" * 60
    ]

    TEXT_OUTPUT.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\n".join(report))


if __name__ == "__main__":
    main()
