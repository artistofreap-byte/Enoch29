
import json
import random
from collections import Counter
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 67
# TRIGRAM PATTERN ANALYSIS
# ============================================================

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)

RANDOM_SEED = 20261130
SHUFFLE_TRIALS = 10000

# Provisional transcription.
# The unknown first red symbol remains excluded.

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
# TRIGRAM GENERATION
# ============================================================

def get_trigrams(values):
    """Generate every consecutive three-symbol sequence."""

    return [
        tuple(values[i:i + 3])
        for i in range(len(values) - 2)
    ]


def format_trigram(trigram):
    """Convert numeric indices into GP symbol labels."""

    return " - ".join(
        GP_ALPHABET[value]
        for value in trigram
    )


# ============================================================
# TRIGRAM ANALYSIS
# ============================================================

def analyze_trigrams(values):

    trigrams = get_trigrams(values)
    counts = Counter(trigrams)

    repeated = {
        trigram: count
        for trigram, count in counts.items()
        if count > 1
    }

    duplicate_occurrences = sum(
        count - 1
        for count in counts.values()
        if count > 1
    )

    return {
        "sequence_length": len(values),
        "trigram_count": len(trigrams),
        "unique_trigram_count": len(counts),
        "repeated_trigram_types": len(repeated),
        "duplicate_trigram_occurrences": duplicate_occurrences,
        "maximum_trigram_frequency": max(
            counts.values(),
            default=0
        ),
        "trigram_counts": counts,
        "repeated_trigrams": repeated
    }


# ============================================================
# FREQUENCY-PRESERVING RANDOMIZATION
# ============================================================

def trigram_shuffle_test(
    values,
    trials,
    random_seed
):
    """
    Randomly reorder the same symbols while preserving
    their original frequencies.

    Both lower-tail and upper-tail comparisons are reported.
    """

    rng = random.Random(random_seed)

    observed = analyze_trigrams(values)

    observed_duplicates = (
        observed["duplicate_trigram_occurrences"]
    )

    observed_repeated_types = (
        observed["repeated_trigram_types"]
    )

    shuffled_duplicates = []
    shuffled_repeated_types = []

    for _ in range(trials):

        shuffled = list(values)
        rng.shuffle(shuffled)

        result = analyze_trigrams(shuffled)

        shuffled_duplicates.append(
            result["duplicate_trigram_occurrences"]
        )

        shuffled_repeated_types.append(
            result["repeated_trigram_types"]
        )

    duplicate_lower = sum(
        value <= observed_duplicates
        for value in shuffled_duplicates
    )

    duplicate_upper = sum(
        value >= observed_duplicates
        for value in shuffled_duplicates
    )

    repeated_lower = sum(
        value <= observed_repeated_types
        for value in shuffled_repeated_types
    )

    repeated_upper = sum(
        value >= observed_repeated_types
        for value in shuffled_repeated_types
    )

    return {
        "trials": trials,
        "random_seed": random_seed,

        "observed_duplicate_occurrences": observed_duplicates,
        "mean_shuffled_duplicate_occurrences": (
            sum(shuffled_duplicates) / trials
        ),
        "minimum_shuffled_duplicate_occurrences": min(
            shuffled_duplicates
        ),
        "maximum_shuffled_duplicate_occurrences": max(
            shuffled_duplicates
        ),

        "duplicate_matches_or_below": duplicate_lower,
        "duplicate_lower_tail_fraction": (
            duplicate_lower + 1
        ) / (trials + 1),

        "duplicate_matches_or_above": duplicate_upper,
        "duplicate_upper_tail_fraction": (
            duplicate_upper + 1
        ) / (trials + 1),

        "observed_repeated_trigram_types": observed_repeated_types,
        "mean_shuffled_repeated_trigram_types": (
            sum(shuffled_repeated_types) / trials
        ),

        "repeated_matches_or_below": repeated_lower,
        "repeated_lower_tail_fraction": (
            repeated_lower + 1
        ) / (trials + 1),

        "repeated_matches_or_above": repeated_upper,
        "repeated_upper_tail_fraction": (
            repeated_upper + 1
        ) / (trials + 1)
    }


# ============================================================
# REPORTING
# ============================================================

def print_trigram_report(label, values):

    result = analyze_trigrams(values)

    print("\n" + "=" * 70)
    print(label)
    print("=" * 70)

    print("Sequence length:", result["sequence_length"])
    print("Trigram count:", result["trigram_count"])
    print("Unique trigrams:", result["unique_trigram_count"])

    print(
        "Repeated trigram types:",
        result["repeated_trigram_types"]
    )

    print(
        "Duplicate trigram occurrences:",
        result["duplicate_trigram_occurrences"]
    )

    print(
        "Maximum trigram frequency:",
        result["maximum_trigram_frequency"]
    )

    print("\nOBSERVED TRIGRAMS")

    for trigram, count in sorted(
        result["trigram_counts"].items()
    ):

        print(
            f"{format_trigram(trigram):>24} : {count}"
        )

    print("\nREPEATED TRIGRAMS")

    if result["repeated_trigrams"]:

        for trigram, count in sorted(
            result["repeated_trigrams"].items()
        ):

            print(
                f"{format_trigram(trigram):>24} : {count}"
            )

    else:
        print("No repeated trigrams.")

    return result


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 67")
    print("TRIGRAM PATTERN ANALYSIS")
    print("=" * 70)

    print("\n[1] TRANSCRIPTION DATA")

    print("Known red symbols:", len(KNOWN_RED))
    print("Known black symbols:", len(KNOWN_BLACK))
    print("Combined known symbols:", len(COMBINED))
    print("Unknown symbols excluded:", 1)

    # ========================================================
    # OBSERVED TRIGRAMS
    # ========================================================

    print("\n[2] RED TRIGRAM ANALYSIS")

    red_analysis = print_trigram_report(
        "RED SECTION",
        KNOWN_RED
    )

    print("\n[3] BLACK TRIGRAM ANALYSIS")

    black_analysis = print_trigram_report(
        "BLACK SECTION",
        KNOWN_BLACK
    )

    print("\n[4] COMBINED TRIGRAM ANALYSIS")

    combined_analysis = print_trigram_report(
        "COMBINED RED + BLACK SEQUENCE",
        COMBINED
    )

    # ========================================================
    # RANDOMIZATION TESTS
    # ========================================================

    print("\n[5] FREQUENCY-PRESERVING RANDOMIZATION")

    random_tests = {}

    sequences = {
        "red": KNOWN_RED,
        "black": KNOWN_BLACK,
        "combined": COMBINED
    }

    for index, (name, values) in enumerate(
        sequences.items()
    ):

        test_seed = RANDOM_SEED + index

        print(f"\n{name.upper()} SHUFFLE TEST")

        result = trigram_shuffle_test(
            values,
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

        "Red trigram count equals 8":
            red_analysis["trigram_count"] == 8,

        "Black trigram count equals 5":
            black_analysis["trigram_count"] == 5,

        "Combined trigram count equals 15":
            combined_analysis["trigram_count"] == 15,

        "Combined count includes two boundary trigrams":
            combined_analysis["trigram_count"]
            == red_analysis["trigram_count"]
            + black_analysis["trigram_count"]
            + 2,

        "All three shuffle tests completed":
            all(
                result["trials"] == SHUFFLE_TRIALS
                for result in random_tests.values()
            ),

        "All lower and upper tail fractions are valid":
            all(
                0 < result["duplicate_lower_tail_fraction"] <= 1
                and 0 < result["duplicate_upper_tail_fraction"] <= 1
                and 0 < result["repeated_lower_tail_fraction"] <= 1
                and 0 < result["repeated_upper_tail_fraction"] <= 1
                for result in random_tests.values()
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
            "Phase 67 validation failed."
        )

    # ========================================================
    # SERIALIZATION
    # ========================================================

    def serialize_analysis(result):

        serialized = {}

        for key, value in result.items():

            if key in (
                "trigram_counts",
                "repeated_trigrams"
            ):

                serialized[key] = {
                    format_trigram(trigram): count
                    for trigram, count in value.items()
                }

            else:
                serialized[key] = value

        return serialized

    report = {
        "phase": 67,
        "title": "Trigram Pattern Analysis",
        "alphabet_modulus": len(GP_ALPHABET),
        "random_seed": RANDOM_SEED,
        "shuffle_trials_per_sequence": SHUFFLE_TRIALS,
        "known_red": KNOWN_RED,
        "known_black": KNOWN_BLACK,
        "combined": COMBINED,
        "unknown_symbols_excluded": 1,

        "observed_analysis": {
            "red": serialize_analysis(red_analysis),
            "black": serialize_analysis(black_analysis),
            "combined": serialize_analysis(combined_analysis)
        },

        "randomization_tests": random_tests,
        "validation": checks,

        "limitations": [
            "Only 17 known symbols are available.",
            "The transcription remains provisional.",
            "The first red symbol is excluded.",
            "The red and black sections are short.",
            "The combined sequence includes two cross-boundary trigrams.",
            "Randomization preserves symbol frequencies but changes order.",
            "Tail fractions are exploratory comparisons, not proof of a cipher.",
            "No historical authenticity or plaintext is established."
        ]
    }

    # ========================================================
    # SAVE JSON
    # ========================================================

    json_path = Path(
        "phase67_trigram_analysis.json"
    )

    txt_path = Path(
        "phase67_trigram_analysis.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    # ========================================================
    # SAVE TEXT REPORT
    # ========================================================

    lines = [
        "ENOCH-29 — PHASE 67",
        "TRIGRAM PATTERN ANALYSIS",
        "=" * 70,
        f"Known red symbols: {len(KNOWN_RED)}",
        f"Known black symbols: {len(KNOWN_BLACK)}",
        f"Combined known symbols: {len(COMBINED)}",
        ""
    ]

    for label, analysis in [
        ("RED", red_analysis),
        ("BLACK", black_analysis),
        ("COMBINED", combined_analysis)
    ]:

        lines.append("=" * 70)
        lines.append(label + " TRIGRAMS")
        lines.append("=" * 70)

        lines.append(
            f"Trigram count: {analysis['trigram_count']}"
        )

        lines.append(
            f"Unique trigrams: {analysis['unique_trigram_count']}"
        )

        lines.append(
            f"Repeated trigram types: {analysis['repeated_trigram_types']}"
        )

        lines.append(
            "Duplicate occurrences: "
            f"{analysis['duplicate_trigram_occurrences']}"
        )

        for trigram, count in sorted(
            analysis["trigram_counts"].items()
        ):

            lines.append(
                f"{format_trigram(trigram)} : {count}"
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
        "Exploratory trigram analysis only.",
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

    print("\nPHASE 67 COMPLETED SUCCESSFULLY.")

    print("=" * 70)


if __name__ == "__main__":
    main()
