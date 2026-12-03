
"""
============================================================
ENOCH-29 — PHASE 38
TRANSCRIPTION COMPARISON ENGINE
============================================================

Researcher: Tiffany J. Mathias Bowman

Purpose:
Compare Phase 36 transcription passes against Phase 37.

The engine identifies matching labels, disagreements,
missing entries, and unverified positions.

It does not modify either source file.
It does not select a correct transcription.
It does not perform translation or decryption.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


# ----------------------------------------------------------
# PROJECT CONFIGURATION
# ----------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent

PHASE36_FILE = (
    PROJECT_DIR / "phase36_transcription_ledger.json"
)

PHASE37_FILE = (
    PROJECT_DIR / "phase37_visual_review.json"
)

JSON_OUTPUT = (
    PROJECT_DIR / "phase38_comparison_report.json"
)

TEXT_OUTPUT = (
    PROJECT_DIR / "phase38_comparison_report.txt"
)


# ----------------------------------------------------------
# FILE LOADING
# ----------------------------------------------------------

def load_json(path):

    if not path.exists():
        raise FileNotFoundError(
            f"Required file not found: {path.name}"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


# ----------------------------------------------------------
# EXTRACT PHASE 36 DATA
# ----------------------------------------------------------

def extract_phase36(phase36):

    line_one = next(
        (
            line for line in phase36["lines"]
            if line.get("line") == 1
        ),
        None
    )

    if line_one is None:
        raise ValueError(
            "Phase 36 does not contain Line 1."
        )

    original = line_one["original_transcription"]

    review = line_one["visual_review_pass_1"]

    return {
        "original": {
            "red": original["red"]["transcription"],
            "black": original["black"]["transcription"]
        },
        "review_1": {
            "red": review["red"]["transcription"],
            "black": review["black"]["transcription"]
        }
    }


# ----------------------------------------------------------
# EXTRACT PHASE 37 DATA
# ----------------------------------------------------------

def extract_phase37(phase37):

    return {
        "red": [
            symbol["proposed_label"]
            for symbol in phase37["red_section"]["symbols"]
        ],
        "black": [
            symbol["proposed_label"]
            for symbol in phase37["black_section"]["symbols"]
        ]
    }


# ----------------------------------------------------------
# COMPARE TWO SEQUENCES
# ----------------------------------------------------------

def compare_sequences(name, first, second):

    comparisons = []

    maximum_length = max(len(first), len(second))

    matches = 0
    disagreements = 0
    missing = 0

    for index in range(maximum_length):

        position = index + 1

        first_value = (
            first[index] if index < len(first) else None
        )

        second_value = (
            second[index] if index < len(second) else None
        )

        if first_value is None or second_value is None:

            status = "MISSING ENTRY"
            missing += 1

        elif first_value == second_value:

            status = "MATCH"
            matches += 1

        else:

            status = "DISAGREEMENT"
            disagreements += 1

        comparisons.append({
            "position": position,
            "first_value": first_value,
            "second_value": second_value,
            "status": status
        })

    return {
        "comparison_name": name,
        "first_count": len(first),
        "second_count": len(second),
        "matches": matches,
        "disagreements": disagreements,
        "missing_entries": missing,
        "positions_compared": maximum_length,
        "positions": comparisons
    }


# ----------------------------------------------------------
# BUILD COMPARISON REPORT
# ----------------------------------------------------------

def build_report(phase36, phase37):

    phase36_data = extract_phase36(phase36)

    phase37_data = extract_phase37(phase37)

    comparisons = []

    # Original Phase 36 versus Phase 37.
    for section in ("red", "black"):

        comparisons.append(
            compare_sequences(
                f"Original Phase 36 vs Phase 37 — {section.upper()}",
                phase36_data["original"][section],
                phase37_data[section]
            )
        )

    # Phase 36 second pass versus Phase 37.
    for section in ("red", "black"):

        comparisons.append(
            compare_sequences(
                f"Phase 36 Review Pass 1 vs Phase 37 — {section.upper()}",
                phase36_data["review_1"][section],
                phase37_data[section]
            )
        )

    total_matches = sum(
        item["matches"] for item in comparisons
    )

    total_disagreements = sum(
        item["disagreements"] for item in comparisons
    )

    total_missing = sum(
        item["missing_entries"] for item in comparisons
    )

    return {
        "project": "ENOCH-29",
        "phase": 38,
        "report_title": "Transcription Comparison Report",
        "researcher": "Tiffany J. Mathias Bowman",

        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_files": [
            PHASE36_FILE.name,
            PHASE37_FILE.name
        ],

        "comparison_method": (
            "Exact positional label comparison"
        ),

        "normalization": (
            "None. Labels are compared exactly as recorded."
        ),

        "comparisons": comparisons,

        "summary": {
            "comparison_count": len(comparisons),
            "total_matches": total_matches,
            "total_disagreements": total_disagreements,
            "total_missing_entries": total_missing
        },

        "interpretation_policy": (
            "A match indicates identical recorded labels only. "
            "It does not establish visual correctness."
        ),

        "source_integrity": {
            "phase36_modified": False,
            "phase37_modified": False
        },

        "translation_status": "NOT ATTEMPTED",
        "decryption_status": "NOT TESTED",
        "correct_transcription_selected": False
    }


# ----------------------------------------------------------
# GENERATE TEXT REPORT
# ----------------------------------------------------------

def create_text_report(report):

    lines = []

    lines.append("=" * 65)
    lines.append("ENOCH-29 — PHASE 38")
    lines.append("TRANSCRIPTION COMPARISON REPORT")
    lines.append("=" * 65)

    lines.append("")

    for comparison in report["comparisons"]:

        lines.append(
            comparison["comparison_name"]
        )

        lines.append("-" * 65)

        lines.append(
            f'First sequence: {comparison["first_count"]} symbols'
        )

        lines.append(
            f'Second sequence: {comparison["second_count"]} symbols'
        )

        lines.append("")

        for item in comparison["positions"]:

            lines.append(
                f'Position {item["position"]:02d}: '
                f'{item["first_value"]} vs '
                f'{item["second_value"]} '
                f'| {item["status"]}'
            )

        lines.append("")

        lines.append(
            f'Matches: {comparison["matches"]}'
        )

        lines.append(
            f'Disagreements: {comparison["disagreements"]}'
        )

        lines.append(
            f'Missing entries: {comparison["missing_entries"]}'
        )

        lines.append("")

    summary = report["summary"]

    lines.append("FINAL SUMMARY")
    lines.append("-" * 65)

    lines.append(
        f'Comparisons performed: {summary["comparison_count"]}'
    )

    lines.append(
        f'Total matches: {summary["total_matches"]}'
    )

    lines.append(
        f'Total disagreements: {summary["total_disagreements"]}'
    )

    lines.append(
        f'Total missing entries: {summary["total_missing_entries"]}'
    )

    lines.append("")
    lines.append("SOURCE FILES MODIFIED: NO")
    lines.append("Correct transcription selected: NO")
    lines.append("Translation: NOT ATTEMPTED")
    lines.append("Decryption: NOT TESTED")

    lines.append("")
    lines.append(
        "A matching label is not proof of visual correctness."
    )

    lines.append("")
    lines.append("=" * 65)
    lines.append("PHASE 38 COMPLETE")
    lines.append("=" * 65)

    return "\n".join(lines)


# ----------------------------------------------------------
# MAIN
# ----------------------------------------------------------

def main():

    print("=" * 65)
    print("ENOCH-29 — PHASE 38")
    print("TRANSCRIPTION COMPARISON ENGINE")
    print("=" * 65)

    phase36 = load_json(PHASE36_FILE)

    phase37 = load_json(PHASE37_FILE)

    report = build_report(phase36, phase37)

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

    # Export text.
    text_report = create_text_report(report)

    with TEXT_OUTPUT.open(
        "w",
        encoding="utf-8"
    ) as file:

        file.write(text_report)

    # Terminal summary.
    summary = report["summary"]

    print("\nCOMPARISON SUMMARY")
    print("-" * 65)

    print(
        "Comparisons performed:",
        summary["comparison_count"]
    )

    print(
        "Total matches:",
        summary["total_matches"]
    )

    print(
        "Total disagreements:",
        summary["total_disagreements"]
    )

    print(
        "Missing entries:",
        summary["total_missing_entries"]
    )

    print("\nSOURCE FILES")
    print("Phase 36 modified: NO")
    print("Phase 37 modified: NO")

    print("\nEXPORTED FILES")
    print(JSON_OUTPUT.name)
    print(TEXT_OUTPUT.name)

    print("\nTranslation: NOT ATTEMPTED")
    print("Decryption: NOT TESTED")

    print("\nPHASE 38 COMPLETE")
    print("=" * 65)


if __name__ == "__main__":
    main()
