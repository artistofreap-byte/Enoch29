
"""
ENOCH-29 — PHASE 30
INDEPENDENT MATHEMATICAL VERIFICATION

Researcher: Tiffany J. Mathias Bowman

This implementation does not import any ENOCH-29 modules.
"""

import json
from pathlib import Path

MODULUS = 29
SEED = (3, 5)
CALENDAR_DAYS = 364
QUARTER_LENGTH = 91


def generate_sequence(seed, modulus, length):
    """Generate a modular Fibonacci sequence from scratch."""

    first, second = seed
    sequence = []

    for _ in range(length):
        sequence.append(first)
        first, second = second, (first + second) % modulus

    return sequence


def find_period(seed, modulus):
    """Find when the original two-value state repeats."""

    first, second = seed
    initial_state = (first, second)

    for period in range(1, modulus * modulus + 1):
        first, second = second, (first + second) % modulus

        if (first, second) == initial_state:
            return period

    return None


def calculate_quarter_sums(sequence, quarter_length):
    """Calculate sums for four consecutive quarters."""

    sums = []

    for quarter in range(4):
        start = quarter * quarter_length
        end = start + quarter_length
        sums.append(sum(sequence[start:end]))

    return sums


def run_verification():
    print("=" * 60)
    print("ENOCH-29 — PHASE 30")
    print("INDEPENDENT MATHEMATICAL VERIFICATION")
    print("=" * 60)

    period = find_period(SEED, MODULUS)

    sequence = generate_sequence(
        SEED,
        MODULUS,
        CALENDAR_DAYS
    )

    quarter_sums = calculate_quarter_sums(
        sequence,
        QUARTER_LENGTH
    )

    first_seven = sum(sequence[:7])
    second_seven = sum(sequence[7:14])
    difference = abs(first_seven - second_seven)

    checks = {
        "period_is_14": period == 14,
        "calendar_is_364_days": len(sequence) == 364,
        "calendar_contains_26_cycles": (
            period is not None
            and CALENDAR_DAYS == 26 * period
        ),
        "quarters_are_91_days": (
            4 * QUARTER_LENGTH == CALENDAR_DAYS
        ),
        "first_seven_sum_is_81": first_seven == 81,
        "second_seven_sum_is_35": second_seven == 35,
        "difference_is_46": difference == 46,
        "quarter_sums_match": (
            quarter_sums == [777, 731, 777, 731]
        ),
    }

    print("\nINDEPENDENT RESULTS")
    print("-" * 60)
    print("Sequence period:", period)
    print("First 14 values:", sequence[:14])
    print("Calendar days:", len(sequence))
    print("Quarter sums:", quarter_sums)
    print("First seven sum:", first_seven)
    print("Second seven sum:", second_seven)
    print("Absolute difference:", difference)

    print("\nVERIFICATION CHECKS")
    print("-" * 60)

    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {name}")

    results = {
        "project": "ENOCH-29",
        "phase": 30,
        "researcher": "Tiffany J. Mathias Bowman",
        "method": "Independent implementation",
        "modulus": MODULUS,
        "seed": list(SEED),
        "period": period,
        "calendar_days": len(sequence),
        "quarter_length": QUARTER_LENGTH,
        "first_14_values": sequence[:14],
        "quarter_sums": quarter_sums,
        "first_seven_sum": first_seven,
        "second_seven_sum": second_seven,
        "difference": difference,
        "checks": checks,
        "all_checks_passed": all(checks.values()),
        "historical_connection_established": False
    }

    output_path = (
        Path(__file__).resolve().parent
        / "phase30_independent_verification.json"
    )

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nRESULT")
    print("-" * 60)
    print(f"Checks passed: {sum(checks.values())}/{len(checks)}")
    print("All checks passed:", all(checks.values()))
    print("Exported:", output_path.name)

    print("=" * 60)


if __name__ == "__main__":
    run_verification()
