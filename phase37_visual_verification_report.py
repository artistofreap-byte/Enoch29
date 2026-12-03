
"""
============================================================
ENOCH-29 — PHASE 37
LIBER PRIMUS VISUAL REVIEW REPORT
============================================================

Researcher: Tiffany J. Mathias Bowman

Purpose:
Record the user's visual review of Line 1.

All alphabet identifications remain provisional.
No translation or decryption is performed.
Phase 36 records are not modified.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


PROJECT_DIR = Path(__file__).resolve().parent

JSON_OUTPUT = PROJECT_DIR / "phase37_visual_review.json"
TEXT_OUTPUT = PROJECT_DIR / "phase37_visual_review.txt"


# ----------------------------------------------------------
# GEMATRIA PRIMUS REFERENCE VALUES
# ----------------------------------------------------------

PRIME_VALUES = {
    "F": 2,
    "U": 3,
    "TH": 5,
    "O": 7,
    "R": 11,
    "C/K": 13,
    "G": 17,
    "W": 19,
    "H": 23,
    "N": 29,
    "I": 31,
    "J": 37,
    "EO": 41,
    "P": 43,
    "X": 47,
    "S/Z": 53,
    "T": 59,
    "B": 61,
    "E": 67,
    "M": 71,
    "L": 73,
    "NG/ING": 79,
    "OE": 83,
    "D": 89,
    "A": 97,
    "AE": 101,
    "Y": 103,
    "IA/IO": 107,
    "EA": 109
}


# ----------------------------------------------------------
# LINE 1 — VISUAL REVIEW
# ----------------------------------------------------------

RED_SECTION = [
    "[UNKNOWN]",
    "H",
    "E",
    "O",
    "G",
    "M",
    "IA/IO",
    "F",
    "S/Z",
    "Y",
    "NG/ING"
]

BLACK_SECTION = [
    "W",
    "J",
    "G",
    "AE",
    "F",
    "J",
    "OE"
]


# ----------------------------------------------------------
# BUILD SYMBOL RECORDS
# ----------------------------------------------------------

def build_symbol_records(labels, color):

    records = []

    for position, label in enumerate(labels, start=1):

        if label == "[UNKNOWN]":
            prime_value = None
            status = "UNIDENTIFIED"
            symbol_type = "DECORATIVE OR UNKNOWN MARK"

        else:
            prime_value = PRIME_VALUES.get(label)
            status = "PROVISIONAL"
            symbol_type = "PROPOSED GEMATRIA LABEL"

        records.append({
            "position": position,
            "color": color,
            "proposed_label": label,
            "gematria_prime_value": prime_value,
            "identification_status": status,
            "symbol_type": symbol_type,
            "independent_verification": False
        })

    return records


# ----------------------------------------------------------
# BUILD REPORT
# ----------------------------------------------------------

def build_report():

    red_records = build_symbol_records(
        RED_SECTION, "RED"
    )

    black_records = build_symbol_records(
        BLACK_SECTION, "BLACK"
    )

    return {
        "project": "ENOCH-29",
        "phase": 37,
        "report_title": "Liber Primus Visual Review",
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_image": (
            "https://i.imgur.com/m4ZdcTq.jpeg"
        ),

        "source_line": 1,

        "reference_system": "Gematria Primus",
        "alphabet_modulus": 29,

        "red_section": {
            "symbol_count": len(red_records),
            "symbols": red_records
        },

        "black_section": {
            "symbol_count": len(black_records),
            "symbols": black_records
        },

        "total_positions": (
            len(red_records) + len(black_records)
        ),

        "verification_status": (
            "USER VISUAL REVIEW COMPLETE - "
            "INDEPENDENT VERIFICATION PENDING"
        ),

        "translation_status": "NOT ATTEMPTED",
        "decryption_status": "NOT TESTED",

        "research_notes": [
            "The large far-left red mark is recorded as UNKNOWN.",
            "The remaining red labels are user-supplied.",
            "All black labels are user-supplied.",
            "Alphabet identifications remain provisional.",
            "Gematria values are reference mappings only.",
            "No plaintext interpretation has been attempted.",
            "No historical authenticity claim is made."
        ]
    }


# ----------------------------------------------------------
# TEXT REPORT
# ----------------------------------------------------------

def create_text_report(report):

    lines = []

    lines.append("=" * 60)
    lines.append("ENOCH-29 — PHASE 37")
    lines.append("LIBER PRIMUS VISUAL REVIEW REPORT")
    lines.append("=" * 60)

    lines.append("")
    lines.append("RESEARCHER: Tiffany J. Mathias Bowman")
    lines.append("SOURCE LINE: 1")

    lines.append("")
    lines.append("RED SECTION")
    lines.append("-" * 60)

    for symbol in report["red_section"]["symbols"]:

        value = symbol["gematria_prime_value"]

        lines.append(
            f'Position {symbol["position"]:02d}: '
            f'{symbol["proposed_label"]} | '
            f'Prime value: {value} | '
            f'{symbol["identification_status"]}'
        )

    lines.append("")
    lines.append("BLACK SECTION")
    lines.append("-" * 60)

    for symbol in report["black_section"]["symbols"]:

        value = symbol["gematria_prime_value"]

        lines.append(
            f'Position {symbol["position"]:02d}: '
            f'{symbol["proposed_label"]} | '
            f'Prime value: {value} | '
            f'{symbol["identification_status"]}'
        )

    lines.append("")
    lines.append("SUMMARY")
    lines.append("-" * 60)

    lines.append(
        "Red positions: "
        + str(report["red_section"]["symbol_count"])
    )

    lines.append(
        "Black positions: "
        + str(report["black_section"]["symbol_count"])
    )

    lines.append(
        "Total positions: "
        + str(report["total_positions"])
    )

    lines.append(
        "Verification: "
        + report["verification_status"]
    )

    lines.append("Translation: NOT ATTEMPTED")
    lines.append("Decryption: NOT TESTED")

    lines.append("")
    lines.append("RESEARCH NOTES")
    lines.append("-" * 60)

    for note in report["research_notes"]:
        lines.append("- " + note)

    lines.append("")
    lines.append("=" * 60)
    lines.append("PHASE 37 REPORT COMPLETE")
    lines.append("=" * 60)

    return "\n".join(lines)


# ----------------------------------------------------------
# MAIN
# ----------------------------------------------------------

def main():

    print("=" * 60)
    print("ENOCH-29 — PHASE 37")
    print("VISUAL REVIEW REPORT")
    print("=" * 60)

    report = build_report()

    # Export JSON.
    with JSON_OUTPUT.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    # Export readable text report.
    text_report = create_text_report(report)

    with TEXT_OUTPUT.open(
        "w",
        encoding="utf-8"
    ) as file:

        file.write(text_report)

    print("\nRED SECTION")
    print(" ".join(RED_SECTION))

    print("\nBLACK SECTION")
    print(" ".join(BLACK_SECTION))

    print("\nSUMMARY")
    print("-" * 60)

    print("Red positions:", len(RED_SECTION))
    print("Black positions:", len(BLACK_SECTION))
    print("Total positions:", report["total_positions"])

    print("All alphabet labels provisional: YES")
    print("Independent verification: PENDING")
    print("Translation: NOT ATTEMPTED")
    print("Decryption: NOT TESTED")

    print("\nEXPORTED FILES")
    print(JSON_OUTPUT.name)
    print(TEXT_OUTPUT.name)

    print("\nPHASE 37 COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()
