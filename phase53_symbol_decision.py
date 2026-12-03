
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent
SOURCE_FILE = BASE_DIR / "phase41_review_data.json"

JSON_OUTPUT = BASE_DIR / "phase53_black_symbol_decisions.json"
TEXT_OUTPUT = BASE_DIR / "phase53_black_symbol_decisions.txt"

# Researcher's selected second visual review
DECISION = {
    "symbol_id": "BLACK_SYMBOL_01",
    "section": "BLACK",
    "position": 1,
    "original_observation": "P",
    "second_visual_review": "W",
    "provisional_label": "W",
    "decision_status": "USER APPROVED",
    "verification_status": "NOT INDEPENDENTLY VERIFIED",
    "original_observations_preserved": True,
    "translation_attempted": False,
    "decryption_tested": False
}


def main():
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(
            f"Required source file not found: {SOURCE_FILE.name}"
        )

    with SOURCE_FILE.open("r", encoding="utf-8") as file:
        source_data = json.load(file)

    black_records = source_data.get("black_records")

    if not isinstance(black_records, list):
        raise ValueError(
            "Could not find the expected 'black_records' list "
            "in phase41_review_data.json."
        )

    matching_records = [
        record for record in black_records
        if record.get("position") == 1
    ]

    if len(matching_records) != 1:
        raise ValueError(
            f"Expected exactly one Black Symbol 1 record; "
            f"found {len(matching_records)}."
        )

    source_record = matching_records[0]

    if source_record.get("first_observation") != "P":
        raise ValueError("Original observation does not match P.")

    if source_record.get("second_observation") != "W":
        raise ValueError("Second visual review does not match W.")

    report = {
        "phase": 53,
        "title": "Black Symbol 1 Decision Record",
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_file": SOURCE_FILE.name,
        "decision": DECISION,
        "source_observations": source_record,
        "summary": {
            "new_decisions_recorded": 1,
            "black_symbols_decided": 1,
            "black_symbols_remaining": 6,
            "automatic_corrections": 0,
            "translation_attempted": False,
            "decryption_tested": False,
            "historical_authenticity_established": False
        }
    }

    with JSON_OUTPUT.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    text_report = f"""
ENOCH-29 — PHASE 53
BLACK SYMBOL 1 DECISION RECORD
========================================

Researcher: Tiffany J. Mathias Bowman

POSITION: Black Symbol 1

Original observation: P
Second visual review: W
Provisional label: W

Decision status: USER APPROVED
Independent verification: NOT COMPLETED

Original observations preserved: YES
Automatic corrections: NONE

BLACK SYMBOLS DECIDED: 1 of 7
BLACK SYMBOLS REMAINING: 6

Translation: NOT ATTEMPTED
Decryption: NOT TESTED
Historical authenticity: NOT ESTABLISHED

This record documents the researcher's selected
provisional reading. It does not establish that
the symbol has been independently verified.
========================================
"""

    TEXT_OUTPUT.write_text(text_report.strip() + "\n", encoding="utf-8")

    print(text_report)
    print(f"JSON saved: {JSON_OUTPUT.name}")
    print(f"Text report saved: {TEXT_OUTPUT.name}")
    print("\nPHASE 53 COMPLETED.")


if __name__ == "__main__":
    main()
