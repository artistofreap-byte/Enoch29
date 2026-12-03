
"""
============================================================
ENOCH-29 — PHASE 52
CONSOLIDATED RED TRANSCRIPTION REPORT
============================================================

Researcher: Tiffany J. Mathias Bowman

Combines:
- Phase 40: Red Symbol 1 decision
- Phase 51: Red Symbols 2 through 11

No decoding or translation is performed.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_DIR = Path(__file__).resolve().parent

PHASE40_FILE = PROJECT_DIR / "phase40_decision_register.json"
PHASE51_FILE = PROJECT_DIR / "phase51_symbol_decisions.json"

JSON_OUTPUT = PROJECT_DIR / "phase52_red_transcription.json"
TEXT_OUTPUT = PROJECT_DIR / "phase52_red_transcription.txt"


def load_json(path):

    if not path.exists():
        raise FileNotFoundError(
            f"Required file missing: {path.name}"
        )

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():

    phase40 = load_json(PHASE40_FILE)
    phase51 = load_json(PHASE51_FILE)

    phase40_decisions = phase40.get("decisions", [])
    phase51_decisions = phase51.get("decisions", [])

    # Recover Red Symbol 1 from Phase 40.
    symbol1_matches = [
        item for item in phase40_decisions
        if item.get("comparison_name")
        == "Original Phase 36 vs Phase 37 — RED"
        and item.get("position") == 1
    ]

    if len(symbol1_matches) != 1:
        raise ValueError(
            "Could not uniquely locate Red Symbol 1 in Phase 40."
        )

    symbol1 = symbol1_matches[0]

    if symbol1.get("provisional_label") != "[UNKNOWN]":
        raise ValueError(
            "Red Symbol 1 is not recorded as [UNKNOWN]."
        )

    # Collect Red Symbols 2 through 11.
    later_symbols = {}

    for item in phase51_decisions:

        symbol_id = item.get("symbol_id", "")

        if not symbol_id.startswith("RED_SYMBOL_"):
            continue

        position = item.get("position")

        if position in later_symbols:
            raise ValueError(
                f"Duplicate red symbol position: {position}"
            )

        later_symbols[position] = item

    expected_positions = set(range(2, 12))

    if set(later_symbols) != expected_positions:
        raise ValueError(
            "Phase 51 must contain exactly Red Symbols 2 through 11. "
            f"Found positions: {sorted(later_symbols)}"
        )

    symbols = [{
        "position": 1,
        "original_observation": symbol1.get("first_observation"),
        "second_visual_review": symbol1.get("second_observation"),
        "provisional_label": symbol1.get("provisional_label"),
        "decision": symbol1.get("decision"),
        "verification_status": "PENDING",
        "notes": (
            "Unknown retained as provisional label. "
            "Original I observation preserved."
        )
    }]

    for position in range(2, 12):

        item = later_symbols[position]

        symbols.append({
            "position": position,
            "original_observation": item.get(
                "original_observation"
            ),
            "second_visual_review": item.get(
                "second_visual_review"
            ),
            "provisional_label": item.get(
                "provisional_label"
            ),
            "decision": item.get("decision"),
            "verification_status": item.get(
                "verification_status"
            ),
            "notes": item.get("notes")
        })

    transcription = " ".join(
        item["provisional_label"]
        for item in symbols
    )

    results = {
        "project": "ENOCH-29",
        "phase": 52,
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "source_files": [
            PHASE40_FILE.name,
            PHASE51_FILE.name
        ],

        "section": "RED",
        "symbol_count": len(symbols),
        "symbols": symbols,
        "provisional_transcription": transcription,

        "summary": {
            "unknown_positions": [
                item["position"]
                for item in symbols
                if item["provisional_label"] == "[UNKNOWN]"
            ],
            "user_approved_positions": sum(
                1 for item in symbols
                if item["decision"] == "USER APPROVED"
            ),
            "independently_verified_positions": 0,
            "automatic_corrections": 0
        },

        "translation_status": "NOT ATTEMPTED",
        "decryption_status": "NOT TESTED",
        "historical_authenticity_status": "NOT ESTABLISHED"
    }

    with JSON_OUTPUT.open("w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    lines = [
        "=" * 65,
        "ENOCH-29 — PHASE 52",
        "CONSOLIDATED RED TRANSCRIPTION REPORT",
        "=" * 65,
        "",
        "POSITION | ORIGINAL | SECOND REVIEW | PROVISIONAL",
        "-" * 65
    ]

    for item in symbols:
        lines.append(
            f'{item["position"]:8} | '
            f'{str(item["original_observation"]):8} | '
            f'{str(item["second_visual_review"]):13} | '
            f'{item["provisional_label"]}'
        )

    lines.extend([
        "",
        "PROVISIONAL RED TRANSCRIPTION",
        "-" * 65,
        transcription,
        "",
        "SUMMARY",
        "-" * 65,
        f'Total symbols: {len(symbols)}',
        f'Unknown positions: {results["summary"]["unknown_positions"]}',
        f'User-approved positions: {results["summary"]["user_approved_positions"]}',
        "Independently verified positions: 0",
        "Automatic corrections: 0",
        "",
        "Translation: NOT ATTEMPTED",
        "Decryption: NOT TESTED",
        "Historical authenticity: NOT ESTABLISHED",
        "",
        JSON_OUTPUT.name,
        TEXT_OUTPUT.name,
        "",
        "PHASE 52 COMPLETE",
        "=" * 65
    ])

    TEXT_OUTPUT.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    print("\n".join(lines))


if __name__ == "__main__":
    main()
