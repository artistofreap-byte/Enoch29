
"""
============================================================
ENOCH-29 — PHASE 41
REMAINING DISCREPANCY REVIEW ENGINE
============================================================

Researcher: Tiffany J. Mathias Bowman

Purpose:
Identify unresolved Phase 40 records.
Organize them for manual symbol review.
Preserve original observations.

No automatic corrections.
No translation.
No decryption.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


PROJECT_DIR = Path(__file__).resolve().parent

INPUT_FILE = PROJECT_DIR / "phase40_decision_register.json"

JSON_OUTPUT = PROJECT_DIR / "phase41_review_data.json"
TEXT_OUTPUT = PROJECT_DIR / "phase41_manual_review_queue.txt"


def load_phase40():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Missing required file: {INPUT_FILE.name}"
        )

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def extract_pending_records(data):

    decisions = data.get("decisions", [])

    pending = [
        item for item in decisions
        if item.get("decision") == "PENDING"
    ]

    return pending


def organize_records(pending):

    red_records = []
    black_records = []

    for item in pending:

        comparison = item.get("comparison_name", "")

        record = {
            "comparison_name": comparison,
            "position": item.get("position"),
            "first_observation": item.get("first_observation"),
            "second_observation": item.get("second_observation"),
            "review_status": "NOT REVIEWED",
            "researcher_decision": None,
            "provisional_label": None,
            "notes": None
        }

        if "RED" in comparison:
            red_records.append(record)

        elif "BLACK" in comparison:
            black_records.append(record)

    return red_records, black_records


def create_summary(red_records, black_records):

    return {
        "total_pending_records": (
            len(red_records) + len(black_records)
        ),
        "red_pending_records": len(red_records),
        "black_pending_records": len(black_records),
        "reviewed": 0,
        "unreviewed": (
            len(red_records) + len(black_records)
        )
    }


def build_text_report(red_records, black_records, summary):

    lines = []

    lines.append("=" * 65)
    lines.append("ENOCH-29 — PHASE 41")
    lines.append("REMAINING DISCREPANCY REVIEW")
    lines.append("=" * 65)

    for section_name, records in [
        ("RED SYMBOL DISCREPANCIES", red_records),
        ("BLACK SYMBOL DISCREPANCIES", black_records)
    ]:

        lines.append("")
        lines.append(section_name)
        lines.append("-" * 65)

        for number, item in enumerate(records, start=1):

            lines.append("")
            lines.append(f"REVIEW ITEM {number:03d}")

            lines.append(
                f'Comparison: {item["comparison_name"]}'
            )

            lines.append(
                f'Position: {item["position"]}'
            )

            lines.append(
                f'First observation: {item["first_observation"]}'
            )

            lines.append(
                f'Second observation: {item["second_observation"]}'
            )

            lines.append("Review status: NOT REVIEWED")
            lines.append("Researcher decision: PENDING")
            lines.append("Provisional label: NONE")

    lines.append("")
    lines.append("=" * 65)
    lines.append("PHASE 41 SUMMARY")
    lines.append("=" * 65)

    lines.append(
        f'Total pending records: '
        f'{summary["total_pending_records"]}'
    )

    lines.append(
        f'Red pending records: '
        f'{summary["red_pending_records"]}'
    )

    lines.append(
        f'Black pending records: '
        f'{summary["black_pending_records"]}'
    )

    lines.append(
        f'Reviewed: {summary["reviewed"]}'
    )

    lines.append(
        f'Unreviewed: {summary["unreviewed"]}'
    )

    lines.append("")
    lines.append("Original observations preserved: YES")
    lines.append("Automatic corrections: NONE")
    lines.append("Translation: NOT ATTEMPTED")
    lines.append("Decryption: NOT TESTED")

    lines.append("")
    lines.append("PHASE 41 COMPLETE")
    lines.append("=" * 65)

    return "\n".join(lines)


def main():

    print("=" * 65)
    print("ENOCH-29 — PHASE 41")
    print("REMAINING DISCREPANCY REVIEW ENGINE")
    print("=" * 65)

    phase40 = load_phase40()

    pending = extract_pending_records(phase40)

    red_records, black_records = organize_records(pending)

    summary = create_summary(
        red_records,
        black_records
    )

    results = {
        "project": "ENOCH-29",
        "phase": 41,
        "researcher": "Tiffany J. Mathias Bowman",

        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_file": INPUT_FILE.name,

        "red_records": red_records,
        "black_records": black_records,

        "summary": summary,

        "automatic_corrections": False,
        "original_observations_preserved": True,
        "translation_status": "NOT ATTEMPTED",
        "decryption_status": "NOT TESTED"
    }

    with JSON_OUTPUT.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    text_report = build_text_report(
        red_records,
        black_records,
        summary
    )

    with TEXT_OUTPUT.open(
        "w",
        encoding="utf-8"
    ) as file:

        file.write(text_report)

    print("\nREVIEW SUMMARY")
    print("-" * 65)

    print(
        "Total pending records:",
        summary["total_pending_records"]
    )

    print(
        "Red pending records:",
        summary["red_pending_records"]
    )

    print(
        "Black pending records:",
        summary["black_pending_records"]
    )

    print("Reviewed:", summary["reviewed"])
    print("Unreviewed:", summary["unreviewed"])

    print("\nEXPORTED FILES")
    print(JSON_OUTPUT.name)
    print(TEXT_OUTPUT.name)

    print("\nOriginal observations preserved: YES")
    print("Automatic corrections: NO")
    print("Translation: NOT ATTEMPTED")
    print("Decryption: NOT TESTED")

    print("\nPHASE 41 COMPLETE")
    print("=" * 65)


if __name__ == "__main__":
    main()
