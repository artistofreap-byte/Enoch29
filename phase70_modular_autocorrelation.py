
import json
import random
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 70
# MODULAR AUTOCORRELATION ANALYSIS
# ============================================================

MODULUS = 29
MAX_LAG = 8
TRIALS = 10000
BASE_SEED = 20261130

RED_VALUES = [
    None, 8, 18, 3, 6, 19, 27, 0, 15, 26, 21
]

BLACK_VALUES = [
    7, 11, 6, 25, 0, 11, 23
]

KNOWN_RED = [
    value for value in RED_VALUES
    if value is not None
]

KNOWN_BLACK = list(BLACK_VALUES)
COMBINED = KNOWN_RED + KNOWN_BLACK


# ============================================================
# MODULAR AUTOCORRELATION
# ============================================================

def modular_lag_analysis(values, lag, modulus):

    differences = [
        (values[i + lag] - values[i]) % modulus
        for i in range(len(values) - lag)
    ]

    counts = {
        str(value): differences.count(value)
        for value in sorted(set(differences))
    }

    total = len(differences)

    # Circular resultant components.
    # The angle for modular difference d is 2*pi*d/modulus.
    import math

    real_component = sum(
        math.cos(2 * math.pi * value / modulus)
        for value in differences
    )

    imaginary_component = sum(
        math.sin(2 * math.pi * value / modulus)
        for value in differences
    )

    resultant = (
        math.sqrt(
            real_component ** 2
            + imaginary_component ** 2
        ) / total
        if total else 0
    )

    # The most common modular difference.
    maximum_frequency = max(
        differences.count(value)
        for value in set(differences)
    ) if differences else 0

    return {
        "lag": lag,
        "comparison_count": total,
        "modular_differences": differences,
        "difference_frequencies": counts,
        "unique_difference_count": len(set(differences)),
        "maximum_difference_frequency": maximum_frequency,
        "circular_resultant": resultant
    }


# ============================================================
# RANDOMIZATION BASELINE
# ============================================================

def randomized_test(values, lag, modulus, trials, seed):

    rng = random.Random(seed)

    observed = modular_lag_analysis(
        values,
        lag,
        modulus
    )

    observed_resultant = observed["circular_resultant"]
    observed_max_frequency = observed["maximum_difference_frequency"]

    randomized_resultants = []
    randomized_max_frequencies = []

    for _ in range(trials):

        shuffled = list(values)
        rng.shuffle(shuffled)

        result = modular_lag_analysis(
            shuffled,
            lag,
            modulus
        )

        randomized_resultants.append(
            result["circular_resultant"]
        )

        randomized_max_frequencies.append(
            result["maximum_difference_frequency"]
        )

    resultant_upper = sum(
        value >= observed_resultant
        for value in randomized_resultants
    )

    frequency_upper = sum(
        value >= observed_max_frequency
        for value in randomized_max_frequencies
    )

    return {
        "trials": trials,
        "observed_circular_resultant": observed_resultant,
        "mean_randomized_circular_resultant": (
            sum(randomized_resultants) / trials
        ),
        "minimum_randomized_circular_resultant": min(
            randomized_resultants
        ),
        "maximum_randomized_circular_resultant": max(
            randomized_resultants
        ),
        "resultant_upper_tail_fraction": (
            resultant_upper + 1
        ) / (trials + 1),

        "observed_maximum_difference_frequency":
            observed_max_frequency,

        "mean_randomized_maximum_difference_frequency": (
            sum(randomized_max_frequencies) / trials
        ),

        "minimum_randomized_maximum_difference_frequency":
            min(randomized_max_frequencies),

        "maximum_randomized_maximum_difference_frequency":
            max(randomized_max_frequencies),

        "frequency_upper_tail_fraction": (
            frequency_upper + 1
        ) / (trials + 1)
    }


# ============================================================
# SEQUENCE ANALYSIS
# ============================================================

def analyze_sequence(name, values):

    print("\n" + "=" * 70)
    print(name.upper(), "MODULAR AUTOCORRELATION")
    print("=" * 70)

    observed = {}
    randomized = {}

    for lag in range(
        1,
        min(MAX_LAG, len(values) - 1) + 1
    ):

        result = modular_lag_analysis(
            values,
            lag,
            MODULUS
        )

        observed[str(lag)] = result

        print(f"\nLAG {lag}")
        print("Comparisons:", result["comparison_count"])

        print(
            "Modular differences:",
            result["modular_differences"]
        )

        print(
            "Unique differences:",
            result["unique_difference_count"]
        )

        print(
            "Difference frequencies:",
            result["difference_frequencies"]
        )

        print(
            "Maximum difference frequency:",
            result["maximum_difference_frequency"]
        )

        print(
            "Circular resultant:",
            round(result["circular_resultant"], 6)
        )

        seed = BASE_SEED + lag + len(values) * 100

        random_result = randomized_test(
            values,
            lag,
            MODULUS,
            TRIALS,
            seed
        )

        randomized[str(lag)] = random_result

        print("\nRANDOMIZATION")
        print(
            "Mean randomized resultant:",
            round(
                random_result[
                    "mean_randomized_circular_resultant"
                ],
                6
            )
        )

        print(
            "Observed resultant upper-tail fraction:",
            round(
                random_result[
                    "resultant_upper_tail_fraction"
                ],
                6
            )
        )

        print(
            "Observed maximum frequency:",
            random_result[
                "observed_maximum_difference_frequency"
            ]
        )

        print(
            "Mean randomized maximum frequency:",
            round(
                random_result[
                    "mean_randomized_maximum_difference_frequency"
                ],
                6
            )
        )

        print(
            "Frequency upper-tail fraction:",
            round(
                random_result[
                    "frequency_upper_tail_fraction"
                ],
                6
            )
        )

    return {
        "observed": observed,
        "randomization": randomized
    }


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 70")
    print("MODULAR AUTOCORRELATION ANALYSIS")
    print("=" * 70)

    print("\nFIXED PARAMETERS")
    print("Modulus:", MODULUS)
    print("Maximum lag:", MAX_LAG)
    print("Randomization trials per lag:", TRIALS)
    print("Unknown red symbols excluded:", 1)

    sequences = {
        "red": KNOWN_RED,
        "black": KNOWN_BLACK,
        "combined": COMBINED
    }

    all_results = {}

    for name, values in sequences.items():

        all_results[name] = analyze_sequence(
            name,
            values
        )

    # ========================================================
    # VALIDATION
    # ========================================================

    print("\n" + "=" * 70)
    print("VALIDATION")
    print("=" * 70)

    checks = {
        "Alphabet modulus is 29":
            MODULUS == 29,

        "Red contains 10 known symbols":
            len(KNOWN_RED) == 10,

        "Black contains 7 symbols":
            len(KNOWN_BLACK) == 7,

        "Combined contains 17 symbols":
            len(COMBINED) == 17,

        "Unknown red symbol excluded":
            len(RED_VALUES) - len(KNOWN_RED) == 1,

        "Red has 8 lag results":
            len(all_results["red"]["observed"]) == 8,

        "Black has 6 lag results":
            len(all_results["black"]["observed"]) == 6,

        "Combined has 8 lag results":
            len(all_results["combined"]["observed"]) == 8,

        "All modular differences are between 0 and 28":
            all(
                0 <= value < MODULUS
                for sequence in all_results.values()
                for lag_result in sequence["observed"].values()
                for value in lag_result["modular_differences"]
            ),

        "All randomized tests completed":
            all(
                result["trials"] == TRIALS
                for sequence in all_results.values()
                for result in sequence["randomization"].values()
            ),

        "All circular resultants are between 0 and 1":
            all(
                0 <= result["circular_resultant"] <= 1.0000001
                for sequence in all_results.values()
                for result in sequence["observed"].values()
            ),

        "All empirical tail fractions are valid":
            all(
                0 < result[key] <= 1
                for sequence in all_results.values()
                for result in sequence["randomization"].values()
                for key in [
                    "resultant_upper_tail_fraction",
                    "frequency_upper_tail_fraction"
                ]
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
            "Phase 70 validation failed."
        )

    # ========================================================
    # SAVE JSON
    # ========================================================

    report = {
        "phase": 70,
        "title": "Modular Autocorrelation Analysis",
        "modulus": MODULUS,
        "maximum_lag": MAX_LAG,
        "randomization_trials": TRIALS,
        "base_random_seed": BASE_SEED,
        "unknown_red_symbols_excluded": 1,
        "sequences": {
            "red": KNOWN_RED,
            "black": KNOWN_BLACK,
            "combined": COMBINED
        },
        "results": all_results,
        "validation": checks,
        "limitations": [
            "The transcription remains provisional.",
            "The first red symbol is excluded.",
            "The sequences are short.",
            "Multiple lags and statistics are examined.",
            "Randomization preserves symbol frequencies but changes positions.",
            "Circular resultant measures concentration of modular differences, not plaintext.",
            "No historical cipher relationship is established."
        ]
    }

    json_path = Path(
        "phase70_modular_autocorrelation.json"
    )

    txt_path = Path(
        "phase70_modular_autocorrelation.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    # ========================================================
    # SAVE TEXT REPORT
    # ========================================================

    lines = [
        "ENOCH-29 — PHASE 70",
        "MODULAR AUTOCORRELATION ANALYSIS",
        "=" * 70,
        f"Modulus: {MODULUS}",
        f"Maximum lag: {MAX_LAG}",
        f"Randomization trials: {TRIALS}",
        ""
    ]

    for name, sequence in all_results.items():

        lines.append("=" * 70)
        lines.append(name.upper())
        lines.append("=" * 70)

        for lag, result in sequence["observed"].items():

            random_result = sequence["randomization"][lag]

            lines.append(
                f"Lag {lag}: differences="
                f"{result['modular_differences']}"
            )

            lines.append(
                f"  Circular resultant="
                f"{result['circular_resultant']:.6f}"
            )

            lines.append(
                f"  Randomized mean resultant="
                f"{random_result['mean_randomized_circular_resultant']:.6f}"
            )

            lines.append(
                f"  Resultant upper-tail fraction="
                f"{random_result['resultant_upper_tail_fraction']:.6f}"
            )

            lines.append(
                f"  Observed max frequency="
                f"{random_result['observed_maximum_difference_frequency']}"
            )

            lines.append(
                f"  Randomized mean max frequency="
                f"{random_result['mean_randomized_maximum_difference_frequency']:.6f}"
            )

            lines.append(
                f"  Frequency upper-tail fraction="
                f"{random_result['frequency_upper_tail_fraction']:.6f}"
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
        "This phase measures concentration of modular differences.",
        "Results are exploratory and depend on the provisional transcription.",
        "No plaintext or historical cipher relationship is established."
    ])

    txt_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    print("\nFILES CREATED:")
    print(json_path.name)
    print(txt_path.name)

    print("\nPHASE 70 COMPLETED SUCCESSFULLY.")
    print("=" * 70)


if __name__ == "__main__":
    main()
