
"""
============================================================
ENOCH-29 — PHASE 40
MANUAL DECISION REGISTER
============================================================

Researcher: Tiffany J. Mathias Bowman

Decision:
Red Symbol 1:
    Original observation: I
    Current provisional label: [UNKNOWN]

All original observations are preserved.

No automatic transcription corrections.
No translation.
No decryption.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


PROJECT_DIR = Path(__file__).resolve().parent

INPUT_FILE = PROJECT_DIR / "phase39_discrepancy_report.json"

JSON_OUTPUT = PROJECT_DIR / "phase40_decision_register.json"
TEXT_OUTPUT = PROJECT_DIR / "phase40_decision_report.txt"


def load_phase39():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Required file not found: {INPUT_FILE.name}"
        )

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def create_decision_register(phase39):

    discrepancies = phase39.get("discrepancies", [])

    if len(discrepancies) != 19:
        raise ValueError(
            "Expected 19 Phase 39 discrepancies. "
            f"Found {len(discrepancies)}."
        )

    decisions = []

    for item in discrepancies:

        decision = {
            "comparison_name": item["comparison_name"],
            "position": item["position"],
            "first_observation": item["first_value"],
            "second_observation": item["second_value"],
            "decision": "PENDING",
            "provisional_label": None,
            "review_notes": None
        }

        # Explicitly preserve the original observation
        # and record the user's decision for Red Symbol 1.
        if (
            item["comparison_name"]
            == "Original Phase 36 vs Phase 37 — RED"
            and item["position"] == 1
        ):

            decision["decision"] = "PROVISIONAL LABEL RECORDED"
            decision["provisional_label"] = "[UNKNOWN]"
            decision["review_notes"] = (
                "User selected [UNKNOWN] as the provisional "
                "label. Original observation I is retained "
                "as historical evidence and is not deleted."
            )

        elif (
            item["comparison_name"]
            == "Phase 36 Review Pass 1 vs Phase 37 — RED"
            and item["position"] == 1
        ):

            decision["decision"] = "CONSISTENCY CONFIRMED"
            decision["provisional_label"] = "[UNKNOWN]"
            decision["review_notes"] = (
                "This comparison reflects the same Red Symbol 1 "
                "decision. The earlier I observation remains "
                "preserved separately."
            )

        decisions.append(decision)

    return decisions


def create_summary(decisions):

    recorded = [
        item for item in decisions
        if item["decision"] != "PENDING"
    ]

    pending = [
        item for item in decisions
        if item["decision"] == "PENDING"
    ]

    return {
        "total_comparison_records": len(decisions),
        "decision_records_updated": len(recorded),
        "pending_records": len(pending),
        "provisional_unknown_labels": sum(
            1 for item in decisions
            if item["provisional_label"] == "[UNKNOWN]"
        ),
        "automatic_corrections": 0
    }


def create_text_report(decisions, summary):

    lines = []

    lines.append("=" * 65)
    lines.append("ENOCH-29 — PHASE 40")
    lines.append("MANUAL DECISION REGISTER")
    lines.append("=" * 65)

    for number, item in enumerate(decisions, start=1):

        lines.append("")
        lines.append(f"RECORD {number:03d}")
        lines.append("-" * 65)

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

        lines.append(
            f'Decision: {item["decision"]}'
        )

        lines.append(
            f'Provisional label: {item["provisional_label"]}'
        )

        if item["review_notes"]:
            lines.append(
                f'Notes: {item["review_notes"]}'
            )

    lines.append("")
    lines.append("=" * 65)
    lines.append("PHASE 40 SUMMARY")
    lines.append("=" * 65)

    lines.append(
        f'Total comparison records: '
        f'{summary["total_comparison_records"]}'
    )

    lines.append(
        f'Decision records updated: '
        f'{summary["decision_records_updated"]}'
    )

    lines.append(
        f'Pending records: {summary["pending_records"]}'
    )

    lines.append(
        f'Provisional UNKNOWN labels: '
        f'{summary["provisional_unknown_labels"]}'
    )

    lines.append(
        f'Automatic corrections: '
        f'{summary["automatic_corrections"]}'
    )

    lines.append("")
    lines.append("Original observations preserved: YES")
    lines.append("Source files modified: NO")
    lines.append("Translation: NOT ATTEMPTED")
    lines.append("Decryption: NOT TESTED")

    lines.append("")
    lines.append("PHASE 40 COMPLETE")
    lines.append("=" * 65)

    return "\n".join(lines)


def main():

    print("=" * 65)
    print("ENOCH-29 — PHASE 40")
    print("MANUAL DECISION REGISTER")
    print("=" * 65)

    phase39 = load_phase39()

    decisions = create_decision_register(phase39)

    summary = create_summary(decisions)

    results = {
        "project": "ENOCH-29",
        "phase": 40,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_file": INPUT_FILE.name,

        "decision_policy": (
            "Preserve historical observations; "
            "record user-approved provisional labels."
        ),

        "decisions": decisions,
        "summary": summary,

        "translation_status": "NOT ATTEMPTED",
        "decryption_status": "NOT TESTED",
        "automatic_corrections": False,
        "source_files_modified": False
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

    text_report = create_text_report(
        decisions,
        summary
    )

    with TEXT_OUTPUT.open(
        "w",
        encoding="utf-8"
    ) as file:

        file.write(text_report)

    print("\nDECISION SUMMARY")
    print("-" * 65)

    print(
        "Total comparison records:",
        summary["total_comparison_records"]
    )

    print(
        "Decision records updated:",
        summary["decision_records_updated"]
    )

    print(
        "Pending records:",
        summary["pending_records"]
    )

    print(
        "Provisional UNKNOWN labels:",
        summary["provisional_unknown_labels"]
    )

    print("\nRED SYMBOL 1")
    print("Original observation: I")
    print("Provisional label: [UNKNOWN]")
    print("Original observation preserved: YES")

    print("\nEXPORTED FILES")
    print(JSON_OUTPUT.name)
    print(TEXT_OUTPUT.name)

    print("\nSource files modified: NO")
    print("Automatic corrections: NO")
    print("Translation: NOT ATTEMPTED")
    print("Decryption: NOT TESTED")

    print("\nPHASE 40 COMPLETE")
    print("=" * 65)


if __name__ == "__main__":
    main()
