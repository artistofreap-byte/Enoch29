
import json
import random
from collections import Counter
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 68
# SYMBOL POSITION & MODULAR DIFFERENCE ANALYSIS
# ============================================================

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)

MODULUS = 29
RANDOM_SEED = 20261130
SHUFFLE_TRIALS = 10000

# Current provisional transcription.
# Unknown first red symbol remains excluded.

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

KNOWN_BLACK = [
    value for value in BLACK_VALUES
    if value is not None
]

COMBINED = KNOWN_RED + KNOWN_BLACK


# ============================================================
# MODULAR DIFFERENCES
# ============================================================

def calculate_differences(values, modulus):
    """
    Calculate forward differences between consecutive
    symbol indices, reduced modulo the alphabet size.
    """

    return [
        (values[i + 1] - values[i]) % modulus
        for i in range(len(values) - 1)
    ]


def analyze_differences(values, modulus):

    differences = calculate_differences(
        values,
        modulus
    )

    counts = Counter(differences)

    repeated = {
        difference: count
        for difference, count in counts.items()
        if count > 1
    }

    duplicate_occurrences = sum(
        count - 1
        for count in counts.values()
        if count > 1
    )

    return {
        "symbol_count": len(values),
        "difference_count": len(differences),
        "differences": differences,
        "unique_difference_count": len(counts),
        "repeated_difference_types": len(repeated),
        "duplicate_difference_occurrences": duplicate_occurrences,
        "maximum_difference_frequency": max(
            counts.values(),
            default=0
        ),
        "difference_counts": counts,
        "repeated_differences": repeated
    }


# ============================================================
# CONSECUTIVE DIFFERENCE PAIRS
# ============================================================

def analyze_difference_pairs(differences):

    pairs = [
        (differences[i], differences[i + 1])
        for i in range(len(differences) - 1)
    ]

    counts = Counter(pairs)

    repeated = {
        pair: count
        for pair, count in counts.items()
        if count > 1
    }

    return {
        "pair_count": len(pairs),
        "unique_pair_count": len(counts),
        "repeated_pair_types": len(repeated),
        "duplicate_pair_occurrences": sum(
            count - 1
            for count in counts.values()
            if count > 1
        ),
        "pair_counts": counts,
        "repeated_pairs": repeated
    }


# ============================================================
# RANDOMIZATION TEST
# ============================================================

def modular_shuffle_test(
    values,
    modulus,
    trials,
    random_seed
):
    """
    Shuffle symbol values while preserving their frequencies.

    Compare repeated modular differences and repeated
    consecutive-difference pairs against the observed sequence.

    Both lower-tail and upper-tail comparisons are reported.
    """

    rng = random.Random(random_seed)

    observed_differences = analyze_differences(
        values,
        modulus
    )

    observed_pairs = analyze_difference_pairs(
        observed_differences["differences"]
    )

    observed_duplicate_differences = (
        observed_differences["duplicate_difference_occurrences"]
    )

    observed_duplicate_pairs = (
        observed_pairs["duplicate_pair_occurrences"]
    )

    shuffled_difference_duplicates = []
    shuffled_pair_duplicates = []

    for _ in range(trials):

        shuffled = list(values)
        rng.shuffle(shuffled)

        difference_result = analyze_differences(
            shuffled,
            modulus
        )

        pair_result = analyze_difference_pairs(
            difference_result["differences"]
        )

        shuffled_difference_duplicates.append(
            difference_result["duplicate_difference_occurrences"]
        )

        shuffled_pair_duplicates.append(
            pair_result["duplicate_pair_occurrences"]
        )

    difference_lower = sum(
        value <= observed_duplicate_differences
        for value in shuffled_difference_duplicates
    )

    difference_upper = sum(
        value >= observed_duplicate_differences
        for value in shuffled_difference_duplicates
    )

    pair_lower = sum(
        value <= observed_duplicate_pairs
        for value in shuffled_pair_duplicates
    )

    pair_upper = sum(
        value >= observed_duplicate_pairs
        for value in shuffled_pair_duplicates
    )

    return {
        "trials": trials,
        "random_seed": random_seed,

        "observed_duplicate_differences":
            observed_duplicate_differences,

        "mean_shuffled_duplicate_differences":
            sum(shuffled_difference_duplicates) / trials,

        "minimum_shuffled_duplicate_differences":
            min(shuffled_difference_duplicates),

        "maximum_shuffled_duplicate_differences":
            max(shuffled_difference_duplicates),

        "difference_matches_or_below":
            difference_lower,

        "difference_lower_tail_fraction":
            (difference_lower + 1) / (trials + 1),

        "difference_matches_or_above":
            difference_upper,

        "difference_upper_tail_fraction":
            (difference_upper + 1) / (trials + 1),

        "observed_duplicate_difference_pairs":
            observed_duplicate_pairs,

        "mean_shuffled_duplicate_difference_pairs":
            sum(shuffled_pair_duplicates) / trials,

        "minimum_shuffled_duplicate_difference_pairs":
            min(shuffled_pair_duplicates),

        "maximum_shuffled_duplicate_difference_pairs":
            max(shuffled_pair_duplicates),

        "pair_matches_or_below":
            pair_lower,

        "pair_lower_tail_fraction":
            (pair_lower + 1) / (trials + 1),

        "pair_matches_or_above":
            pair_upper,

        "pair_upper_tail_fraction":
            (pair_upper + 1) / (trials + 1)
    }


# ============================================================
# DISPLAY HELPERS
# ============================================================

def print_analysis(label, values):

    result = analyze_differences(
        values,
        MODULUS
    )

    pair_result = analyze_difference_pairs(
        result["differences"]
    )

    print("\n" + "=" * 70)
    print(label)
    print("=" * 70)

    print("Symbol count:", result["symbol_count"])
    print("Difference count:", result["difference_count"])

    print(
        "Modular differences:",
        result["differences"]
    )

    print(
        "Unique differences:",
        result["unique_difference_count"]
    )

    print(
        "Repeated difference types:",
        result["repeated_difference_types"]
    )

    print(
        "Duplicate difference occurrences:",
        result["duplicate_difference_occurrences"]
    )

    print("\nDIFFERENCE FREQUENCIES")

    for difference, count in sorted(
        result["difference_counts"].items()
    ):
        print(
            f"{difference:>3} : {count}"
        )

    print("\nCONSECUTIVE DIFFERENCE PAIRS")

    differences = result["differences"]

    for index in range(len(differences) - 1):

        print(
            f"{differences[index]} -> {differences[index + 1]}"
        )

    print("\nPAIR STATISTICS")

    print("Pair count:", pair_result["pair_count"])
    print("Unique pairs:", pair_result["unique_pair_count"])

    print(
        "Repeated pair types:",
        pair_result["repeated_pair_types"]
    )

    print(
        "Duplicate pair occurrences:",
        pair_result["duplicate_pair_occurrences"]
    )

    return result, pair_result


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 68")
    print("SYMBOL POSITION & MODULAR DIFFERENCE ANALYSIS")
    print("=" * 70)

    print("\n[1] FIXED PARAMETERS")

    print("Alphabet modulus:", MODULUS)
    print("Random seed:", RANDOM_SEED)
    print("Shuffle trials:", SHUFFLE_TRIALS)
    print("Known red symbols:", len(KNOWN_RED))
    print("Known black symbols:", len(KNOWN_BLACK))
    print("Combined known symbols:", len(COMBINED))
    print("Unknown symbols excluded:", 1)

    # ========================================================
    # ANALYZE EACH SECTION
    # ========================================================

    print("\n[2] RED MODULAR ANALYSIS")

    red_analysis, red_pairs = print_analysis(
        "RED SECTION",
        KNOWN_RED
    )

    print("\n[3] BLACK MODULAR ANALYSIS")

    black_analysis, black_pairs = print_analysis(
        "BLACK SECTION",
        KNOWN_BLACK
    )

    print("\n[4] COMBINED MODULAR ANALYSIS")

    combined_analysis, combined_pairs = print_analysis(
        "COMBINED RED + BLACK",
        COMBINED
    )

    # ========================================================
    # RANDOMIZATION
    # ========================================================

    print("\n[5] FREQUENCY-PRESERVING RANDOMIZATION")

    sequences = {
        "red": KNOWN_RED,
        "black": KNOWN_BLACK,
        "combined": COMBINED
    }

    random_tests = {}

    for index, (name, values) in enumerate(
        sequences.items()
    ):

        test_seed = RANDOM_SEED + index

        print(f"\n{name.upper()} SHUFFLE TEST")

        result = modular_shuffle_test(
            values,
            MODULUS,
            SHUFFLE_TRIALS,
            test_seed
        )

        random_tests[name] = result

        for key, value in result.items():
            print(f"{key}: {value}")

    # ========================================================
    # VALIDATION
    # ========================================================

    print("\n[6] VALIDATION")

    checks = {
        "Alphabet contains 29 symbols":
            len(GP_ALPHABET) == 29,

        "Ten known red symbols":
            len(KNOWN_RED) == 10,

        "Seven known black symbols":
            len(KNOWN_BLACK) == 7,

        "Seventeen combined known symbols":
            len(COMBINED) == 17,

        "Unknown symbol excluded":
            len(RED_VALUES + BLACK_VALUES)
            - len(COMBINED) == 1,

        "Red has nine modular differences":
            red_analysis["difference_count"] == 9,

        "Black has six modular differences":
            black_analysis["difference_count"] == 6,

        "Combined has sixteen modular differences":
            combined_analysis["difference_count"] == 16,

        "All modular differences are between 0 and 28":
            all(
                0 <= difference < MODULUS
                for analysis in [
                    red_analysis,
                    black_analysis,
                    combined_analysis
                ]
                for difference in analysis["differences"]
            ),

        "All three randomization tests completed":
            all(
                result["trials"] == SHUFFLE_TRIALS
                for result in random_tests.values()
            ),

        "All empirical tail fractions are valid":
            all(
                0 < result[key] <= 1
                for result in random_tests.values()
                for key in [
                    "difference_lower_tail_fraction",
                    "difference_upper_tail_fraction",
                    "pair_lower_tail_fraction",
                    "pair_upper_tail_fraction"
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
            "Phase 68 validation failed."
        )

    # ========================================================
    # SERIALIZATION
    # ========================================================

    def serialize_analysis(result):

        serialized = {}

        for key, value in result.items():

            if key in (
                "difference_counts",
                "repeated_differences"
            ):

                serialized[key] = {
                    str(difference): count
                    for difference, count in value.items()
                }

            else:
                serialized[key] = value

        return serialized

    def serialize_pairs(result):

        serialized = {}

        for key, value in result.items():

            if key in (
                "pair_counts",
                "repeated_pairs"
            ):

                serialized[key] = {
                    f"{pair[0]}->{pair[1]}": count
                    for pair, count in value.items()
                }

            else:
                serialized[key] = value

        return serialized

    report = {
        "phase": 68,
        "title": "Symbol Position and Modular Difference Analysis",
        "alphabet_modulus": MODULUS,
        "random_seed": RANDOM_SEED,
        "shuffle_trials": SHUFFLE_TRIALS,
        "known_red": KNOWN_RED,
        "known_black": KNOWN_BLACK,
        "combined": COMBINED,
        "unknown_symbols_excluded": 1,

        "observed_analysis": {
            "red": {
                "differences": serialize_analysis(red_analysis),
                "consecutive_pairs": serialize_pairs(red_pairs)
            },
            "black": {
                "differences": serialize_analysis(black_analysis),
                "consecutive_pairs": serialize_pairs(black_pairs)
            },
            "combined": {
                "differences": serialize_analysis(combined_analysis),
                "consecutive_pairs": serialize_pairs(combined_pairs)
            }
        },

        "randomization_tests": random_tests,
        "validation": checks,

        "limitations": [
            "Only 17 known symbols are available.",
            "The transcription remains provisional.",
            "The first red symbol is excluded.",
            "The red and black sections are short.",
            "The combined sequence includes the red-black boundary.",
            "Randomization preserves symbol frequencies but changes positions.",
            "Modular differences are exploratory mathematical features.",
            "No historical cipher relationship or plaintext is established."
        ]
    }

    # ========================================================
    # SAVE JSON
    # ========================================================

    json_path = Path(
        "phase68_modular_position_analysis.json"
    )

    txt_path = Path(
        "phase68_modular_position_analysis.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    # ========================================================
    # SAVE TEXT REPORT
    # ========================================================

    lines = [
        "ENOCH-29 — PHASE 68",
        "SYMBOL POSITION & MODULAR DIFFERENCE ANALYSIS",
        "=" * 70,
        f"Alphabet modulus: {MODULUS}",
        f"Known red symbols: {len(KNOWN_RED)}",
        f"Known black symbols: {len(KNOWN_BLACK)}",
        f"Combined known symbols: {len(COMBINED)}",
        ""
    ]

    for label, analysis, pairs in [
        ("RED", red_analysis, red_pairs),
        ("BLACK", black_analysis, black_pairs),
        ("COMBINED", combined_analysis, combined_pairs)
    ]:

        lines.append("=" * 70)
        lines.append(label + " MODULAR ANALYSIS")
        lines.append("=" * 70)

        lines.append(
            f"Differences: {analysis['differences']}"
        )

        lines.append(
            f"Unique differences: {analysis['unique_difference_count']}"
        )

        lines.append(
            "Repeated difference types: "
            f"{analysis['repeated_difference_types']}"
        )

        lines.append(
            f"Difference frequencies: "
            f"{dict(analysis['difference_counts'])}"
        )

        lines.append(
            f"Consecutive pair count: {pairs['pair_count']}"
        )

        lines.append(
            f"Unique consecutive pairs: {pairs['unique_pair_count']}"
        )

        lines.append(
            f"Repeated consecutive pairs: {pairs['repeated_pair_types']}"
        )

        lines.append("")

    lines.append("RANDOMIZATION TESTS")

    for name, result in random_tests.items():

        lines.append(f"\n{name.upper()}")

        for key, value in result.items():
            lines.append(f"{key}: {value}")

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
        "Exploratory modular analysis only.",
        "No plaintext or historical cipher relationship established."
    ])

    txt_path.write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

    # ========================================================
    # COMPLETION
    # ========================================================

    print("\nFILES CREATED:")
    print(json_path.name)
    print(txt_path.name)

    print("\nPHASE 68 COMPLETED SUCCESSFULLY.")

    print("=" * 70)


if __name__ == "__main__":
    main()
