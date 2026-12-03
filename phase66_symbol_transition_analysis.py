
import json
import random
from collections import Counter
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 66
# SYMBOL TRANSITION & SEQUENCE STRUCTURE ANALYSIS
# ============================================================

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)

RANDOM_SEED = 20261130
SHUFFLE_TRIALS = 10000

# Provisional transcription, encoded using zero-based GP values.
# Unknown red symbol 1 remains excluded.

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
# TRANSITION ANALYSIS
# ============================================================

def get_transitions(values):
    """Return ordered adjacent-symbol pairs."""

    return [
        (values[i], values[i + 1])
        for i in range(len(values) - 1)
    ]


def analyze_transitions(values):

    transitions = get_transitions(values)
    counts = Counter(transitions)

    repeated_pairs = {
        pair: count
        for pair, count in counts.items()
        if count > 1
    }

    duplicate_occurrences = sum(
        count - 1
        for count in counts.values()
        if count > 1
    )

    return {
        "sequence_length": len(values),
        "transition_count": len(transitions),
        "unique_transition_count": len(counts),
        "repeated_pair_count": len(repeated_pairs),
        "duplicate_transition_occurrences": duplicate_occurrences,
        "maximum_pair_frequency": max(counts.values(), default=0),
        "transition_counts": counts,
        "repeated_pairs": repeated_pairs
    }


def format_pair(pair):
    return (
        GP_ALPHABET[pair[0]]
        + " -> "
        + GP_ALPHABET[pair[1]]
    )


# ============================================================
# RANDOMIZATION TEST
# ============================================================

def transition_shuffle_test(
    values,
    trials,
    random_seed
):
    """
    Shuffle the same symbols while preserving their frequencies.

    Compare the observed number of duplicate adjacent pairs
    against the randomized sequences.
    """

    rng = random.Random(random_seed)

    observed = analyze_transitions(values)

    observed_duplicates = (
        observed["duplicate_transition_occurrences"]
    )

    observed_repeated_pairs = (
        observed["repeated_pair_count"]
    )

    shuffled_duplicate_counts = []
    shuffled_repeated_pair_counts = []

    for _ in range(trials):

        shuffled = list(values)
        rng.shuffle(shuffled)

        result = analyze_transitions(shuffled)

        shuffled_duplicate_counts.append(
            result["duplicate_transition_occurrences"]
        )

        shuffled_repeated_pair_counts.append(
            result["repeated_pair_count"]
        )

    duplicate_matches = sum(
        value >= observed_duplicates
        for value in shuffled_duplicate_counts
    )

    repeated_pair_matches = sum(
        value >= observed_repeated_pairs
        for value in shuffled_repeated_pair_counts
    )

    return {
        "trials": trials,
        "random_seed": random_seed,
        "observed_duplicate_occurrences": observed_duplicates,
        "mean_shuffled_duplicate_occurrences": (
            sum(shuffled_duplicate_counts) / trials
        ),
        "minimum_shuffled_duplicate_occurrences": min(
            shuffled_duplicate_counts
        ),
        "maximum_shuffled_duplicate_occurrences": max(
            shuffled_duplicate_counts
        ),
        "duplicate_matches_or_exceeds": duplicate_matches,
        "duplicate_plus_one_tail_fraction": (
            duplicate_matches + 1
        ) / (trials + 1),
        "observed_repeated_pair_count": observed_repeated_pairs,
        "mean_shuffled_repeated_pair_count": (
            sum(shuffled_repeated_pair_counts) / trials
        ),
        "repeated_pair_matches_or_exceeds": repeated_pair_matches,
        "repeated_pair_plus_one_tail_fraction": (
            repeated_pair_matches + 1
        ) / (trials + 1)
    }


# ============================================================
# REPORTING
# ============================================================

def print_transition_report(label, values):

    result = analyze_transitions(values)

    print("\n" + "=" * 65)
    print(label)
    print("=" * 65)

    print("Sequence length:", result["sequence_length"])
    print("Adjacent transitions:", result["transition_count"])
    print("Unique transitions:", result["unique_transition_count"])
    print("Repeated pair types:", result["repeated_pair_count"])

    print(
        "Duplicate transition occurrences:",
        result["duplicate_transition_occurrences"]
    )

    print(
        "Maximum frequency of one pair:",
        result["maximum_pair_frequency"]
    )

    print("\nOBSERVED TRANSITIONS")

    for pair, count in sorted(
        result["transition_counts"].items()
    ):

        print(
            f"{format_pair(pair):>12} : {count}"
        )

    print("\nREPEATED PAIRS")

    if result["repeated_pairs"]:

        for pair, count in sorted(
            result["repeated_pairs"].items()
        ):

            print(
                f"{format_pair(pair):>12} : {count}"
            )

    else:
        print("No repeated adjacent pairs.")

    return result


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 66")
    print("SYMBOL TRANSITION & SEQUENCE STRUCTURE ANALYSIS")
    print("=" * 70)

    print("\n[1] TRANSCRIPTION DATA")

    print("Known red symbols:", len(KNOWN_RED))
    print("Known black symbols:", len(KNOWN_BLACK))
    print("Combined known symbols:", len(COMBINED))
    print("Unknown symbols excluded:", 1)

    # ========================================================
    # OBSERVED TRANSITIONS
    # ========================================================

    print("\n[2] RED SECTION ANALYSIS")

    red_analysis = print_transition_report(
        "RED SECTION",
        KNOWN_RED
    )

    print("\n[3] BLACK SECTION ANALYSIS")

    black_analysis = print_transition_report(
        "BLACK SECTION",
        KNOWN_BLACK
    )

    print("\n[4] COMBINED SEQUENCE ANALYSIS")

    combined_analysis = print_transition_report(
        "COMBINED RED + BLACK SEQUENCE",
        COMBINED
    )

    # ========================================================
    # RANDOMIZED COMPARISON
    # ========================================================

    print("\n[5] FREQUENCY-PRESERVING RANDOMIZATION")

    random_tests = {}

    test_sequences = {
        "red": KNOWN_RED,
        "black": KNOWN_BLACK,
        "combined": COMBINED
    }

    for index, (name, values) in enumerate(
        test_sequences.items()
    ):

        test_seed = RANDOM_SEED + index

        print(f"\n{name.upper()} SHUFFLE TEST")

        test_result = transition_shuffle_test(
            values,
            SHUFFLE_TRIALS,
            test_seed
        )

        random_tests[name] = test_result

        print("Trials:", test_result["trials"])

        print(
            "Observed duplicate occurrences:",
            test_result["observed_duplicate_occurrences"]
        )

        print(
            "Mean shuffled duplicate occurrences:",
            test_result["mean_shuffled_duplicate_occurrences"]
        )

        print(
            "Minimum shuffled duplicate occurrences:",
            test_result["minimum_shuffled_duplicate_occurrences"]
        )

        print(
            "Maximum shuffled duplicate occurrences:",
            test_result["maximum_shuffled_duplicate_occurrences"]
        )

        print(
            "Duplicate matches or exceeds:",
            test_result["duplicate_matches_or_exceeds"]
        )

        print(
            "Duplicate plus-one tail fraction:",
            test_result["duplicate_plus_one_tail_fraction"]
        )

        print(
            "Observed repeated pair types:",
            test_result["observed_repeated_pair_count"]
        )

        print(
            "Mean shuffled repeated pair types:",
            test_result["mean_shuffled_repeated_pair_count"]
        )

        print(
            "Repeated-pair plus-one tail fraction:",
            test_result["repeated_pair_plus_one_tail_fraction"]
        )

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

        "Red transition count equals 9":
            red_analysis["transition_count"] == 9,

        "Black transition count equals 6":
            black_analysis["transition_count"] == 6,

        "Combined transition count equals 16":
            combined_analysis["transition_count"] == 16,

        "Combined transitions include the red-black boundary":
            combined_analysis["transition_count"]
            == red_analysis["transition_count"]
            + black_analysis["transition_count"]
            + 1,

        "All three shuffle tests completed":
            all(
                result["trials"] == SHUFFLE_TRIALS
                for result in random_tests.values()
            ),

        "Randomization results contain valid tail fractions":
            all(
                0 < result["duplicate_plus_one_tail_fraction"] <= 1
                and 0 < result["repeated_pair_plus_one_tail_fraction"] <= 1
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
            "Phase 66 validation failed."
        )

    # ========================================================
    # SERIALIZE RESULTS
    # ========================================================

    def serialize_analysis(result):

        return {
            key: (
                {
                    format_pair(pair): count
                    for pair, count in value.items()
                }
                if key in ("transition_counts", "repeated_pairs")
                else value
            )
            for key, value in result.items()
        }

    report = {
        "phase": 66,
        "title": "Symbol Transition and Sequence Structure Analysis",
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
            "Red and black sections are short.",
            "The combined sequence includes one red-to-black boundary.",
            "Shuffle comparisons preserve symbol frequencies but randomize order.",
            "The tests are exploratory and do not establish plaintext or historical authenticity."
        ]
    }

    json_path = Path(
        "phase66_symbol_transition_analysis.json"
    )

    txt_path = Path(
        "phase66_symbol_transition_analysis.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    # ========================================================
    # TEXT REPORT
    # ========================================================

    lines = [
        "ENOCH-29 — PHASE 66",
        "SYMBOL TRANSITION & SEQUENCE STRUCTURE ANALYSIS",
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

        lines.append("=" * 65)
        lines.append(label + " TRANSITIONS")
        lines.append("=" * 65)

        lines.append(
            f"Transition count: {analysis['transition_count']}"
        )

        lines.append(
            f"Unique transitions: {analysis['unique_transition_count']}"
        )

        lines.append(
            f"Repeated pair types: {analysis['repeated_pair_count']}"
        )

        lines.append(
            "Duplicate occurrences: "
            f"{analysis['duplicate_transition_occurrences']}"
        )

        for pair, count in sorted(
            analysis["transition_counts"].items()
        ):

            lines.append(
                f"{format_pair(pair)} : {count}"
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
        "Exploratory sequence analysis only.",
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

    print("\nPHASE 66 COMPLETED SUCCESSFULLY.")

    print("=" * 70)


if __name__ == "__main__":
    main()
