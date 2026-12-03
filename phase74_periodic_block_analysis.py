
import json
import random
import hashlib
import math
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

# ============================================================
# ENOCH-29 — PHASE 74
# PERIODIC STRUCTURE AND BLOCK-SIZE ANALYSIS
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent

MASTER_FILE = PROJECT_DIR / "phase60_master_transcription.json"

OUTPUT_JSON = PROJECT_DIR / "phase74_periodic_block_analysis.json"
OUTPUT_TXT = PROJECT_DIR / "phase74_periodic_block_analysis.txt"

MODULUS = 29
BLOCK_SIZES = range(2, 9)
TEST_LAGS = range(2, 9)

TRIALS = 10000
RANDOM_SEED = 20261130

# Canonical working alphabet.
GP_ALPHABET = [
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
]

TOKEN_TO_VALUE = {
    token: index
    for index, token in enumerate(GP_ALPHABET)
}

VALUE_TO_TOKEN = {
    index: token
    for index, token in enumerate(GP_ALPHABET)
}

# Confirmed working transcription.
RED_LABELS = [
    "[UNKNOWN]", "H", "E", "O", "G", "M",
    "IA/IO", "F", "S/Z", "Y", "NG/ING"
]

BLACK_LABELS = [
    "W", "J", "G", "AE", "F", "J", "OE"
]

# Analytical normalization only.
# Original transcription is never modified.
NORMALIZATION = {
    "IA/IO": "IA",
    "S/Z": "S",
    "NG/ING": "NG"
}


# ============================================================
# SOURCE AND SEQUENCE FUNCTIONS
# ============================================================

def sha256_file(path):
    digest = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


def normalize_labels(labels):
    output = []

    for label in labels:
        if label == "[UNKNOWN]":
            continue

        token = NORMALIZATION.get(label, label)

        if token not in TOKEN_TO_VALUE:
            raise ValueError(
                f"Unknown numerical token: {token}"
            )

        output.append(token)

    return output


def calculate_ic(values):
    if len(values) < 2:
        return None

    counts = Counter(values)

    numerator = sum(
        count * (count - 1)
        for count in counts.values()
    )

    denominator = len(values) * (len(values) - 1)

    return numerator / denominator


# ============================================================
# BLOCK-SIZE ANALYSIS
# ============================================================

def create_block_layout(sequence, block_size):
    rows = []

    for start in range(0, len(sequence), block_size):
        rows.append(
            sequence[start:start + block_size]
        )

    return rows


def create_columns(sequence, block_size):
    columns = []

    for column_index in range(block_size):
        column = sequence[column_index::block_size]

        if column:
            columns.append(column)

    return columns


def analyze_block_size(sequence, block_size):
    rows = create_block_layout(sequence, block_size)
    columns = create_columns(sequence, block_size)

    column_results = []

    for index, column in enumerate(columns):
        column_results.append({
            "column_number": index + 1,
            "symbols": column,
            "length": len(column),
            "unique_symbols": len(set(column)),
            "symbol_counts": dict(Counter(column)),
            "index_of_coincidence": calculate_ic(column)
        })

    valid_ics = [
        item["index_of_coincidence"]
        for item in column_results
        if item["index_of_coincidence"] is not None
    ]

    column_ic_mean = (
        sum(valid_ics) / len(valid_ics)
        if valid_ics else None
    )

    return {
        "block_size": block_size,
        "row_count": len(rows),
        "rows": rows,
        "columns": column_results,
        "column_ic_mean": column_ic_mean
    }


# ============================================================
# PERIODICITY ANALYSIS
# ============================================================

def calculate_lag_matches(sequence, lag):
    comparisons = len(sequence) - lag

    if comparisons <= 0:
        return {
            "lag": lag,
            "comparisons": 0,
            "matches": 0,
            "match_fraction": None
        }

    matches = sum(
        sequence[index] == sequence[index + lag]
        for index in range(comparisons)
    )

    return {
        "lag": lag,
        "comparisons": comparisons,
        "matches": matches,
        "match_fraction": matches / comparisons
    }


def analyze_periodicity(sequence):
    return {
        str(lag): calculate_lag_matches(sequence, lag)
        for lag in TEST_LAGS
    }


# ============================================================
# RANDOMIZATION TEST
# All lag dictionary keys are explicitly converted to integers.
# ============================================================

def randomized_periodicity_test(sequence):
    rng = random.Random(RANDOM_SEED)

    observed = analyze_periodicity(sequence)

    observed_matches = {
        int(lag): result["matches"]
        for lag, result in observed.items()
    }

    # Confirm the expected lag keys exist.
    expected_lags = set(TEST_LAGS)

    if set(observed_matches.keys()) != expected_lags:
        raise ValueError(
            "Observed lag dictionary has unexpected keys."
        )

    observed_maximum = max(observed_matches.values())

    randomized_maxima = []

    lag_exceedances = {
        lag: 0 for lag in TEST_LAGS
    }

    for trial in range(TRIALS):
        shuffled = sequence.copy()
        rng.shuffle(shuffled)

        randomized = analyze_periodicity(shuffled)

        randomized_counts = {
            int(lag): result["matches"]
            for lag, result in randomized.items()
        }

        if set(randomized_counts.keys()) != expected_lags:
            raise ValueError(
                f"Randomized lag keys incorrect in trial {trial + 1}."
            )

        randomized_maxima.append(
            max(randomized_counts.values())
        )

        for lag in TEST_LAGS:
            if randomized_counts[lag] >= observed_matches[lag]:
                lag_exceedances[lag] += 1

    maximum_exceedances = sum(
        value >= observed_maximum
        for value in randomized_maxima
    )

    return {
        "trials": TRIALS,
        "random_seed": RANDOM_SEED,
        "observed_matches_by_lag": observed_matches,
        "observed_maximum_matches": observed_maximum,
        "individual_lag_exceedances": lag_exceedances,
        "maximum_statistic": {
            "observed": observed_maximum,
            "random_mean": (
                sum(randomized_maxima) / len(randomized_maxima)
            ),
            "random_minimum": min(randomized_maxima),
            "random_maximum": max(randomized_maxima),
            "exceedances": maximum_exceedances,
            "plus_one_fraction": (
                (maximum_exceedances + 1) / (TRIALS + 1)
            )
        }
    }


# ============================================================
# MAIN
# ============================================================

def main():
    print("=" * 64)
    print("ENOCH-29 — PHASE 74")
    print("PERIODIC STRUCTURE AND BLOCK-SIZE ANALYSIS")
    print("=" * 64)

    if not MASTER_FILE.exists():
        raise FileNotFoundError(
            f"Missing Phase 60 source: {MASTER_FILE}"
        )

    source_hash = sha256_file(MASTER_FILE)

    red_symbols = normalize_labels(RED_LABELS)
    black_symbols = normalize_labels(BLACK_LABELS)

    combined_symbols = red_symbols + black_symbols

    if len(combined_symbols) != 17:
        raise ValueError(
            "Expected exactly 17 known symbols."
        )

    numerical_values = [
        TOKEN_TO_VALUE[token]
        for token in combined_symbols
    ]

    # --------------------------------------------------------
    # BLOCK-SIZE ANALYSIS
    # --------------------------------------------------------

    block_results = {}

    for block_size in BLOCK_SIZES:
        block_results[str(block_size)] = analyze_block_size(
            combined_symbols,
            block_size
        )

    # --------------------------------------------------------
    # PERIODICITY ANALYSIS
    # --------------------------------------------------------

    periodicity = analyze_periodicity(combined_symbols)

    # --------------------------------------------------------
    # RANDOMIZATION
    # --------------------------------------------------------

    randomization = randomized_periodicity_test(
        combined_symbols
    )

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    checks = {
        "phase60_source_exists": MASTER_FILE.exists(),

        "red_has_11_recorded_positions": (
            len(RED_LABELS) == 11
        ),

        "black_has_7_recorded_positions": (
            len(BLACK_LABELS) == 7
        ),

        "unknown_symbol_preserved_in_source": (
            RED_LABELS[0] == "[UNKNOWN]"
        ),

        "combined_known_symbols_equal_17": (
            len(combined_symbols) == 17
        ),

        "numerical_values_within_modulus": all(
            0 <= value < MODULUS
            for value in numerical_values
        ),

        "seven_block_sizes_analyzed": (
            len(block_results) == 7
        ),

        "seven_periodic_lags_analyzed": (
            len(periodicity) == 7
        ),

        "randomization_completed": (
            len(randomization["observed_matches_by_lag"]) == 7
        ),

        "all_block_layouts_preserve_symbol_count": all(
            sum(
                len(row)
                for row in result["rows"]
            ) == len(combined_symbols)
            for result in block_results.values()
        ),

        "source_hash_recorded": (
            len(source_hash) == 64
        ),

        "randomization_trial_count_correct": (
            randomization["trials"] == TRIALS
        ),

        "observed_lag_keys_are_integers": all(
            isinstance(key, int)
            for key in randomization[
                "observed_matches_by_lag"
            ].keys()
        ),

        "randomized_comparisons_completed": (
            len(randomization["individual_lag_exceedances"]) == 7
        )
    }

    # --------------------------------------------------------
    # JSON REPORT
    # --------------------------------------------------------

    data = {
        "phase": 74,
        "title": "Periodic Structure and Block-Size Analysis",
        "created_utc": datetime.now(timezone.utc).isoformat(),

        "source_file": MASTER_FILE.name,
        "source_sha256": source_hash,

        "alphabet_modulus": MODULUS,

        "transcription": {
            "red": RED_LABELS,
            "black": BLACK_LABELS,
            "known_symbols_analyzed": combined_symbols,
            "numerical_values": numerical_values,
            "normalization": NORMALIZATION
        },

        "block_sizes_tested": list(BLOCK_SIZES),
        "block_analysis": block_results,

        "periodicity": {
            "lags_tested": list(TEST_LAGS),
            "results": periodicity
        },

        "randomization": randomization,

        "interpretation": {
            "transcription_modified": False,
            "unknown_position_preserved_in_source": True,
            "symbol_frequencies_preserved_in_randomization": True,
            "maximum_statistic_corrects_for_tested_lags": True,
            "cipher_confirmed": False,
            "plaintext_confirmed": False,
            "note": (
                "Block layouts and periodic matches are descriptive "
                "explorations. The randomization test compares the "
                "largest exact-match count across tested lags against "
                "shuffled sequences with the same symbol frequencies. "
                "This does not prove or disprove a cipher."
            )
        },

        "validation": {
            "checks": checks,
            "passed": sum(checks.values()),
            "total": len(checks),
            "all_passed": all(checks.values())
        }
    }

    with open(OUTPUT_JSON, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )

    # --------------------------------------------------------
    # TEXT REPORT
    # --------------------------------------------------------

    report = []

    report.append("=" * 64)
    report.append("ENOCH-29 — PHASE 74 RESULTS")
    report.append("=" * 64)

    report.append("")
    report.append("KNOWN SYMBOL SEQUENCE")
    report.append(" ".join(combined_symbols))

    report.append("")
    report.append("NUMERICAL SEQUENCE")
    report.append(str(numerical_values))

    report.append("")
    report.append("BLOCK-SIZE ANALYSIS")

    for size, result in block_results.items():
        report.append("")
        report.append(f"BLOCK SIZE: {size}")
        report.append(f"Rows: {result['row_count']}")
        report.append(
            f"Column IC mean: {result['column_ic_mean']}"
        )

        for column in result["columns"]:
            report.append(
                f"Column {column['column_number']}: "
                f"{' '.join(column['symbols'])} | "
                f"length={column['length']} | "
                f"unique={column['unique_symbols']} | "
                f"IC={column['index_of_coincidence']}"
            )

    report.append("")
    report.append("PERIODIC MATCH ANALYSIS")

    for lag, result in periodicity.items():
        report.append(
            f"Lag {lag}: "
            f"{result['matches']} matches / "
            f"{result['comparisons']} comparisons | "
            f"fraction={result['match_fraction']}"
        )

    report.append("")
    report.append("RANDOMIZATION RESULTS")

    report.append(
        "Individual lag exceedances: "
        + str(randomization["individual_lag_exceedances"])
    )

    maximum = randomization["maximum_statistic"]

    for key, value in maximum.items():
        report.append(
            f"maximum_statistic.{key}: {value}"
        )

    report.append("")
    report.append("VALIDATION")

    for name, passed in checks.items():
        report.append(
            f"{'PASS' if passed else 'FAIL'}: {name}"
        )

    report.append("")
    report.append(
        f"TOTAL: {sum(checks.values())}/{len(checks)} checks passed"
    )

    report.append("")
    report.append("SCIENTIFIC LIMITATIONS")
    report.append(
        "- Only block sizes 2 through 8 were examined."
    )
    report.append(
        "- Only exact symbol matches were used for periodicity."
    )
    report.append(
        "- Short sequences limit statistical conclusions."
    )
    report.append(
        "- Randomization results depend on the selected null model."
    )
    report.append(
        "- No historical cipher or plaintext is established."
    )

    with open(OUTPUT_TXT, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    # --------------------------------------------------------
    # TERMINAL OUTPUT
    # --------------------------------------------------------

    print("")
    print("VALIDATION RESULTS")

    for name, passed in checks.items():
        print(
            f"{'PASS' if passed else 'FAIL'}: {name}"
        )

    print("")
    print("Known symbols:", len(combined_symbols))
    print("Block sizes tested:", len(block_results))
    print("Periodic lags tested:", len(periodicity))
    print("Randomization trials:", TRIALS)

    print("")
    print("PERIODIC MATCH COUNTS")

    for lag, result in periodicity.items():
        print(
            f"Lag {lag}: "
            f"{result['matches']}/{result['comparisons']}"
        )

    print("")
    print("MAXIMUM-STATISTIC RANDOMIZATION")
    print("Observed maximum:", maximum["observed"])
    print("Random mean:", maximum["random_mean"])
    print("Exceedances:", maximum["exceedances"])
    print("Plus-one fraction:", maximum["plus_one_fraction"])

    print("")
    print("FILES CREATED")
    print(OUTPUT_JSON.name)
    print(OUTPUT_TXT.name)

    print("")

    if all(checks.values()):
        print("PHASE 74 COMPLETED SUCCESSFULLY.")
    else:
        print("PHASE 74 COMPLETED WITH VALIDATION FAILURES.")

    print("=" * 64)


if __name__ == "__main__":
    main()
