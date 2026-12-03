
import json
import math
import random
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 71
# RED LAG-3 INVESTIGATION
# ============================================================

MODULUS = 29
MAX_LAG = 8
TRIALS = 10000
RANDOM_SEED = 20261201

RED_VALUES = [
    8, 18, 3, 6, 19, 27, 0, 15, 26, 21
]


# ============================================================
# CIRCULAR RESULTANT
# ============================================================

def circular_resultant(differences, modulus=MODULUS):

    if not differences:
        return 0.0

    real = sum(
        math.cos(2 * math.pi * value / modulus)
        for value in differences
    )

    imaginary = sum(
        math.sin(2 * math.pi * value / modulus)
        for value in differences
    )

    return math.sqrt(
        real ** 2 + imaginary ** 2
    ) / len(differences)


def circular_center(differences, modulus=MODULUS):

    if not differences:
        return None

    real = sum(
        math.cos(2 * math.pi * value / modulus)
        for value in differences
    )

    imaginary = sum(
        math.sin(2 * math.pi * value / modulus)
        for value in differences
    )

    if abs(real) < 1e-12 and abs(imaginary) < 1e-12:
        return None

    angle = math.atan2(imaginary, real)

    center = (
        angle * modulus / (2 * math.pi)
    ) % modulus

    return center


# ============================================================
# LAG DIFFERENCES
# ============================================================

def get_lag_differences(values, lag):

    return [
        (values[index + lag] - values[index]) % MODULUS
        for index in range(len(values) - lag)
    ]


def analyze_all_lags(values):

    results = {}

    for lag in range(1, MAX_LAG + 1):

        differences = get_lag_differences(
            values,
            lag
        )

        results[str(lag)] = {
            "lag": lag,
            "differences": differences,
            "comparison_count": len(differences),
            "circular_resultant": circular_resultant(
                differences
            ),
            "circular_center": circular_center(
                differences
            )
        }

    return results


# ============================================================
# LEAVE-ONE-OUT STABILITY
# ============================================================

def leave_one_out_analysis(differences):

    results = []

    for removed_index in range(len(differences)):

        remaining = [
            value
            for index, value in enumerate(differences)
            if index != removed_index
        ]

        results.append({
            "removed_position": removed_index + 1,
            "removed_value": differences[removed_index],
            "remaining_values": remaining,
            "remaining_resultant": circular_resultant(
                remaining
            ),
            "remaining_center": circular_center(
                remaining
            )
        })

    return results


# ============================================================
# RANDOMIZATION TEST
# ============================================================

def run_randomization(values):

    rng = random.Random(RANDOM_SEED)

    observed_lags = analyze_all_lags(values)

    observed_lag3 = observed_lags["3"][
        "circular_resultant"
    ]

    observed_maximum = max(
        result["circular_resultant"]
        for result in observed_lags.values()
    )

    lag3_randomized = []
    maximum_randomized = []

    for _ in range(TRIALS):

        shuffled = list(values)
        rng.shuffle(shuffled)

        randomized_lags = analyze_all_lags(
            shuffled
        )

        randomized_lag3 = randomized_lags["3"][
            "circular_resultant"
        ]

        randomized_maximum = max(
            result["circular_resultant"]
            for result in randomized_lags.values()
        )

        lag3_randomized.append(randomized_lag3)
        maximum_randomized.append(randomized_maximum)

    lag3_upper_count = sum(
        value >= observed_lag3
        for value in lag3_randomized
    )

    maximum_upper_count = sum(
        value >= observed_maximum
        for value in maximum_randomized
    )

    return {
        "trials": TRIALS,
        "random_seed": RANDOM_SEED,

        "lag3": {
            "observed_resultant": observed_lag3,
            "randomized_mean": (
                sum(lag3_randomized) / TRIALS
            ),
            "randomized_minimum": min(lag3_randomized),
            "randomized_maximum": max(lag3_randomized),
            "upper_tail_count": lag3_upper_count,
            "plus_one_upper_tail_fraction": (
                lag3_upper_count + 1
            ) / (TRIALS + 1)
        },

        "maximum_across_all_lags": {
            "observed_maximum_resultant": observed_maximum,
            "randomized_mean": (
                sum(maximum_randomized) / TRIALS
            ),
            "randomized_minimum": min(maximum_randomized),
            "randomized_maximum": max(maximum_randomized),
            "upper_tail_count": maximum_upper_count,
            "plus_one_upper_tail_fraction": (
                maximum_upper_count + 1
            ) / (TRIALS + 1)
        }
    }


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 71")
    print("RED LAG-3 INVESTIGATION")
    print("=" * 70)

    print("\nFIXED PARAMETERS")
    print("Modulus:", MODULUS)
    print("Red symbols:", len(RED_VALUES))
    print("Lags examined:", MAX_LAG)
    print("Randomization trials:", TRIALS)
    print("Random seed:", RANDOM_SEED)

    # --------------------------------------------------------
    # OBSERVED LAG RESULTS
    # --------------------------------------------------------

    observed = analyze_all_lags(RED_VALUES)

    print("\n[1] ALL RED LAG RESULTS")

    for lag, result in observed.items():

        print(
            f"Lag {lag}: "
            f"Differences={result['differences']}, "
            f"Resultant={result['circular_resultant']:.6f}, "
            f"Center={result['circular_center']}"
        )

    lag3 = observed["3"]
    lag3_differences = lag3["differences"]

    print("\n[2] LAG-3 DETAIL")

    print("Lag-3 differences:", lag3_differences)

    print(
        "Circular resultant:",
        lag3["circular_resultant"]
    )

    print(
        "Circular center:",
        lag3["circular_center"]
    )

    # --------------------------------------------------------
    # LEAVE-ONE-OUT
    # --------------------------------------------------------

    print("\n[3] LEAVE-ONE-OUT STABILITY")

    leave_one_out = leave_one_out_analysis(
        lag3_differences
    )

    for result in leave_one_out:

        print(
            f"Remove position {result['removed_position']} "
            f"(value {result['removed_value']}): "
            f"Resultant={result['remaining_resultant']:.6f}, "
            f"Center={result['remaining_center']}"
        )

    # --------------------------------------------------------
    # RANDOMIZATION
    # --------------------------------------------------------

    print("\n[4] RANDOMIZATION TEST")

    randomization = run_randomization(
        RED_VALUES
    )

    print("\nLAG-3 ONLY")

    for key, value in randomization["lag3"].items():
        print(f"{key}: {value}")

    print("\nMAXIMUM ACROSS ALL EIGHT LAGS")

    for key, value in randomization[
        "maximum_across_all_lags"
    ].items():
        print(f"{key}: {value}")

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    print("\n[5] VALIDATION")

    checks = {
        "Ten known red symbols":
            len(RED_VALUES) == 10,

        "Lag 3 contains seven differences":
            len(lag3_differences) == 7,

        "Lag 3 matches Phase 70 differences":
            lag3_differences == [
                27, 1, 24, 23, 25, 28, 21
            ],

        "All eight lags analyzed":
            len(observed) == 8,

        "Seven leave-one-out tests completed":
            len(leave_one_out) == 7,

        "Circular resultant is between 0 and 1":
            0 <= lag3["circular_resultant"] <= 1,

        "Randomization completed":
            randomization["trials"] == TRIALS,

        "Multiple-lag comparison completed":
            randomization["trials"] == TRIALS,

        "Empirical fractions are valid":
            0 < randomization["lag3"][
                "plus_one_upper_tail_fraction"
            ] <= 1
            and
            0 < randomization[
                "maximum_across_all_lags"
            ]["plus_one_upper_tail_fraction"] <= 1
    }

    for description, passed in checks.items():

        print(
            ("PASS" if passed else "FAIL")
            + ": "
            + description
        )

    if not all(checks.values()):
        raise RuntimeError(
            "Phase 71 validation failed."
        )

    # --------------------------------------------------------
    # SAVE REPORT
    # --------------------------------------------------------

    report = {
        "phase": 71,
        "title": "Red Lag-3 Investigation",
        "modulus": MODULUS,
        "red_values": RED_VALUES,
        "maximum_lag": MAX_LAG,
        "randomization_trials": TRIALS,
        "random_seed": RANDOM_SEED,
        "observed_lag_results": observed,
        "lag3_leave_one_out": leave_one_out,
        "randomization": randomization,
        "validation": checks,
        "limitations": [
            "The transcription remains provisional.",
            "Only ten known red symbols are analyzed.",
            "The lag-3 result was selected after examining eight lags.",
            "The maximum-across-lags comparison addresses this selection.",
            "The randomization preserves symbol frequencies but changes positions.",
            "The test does not establish a cipher or plaintext.",
            "The result requires independent confirmation."
        ]
    }

    json_path = Path(
        "phase71_red_lag3_investigation.json"
    )

    txt_path = Path(
        "phase71_red_lag3_investigation.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    lines = [
        "ENOCH-29 — PHASE 71",
        "RED LAG-3 INVESTIGATION",
        "=" * 70,
        f"Red values: {RED_VALUES}",
        f"Lag-3 differences: {lag3_differences}",
        f"Circular resultant: {lag3['circular_resultant']:.8f}",
        f"Circular center: {lag3['circular_center']}",
        "",
        "LEAVE-ONE-OUT RESULTS"
    ]

    for result in leave_one_out:

        lines.append(
            f"Removed position {result['removed_position']}: "
            f"resultant={result['remaining_resultant']:.8f}, "
            f"center={result['remaining_center']}"
        )

    lines.append("\nRANDOMIZATION RESULTS")

    for section, section_values in randomization.items():

        lines.append("\n" + section.upper())

        if isinstance(section_values, dict):

            for key, value in section_values.items():
                lines.append(f"{key}: {value}")

        else:
            lines.append(f"{section}: {section_values}")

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
        "The lag-3 concentration is evaluated both individually",
        "and against the maximum concentration across all eight lags.",
        "This is an exploratory frequency-preserving randomization test.",
        "No plaintext or historical cipher relationship is established."
    ])

    txt_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    print("\nFILES CREATED:")
    print(json_path.name)
    print(txt_path.name)

    print("\nPHASE 71 COMPLETED SUCCESSFULLY.")
    print("=" * 70)


if __name__ == "__main__":
    main()
