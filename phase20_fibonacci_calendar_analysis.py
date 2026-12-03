
"""
ENOCH-29 PHASE 20
FIBONACCI CALENDAR ANALYSIS

Studies the 364-day calendar against a
Fibonacci-like sequence modulo 29.

This is mathematical exploration, not evidence
of a historical Cicada 3301 connection.
"""

import csv
import json
from collections import Counter

from cipher_engine import fibonacci_stream

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

CALENDAR_DAYS = 364
MODULUS = 29
SEED = (3, 5)
CALENDAR_OFFSETS = [0, 1, 14, 16, 28]

OUTPUT_CSV = "phase20_fibonacci_calendar.csv"
OUTPUT_JSON = "phase20_fibonacci_summary.json"


# --------------------------------------------------
# GENERATE SEQUENCE
# --------------------------------------------------

def generate_calendar_sequence(offset=0):
    stream = fibonacci_stream(
        CALENDAR_DAYS + offset,
        seed=SEED,
    )

    return stream[offset:]


# --------------------------------------------------
# PERIOD ANALYSIS
# --------------------------------------------------

def find_pair_period(seed=SEED):
    """Find the recurrence period of ordered pairs."""

    first, second = seed
    first %= MODULUS
    second %= MODULUS

    initial_state = (first, second)
    current_state = initial_state
    period = 0

    while True:
        next_state = (
            current_state[1],
            (current_state[0] + current_state[1]) % MODULUS,
        )

        period += 1
        current_state = next_state

        if current_state == initial_state:
            return period

        if period > MODULUS * MODULUS:
            raise RuntimeError("Period search exceeded limit.")


# --------------------------------------------------
# QUARTER ANALYSIS
# --------------------------------------------------

def analyze_quarters(sequence):
    quarters = []

    for index in range(4):
        start = index * 91
        end = start + 91
        section = sequence[start:end]

        quarters.append({
            "quarter": index + 1,
            "days": len(section),
            "unique_values": len(set(section)),
            "sum": sum(section),
            "average": round(sum(section) / len(section), 4),
        })

    return quarters


# --------------------------------------------------
# OFFSET COMPARISON
# --------------------------------------------------

def analyze_offsets():
    results = []

    for offset in CALENDAR_OFFSETS:
        sequence = generate_calendar_sequence(offset)
        counts = Counter(sequence)

        results.append({
            "offset": offset,
            "days": len(sequence),
            "unique_values": len(counts),
            "frequency_distribution": dict(
                sorted(counts.items())
            ),
            "first_14_values": sequence[:14],
            "quarters": analyze_quarters(sequence),
        })

    return results


# --------------------------------------------------
# EXPORT CSV
# --------------------------------------------------

def export_csv(sequence):
    with open(
        OUTPUT_CSV,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "day",
            "quarter",
            "fibonacci_value",
            "value_mod_29",
        ])

        for day, value in enumerate(sequence, start=1):
            quarter = ((day - 1) // 91) + 1

            writer.writerow([
                day,
                quarter,
                value,
                value % MODULUS,
            ])


# --------------------------------------------------
# MAIN ANALYSIS
# --------------------------------------------------

def main():
    sequence = generate_calendar_sequence()

    period = find_pair_period()

    summary = {
        "project": "ENOCH-29",
        "phase": 20,
        "calendar_days": CALENDAR_DAYS,
        "modulus": MODULUS,
        "seed": list(SEED),
        "pair_period": period,
        "complete_cycles": CALENDAR_DAYS // period,
        "remaining_days": CALENDAR_DAYS % period,
        "calendar_remainder_mod_29": CALENDAR_DAYS % MODULUS,
        "unique_values": sorted(set(sequence)),
        "frequency_distribution": dict(
            sorted(Counter(sequence).items())
        ),
        "quarters": analyze_quarters(sequence),
        "offset_analysis": analyze_offsets(),
    }

    export_csv(sequence)

    with open(
        OUTPUT_JSON,
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("=" * 55)
    print("ENOCH-29 PHASE 20")
    print("FIBONACCI CALENDAR ANALYSIS")
    print("=" * 55)

    print("Calendar days:", CALENDAR_DAYS)
    print("Modulus:", MODULUS)
    print("Seed:", SEED)
    print("Pair period:", period)
    print("Complete cycles:", CALENDAR_DAYS // period)
    print("Remaining days:", CALENDAR_DAYS % period)
    print("Calendar remainder mod 29:", CALENDAR_DAYS % MODULUS)

    print("\nUNIQUE VALUES")
    print(summary["unique_values"])

    print("\nQUARTER ANALYSIS")

    for quarter in summary["quarters"]:
        print(quarter)

    print("\nOFFSET ANALYSIS")

    for result in summary["offset_analysis"]:
        print(
            "Offset:",
            result["offset"],
            "| Unique values:",
            result["unique_values"],
            "| First 14:",
            result["first_14_values"],
        )

    print("\nEXPORTED FILES")
    print(OUTPUT_CSV)
    print(OUTPUT_JSON)

    print("\nPhase 20 analysis complete.")


if __name__ == "__main__":
    main()
