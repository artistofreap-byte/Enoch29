
"""
ENOCH-29 PHASE 23
INDEPENDENT STATISTICAL VALIDATION

Tests:
- All 841 seed pairs
- All 14 distinct Fibonacci phases
- Independent quarter calculations
- Alternative recurrence models
- Frequency-preserving shuffled controls

No historical Cicada connection is assumed.
"""

import csv
import json
import random
from collections import Counter

MODULUS = 29
DAYS = 364
QUARTER_LENGTH = 91
TARGET_SEED = (3, 5)
RANDOM_TRIALS = 10000
RANDOM_SEED = 20261130

OUTPUT_CSV = "phase23_independent_validation.csv"
OUTPUT_JSON = "phase23_independent_summary.json"


# --------------------------------------------------
# RECURRENCE
# --------------------------------------------------

def generate_sequence(seed, length, a=1, b=1):
    first, second = seed
    sequence = [first % MODULUS, second % MODULUS]

    if length <= 2:
        return sequence[:length]

    while len(sequence) < length:
        next_value = (
            a * sequence[-1] + b * sequence[-2]
        ) % MODULUS
        sequence.append(next_value)

    return sequence[:length]


# --------------------------------------------------
# EXACT PAIR PERIOD
# --------------------------------------------------

def find_pair_period(seed, a=1, b=1):
    initial = (seed[0] % MODULUS, seed[1] % MODULUS)
    state = initial

    for period in range(1, MODULUS * MODULUS + 1):
        state = (
            state[1],
            (a * state[1] + b * state[0]) % MODULUS,
        )

        if state == initial:
            return period

    return None


# --------------------------------------------------
# QUARTER ANALYSIS
# --------------------------------------------------

def quarter_sums(sequence):
    return [
        sum(sequence[i * QUARTER_LENGTH:
                     (i + 1) * QUARTER_LENGTH])
        for i in range(4)
    ]


def alternating_pattern(sums):
    return sums[0] == sums[2] and sums[1] == sums[3]


# --------------------------------------------------
# ALL SEEDS
# --------------------------------------------------

def analyze_all_seeds():
    results = []

    for first in range(MODULUS):
        for second in range(MODULUS):
            seed = (first, second)

            sequence = generate_sequence(seed, DAYS)
            sums = quarter_sums(sequence)

            results.append({
                "seed_1": first,
                "seed_2": second,
                "period": find_pair_period(seed),
                "unique_values": len(set(sequence)),
                "alternating_quarters": alternating_pattern(sums),
                "quarter_sums": sums,
            })

    return results


# --------------------------------------------------
# DISTINCT PHASES
# --------------------------------------------------

def analyze_phases():
    cycle = generate_sequence(
        TARGET_SEED,
        find_pair_period(TARGET_SEED),
    )

    results = []

    for phase in range(len(cycle)):
        sequence = [
            cycle[(phase + day) % len(cycle)]
            for day in range(DAYS)
        ]

        sums = quarter_sums(sequence)

        results.append({
            "phase": phase,
            "first_value": cycle[phase],
            "quarter_sums": sums,
            "alternating_quarters": alternating_pattern(sums),
            "unique_values": len(set(sequence)),
        })

    return results


# --------------------------------------------------
# FREQUENCY-PRESERVING RANDOM CONTROL
# --------------------------------------------------

def frequency_preserving_control(sequence):
    """
    Shuffle the observed values without changing
    their overall frequency distribution.

    Quarter boundaries remain fixed.
    """

    rng = random.Random(RANDOM_SEED)

    original_sums = quarter_sums(sequence)
    original_pattern = alternating_pattern(original_sums)

    matching = 0
    q1_equals_q3 = 0
    q2_equals_q4 = 0

    for _ in range(RANDOM_TRIALS):
        shuffled = sequence.copy()
        rng.shuffle(shuffled)

        sums = quarter_sums(shuffled)

        if alternating_pattern(sums):
            matching += 1

        if sums[0] == sums[2]:
            q1_equals_q3 += 1

        if sums[1] == sums[3]:
            q2_equals_q4 += 1

    # Plus-one estimates avoid reporting a zero
    # probability from a finite simulation.
    return {
        "trials": RANDOM_TRIALS,
        "random_seed": RANDOM_SEED,
        "original_quarter_sums": original_sums,
        "original_alternating_pattern": original_pattern,
        "matching_both_equalities": matching,
        "estimated_pattern_probability": (
            (matching + 1) / (RANDOM_TRIALS + 1)
        ),
        "q1_equals_q3_count": q1_equals_q3,
        "q2_equals_q4_count": q2_equals_q4,
    }


# --------------------------------------------------
# ALTERNATIVE RECURRENCES
# --------------------------------------------------

def analyze_alternative_recurrences():
    coefficients = [
        (1, 1), (1, 2), (2, 1), (2, 3),
        (3, 2), (1, 3), (3, 1), (2, 2),
    ]

    results = []

    for a, b in coefficients:
        sequence = generate_sequence(
            TARGET_SEED,
            DAYS,
            a,
            b,
        )

        sums = quarter_sums(sequence)

        results.append({
            "a": a,
            "b": b,
            "period": find_pair_period(TARGET_SEED, a, b),
            "unique_values": len(set(sequence)),
            "quarter_sums": sums,
            "alternating_quarters": alternating_pattern(sums),
        })

    return results


# --------------------------------------------------
# EXPORT
# --------------------------------------------------

def export_seed_csv(results):
    with open(
        OUTPUT_CSV,
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "seed_1",
                "seed_2",
                "period",
                "unique_values",
                "alternating_quarters",
                "quarter_sums",
            ],
        )

        writer.writeheader()

        for result in results:
            row = result.copy()
            row["quarter_sums"] = json.dumps(row["quarter_sums"])
            writer.writerow(row)


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():
    target = generate_sequence(TARGET_SEED, DAYS)

    seeds = analyze_all_seeds()
    phases = analyze_phases()
    alternatives = analyze_alternative_recurrences()

    controls = frequency_preserving_control(target)

    target_period = find_pair_period(TARGET_SEED)

    summary = {
        "project": "ENOCH-29",
        "phase": 23,
        "modulus": MODULUS,
        "calendar_days": DAYS,
        "quarter_length": QUARTER_LENGTH,
        "target_seed": list(TARGET_SEED),
        "target_period": target_period,
        "target_unique_values": len(set(target)),
        "target_quarter_sums": quarter_sums(target),
        "seed_pair_count": len(seeds),
        "seed_pairs_matching_pattern": sum(
            item["alternating_quarters"] for item in seeds
        ),
        "phase_count": len(phases),
        "phases_matching_pattern": sum(
            item["alternating_quarters"] for item in phases
        ),
        "phase_results": phases,
        "frequency_preserving_control": controls,
        "alternative_recurrences": alternatives,
    }

    export_seed_csv(seeds)

    with open(
        OUTPUT_JSON,
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("=" * 55)
    print("ENOCH-29 PHASE 23")
    print("INDEPENDENT STATISTICAL VALIDATION")
    print("=" * 55)

    print("Target seed:", TARGET_SEED)
    print("Target period:", target_period)
    print("Target unique values:", len(set(target)))
    print("Target quarter sums:", quarter_sums(target))

    print("\nSEED ANALYSIS")
    print("Seed pairs tested:", len(seeds))
    print(
        "Seed pairs matching pattern:",
        summary["seed_pairs_matching_pattern"],
    )

    print("\nPHASE ANALYSIS")
    print("Distinct phases tested:", len(phases))
    print(
        "Phases matching pattern:",
        summary["phases_matching_pattern"],
    )

    print("\nFREQUENCY-PRESERVING CONTROL")

    for key, value in controls.items():
        print(f"{key}: {value}")

    print("\nALTERNATIVE RECURRENCES")

    for result in alternatives:
        print(result)

    print("\nEXPORTED FILES")
    print(OUTPUT_CSV)
    print(OUTPUT_JSON)

    print("\nPhase 23 analysis complete.")


if __name__ == "__main__":
    main()
