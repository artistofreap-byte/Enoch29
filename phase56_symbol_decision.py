
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent

SOURCE_FILE = BASE_DIR / "phase41_review_data.json"
PREVIOUS_FILE = BASE_DIR / "phase55_black_symbol_decisions.json"

JSON_OUTPUT = BASE_DIR / "phase56_black_symbol_decisions.json"
TEXT_OUTPUT = BASE_DIR / "phase56_black_symbol_decisions.txt"

DECISION = {
    "symbol_id": "BLACK_SYMBOL_04",
    "section": "BLACK",
    "position": 4,
    "original_observation": "F",
    "second_visual_review": "AE",
    "provisional_label": "AE",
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
        if record.get("position") == 4
    ]

    if len(matches) != 1:
        raise ValueError(
            f"Expected one Black Symbol 4 source record; found {len(matches)}."
        )

    source_record = matches[0]

    if source_record.get("first_observation") != "F":
        raise ValueError("Original observation does not match F.")

    if source_record.get("second_observation") != "AE":
        raise ValueError("Second visual review does not match AE.")

    previous_decisions = previous_data.get("decisions", [])

    if not isinstance(previous_decisions, list):
        raise ValueError("Previous decisions list is invalid.")

    if any(
        item.get("symbol_id") == DECISION["symbol_id"]
        for item in previous_decisions
    ):
        raise ValueError("Black Symbol 4 has already been recorded.")

    decisions = previous_decisions + [DECISION]

    report = {
        "phase": 56,
        "title": "Black Symbol 4 Decision Record",
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_file": SOURCE_FILE.name,
        "previous_phase_file": PREVIOUS_FILE.name,
        "decisions": decisions,
        "source_observations": source_record,
        "summary": {
            "new_decisions_recorded": 1,
            "black_symbols_decided": 4,
            "black_symbols_remaining": 3,
            "automatic_corrections": 0,
            "translation_attempted": False,
            "decryption_tested": False,
            "historical_authenticity_established": False
        }
    }

    with JSON_OUTPUT.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    text_report = """
ENOCH-29 — PHASE 56
BLACK SYMBOL 4 DECISION RECORD
========================================

Researcher: Tiffany J. Mathias Bowman

POSITION: Black Symbol 4

Original observation: F
Second visual review: AE
Provisional label: AE

Decision status: USER APPROVED
Independent verification: NOT COMPLETED

Original observations preserved: YES
Automatic corrections: NONE

BLACK SYMBOLS DECIDED: 4 of 7
BLACK SYMBOLS REMAINING: 3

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
    print("\nPHASE 56 COMPLETED.")


if __name__ == "__main__":
    main()
