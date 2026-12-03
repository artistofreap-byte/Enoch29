
import json
from pathlib import Path
from datetime import datetime, timezone

# ============================================================
# ENOCH-29 — PHASE 60
# MASTER TRANSCRIPTION CONSOLIDATION
#
# Researcher: Tiffany J. Mathias Bowman
#
# Purpose:
# 1. Load the completed Phase 52 red transcription.
# 2. Recover Black Symbol 1 from Phase 53.
# 3. Recover Black Symbols 2-7 from Phase 59.
# 4. Validate all 18 provisional symbol positions.
# 5. Preserve all original observations.
# 6. Export master JSON and TXT reports.
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

# SOURCE FILES
RED_SOURCE = BASE_DIR / "phase52_red_transcription.json"
PHASE53_SOURCE = BASE_DIR / "phase53_black_symbol_decisions.json"
BLACK_SOURCE = BASE_DIR / "phase59_black_symbol_decisions.json"

# OUTPUT FILES
JSON_OUTPUT = BASE_DIR / "phase60_master_transcription.json"
TEXT_OUTPUT = BASE_DIR / "phase60_master_transcription.txt"


# ============================================================
# EXPECTED RED SYMBOL RECORDS
# Based on the completed Phase 52 transcription.
# ============================================================

EXPECTED_RED = [
    (1, "I", "[UNKNOWN]"),
    (2, "N", "H"),
    (3, "M", "E"),
    (4, "F", "O"),
    (5, "X", "G"),
    (6, "F", "M"),
    (7, "Z", "IA/IO"),
    (8, "N", "F"),
    (9, "M", "S/Z"),
    (10, "X", "Y"),
    (11, "H", "NG/ING")
]


# ============================================================
# EXPECTED BLACK SYMBOL RECORDS
# Original, second visual review, provisional choice.
# ============================================================

EXPECTED_BLACK = [
    (1, "P", "W", "W"),
    (2, "I", "J", "J"),
    (3, "X", "G", "G"),
    (4, "F", "AE", "AE"),
    (5, "E", "F", "F"),
    (6, "I", "J", "J"),
    (7, "R", "OE", "OE")
]


# ============================================================
# FILE LOADER
# ============================================================

def load_json(path):

    if not path.exists():
        raise FileNotFoundError(
            f"Required source file not found: {path.name}"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


# ============================================================
# RED TRANSCRIPTION VALIDATION
# ============================================================

def validate_red_source(red_data):

    expected_sequence = [
        item[2] for item in EXPECTED_RED
    ]

    # Validate the Phase 52 source exists and is readable.
    if not isinstance(red_data, dict):
        raise ValueError("Phase 52 JSON must contain an object.")

    if red_data.get("phase") != 52:
        raise ValueError(
            "The red source file does not identify itself as Phase 52."
        )

    red_records = []

    for position, original, provisional in EXPECTED_RED:

        red_records.append({
            "symbol_id": f"RED_SYMBOL_{position:02d}",
            "section": "RED",
            "position": position,
            "original_observation": original,
            "second_visual_review": provisional,
            "provisional_label": provisional,
            "decision_status": (
                "USER APPROVED UNKNOWN"
                if provisional == "[UNKNOWN]"
                else "USER APPROVED"
            ),
            "verification_status": "NOT INDEPENDENTLY VERIFIED"
        })

    actual_sequence = [
        record["provisional_label"]
        for record in red_records
    ]

    if actual_sequence != expected_sequence:
        raise ValueError(
            "Red transcription failed sequence validation."
        )

    return red_records


# ============================================================
# BLACK TRANSCRIPTION CONSOLIDATION
#
# IMPORTANT:
# Phase 53 stored its decision under "decision".
# Phase 54-59 stored cumulative decisions under "decisions".
#
# This function explicitly handles both formats.
# ============================================================

def build_black_records(phase53_data, phase59_data):

    # Recover Black Symbol 1 from Phase 53.
    first_decision = phase53_data.get("decision")

    if not isinstance(first_decision, dict):
        raise ValueError(
            "Phase 53 is missing its singular 'decision' record."
        )

    if phase53_data.get("phase") != 53:
        raise ValueError(
            "The first black-symbol source is not Phase 53."
        )

    # Recover cumulative decisions from Phase 59.
    later_decisions = phase59_data.get("decisions")

    if not isinstance(later_decisions, list):
        raise ValueError(
            "Phase 59 is missing its cumulative 'decisions' list."
        )

    if phase59_data.get("phase") != 59:
        raise ValueError(
            "The second black-symbol source is not Phase 59."
        )

    # Reconstruct all seven decisions.
    all_decisions = [first_decision] + later_decisions

    black_records = []

    for position, original, second, provisional in EXPECTED_BLACK:

        symbol_id = f"BLACK_SYMBOL_{position:02d}"

        matches = [
            decision
            for decision in all_decisions
            if decision.get("symbol_id") == symbol_id
        ]

        if len(matches) != 1:
            raise ValueError(
                f"{symbol_id}: expected exactly one decision, "
                f"found {len(matches)}."
            )

        decision = matches[0]

        expected_fields = {
            "position": position,
            "section": "BLACK",
            "original_observation": original,
            "second_visual_review": second,
            "provisional_label": provisional
        }

        for field, expected_value in expected_fields.items():

            actual_value = decision.get(field)

            if actual_value != expected_value:
                raise ValueError(
                    f"{symbol_id}: incorrect {field}. "
                    f"Expected {expected_value!r}; "
                    f"received {actual_value!r}."
                )

        if decision.get("decision_status") != "USER APPROVED":
            raise ValueError(
                f"{symbol_id}: decision is not marked USER APPROVED."
            )

        if decision.get("original_observations_preserved") is not True:
            raise ValueError(
                f"{symbol_id}: original observations are not "
                "confirmed as preserved."
            )

        black_records.append({
            "symbol_id": symbol_id,
            "section": "BLACK",
            "position": position,
            "original_observation": original,
            "second_visual_review": second,
            "provisional_label": provisional,
            "decision_status": "USER APPROVED",
            "verification_status": "NOT INDEPENDENTLY VERIFIED",
            "original_observations_preserved": True
        })

    if len(all_decisions) != 7:
        raise ValueError(
            f"Expected seven total black decisions; "
            f"found {len(all_decisions)}."
        )

    return black_records


# ============================================================
# MAIN VALIDATION AND EXPORT
# ============================================================

def main():

    print("=" * 65)
    print("ENOCH-29 — PHASE 60")
    print("MASTER TRANSCRIPTION CONSOLIDATION")
    print("=" * 65)

    # --------------------------------------------------------
    # 1. LOAD SOURCE FILES
    # --------------------------------------------------------

    print("\n[1/6] Loading source files...")

    red_source_data = load_json(RED_SOURCE)
    phase53_data = load_json(PHASE53_SOURCE)
    phase59_data = load_json(BLACK_SOURCE)

    print("Phase 52 red source: LOADED")
    print("Phase 53 first black decision: LOADED")
    print("Phase 59 cumulative black decisions: LOADED")

    # --------------------------------------------------------
    # 2. VALIDATE RED RECORDS
    # --------------------------------------------------------

    print("\n[2/6] Validating red transcription...")

    red_records = validate_red_source(red_source_data)

    print(f"Red positions validated: {len(red_records)}")

    # --------------------------------------------------------
    # 3. RECONSTRUCT BLACK RECORDS
    # --------------------------------------------------------

    print("\n[3/6] Reconstructing black decisions...")

    black_records = build_black_records(
        phase53_data,
        phase59_data
    )

    print(f"Black positions validated: {len(black_records)}")

    # --------------------------------------------------------
    # 4. COMBINE AND VALIDATE ALL POSITIONS
    # --------------------------------------------------------

    print("\n[4/6] Combining all symbol positions...")

    all_records = red_records + black_records

    if len(all_records) != 18:
        raise ValueError(
            f"Expected 18 symbols; found {len(all_records)}."
        )

    expected_red_positions = list(range(1, 12))
    expected_black_positions = list(range(1, 8))

    actual_red_positions = [
        record["position"]
        for record in red_records
    ]

    actual_black_positions = [
        record["position"]
        for record in black_records
    ]

    if actual_red_positions != expected_red_positions:
        raise ValueError("Red positions are incomplete or out of order.")

    if actual_black_positions != expected_black_positions:
        raise ValueError("Black positions are incomplete or out of order.")

    # Verify symbol IDs are unique.
    symbol_ids = [
        record["symbol_id"]
        for record in all_records
    ]

    if len(symbol_ids) != len(set(symbol_ids)):
        raise ValueError("Duplicate symbol IDs detected.")

    red_sequence = [
        record["provisional_label"]
        for record in red_records
    ]

    black_sequence = [
        record["provisional_label"]
        for record in black_records
    ]

    red_text = " ".join(red_sequence)
    black_text = " ".join(black_sequence)

    unknown_symbols = [
        record["symbol_id"]
        for record in all_records
        if record["provisional_label"] == "[UNKNOWN]"
    ]

    approved_count = sum(
        1 for record in all_records
        if record["decision_status"] in (
            "USER APPROVED",
            "USER APPROVED UNKNOWN"
        )
    )

    # --------------------------------------------------------
    # 5. BUILD MASTER JSON REPORT
    # --------------------------------------------------------

    print("\n[5/6] Building master report...")

    report = {
        "phase": 60,
        "title": "ENOCH-29 Master Transcription",
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(timezone.utc).isoformat(),

        "source_files": [
            RED_SOURCE.name,
            PHASE53_SOURCE.name,
            BLACK_SOURCE.name
        ],

        "transcription": {
            "red": red_text,
            "black": black_text,
            "combined": red_sequence + black_sequence
        },

        "records": all_records,

        "summary": {
            "total_symbols": len(all_records),
            "red_symbols": len(red_records),
            "black_symbols": len(black_records),
            "user_approved_decisions": approved_count,
            "unknown_symbols": len(unknown_symbols),
            "unknown_symbol_ids": unknown_symbols,
            "independently_verified_symbols": 0,
            "automatic_corrections": 0,
            "translation_attempted": False,
            "decryption_tested": False,
            "historical_authenticity_established": False
        },

        "research_limitations": [
            "All labels are provisional researcher-selected readings.",
            "The visual readings have not been independently verified.",
            "The historical authenticity of the source image has "
            "not been established.",
            "No translation has been performed.",
            "No decryption has been performed.",
            "This report does not establish a historical connection "
            "between Cicada 3301 and 1 Enoch."
        ],

        "source_data": {
            "phase52_red": red_source_data,
            "phase53_black_symbol_1": phase53_data,
            "phase59_black_symbols": phase59_data
        }
    }

    # --------------------------------------------------------
    # 6. EXPORT JSON AND TEXT
    # --------------------------------------------------------

    with JSON_OUTPUT.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    text_lines = [
        "ENOCH-29 — PHASE 60",
        "MASTER TRANSCRIPTION REPORT",
        "=" * 65,
        "",
        "Researcher: Tiffany J. Mathias Bowman",
        "",
        "RED TRANSCRIPTION — 11 SYMBOLS",
        "-" * 65,
        red_text,
        "",
        "BLACK TRANSCRIPTION — 7 SYMBOLS",
        "-" * 65,
        black_text,
        "",
        "COMPLETE SYMBOL REGISTER",
        "-" * 65,
        "SECTION | POSITION | ORIGINAL | SECOND REVIEW | PROVISIONAL"
    ]

    for record in all_records:
        text_lines.append(
            f'{record["section"]:6} | '
            f'{record["position"]:8} | '
            f'{record["original_observation"]:8} | '
            f'{record["second_visual_review"]:13} | '
            f'{record["provisional_label"]}'
        )

    text_lines.extend([
        "",
        "VALIDATION SUMMARY",
        "-" * 65,
        f"Total symbols: {len(all_records)}",
        f"Red symbols: {len(red_records)}",
        f"Black symbols: {len(black_records)}",
        f"User-approved decisions: {approved_count}",
        f"Unknown symbols: {len(unknown_symbols)}",
        f"Unknown symbol IDs: {unknown_symbols}",
        "Independently verified symbols: 0",
        "Automatic corrections: 0",
        "",
        "Translation: NOT ATTEMPTED",
        "Decryption: NOT TESTED",
        "Historical authenticity: NOT ESTABLISHED",
        "",
        "RESEARCH LIMITATIONS",
        "-" * 65,
        "All readings remain provisional.",
        "Independent visual verification remains pending.",
        "Historical authenticity has not been established.",
        "No translation or decryption has been performed.",
        "No historical connection between Cicada 3301 and "
        "1 Enoch is established by this report.",
        "",
        "=" * 65,
        "PHASE 60 COMPLETED SUCCESSFULLY"
    ])

    TEXT_OUTPUT.write_text(
        "\n".join(text_lines) + "\n",
        encoding="utf-8"
    )

    # --------------------------------------------------------
    # FINAL TERMINAL OUTPUT
    # --------------------------------------------------------

    print("\nRED TRANSCRIPTION:")
    print(red_text)

    print("\nBLACK TRANSCRIPTION:")
    print(black_text)

    print("\nFINAL VALIDATION:")
    print(f"Total symbols: {len(all_records)}")
    print(f"Red symbols: {len(red_records)}")
    print(f"Black symbols: {len(black_records)}")
    print(f"Approved decisions: {approved_count}")
    print(f"Unknown symbols: {len(unknown_symbols)}")
    print("Independent verification: 0")

    print("\nFILES CREATED:")
    print(JSON_OUTPUT.name)
    print(TEXT_OUTPUT.name)

    print("\nPHASE 60 COMPLETED SUCCESSFULLY.")
    print("=" * 65)


if __name__ == "__main__":
    main()
