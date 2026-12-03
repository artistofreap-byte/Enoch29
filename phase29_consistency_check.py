
"""
ENOCH-29 — PHASE 29
FINAL DOCUMENTATION CONSISTENCY CHECK

Creator: Tiffany J. Mathias Bowman
"""

import json
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent

MASTER_FILE = PROJECT_DIR / "phase25_master_analysis.json"
RESULTS_FILE = PROJECT_DIR / "ENOCH29_MATHEMATICAL_RESULTS.json"

DOCUMENT_FILES = [
    "phase25_master_analysis.txt",
    "ENOCH29_RESEARCH_REPORT.md",
    "ENOCH29_PHASE_INDEX.md",
]


def load_json(path):
    if not path.exists():
        print(f"MISSING: {path.name}")
        return None

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"ERROR reading {path.name}: {error}")
        return None


def check(label, condition):
    status = "PASS" if condition else "FAIL"
    print(f"{status}: {label}")
    return condition


def main():
    print("=" * 60)
    print("ENOCH-29 — PHASE 29")
    print("FINAL CONSISTENCY CHECK")
    print("=" * 60)

    master = load_json(MASTER_FILE)
    results = load_json(RESULTS_FILE)

    if master is None or results is None:
        print("\nCannot complete comparison until both JSON files exist.")
        return

    master_math = master.get("confirmed_mathematics", {})
    results_calendar = results.get("calendar_model", {})
    results_alphabet = results.get("alphabet_model", {})
    results_fibonacci = results.get("fibonacci_model", {})
    results_quarters = results.get("quarter_analysis", {})

    checks = []

    checks.append(check(
        "Calendar length agrees",
        master_math.get("calendar_days") == results_calendar.get("days") == 364
    ))

    checks.append(check(
        "Alphabet modulus agrees",
        master_math.get("alphabet_modulus") ==
        results_alphabet.get("modulus") == 29
    ))

    checks.append(check(
        "Fibonacci seed agrees",
        master_math.get("fibonacci_seed") ==
        results_fibonacci.get("starting_values") == [3, 5]
    ))

    checks.append(check(
        "Sequence period agrees",
        master_math.get("sequence_period") ==
        results_fibonacci.get("period") == 14
    ))

    checks.append(check(
        "Complete cycle count agrees",
        master_math.get("complete_cycles") ==
        results_fibonacci.get("complete_cycles") == 26
    ))

    checks.append(check(
        "Quarter length agrees",
        master_math.get("quarter_length") ==
        results_calendar.get("days_per_quarter") == 91
    ))

    checks.append(check(
        "First seven-term sum agrees",
        master_math.get("first_seven_sum") ==
        results_quarters.get("first_seven_sum") == 81
    ))

    checks.append(check(
        "Second seven-term sum agrees",
        master_math.get("second_seven_sum") ==
        results_quarters.get("second_seven_sum") == 35
    ))

    checks.append(check(
        "Seven-term difference agrees",
        master_math.get("seven_term_sum_difference") ==
        results_quarters.get("absolute_difference") == 46
    ))

    checks.append(check(
        "Quarter sums agree",
        master_math.get("quarter_sums") ==
        results_quarters.get("quarter_sums") == [777, 731, 777, 731]
    ))

    checks.append(check(
        "Offset equivalence agrees",
        master_math.get("offset_2_and_16_equivalent") is True
        and results.get("offset_analysis", {}).get(
            "tested_equivalent_offsets"
        ) == [2, 16]
    ))

    checks.append(check(
        "Historical connection remains unestablished",
        results.get("historical_interpretation", {}).get(
            "connection_to_cicada_3301"
        ) == "Not established"
        and results.get("historical_interpretation", {}).get(
            "connection_to_1_enoch"
        ) == "Not established"
    ))

    print("\nDOCUMENT FILES")
    print("-" * 60)

    for filename in DOCUMENT_FILES:
        path = PROJECT_DIR / filename
        status = "FOUND" if path.exists() else "MISSING"
        print(f"{status}: {filename}")

    print("\n" + "=" * 60)
    passed = sum(checks)
    total = len(checks)

    print(f"MATHEMATICAL CONSISTENCY: {passed}/{total} checks passed")

    if all(checks):
        print("All mathematical consistency checks passed.")
    else:
        print("Some checks failed. Review the results above.")

    print("=" * 60)


if __name__ == "__main__":
    main()
