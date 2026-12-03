
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent

SOURCE_FILE = BASE_DIR / "phase41_review_data.json"
PREVIOUS_FILE = BASE_DIR / "phase58_black_symbol_decisions.json"

JSON_OUTPUT = BASE_DIR / "phase59_black_symbol_decisions.json"
TEXT_OUTPUT = BASE_DIR / "phase59_black_symbol_decisions.txt"

DECISION = {
    "symbol_id": "BLACK_SYMBOL_07",
    "section": "BLACK",
    "position": 7,
    "original_observation": "R",
    "second_visual_review": "OE",
    "provisional_label": "OE",
    "decision_status": "USER APPROVED",
    "verification_status": "NOT INDEPENDENTLY VERIFIED",
    "original_observations_preserved": True,
    "translation_attempted": False,
    "decryption_tested": False
}


def load_json(path):
    if not path.exists():
        raise FileNotFoundError(f"Missing required file: {path.name}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    source_data = load_json(SOURCE_FILE)
    previous_data = load_json(PREVIOUS_FILE)

    black_records = source_data.get("black_records")

    if not isinstance(black_records, list):
        raise ValueError("Missing expected black_records list.")

    matches = [
        record for record in black_records
        if record.get("position") == 7
    ]

    if len(matches) != 1:
        raise ValueError(
            f"Expected one Black Symbol 7 source record; found {len(matches)}."
        )

    source_record = matches[0]

    if source_record.get("first_observation") != "R":
        raise ValueError("Original observation does not match R.")

    if source_record.get("second_observation") != "OE":
        raise ValueError("Second visual review does not match OE.")

    previous_decisions = previous_data.get("decisions", [])

    if not isinstance(previous_decisions, list):
        raise ValueError("Previous decisions list is invalid.")

    if any(
        item.get("symbol_id") == DECISION["symbol_id"]
        for item in previous_decisions
    ):
        raise ValueError("Black Symbol 7 has already been recorded.")

    decisions = previous_decisions + [DECISION]

    report = {
        "phase": 59,
        "title": "Black Symbol 7 Decision Record",
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_file": SOURCE_FILE.name,
        "previous_phase_file": PREVIOUS_FILE.name,
        "decisions": decisions,
        "source_observations": source_record,
        "summary": {
            "new_decisions_recorded": 1,
            "black_symbols_decided": 7,
            "black_symbols_remaining": 0,
            "automatic_corrections": 0,
            "translation_attempted": False,
            "decryption_tested": False,
            "historical_authenticity_established": False
        }
    }

    with JSON_OUTPUT.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    text_report = """
ENOCH-29 — PHASE 59
BLACK SYMBOL 7 DECISION RECORD
========================================

Researcher: Tiffany J. Mathias Bowman

POSITION: Black Symbol 7

Original observation: R
Second visual review: OE
Provisional label: OE

Decision status: USER APPROVED
Independent verification: NOT COMPLETED

Original observations preserved: YES
Automatic corrections: NONE

BLACK SYMBOLS DECIDED: 7 of 7
BLACK SYMBOLS REMAINING: 0

Translation: NOT ATTEMPTED
Decryption: NOT TESTED
Historical authenticity: NOT ESTABLISHED

This record documents the researcher's selected
provisional reading. It does not establish that
the symbol has been independently verified.
========================================
"""

    TEXT_OUTPUT.write_text(
        text_report.strip() + "\n",
        encoding="utf-8"
    )

    print(text_report)
    print(f"JSON saved: {JSON_OUTPUT.name}")
    print(f"Text report saved: {TEXT_OUTPUT.name}")
    print("\nPHASE 59 COMPLETED.")


if __name__ == "__main__":
    main()
