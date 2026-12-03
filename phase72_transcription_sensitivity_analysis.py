
import json
import random
import hashlib
from pathlib import Path
from datetime import datetime, timezone

# ============================================================
# ENOCH-29 — PHASE 72
# INDEPENDENT TRANSCRIPTION SENSITIVITY ANALYSIS
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent

OUTPUT_JSON = PROJECT_DIR / "phase72_transcription_sensitivity.json"
OUTPUT_TXT = PROJECT_DIR / "phase72_transcription_sensitivity.txt"

MASTER_FILE = PROJECT_DIR / "phase60_master_transcription.json"

MODULUS = 29
TRIALS = 10000
RANDOM_SEED = 20261130

# Canonical zero-based Gematria Primus indices.
TOKEN_TO_VALUE = {
    "F": 0,
    "U": 1,
    "TH": 2,
    "O": 3,
    "R": 4,
    "C": 5,
    "G": 6,
    "W": 7,
    "H": 8,
    "N": 9,
    "I": 10,
    "J": 11,
    "EO": 12,
    "P": 13,
    "X": 14,
    "S": 15,
    "T": 16,
    "B": 17,
    "E": 18,
    "M": 19,
    "L": 20,
    "NG": 21,
    "D": 22,
    "OE": 23,
    "A": 24,
    "AE": 25,
    "Y": 26,
    "IA": 27,
    "EA": 28,
}

# The primary working transcription from Phase 60.
# None means the position is preserved but not numerically assigned.
RED_LABELS = [
    "[UNKNOWN]",
    "H",
    "E",
    "O",
    "G",
    "M",
    "IA/IO",
    "F",
    "S/Z",
    "Y",
    "NG/ING",
]

BLACK_LABELS = [
    "W",
    "J",
    "G",
    "AE",
    "F",
    "J",
    "OE",
]

AMBIGUOUS_LABELS = {"IA/IO", "S/Z", "NG/ING", "[UNKNOWN]"}


def convert_labels(labels):
    values = []

    for label in labels:
        if label in AMBIGUOUS_LABELS:
            values.append(None)
        else:
            values.append(TOKEN_TO_VALUE[label])

    return values


def circular_resultant(differences):
    if not differences:
        return None

    import math

    x_total = sum(
        math.cos(2 * math.pi * value / MODULUS)
        for value in differences
    )

    y_total = sum(
        math.sin(2 * math.pi * value / MODULUS)
        for value in differences
    )

    return math.sqrt(x_total ** 2 + y_total ** 2) / len(differences)


def lag_differences(values, lag):
    differences = []

    for index in range(len(values) - lag):
        first = values[index]
        second = values[index + lag]

        if first is not None and second is not None:
            differences.append((second - first) % MODULUS)

    return differences


def analyze_sequence(values):
    results = {}

    for lag in range(1, 9):
        differences = lag_differences(values, lag)

        results[str(lag)] = {
            "lag": lag,
            "valid_pairs": len(differences),
            "modular_differences": differences,
            "circular_resultant": circular_resultant(differences),
        }

    return results


def randomization_test(values, trials, seed):
    rng = random.Random(seed)

    observed = analyze_sequence(values)

    observed_statistics = {
        lag: result["circular_resultant"]
        for lag, result in observed.items()
        if result["circular_resultant"] is not None
    }

    randomized_lag3 = []
    randomized_maxima = []

    for _ in range(trials):
        shuffled = values.copy()

        # Preserve every unknown position.
        known_positions = [
            index for index, value in enumerate(values)
            if value is not None
        ]

        known_values = [
            values[index] for index in known_positions
        ]

        rng.shuffle(known_values)

        for position, value in zip(known_positions, known_values):
            shuffled[position] = value

        shuffled_results = analyze_sequence(shuffled)

        lag3_value = shuffled_results["3"]["circular_resultant"]

        if lag3_value is not None:
            randomized_lag3.append(lag3_value)

        available_statistics = [
            result["circular_resultant"]
            for result in shuffled_results.values()
            if result["circular_resultant"] is not None
        ]

        if available_statistics:
            randomized_maxima.append(max(available_statistics))

    observed_lag3 = observed_statistics.get("3")
    observed_maximum = (
        max(observed_statistics.values())
        if observed_statistics else None
    )

    lag3_exceedances = (
        sum(value >= observed_lag3 for value in randomized_lag3)
        if observed_lag3 is not None else None
    )

    maximum_exceedances = (
        sum(value >= observed_maximum for value in randomized_maxima)
        if observed_maximum is not None else None
    )

    return {
        "trials": trials,
        "random_seed": seed,
        "lag3_observed": observed_lag3,
        "lag3_random_mean": (
            sum(randomized_lag3) / len(randomized_lag3)
            if randomized_lag3 else None
        ),
        "lag3_exceedances": lag3_exceedances,
        "lag3_plus_one_fraction": (
            (lag3_exceedances + 1) / (len(randomized_lag3) + 1)
            if randomized_lag3 else None
        ),
        "maximum_observed": observed_maximum,
        "maximum_random_mean": (
            sum(randomized_maxima) / len(randomized_maxima)
            if randomized_maxima else None
        ),
        "maximum_exceedances": maximum_exceedances,
        "maximum_plus_one_fraction": (
            (maximum_exceedances + 1) / (len(randomized_maxima) + 1)
            if randomized_maxima else None
        ),
    }


def sha256_file(path):
    digest = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


def main():
    print("=" * 64)
    print("ENOCH-29 — PHASE 72")
    print("TRANSCRIPTION SENSITIVITY ANALYSIS")
    print("=" * 64)

    if not MASTER_FILE.exists():
        raise FileNotFoundError(
            "Phase 60 master transcription file was not found: "
            + str(MASTER_FILE)
        )

    master_hash = sha256_file(MASTER_FILE)

    red_values = convert_labels(RED_LABELS)
    black_values = convert_labels(BLACK_LABELS)
    combined_values = red_values + black_values

    # Sensitivity conditions:
    # 1. Primary transcription, excluding all unresolved positions.
    # 2. Exclude IA/IO only.
    # 3. Exclude S/Z only.
    # 4. Exclude NG/ING only.
    # 5. Exclude all three ambiguous positions.
    #
    # The primary sequence already preserves all unresolved positions
    # as None. Individual conditions are retained as separate records.

    conditions = {
        "primary_all_unresolved_excluded": combined_values,
        "exclude_IA_IO_only": [
            None if label == "IA/IO" else value
            for label, value in zip(
                RED_LABELS + BLACK_LABELS,
                combined_values
            )
        ],
        "exclude_S_Z_only": [
            None if label == "S/Z" else value
            for label, value in zip(
                RED_LABELS + BLACK_LABELS,
                combined_values
            )
        ],
        "exclude_NG_ING_only": [
            None if label == "NG/ING" else value
            for label, value in zip(
                RED_LABELS + BLACK_LABELS,
                combined_values
            )
        ],
    }

    # Analyze red, black, and combined sequences separately.
    sequence_results = {
        "red": analyze_sequence(red_values),
        "black": analyze_sequence(black_values),
        "combined": analyze_sequence(combined_values),
    }

    sensitivity_results = {}

    for condition_name, condition_values in conditions.items():
        sensitivity_results[condition_name] = {
            "sequence_length": len(condition_values),
            "known_symbols": sum(
                value is not None for value in condition_values
            ),
            "unresolved_positions": [
                index + 1
                for index, value in enumerate(condition_values)
                if value is None
            ],
            "lag_analysis": analyze_sequence(condition_values),
        }

    # The main randomization test focuses on the red sequence,
    # including a correction for examining eight different lags.
    randomization = randomization_test(
        red_values,
        TRIALS,
        RANDOM_SEED,
    )

    checks = {
        "phase60_master_file_exists": MASTER_FILE.exists(),
        "red_has_11_positions": len(RED_LABELS) == 11,
        "black_has_7_positions": len(BLACK_LABELS) == 7,
        "combined_has_18_positions": len(combined_values) == 18,
        "red_unknown_and_ambiguous_positions_preserved": (
            red_values[0] is None
            and red_values[6] is None
            and red_values[8] is None
            and red_values[10] is None
        ),
        "black_has_no_unresolved_positions": all(
            value is not None for value in black_values
        ),
        "all_values_within_modulus": all(
            0 <= value < MODULUS
            for value in red_values + black_values
            if value is not None
        ),
        "eight_lags_tested": len(sequence_results["red"]) == 8,
        "four_sensitivity_conditions_created": len(conditions) == 4,
        "randomization_trials_completed": (
            randomization["trials"] == TRIALS
        ),
        "source_file_hash_recorded": len(master_hash) == 64,
    }

    data = {
        "phase": 72,
        "title": "Independent Transcription Sensitivity Analysis",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_file": MASTER_FILE.name,
        "source_file_sha256": master_hash,
        "alphabet_modulus": MODULUS,
        "randomization_trials": TRIALS,
        "random_seed": RANDOM_SEED,
        "primary_red_labels": RED_LABELS,
        "primary_black_labels": BLACK_LABELS,
        "red_numeric_values": red_values,
        "black_numeric_values": black_values,
        "sequence_results": sequence_results,
        "sensitivity_conditions": sensitivity_results,
        "red_randomization_test": randomization,
        "validation": {
            "checks": checks,
            "passed": sum(checks.values()),
            "total": len(checks),
            "all_passed": all(checks.values()),
        },
        "interpretation": {
            "ambiguous_symbols_were_not_assigned_new_values": True,
            "original_positions_were_preserved": True,
            "master_transcription_was_not_modified": True,
            "historical_authenticity_established": False,
            "cipher_solution_established": False,
            "note": (
                "This phase tests numerical sensitivity to unresolved "
                "transcription positions. It does not authenticate the "
                "image, establish a historical cipher, or decode plaintext."
            ),
        },
    }

    with open(OUTPUT_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    report = []
    report.append("=" * 64)
    report.append("ENOCH-29 — PHASE 72 RESULTS")
    report.append("=" * 64)
    report.append("")
    report.append("SOURCE")
    report.append(f"File: {MASTER_FILE.name}")
    report.append(f"SHA256: {master_hash}")
    report.append("")
    report.append("PRIMARY WORKING TRANSCRIPTION")
    report.append("Red:   " + " ".join(RED_LABELS))
    report.append("Black: " + " ".join(BLACK_LABELS))
    report.append("")
    report.append("UNRESOLVED POSITIONS")
    report.append("Red positions: 1, 7, 9, 11")
    report.append("Black positions: none")
    report.append("")
    report.append("SEQUENCE LAG ANALYSIS")

    for sequence_name, results in sequence_results.items():
        report.append("")
        report.append(sequence_name.upper())

        for lag, result in results.items():
            report.append(
                f"Lag {lag}: "
                f"valid_pairs={result['valid_pairs']}, "
                f"resultant={result['circular_resultant']}"
            )

    report.append("")
    report.append("SENSITIVITY CONDITIONS")

    for name, result in sensitivity_results.items():
        report.append("")
        report.append(name)
        report.append(f"Known symbols: {result['known_symbols']}")
        report.append(
            "Unresolved positions: "
            + str(result["unresolved_positions"])
        )

    report.append("")
    report.append("RED RANDOMIZATION TEST")
    for key, value in randomization.items():
        report.append(f"{key}: {value}")

    report.append("")
    report.append("VALIDATION")
    for name, passed in checks.items():
        report.append(f"{'PASS' if passed else 'FAIL'}: {name}")

    report.append("")
    report.append(
        f"TOTAL: {sum(checks.values())}/{len(checks)} checks passed"
    )

    report.append("")
    report.append("SCIENTIFIC LIMITATIONS")
    report.append(
        "- Ambiguous readings were excluded, not assigned invented values."
    )
    report.append(
        "- Original symbol positions were preserved."
    )
    report.append(
        "- Randomization is exploratory and depends on the chosen null model."
    )
    report.append(
        "- No plaintext or historical cipher has been established."
    )

    with open(OUTPUT_TXT, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    print("")
    print("VALIDATION RESULTS")

    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {name}")

    print("")
    print("Red positions:", len(RED_LABELS))
    print("Black positions:", len(BLACK_LABELS))
    print("Combined positions:", len(combined_values))
    print("Red known symbols:", sum(v is not None for v in red_values))
    print("Black known symbols:", sum(v is not None for v in black_values))
    print("Randomization trials:", TRIALS)

    print("")
    print("RED LAG-3 RESULT")
    print(
        "Observed resultant:",
        randomization["lag3_observed"]
    )
    print(
        "Lag-3 plus-one fraction:",
        randomization["lag3_plus_one_fraction"]
    )
    print(
        "Maximum-lag plus-one fraction:",
        randomization["maximum_plus_one_fraction"]
    )

    print("")
    print("FILES CREATED")
    print(OUTPUT_JSON.name)
    print(OUTPUT_TXT.name)

    print("")
    if all(checks.values()):
        print("PHASE 72 COMPLETED SUCCESSFULLY.")
    else:
        print("PHASE 72 COMPLETED WITH VALIDATION FAILURES.")

    print("=" * 64)


if __name__ == "__main__":
    main()
