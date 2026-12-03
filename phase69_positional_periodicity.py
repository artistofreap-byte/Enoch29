
import json
from collections import Counter
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 69
# POSITIONAL PERIODICITY ANALYSIS
# ============================================================

MODULUS = 29
MAX_LAG = 8

RED_VALUES = [
    None, 8, 18, 3, 6, 19, 27, 0, 15, 26, 21
]

BLACK_VALUES = [
    7, 11, 6, 25, 0, 11, 23
]

# Preserve the unknown red symbol.
# Exclude it only when building the known-symbol sequence.
KNOWN_RED = [
    value for value in RED_VALUES
    if value is not None
]

KNOWN_BLACK = list(BLACK_VALUES)

COMBINED = KNOWN_RED + KNOWN_BLACK


# ============================================================
# PERIODICITY ANALYSIS
# ============================================================

def analyze_lag(values, lag):

    comparisons = []

    for position in range(len(values) - lag):

        left = values[position]
        right = values[position + lag]

        comparisons.append({
            "position_1": position + 1,
            "position_2": position + lag + 1,
            "symbol_1": left,
            "symbol_2": right,
            "match": left == right
        })

    matches = sum(
        comparison["match"]
        for comparison in comparisons
    )

    total = len(comparisons)

    return {
        "lag": lag,
        "comparison_count": total,
        "matching_positions": matches,
        "matching_fraction": (
            matches / total if total else 0
        ),
        "comparisons": comparisons
    }


def analyze_sequence(values, max_lag):

    results = []

    for lag in range(1, max_lag + 1):

        if lag >= len(values):
            break

        results.append(
            analyze_lag(values, lag)
        )

    return results


# ============================================================
# RANDOMIZATION BASELINE
# ============================================================

def randomized_lag_test(
    values,
    lag,
    trials,
    seed
):

    import random

    rng = random.Random(seed)

    observed = analyze_lag(
        values,
        lag
    )["matching_positions"]

    randomized_matches = []

    for _ in range(trials):

        shuffled = list(values)
        rng.shuffle(shuffled)

        result = analyze_lag(
            shuffled,
            lag
        )

        randomized_matches.append(
            result["matching_positions"]
        )

    lower_count = sum(
        value <= observed
        for value in randomized_matches
    )

    upper_count = sum(
        value >= observed
        for value in randomized_matches
    )

    return {
        "observed_matches": observed,
        "mean_randomized_matches": (
            sum(randomized_matches) / trials
        ),
        "minimum_randomized_matches": min(
            randomized_matches
        ),
        "maximum_randomized_matches": max(
            randomized_matches
        ),
        "trials": trials,
        "lower_tail_fraction": (
            lower_count + 1
        ) / (trials + 1),
        "upper_tail_fraction": (
            upper_count + 1
        ) / (trials + 1)
    }


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 69")
    print("POSITIONAL PERIODICITY ANALYSIS")
    print("=" * 70)

    print("\nFIXED PARAMETERS")
    print("Alphabet modulus:", MODULUS)
    print("Maximum lag:", MAX_LAG)
    print("Randomization trials:", 10000)
    print("Unknown symbols excluded: 1")

    sequences = {
        "red": KNOWN_RED,
        "black": KNOWN_BLACK,
        "combined": COMBINED
    }

    observed_results = {}
    randomization_results = {}

    # ========================================================
    # OBSERVED LAG ANALYSIS
    # ========================================================

    for name, values in sequences.items():

        print("\n" + "=" * 70)
        print(name.upper(), "POSITIONAL ANALYSIS")
        print("=" * 70)

        lag_results = analyze_sequence(
            values,
            MAX_LAG
        )

        observed_results[name] = lag_results

        for result in lag_results:

            print(
                f"\nLAG {result['lag']}"
            )

            print(
                "Comparisons:",
                result["comparison_count"]
            )

            print(
                "Matching positions:",
                result["matching_positions"]
            )

            print(
                "Matching fraction:",
                round(result["matching_fraction"], 6)
            )

            for comparison in result["comparisons"]:

                print(
                    f"Position {comparison['position_1']} "
                    f"({comparison['symbol_1']}) vs "
                    f"Position {comparison['position_2']} "
                    f"({comparison['symbol_2']}): "
                    f"{'MATCH' if comparison['match'] else 'NO MATCH'}"
                )

    # ========================================================
    # RANDOMIZATION
    # ========================================================

    print("\n" + "=" * 70)
    print("FREQUENCY-PRESERVING RANDOMIZATION")
    print("=" * 70)

    trials = 10000
    base_seed = 20261130

    for sequence_index, (name, values) in enumerate(
        sequences.items()
    ):

        randomization_results[name] = {}

        print("\n", name.upper())

        for lag in range(
            1,
            min(MAX_LAG, len(values) - 1) + 1
        ):

            seed = (
                base_seed
                + sequence_index * 100
                + lag
            )

            result = randomized_lag_test(
                values,
                lag,
                trials,
                seed
            )

            randomization_results[name][str(lag)] = result

            print(
                f"Lag {lag}: "
                f"Observed={result['observed_matches']}, "
                f"Random mean={result['mean_randomized_matches']:.4f}, "
                f"Range="
                f"{result['minimum_randomized_matches']}-"
                f"{result['maximum_randomized_matches']}, "
                f"Lower tail={result['lower_tail_fraction']:.6f}, "
                f"Upper tail={result['upper_tail_fraction']:.6f}"
            )

    # ========================================================
    # VALIDATION
    # ========================================================

    print("\n" + "=" * 70)
    print("VALIDATION")
    print("=" * 70)

    checks = {
        "Red contains 10 known symbols":
            len(KNOWN_RED) == 10,

        "Black contains 7 symbols":
            len(KNOWN_BLACK) == 7,

        "Combined contains 17 symbols":
            len(COMBINED) == 17,

        "Unknown red symbol excluded":
            len(RED_VALUES) - len(KNOWN_RED) == 1,

        "Red lag analysis has 8 lags":
            len(observed_results["red"]) == 8,

        "Black lag analysis has 6 lags":
            len(observed_results["black"]) == 6,

        "Combined lag analysis has 8 lags":
            len(observed_results["combined"]) == 8,

        "Red lag 1 has 9 comparisons":
            observed_results["red"][0]["comparison_count"] == 9,

        "Black lag 1 has 6 comparisons":
            observed_results["black"][0]["comparison_count"] == 6,

        "Combined lag 1 has 16 comparisons":
            observed_results["combined"][0]["comparison_count"] == 16,

        "Randomization completed for all tested lags":
            all(
                result["trials"] == trials
                for sequence in randomization_results.values()
                for result in sequence.values()
            ),

        "All matching fractions are valid":
            all(
                0 <= result["matching_fraction"] <= 1
                for sequence in observed_results.values()
                for result in sequence
            )
    }

    for description, passed in checks.items():

        print(
            ("PASS" if passed else "FAIL")
            + ": "
            + description
        )

    if not all(checks.values()):
        raise RuntimeError(
            "Phase 69 validation failed."
        )

    # ========================================================
    # SAVE JSON
    # ========================================================

    report = {
        "phase": 69,
        "title": "Positional Periodicity Analysis",
        "alphabet_modulus": MODULUS,
        "maximum_lag": MAX_LAG,
        "randomization_trials": trials,
        "unknown_symbols_excluded": 1,
        "sequences": {
            "red": KNOWN_RED,
            "black": KNOWN_BLACK,
            "combined": COMBINED
        },
        "observed_lag_results": observed_results,
        "randomization_results": randomization_results,
        "validation": checks,
        "limitations": [
            "The transcription remains provisional.",
            "The first red symbol is excluded.",
            "Short sequences limit interpretation.",
            "Multiple lags are examined.",
            "Randomization preserves symbol frequencies but changes positions.",
            "Results are exploratory and do not establish encryption or plaintext."
        ]
    }

    json_path = Path(
        "phase69_positional_periodicity.json"
    )

    txt_path = Path(
        "phase69_positional_periodicity.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    # ========================================================
    # SAVE TEXT REPORT
    # ========================================================

    lines = [
        "ENOCH-29 — PHASE 69",
        "POSITIONAL PERIODICITY ANALYSIS",
        "=" * 70,
        f"Maximum lag: {MAX_LAG}",
        f"Randomization trials: {trials}",
        ""
    ]

    for name, results in observed_results.items():

        lines.append("=" * 70)
        lines.append(name.upper())
        lines.append("=" * 70)

        for result in results:

            lines.append(
                f"Lag {result['lag']}: "
                f"{result['matching_positions']} matches "
                f"out of {result['comparison_count']}"
            )

    lines.append("\nRANDOMIZATION RESULTS")

    for name, results in randomization_results.items():

        lines.append("\n" + name.upper())

        for lag, result in results.items():

            lines.append(
                f"Lag {lag}: "
                f"Observed={result['observed_matches']}, "
                f"Mean={result['mean_randomized_matches']:.4f}, "
                f"Lower={result['lower_tail_fraction']:.6f}, "
                f"Upper={result['upper_tail_fraction']:.6f}"
            )

    lines.append("\nVALIDATION")

    for description, passed in checks.items():

        lines.append(
            ("PASS" if passed else "FAIL")
            + ": "
            + description
        )

    lines.extend([
        "",
        "INTERPRETATION",
        "This phase tests positional recurrence at selected lags.",
        "Results are exploratory, not proof of a cipher.",
        "No plaintext or historical connection is established."
    ])

    txt_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    print("\nFILES CREATED:")
    print(json_path.name)
    print(txt_path.name)

    print("\nPHASE 69 COMPLETED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
