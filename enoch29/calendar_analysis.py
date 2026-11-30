
"""
ENOCH-29
Phase 2: Calendar and Numerical Pattern Analysis
"""

from collections import Counter

from .alphabet import MODULUS
from .cipher import (
    ENOCH_YEAR_DAYS,
    CALENDAR_OFFSET,
    fibonacci_stream,
)

def test_all_fibonacci_seeds():
    """Test every possible Fibonacci seed pair modulo 29."""

    from collections import Counter

    period_counts = Counter()

    for seed_a in range(MODULUS):
        for seed_b in range(MODULUS):

            a, b = seed_a, seed_b
            period = 0

            while True:
                a, b = b, (a + b) % MODULUS
                period += 1

                if (a, b) == (seed_a, seed_b):
                    break

            period_counts[period] += 1

    print("\n6. ALL FIBONACCI SEED PAIRS")

    for period, count in sorted(period_counts.items()):
        print(f"Period {period}: {count} seed pairs")

    print("Total pairs tested:", sum(period_counts.values()))

    print("\nPeriods dividing 364:")

    for period in sorted(period_counts):
        print(
            period,
            "divides 364:",
            364 % period == 0
        )


def analyze_calendar():
    print("=" * 55)
    print("ENOCH-29 CALENDAR ANALYSIS")
    print("=" * 55)

    print("\n1. CALENDAR MATHEMATICS")

    print("Enoch calendar:", ENOCH_YEAR_DAYS)
    print("Alphabet modulus:", MODULUS)
    print(
        "Calendar offset:",
        ENOCH_YEAR_DAYS % MODULUS
    )

    print("\n2. FIBONACCI SEQUENCE")

    sequence = fibonacci_stream(1000)

    print("Starting values:", sequence[:10])

    frequencies = Counter(sequence)

    print("\nValue frequencies:")

    for value in sorted(frequencies):
        print(value, ":", frequencies[value])

    print("\n3. SEQUENCE PERIOD")

    a, b = 3, 5
    starting_pair = (a, b)
    period = 0

    while True:
        a, b = b, (a + b) % MODULUS
        period += 1

        if (a, b) == starting_pair:
            break

    print("Detected pair period:", period)

    print("\n4. CALENDAR OFFSET EFFECT")

    print("Baseline offset: 0")
    print("Enoch offset:", CALENDAR_OFFSET)

    baseline = [
        (value - sequence[i]) % MODULUS
        for i, value in enumerate(range(100))
    ]

    adjusted = [
        (value - sequence[i] + CALENDAR_OFFSET) % MODULUS
        for i, value in enumerate(range(100))
    ]

    differences = [
        (adjusted[i] - baseline[i]) % MODULUS
        for i in range(100)
    ]

    print("First 10 baseline values:", baseline[:10])
    print("First 10 adjusted values:", adjusted[:10])
    print("Observed differences:", sorted(set(differences)))

    print("\n5. VALIDATION")

    if all(value == CALENDAR_OFFSET for value in differences):
        print("PASS: Offset calculation is consistent.")
    else:
        print("FAIL: Unexpected numerical difference.")

    print("\n" + "=" * 55)
    print("ANALYSIS COMPLETE")
    print("=" * 55)


if __name__ == "__main__":
    analyze_calendar()
test_all_fibonacci_seeds()