
"""
============================================================
ENOCH-29 — PHASE 51
SYMBOL DECISION RECORD 010
============================================================

Researcher: Tiffany J. Mathias Bowman

Symbol: Red Symbol 11
Original observation: H
Second visual review: NG/ING
User-approved provisional label: NG/ING

All previous decisions and observations are preserved.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_DIR = Path(__file__).resolve().parent

PHASE41_FILE = PROJECT_DIR / "phase41_review_data.json"
PHASE50_FILE = PROJECT_DIR / "phase50_symbol_decisions.json"

JSON_OUTPUT = PROJECT_DIR / "phase51_symbol_decisions.json"
TEXT_OUTPUT = PROJECT_DIR / "phase51_symbol_decisions.txt"


def load_json(path):
    if not path.exists():
        raise FileNotFoundError(
            f"Required file not found: {path.name}"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():

    phase41 = load_json(PHASE41_FILE)
    phase50 = load_json(PHASE50_FILE)

    red_records = phase41.get("red_records", [])

    matches = [
        item for item in red_records
        if item.get("position") == 11
        and item.get("first_observation") == "H"
        and item.get("second_observation") == "NG/ING"
    ]

    if len(matches) != 1:
        raise ValueError(
            "Expected exactly one Red Symbol 11 record "
            "with observations H and NG/ING. "
            f"Found: {len(matches)}"
        )

    previous_decisions = phase50.get("decisions", [])

    expected_symbols = {
        "RED_SYMBOL_02": "H",
        "RED_SYMBOL_03": "E",
        "RED_SYMBOL_04": "O",
        "RED_SYMBOL_05": "G",
        "RED_SYMBOL_06": "M",
        "RED_SYMBOL_07": "IA/IO",
        "RED_SYMBOL_08": "F",
        "RED_SYMBOL_09": "S/Z",
        "RED_SYMBOL_10": "Y"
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
        item.get("symbol_id") == "RED_SYMBOL_11"
        for item in previous_decisions
    ):
        raise ValueError(
            "Red Symbol 11 already has a decision record."
        )

    decision = {
        "symbol_id": "RED_SYMBOL_11",
        "section": "RED",
        "position": 11,
        "original_observation": "H",
        "second_visual_review": "NG/ING",
        "provisional_label": "NG/ING",
        "decision": "USER APPROVED",
        "verification_status": "NOT INDEPENDENTLY VERIFIED",
        "original_observations_preserved": True,
        "notes": (
            "User selected NG/ING as the provisional label. "
            "Both earlier observations are retained. "
            "NG/ING remains a transcription variant pending "
            "independent verification."
        )
    }

    all_decisions = previous_decisions + [decision]

    results = {
        "project": "ENOCH-29",
        "phase": 51,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_files": [
            PHASE41_FILE.name,
            PHASE50_FILE.name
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
            "red_symbol_10": "Y",
            "red_symbol_11": "NG/ING",
            "red_positions_reviewed": 10,
            "red_positions_pending_decision": 0,
            "remaining_phase41_records": 7,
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
        "ENOCH-29 — PHASE 51",
        "SYMBOL DECISION RECORD 010",
        "=" * 60,
        "",
        "Symbol: RED SYMBOL 11",
        "Original observation: H",
        "Second visual review: NG/ING",
        "User-approved provisional label: NG/ING",
        "Decision: USER APPROVED",
        "Independent verification: PENDING",
        "Original observations preserved: YES",
        "",
        "CUMULATIVE RED DECISIONS",
        "Red Symbol 2: H",
        "Red Symbol 3: E",
        "Red Symbol 4: O",
        "Red Symbol 5: G",
        "Red Symbol 6: M",
        "Red Symbol 7: IA/IO",
        "Red Symbol 8: F",
        "Red Symbol 9: S/Z",
        "Red Symbol 10: Y",
        "Red Symbol 11: NG/ING",
        "",
        f"Total decisions recorded: {len(all_decisions)}",
        "Red positions reviewed: 10",
        "Red positions pending decision: 0",
        "Remaining Phase 41 records: 7",
        "Automatic corrections: NONE",
        "Translation: NOT ATTEMPTED",
        "Decryption: NOT TESTED",
        "",
        JSON_OUTPUT.name,
        TEXT_OUTPUT.name,
        "",
        "PHASE 51 COMPLETE",
        "=" * 60
    ]

    TEXT_OUTPUT.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\n".join(report))


if __name__ == "__main__":
    main()
