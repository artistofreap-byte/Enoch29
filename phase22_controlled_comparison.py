
"""
ENOCH-29 PHASE 22
CONTROLLED STATISTICAL COMPARISON

Compares the selected Fibonacci recurrence against
alternative seeds and recurrence sequences modulo 29.

Exploratory computational research.
No historical Cicada connection is assumed.
"""

import csv
import json
from collections import Counter

MODULUS = 29
DAYS = 364
PERIOD = 14
TARGET_SEED = (3, 5)

OUTPUT_CSV = "phase22_controlled_comparison.csv"
OUTPUT_JSON = "phase22_controlled_summary.json"


# --------------------------------------------------
# RECURRENCE GENERATION
# --------------------------------------------------

def generate_sequence(seed, coefficient_a=1, coefficient_b=1):
    """
    Generate:
    x(n) = a*x(n-1) + b*x(n-2) mod 29
    """

    first, second = seed
    sequence = [first % MODULUS, second % MODULUS]

    while len(sequence) < DAYS:
        next_value = (
            coefficient_a * sequence[-1]
            + coefficient_b * sequence[-2]
        ) % MODULUS

        sequence.append(next_value)

    return sequence[:DAYS]


# --------------------------------------------------
# PAIR PERIOD
# --------------------------------------------------

def find_period(seed, coefficient_a=1, coefficient_b=1):
    initial = (
        seed[0] % MODULUS,
        seed[1] % MODULUS,
    )

    state = initial
    period = 0

    while True:
        state = (
            state[1],
            (
                coefficient_a * state[1]
                + coefficient_b * state[0]
            ) % MODULUS,
        )

        period += 1

        if state == initial:
            return period

        if period > MODULUS * MODULUS:
            return None


# --------------------------------------------------
# QUARTER ANALYSIS
# --------------------------------------------------

def quarter_sums(sequence):
    return [
        sum(sequence[index * 91:(index + 1) * 91])
        for index in range(4)
    ]


def has_alternating_quarter_pattern(sums):
    return sums[0] == sums[2] and sums[1] == sums[3]


# --------------------------------------------------
# OFFSET TEST
# --------------------------------------------------

def offset_analysis(sequence):
    results = []

    for offset in range(MODULUS):
        rotated = [
            sequence[(index + offset) % len(sequence)]
            for index in range(DAYS)
        ]

        sums = quarter_sums(rotated)

        results.append({
            "offset": offset,
            "unique_values": len(set(rotated)),
            "quarter_sums": sums,
            "alternating_pattern": has_alternating_quarter_pattern(sums),
        })

    return results


# --------------------------------------------------
# SEED COMPARISON
# --------------------------------------------------

def seed_analysis():
    results = []

    for first in range(MODULUS):
        for second in range(MODULUS):

            sequence = generate_sequence((first, second))

            period = find_period((first, second))
            sums = quarter_sums(sequence)

            results.append({
                "seed_1": first,
                "seed_2": second,
                "period": period,
                "unique_values": len(set(sequence)),
                "alternating_quarter_pattern": (
                    has_alternating_quarter_pattern(sums)
                ),
                "quarter_1": sums[0],
                "quarter_2": sums[1],
                "quarter_3": sums[2],
                "quarter_4": sums[3],
            })

    return results


# --------------------------------------------------
# ALTERNATIVE RECURRENCE COMPARISON
# --------------------------------------------------

def recurrence_analysis():
    results = []

    coefficients = [
        (1, 1),
        (1, 2),
        (2, 1),
        (2, 3),
        (3, 2),
        (1, 3),
        (3, 1),
        (2, 2),
    ]

    for a, b in coefficients:

        sequence = generate_sequence(
            TARGET_SEED,
            coefficient_a=a,
            coefficient_b=b,
        )

        period = find_period(
            TARGET_SEED,
            coefficient_a=a,
            coefficient_b=b,
        )

        sums = quarter_sums(sequence)

        results.append({
            "coefficient_a": a,
            "coefficient_b": b,
            "period": period,
            "unique_values": len(set(sequence)),
            "quarter_sums": sums,
            "alternating_quarter_pattern": (
                has_alternating_quarter_pattern(sums)
            ),
        })

    return results


# --------------------------------------------------
# MULTIPLE COMPARISON CORRECTION
# --------------------------------------------------

def bonferroni_adjust(p_values):
    """
    Bonferroni-adjusted p-values.
    """

    count = len(p_values)

    return [
        min(1.0, value * count)
        for value in p_values
    ]


# --------------------------------------------------
# EXPORT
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

    target_sequence = generate_sequence(TARGET_SEED)

    offsets = offset_analysis(target_sequence)
    seeds = seed_analysis()
    recurrences = recurrence_analysis()

    target_period = find_period(TARGET_SEED)

    matching_seed_count = sum(
        result["alternating_quarter_pattern"]
        for result in seeds
    )

    matching_recurrence_count = sum(
        result["alternating_quarter_pattern"]
        for result in recurrences
    )

    offset_pattern_count = sum(
        result["alternating_pattern"]
        for result in offsets
    )

    summary = {
        "project": "ENOCH-29",
        "phase": 22,
        "modulus": MODULUS,
        "calendar_days": DAYS,
        "target_seed": list(TARGET_SEED),
        "target_period": target_period,
        "target_unique_values": len(set(target_sequence)),
        "target_quarter_sums": quarter_sums(target_sequence),
        "all_offset_results": offsets,
        "all_seed_results": seeds,
        "alternative_recurrences": recurrences,
        "seed_space_size": len(seeds),
        "matching_seed_count": matching_seed_count,
        "matching_seed_fraction": (
            matching_seed_count / len(seeds)
        ),
        "offset_count": len(offsets),
        "matching_offset_count": offset_pattern_count,
        "recurrence_count": len(recurrences),
        "matching_recurrence_count": matching_recurrence_count,
    }

    export_csv(seeds)

    with open(
        OUTPUT_JSON,
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=4)

    print("=" * 55)
    print("ENOCH-29 PHASE 22")
    print("CONTROLLED STATISTICAL COMPARISON")
    print("=" * 55)

    print("Target seed:", TARGET_SEED)
    print("Target period:", target_period)
    print("Target unique values:", len(set(target_sequence)))
    print("Target quarter sums:", quarter_sums(target_sequence))

    print("\nSEED COMPARISON")
    print("Total seed pairs:", len(seeds))
    print("Matching seed pairs:", matching_seed_count)
    print(
        "Matching fraction:",
        round(matching_seed_count / len(seeds), 6),
    )

    print("\nOFFSET COMPARISON")
    print("Offsets tested:", len(offsets))
    print("Matching offsets:", offset_pattern_count)

    print("\nALTERNATIVE RECURRENCES")

    for result in recurrences:
        print(result)

    print("\nEXPORTED FILES")
    print(OUTPUT_CSV)
    print(OUTPUT_JSON)

    print("\nPhase 22 analysis complete.")


if __name__ == "__main__":
    main()
