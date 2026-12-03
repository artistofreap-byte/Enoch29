
"""
ENOCH-29 PHASE 21
STATISTICAL SIGNIFICANCE AND PATTERN TESTING

Tests:
- All 29 possible sequence offsets
- Quarter-sum behavior
- Unique-value distribution
- Randomized comparison sequences
- Repeating-period behavior

Random comparisons are exploratory, not proof
of a historical Cicada 3301 connection.
"""

import csv
import json
import random
from collections import Counter

from cipher_engine import fibonacci_stream

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

DAYS = 364
MODULUS = 29
SEED = (3, 5)
PERIOD = 14

RANDOM_TRIALS = 10000
RANDOM_SEED = 20261130

OUTPUT_CSV = "phase21_offset_analysis.csv"
OUTPUT_JSON = "phase21_statistical_summary.json"


# --------------------------------------------------
# SEQUENCE GENERATION
# --------------------------------------------------

def generate_sequence(offset=0):
    stream = fibonacci_stream(
        DAYS + offset,
        seed=SEED,
    )
    return stream[offset:]


# --------------------------------------------------
# QUARTER ANALYSIS
# --------------------------------------------------

def quarter_sums(sequence):
    return [
        sum(sequence[index * 91:(index + 1) * 91])
        for index in range(4)
    ]


# --------------------------------------------------
# ALL OFFSET ANALYSIS
# --------------------------------------------------

def analyze_all_offsets():
    results = []

    for offset in range(MODULUS):
        sequence = generate_sequence(offset)

        sums = quarter_sums(sequence)

        results.append({
            "offset": offset,
            "unique_values": len(set(sequence)),
            "quarter_1_sum": sums[0],
            "quarter_2_sum": sums[1],
            "quarter_3_sum": sums[2],
            "quarter_4_sum": sums[3],
            "first_value": sequence[0],
        })

    return results


# --------------------------------------------------
# RANDOM COMPARISON
# --------------------------------------------------

def randomized_comparison():
    """
    Compare the Fibonacci sequence with random
    sequences of equal length over modulo 29.

    This is a simple uniform-random baseline.
    """

    rng = random.Random(RANDOM_SEED)

    fibonacci = generate_sequence()

    fib_unique = len(set(fibonacci))
    fib_quarter_sums = quarter_sums(fibonacci)

    unique_counts = []
    matching_quarter_patterns = 0

    for _ in range(RANDOM_TRIALS):
        sample = [
            rng.randrange(MODULUS)
            for _ in range(DAYS)
        ]

        unique_counts.append(len(set(sample)))

        sums = quarter_sums(sample)

        if sums[0] == sums[2] and sums[1] == sums[3]:
            matching_quarter_patterns += 1

    at_most_fib_unique = sum(
        count <= fib_unique
        for count in unique_counts
    )

    return {
        "trials": RANDOM_TRIALS,
        "random_seed": RANDOM_SEED,
        "fibonacci_unique_values": fib_unique,
        "random_mean_unique_values": round(
            sum(unique_counts) / RANDOM_TRIALS,
            4,
        ),
        "random_min_unique_values": min(unique_counts),
        "random_max_unique_values": max(unique_counts),
        "random_fraction_with_at_most_fibonacci_unique": (
            at_most_fib_unique / RANDOM_TRIALS
        ),
        "fibonacci_quarter_sums": fib_quarter_sums,
        "random_matching_quarter_sum_patterns": (
            matching_quarter_patterns
        ),
        "random_matching_quarter_pattern_fraction": (
            matching_quarter_patterns / RANDOM_TRIALS
        ),
    }


# --------------------------------------------------
# PERIOD VALIDATION
# --------------------------------------------------

def validate_period(sequence):
    if len(sequence) < PERIOD * 2:
        return False

    first_cycle = sequence[:PERIOD]
    second_cycle = sequence[PERIOD:PERIOD * 2]

    return first_cycle == second_cycle


# --------------------------------------------------
# CSV EXPORT
# --------------------------------------------------

def export_csv(results):
    with open(
        OUTPUT_CSV,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(results[0].keys()),
        )

        writer.writeheader()
        writer.writerows(results)


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():
    sequence = generate_sequence()

    offsets = analyze_all_offsets()
    random_results = randomized_comparison()

    summary = {
        "project": "ENOCH-29",
        "phase": 21,
        "calendar_days": DAYS,
        "modulus": MODULUS,
        "seed": list(SEED),
        "period": PERIOD,
        "complete_cycles": DAYS // PERIOD,
        "calendar_remainder": DAYS % PERIOD,
        "period_repeats": validate_period(sequence),
        "unique_values": sorted(set(sequence)),
        "quarter_sums": quarter_sums(sequence),
        "all_offsets": offsets,
        "randomized_comparison": random_results,
    }

    export_csv(offsets)

    with open(
        OUTPUT_JSON,
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("=" * 55)
    print("ENOCH-29 PHASE 21")
    print("STATISTICAL ANALYSIS")
    print("=" * 55)

    print("Calendar days:", DAYS)
    print("Modulus:", MODULUS)
    print("Period:", PERIOD)
    print("Complete cycles:", DAYS // PERIOD)
    print("Remainder:", DAYS % PERIOD)
    print("Period repeats:", validate_period(sequence))

    print("\nALL 29 OFFSETS")

    for result in offsets:
        print(
            "Offset:", result["offset"],
            "| Unique:", result["unique_values"],
            "| Q1:", result["quarter_1_sum"],
            "| Q2:", result["quarter_2_sum"],
            "| Q3:", result["quarter_3_sum"],
            "| Q4:", result["quarter_4_sum"],
        )

    print("\nRANDOMIZED COMPARISON")

    for key, value in random_results.items():
        print(f"{key}: {value}")

    print("\nEXPORTED FILES")
    print(OUTPUT_CSV)
    print(OUTPUT_JSON)

    print("\nPhase 21 analysis complete.")


if __name__ == "__main__":
    main()
