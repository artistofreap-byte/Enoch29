
import json
import random
from collections import Counter
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 65
# SYMBOL FREQUENCY & STATISTICAL BASELINE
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
# First red symbol is unknown and deliberately excluded.

RED_VALUES = [
    None, 8, 18, 3, 6, 19, 27, 0, 15, 26, 21
]

BLACK_VALUES = [
    7, 11, 6, 25, 0, 11, 23
]

KNOWN_VALUES = [
    value
    for value in RED_VALUES + BLACK_VALUES
    if value is not None
]


# ============================================================
# FREQUENCY ANALYSIS
# ============================================================

def calculate_frequencies(values):

    counts = Counter(values)

    return {
        GP_ALPHABET[index]: counts.get(index, 0)
        for index in range(MODULUS)
    }


def calculate_index_of_coincidence(values):

    n = len(values)

    if n < 2:
        return None

    counts = Counter(values)

    numerator = sum(
        count * (count - 1)
        for count in counts.values()
    )

    denominator = n * (n - 1)

    return numerator / denominator


def calculate_expected_uniform_ic(modulus, length):

    return 1 / modulus


# ============================================================
# SHUFFLE TEST
# ============================================================

def frequency_preserving_shuffle_test(
    values,
    trials,
    random_seed
):

    rng = random.Random(random_seed)

    observed_ic = calculate_index_of_coincidence(values)

    shuffled_ics = []

    for _ in range(trials):

        shuffled = list(values)
        rng.shuffle(shuffled)

        shuffled_ic = calculate_index_of_coincidence(
            shuffled
        )

        shuffled_ics.append(shuffled_ic)

    mean_ic = sum(shuffled_ics) / trials

    matches_or_exceeds = sum(
        value >= observed_ic
        for value in shuffled_ics
    )

    # Plus-one correction avoids reporting a zero estimate.
    empirical_p = (
        matches_or_exceeds + 1
    ) / (
        trials + 1
    )

    return {
        "trials": trials,
        "random_seed": random_seed,
        "observed_ic": observed_ic,
        "mean_shuffled_ic": mean_ic,
        "minimum_shuffled_ic": min(shuffled_ics),
        "maximum_shuffled_ic": max(shuffled_ics),
        "matches_or_exceeds_observed": matches_or_exceeds,
        "plus_one_empirical_tail_fraction": empirical_p,
        "interpretation": (
            "Exploratory frequency-preserving shuffle comparison. "
            "This is not a test of whether the transcription is "
            "authentic or whether a cipher has been identified."
        )
    }


# ============================================================
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 65")
    print("SYMBOL FREQUENCY & STATISTICAL BASELINE")
    print("=" * 70)

    print("\n[1] TRANSCRIPTION DATA")

    print("Red positions:", len(RED_VALUES))
    print("Black positions:", len(BLACK_VALUES))
    print("Total positions:", len(RED_VALUES) + len(BLACK_VALUES))
    print("Unknown positions:", (RED_VALUES + BLACK_VALUES).count(None))
    print("Known symbols:", len(KNOWN_VALUES))

    # ========================================================
    # FREQUENCY TABLE
    # ========================================================

    print("\n[2] SYMBOL FREQUENCIES")

    frequencies = calculate_frequencies(KNOWN_VALUES)

    for symbol, count in frequencies.items():

        if count > 0:
            percentage = count / len(KNOWN_VALUES) * 100

            print(
                f"{symbol:>4} : {count:>2} "
                f"({percentage:.2f}%)"
            )

    # ========================================================
    # BASIC STATISTICS
    # ========================================================

    observed_ic = calculate_index_of_coincidence(
        KNOWN_VALUES
    )

    expected_uniform_ic = calculate_expected_uniform_ic(
        MODULUS,
        len(KNOWN_VALUES)
    )

    unique_symbols = len(set(KNOWN_VALUES))

    print("\n[3] STATISTICAL MEASUREMENTS")

    print("Known symbol count:", len(KNOWN_VALUES))
    print("Unique symbols:", unique_symbols)
    print("Observed index of coincidence:", observed_ic)
    print("Uniform 29-symbol reference:", expected_uniform_ic)

    # ========================================================
    # RED AND BLACK SEPARATE ANALYSIS
    # ========================================================

    known_red = [
        value for value in RED_VALUES
        if value is not None
    ]

    known_black = [
        value for value in BLACK_VALUES
        if value is not None
    ]

    red_ic = calculate_index_of_coincidence(known_red)
    black_ic = calculate_index_of_coincidence(known_black)

    print("\n[4] RED AND BLACK COMPARISON")

    print("Known red symbols:", len(known_red))
    print("Red index of coincidence:", red_ic)

    print("Known black symbols:", len(known_black))
    print("Black index of coincidence:", black_ic)

    # ========================================================
    # FREQUENCY-PRESERVING RANDOMIZATION
    # ========================================================

    print("\n[5] FREQUENCY-PRESERVING SHUFFLE TEST")

    shuffle_results = frequency_preserving_shuffle_test(
        KNOWN_VALUES,
        SHUFFLE_TRIALS,
        RANDOM_SEED
    )

    print("Shuffle trials:", shuffle_results["trials"])
    print("Random seed:", RANDOM_SEED)

    print(
        "Observed IC:",
        shuffle_results["observed_ic"]
    )

    print(
        "Mean shuffled IC:",
        shuffle_results["mean_shuffled_ic"]
    )

    print(
        "Minimum shuffled IC:",
        shuffle_results["minimum_shuffled_ic"]
    )

    print(
        "Maximum shuffled IC:",
        shuffle_results["maximum_shuffled_ic"]
    )

    print(
        "Shuffles matching or exceeding observed IC:",
        shuffle_results["matches_or_exceeds_observed"]
    )

    print(
        "Plus-one empirical tail fraction:",
        shuffle_results["plus_one_empirical_tail_fraction"]
    )

    # ========================================================
    # VALIDATION
    # ========================================================

    print("\n[6] VALIDATION")

    checks = {
        "Alphabet contains 29 symbols":
            len(GP_ALPHABET) == 29,

        "Original transcription contains 18 positions":
            len(RED_VALUES) + len(BLACK_VALUES) == 18,

        "Exactly one unknown position":
            (RED_VALUES + BLACK_VALUES).count(None) == 1,

        "Seventeen known symbols analyzed":
            len(KNOWN_VALUES) == 17,

        "All known values are valid alphabet indices":
            all(
                isinstance(value, int)
                and 0 <= value < MODULUS
                for value in KNOWN_VALUES
            ),

        "Frequency counts total 17":
            sum(frequencies.values()) == 17,

        "Observed IC is valid":
            observed_ic is not None
            and 0 <= observed_ic <= 1,

        "Shuffle test completed 10000 trials":
            len(
                [
                    shuffle_results["trials"]
                ]
            ) == 1
            and shuffle_results["trials"] == 10000,

        "Shuffle comparison produced valid empirical fraction":
            0 < shuffle_results[
                "plus_one_empirical_tail_fraction"
            ] <= 1
    }

    for description, passed in checks.items():

        print(
            ("PASS" if passed else "FAIL")
            + ": "
            + description
        )

    if not all(checks.values()):

        raise RuntimeError(
            "Phase 65 validation failed."
        )

    # ========================================================
    # SAVE JSON REPORT
    # ========================================================

    report = {
        "phase": 65,
        "title": "Symbol Frequency and Statistical Baseline",
        "alphabet_modulus": MODULUS,
        "red_values": RED_VALUES,
        "black_values": BLACK_VALUES,
        "known_values": KNOWN_VALUES,
        "known_symbol_count": len(KNOWN_VALUES),
        "unknown_symbol_count": 1,
        "frequencies": frequencies,
        "unique_symbols": unique_symbols,
        "observed_index_of_coincidence": observed_ic,
        "uniform_29_symbol_reference": expected_uniform_ic,
        "red_index_of_coincidence": red_ic,
        "black_index_of_coincidence": black_ic,
        "shuffle_test": shuffle_results,
        "validation": checks,
        "limitations": [
            "Only 17 known symbols are available.",
            "The transcription remains provisional.",
            "The first red symbol is excluded.",
            "The uniform reference is not a language model.",
            "Frequency-preserving shuffles test ordering, not transcription authenticity.",
            "The empirical tail fraction is exploratory, not proof of a cipher."
        ]
    }

    json_path = Path(
        "phase65_symbol_frequency_analysis.json"
    )

    txt_path = Path(
        "phase65_symbol_frequency_analysis.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    # ========================================================
    # SAVE TEXT REPORT
    # ========================================================

    lines = [
        "ENOCH-29 — PHASE 65",
        "SYMBOL FREQUENCY & STATISTICAL BASELINE",
        "=" * 70,
        f"Known symbols: {len(KNOWN_VALUES)}",
        f"Unknown symbols: 1",
        f"Unique symbols: {unique_symbols}",
        f"Observed IC: {observed_ic}",
        f"Uniform reference IC: {expected_uniform_ic}",
        "",
        "SYMBOL FREQUENCIES"
    ]

    for symbol, count in frequencies.items():

        if count > 0:
            percentage = count / len(KNOWN_VALUES) * 100

            lines.append(
                f"{symbol}: {count} ({percentage:.2f}%)"
            )

    lines.extend([
        "",
        "RED AND BLACK COMPARISON",
        f"Red IC: {red_ic}",
        f"Black IC: {black_ic}",
        "",
        "SHUFFLE TEST",
        f"Trials: {shuffle_results['trials']}",
        f"Mean shuffled IC: {shuffle_results['mean_shuffled_ic']}",
        f"Observed IC: {shuffle_results['observed_ic']}",
        f"Matches or exceeds: {shuffle_results['matches_or_exceeds_observed']}",
        f"Plus-one empirical tail fraction: {shuffle_results['plus_one_empirical_tail_fraction']}",
        "",
        "VALIDATION"
    ])

    for description, passed in checks.items():

        lines.append(
            ("PASS" if passed else "FAIL")
            + ": "
            + description
        )

    lines.extend([
        "",
        "INTERPRETATION",
        "Exploratory statistical baseline only.",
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

    print("\nPHASE 65 COMPLETED SUCCESSFULLY.")

    print("=" * 70)


if __name__ == "__main__":
    main()
