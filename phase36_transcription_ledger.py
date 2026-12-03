
"""
============================================================
ENOCH-29 — PHASE 36
LIBER PRIMUS TRANSCRIPTION LEDGER
============================================================

Researcher: Tiffany J. Mathias Bowman

Purpose:
Preserve multiple visual transcription observations
without treating unverified labels as confirmed runes.

No translation or decryption is performed.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


# ----------------------------------------------------------
# PROJECT CONFIGURATION
# ----------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent

OUTPUT_FILE = PROJECT_DIR / "phase36_transcription_ledger.json"

SOURCE_IMAGE = "https://i.imgur.com/m4ZdcTq.jpeg"

UNKNOWN = "[UNKNOWN]"


# ----------------------------------------------------------
# GEMATRIA PRIMUS REFERENCE
# ----------------------------------------------------------

ALPHABET = [
    "F", "U", "TH", "O", "R", "C/K", "G", "W", "H",
    "N", "I", "J", "EO", "P", "X", "S/Z", "T", "B",
    "E", "M", "L", "NG/ING", "OE", "D", "A", "AE",
    "Y", "IA/IO", "EA"
]

PRIME_VALUES = [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
    31, 37, 41, 43, 47, 53, 59, 61, 67,
    71, 73, 79, 83, 89, 97, 101, 103, 107, 109
]


# ----------------------------------------------------------
# LINE 1 — ORIGINAL TRANSCRIPTION PASS
# Supplied earlier by the researcher.
# ----------------------------------------------------------

ORIGINAL_RED = [
    "I", "N", "M", "F", "X", "F",
    "Z", "N", "M", "X", "H"
]

ORIGINAL_BLACK = [
    "P", "I", "X", "F", "E", "I", "R"
]


# ----------------------------------------------------------
# LINE 1 — VISUAL REVIEW PASS 1
# Newer user-supplied observation.
# These labels remain unverified.
# ----------------------------------------------------------

REVIEW_RED = [
    "I", "H", "E", "O", "G", "M",
    "IA/IO", "F", "S/Z", "Y", "NG/ING"
]

REVIEW_BLACK = [
    "W", "J", "G", "AE", "F", "J", "OE"
]


# ----------------------------------------------------------
# LOOKUP
# ----------------------------------------------------------

def build_lookup():
    return {
        label: {
            "index": index,
            "gematria_value": PRIME_VALUES[index]
        }
        for index, label in enumerate(ALPHABET)
    }


# ----------------------------------------------------------
# PROCESS A SECTION
# ----------------------------------------------------------

def process_section(labels, lookup):

    indices = []
    prime_values = []
    unknown_positions = []
    unrecognized_labels = []

    for position, label in enumerate(labels, start=1):

        label = label.upper()

        if label == UNKNOWN:
            indices.append(None)
            prime_values.append(None)
            unknown_positions.append(position)

        elif label in lookup:

            indices.append(lookup[label]["index"])

            prime_values.append(
                lookup[label]["gematria_value"]
            )

        else:

            indices.append(None)
            prime_values.append(None)

            unknown_positions.append(position)
            unrecognized_labels.append(label)

    return {
        "transcription": labels,
        "indices": indices,
        "prime_values": prime_values,
        "unknown_positions": unknown_positions,
        "unrecognized_labels": unrecognized_labels,
        "symbol_count": len(labels),
        "status": "UNVERIFIED - USER-SUPPLIED LABELS",
        "visual_verification": False
    }


# ----------------------------------------------------------
# PROCESS A COMPLETE TRANSCRIPTION PASS
# ----------------------------------------------------------

def process_pass(red_labels, black_labels, lookup):

    red = process_section(red_labels, lookup)
    black = process_section(black_labels, lookup)

    return {
        "red": red,
        "black": black,
        "total_symbols": (
            red["symbol_count"] + black["symbol_count"]
        ),
        "status": "UNVERIFIED",
        "translation_status": "NOT ATTEMPTED",
        "decryption_status": "NOT TESTED"
    }


# ----------------------------------------------------------
# BUILD LINE 1
# ----------------------------------------------------------

def build_line_1(lookup):

    original_pass = process_pass(
        ORIGINAL_RED,
        ORIGINAL_BLACK,
        lookup
    )

    review_pass = process_pass(
        REVIEW_RED,
        REVIEW_BLACK,
        lookup
    )

    return {
        "line": 1,

        # Original pass retained without alteration.
        "original_transcription": {
            "red": original_pass["red"],
            "black": original_pass["black"],
            "total_symbols": original_pass["total_symbols"],
            "status": "UNVERIFIED - ORIGINAL OBSERVATION"
        },

        # New visual review retained separately.
        "visual_review_pass_1": {
            "red": review_pass["red"],
            "black": review_pass["black"],
            "total_symbols": review_pass["total_symbols"],
            "status": "UNVERIFIED - SECOND OBSERVATION"
        },

        "visual_verification": False,
        "translation_status": "NOT ATTEMPTED",
        "decryption_status": "NOT TESTED",

        "research_notes": [
            "Two separate user-supplied transcription passes exist.",
            "Neither pass has been independently verified.",
            "The original transcription has been preserved.",
            "No translation or decryption has been performed."
        ]
    }


# ----------------------------------------------------------
# BUILD EMPTY LINES
# ----------------------------------------------------------

def build_empty_line(line_number):

    return {
        "line": line_number,
        "transcription": None,
        "indices": None,
        "prime_values": None,
        "unknown_positions": [],
        "status": "NOT TRANSCRIBED",
        "visual_verification": False
    }


# ----------------------------------------------------------
# MAIN
# ----------------------------------------------------------

def main():

    print("=" * 60)
    print("ENOCH-29 — PHASE 36")
    print("LIBER PRIMUS TRANSCRIPTION LEDGER")
    print("=" * 60)

    lookup = build_lookup()

    lines = []

    # Line 1 contains both transcription passes.
    lines.append(build_line_1(lookup))

    # Lines 2 through 11 remain empty.
    for line_number in range(2, 12):
        lines.append(build_empty_line(line_number))

    results = {

        "project": "ENOCH-29",

        "phase": 36,

        "researcher": "Tiffany J. Mathias Bowman",

        "updated_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_image": SOURCE_IMAGE,

        "alphabet_modulus": 29,

        "numerical_systems": {
            "indices": "Zero-based positions 0-28",
            "prime_values": "Gematria reference values"
        },

        "line_count": 11,

        "transcription_method": (
            "Manual visual observation"
        ),

        "verification_policy": (
            "All user-supplied labels remain unverified "
            "until independently compared against the "
            "source image and reference chart."
        ),

        "lines": lines,

        "translation_status": "NOT ATTEMPTED",

        "decryption_status": "NOT TESTED",

        "historical_authenticity": (
            "Requires independent source verification"
        )
    }

    # Export JSON.
    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    # ------------------------------------------------------
    # TERMINAL SUMMARY
    # ------------------------------------------------------

    print("\nLINE 1 — ORIGINAL PASS")

    print(
        "Red:",
        " ".join(ORIGINAL_RED)
    )

    print(
        "Black:",
        " ".join(ORIGINAL_BLACK)
    )

    print("\nLINE 1 — VISUAL REVIEW PASS 1")

    print(
        "Red:",
        " ".join(REVIEW_RED)
    )

    print(
        "Black:",
        " ".join(REVIEW_BLACK)
    )

    print("\nVALIDATION SUMMARY")

    print("-" * 60)

    print("Original red symbols:", len(ORIGINAL_RED))
    print("Original black symbols:", len(ORIGINAL_BLACK))

    print("Review red symbols:", len(REVIEW_RED))
    print("Review black symbols:", len(REVIEW_BLACK))

    print(
        "Original total:",
        len(ORIGINAL_RED) + len(ORIGINAL_BLACK)
    )

    print(
        "Review total:",
        len(REVIEW_RED) + len(REVIEW_BLACK)
    )

    print("Lines remaining:", 10)

    print("Visual verification: NOT COMPLETE")
    print("Translation: NOT ATTEMPTED")
    print("Decryption: NOT TESTED")

    print("\nEXPORTED FILE:")
    print(OUTPUT_FILE.name)

    print("\nPHASE 36 UPDATE COMPLETE")

    print("=" * 60)


if __name__ == "__main__":
    main()
