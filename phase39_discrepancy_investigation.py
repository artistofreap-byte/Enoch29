
"""
============================================================
ENOCH-29 — PHASE 39
DISCREPANCY INVESTIGATION ENGINE
============================================================

Researcher: Tiffany J. Mathias Bowman

Purpose:
Extract disagreements from Phase 38.
Create a structured investigation queue.
Preserve all competing transcription observations.

No automatic correction.
No translation.
No decryption.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


PROJECT_DIR = Path(__file__).resolve().parent

INPUT_FILE = PROJECT_DIR / "phase38_comparison_report.json"

JSON_OUTPUT = PROJECT_DIR / "phase39_discrepancy_report.json"
TEXT_OUTPUT = PROJECT_DIR / "phase39_review_queue.txt"


def load_comparison_report():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Missing required file: {INPUT_FILE.name}"
        )

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def extract_disagreements(report):

    queue = []

    for comparison in report["comparisons"]:

        comparison_name = comparison["comparison_name"]

        for position_record in comparison["positions"]:

            if position_record["status"] != "DISAGREEMENT":
                continue

            queue.append({
                "comparison_name": comparison_name,
                "position": position_record["position"],
                "first_value": position_record["first_value"],
                "second_value": position_record["second_value"],
                "status": "REQUIRES INVESTIGATION",
                "decision": None,
                "verified_label": None,
                "review_notes": None
            })

    return queue


def summarize_queue(queue):

    red_items = [
        item for item in queue
        if "RED" in item["comparison_name"]
    ]

    black_items = [
        item for item in queue
        if "BLACK" in item["comparison_name"]
    ]

    return {
        "total_discrepancies": len(queue),
        "red_comparison_discrepancies": len(red_items),
        "black_comparison_discrepancies": len(black_items),
        "resolved": 0,
        "unresolved": len(queue)
    }


def create_text_report(queue, summary):

    lines = []

    lines.append("=" * 65)
    lines.append("ENOCH-29 — PHASE 39")
    lines.append("DISCREPANCY INVESTIGATION QUEUE")
    lines.append("=" * 65)

    for number, item in enumerate(queue, start=1):

        lines.append("")
        lines.append(f"INVESTIGATION {number:03d}")
        lines.append("-" * 65)

        lines.append(
            f'Comparison: {item["comparison_name"]}'
        )

        lines.append(
            f'Position: {item["position"]}'
        )

        lines.append(
            f'First observation: {item["first_value"]}'
        )

        lines.append(
            f'Second observation: {item["second_value"]}'
        )

        lines.append(
            f'Status: {item["status"]}'
        )

        lines.append("Decision: PENDING")
        lines.append("Verified label: NONE")

    lines.append("")
    lines.append("=" * 65)
    lines.append("SUMMARY")
    lines.append("=" * 65)

    lines.append(
        f'Total discrepancies: {summary["total_discrepancies"]}'
    )

    lines.append(
        f'Red comparisons: {summary["red_comparison_discrepancies"]}'
    )

    lines.append(
        f'Black comparisons: {summary["black_comparison_discrepancies"]}'
    )

    lines.append(
        f'Unresolved: {summary["unresolved"]}'
    )

    lines.append(
        f'Resolved: {summary["resolved"]}'
    )

    lines.append("")
    lines.append("Automatic corrections: NONE")
    lines.append("Translation: NOT ATTEMPTED")
    lines.append("Decryption: NOT TESTED")

    lines.append("")
    lines.append("PHASE 39 COMPLETE")
    lines.append("=" * 65)

    return "\n".join(lines)


def main():

    print("=" * 65)
    print("ENOCH-29 — PHASE 39")
    print("DISCREPANCY INVESTIGATION ENGINE")
    print("=" * 65)

    report = load_comparison_report()

    queue = extract_disagreements(report)

    summary = summarize_queue(queue)

    results = {
        "project": "ENOCH-29",
        "phase": 39,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_file": INPUT_FILE.name,

        "investigation_method": (
            "Positional disagreement extraction"
        ),

        "discrepancies": queue,

        "summary": summary,

        "automatic_corrections": False,

        "verification_status": (
            "ALL DISCREPANCIES REQUIRE MANUAL REVIEW"
        ),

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

    text_report = create_text_report(queue, summary)

    with TEXT_OUTPUT.open(
        "w",
        encoding="utf-8"
    ) as file:

        file.write(text_report)

    print("\nINVESTIGATION SUMMARY")
    print("-" * 65)

    print("Total discrepancies:", summary["total_discrepancies"])
    print("Red comparisons:", summary["red_comparison_discrepancies"])
    print("Black comparisons:", summary["black_comparison_discrepancies"])
    print("Resolved:", summary["resolved"])
    print("Unresolved:", summary["unresolved"])

    print("\nEXPORTED FILES")
    print(JSON_OUTPUT.name)
    print(TEXT_OUTPUT.name)

    print("\nAutomatic corrections: NO")
    print("Translation: NOT ATTEMPTED")
    print("Decryption: NOT TESTED")

    print("\nPHASE 39 COMPLETE")
    print("=" * 65)


if __name__ == "__main__":
    main()
