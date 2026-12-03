
"""
PHASE 78 — HILL CIPHER MATRIX DECRYPTION

Researcher: Tiffany J. Mathias Bowman

Tests:
- Exhaustive invertible 2x2 matrices modulo 29
- Reproducible sampled 3x3 matrices modulo 29
- Red, black, and combined sequences
- Alphabet-index representation
- Prime-value-modulo-29 representation
- Forward and reverse directions
- Every possible block alignment

Unknown symbols remain unknown.

Candidate rankings are exploratory only.
No candidate is automatically declared a decryption.
"""

import json
import math
import random
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter


# ============================================================
# CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent

INPUT_FILE = ROOT / "phase75_dual_system_decoding.json"

JSON_OUTPUT = ROOT / "phase78_hill_matrix_decryption.json"
TXT_OUTPUT = ROOT / "phase78_hill_matrix_decryption.txt"

MOD = 29

# Reproducible random sample for 3x3 matrices.
RANDOM_SEED = 782026
THREE_BY_THREE_SAMPLE_SIZE = 10000

TOP_RESULTS_PER_TEST = 20

# Keep the complete unknown position outside matrix operations.
# This avoids inventing a numerical value for it.


# ============================================================
# LOAD PHASE 75
# ============================================================

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        "Phase 75 JSON not found. Run Phase 75 first."
    )

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    phase75 = json.load(file)

if phase75.get("phase") != 75:
    raise ValueError("Invalid Phase 75 input.")

if not phase75.get("all_validations_passed", False):
    raise ValueError("Phase 75 validations must pass.")


# ============================================================
# ALPHABET
# ============================================================

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)


# ============================================================
# LOAD SEQUENCES
# ============================================================

numerical = phase75["numerical_values"]

SYSTEMS = {
    "alphabet_indices": {
        "red": numerical["red_alphabet_indices"],
        "black": numerical["black_alphabet_indices"],
    },
    "prime_values_mod29": {
        "red": numerical["red_prime_values_mod29"],
        "black": numerical["black_prime_values_mod29"],
    },
}

for system in SYSTEMS.values():
    system["combined"] = system["red"] + system["black"]

SEQUENCE_NAMES = ("red", "black", "combined")


# ============================================================
# MATRIX MATHEMATICS
# ============================================================

def determinant_2(matrix):
    a, b = matrix[0]
    c, d = matrix[1]
    return (a * d - b * c) % MOD


def inverse_2(matrix):
    """Return inverse of a 2x2 matrix modulo 29."""
    a, b = matrix[0]
    c, d = matrix[1]

    det = determinant_2(matrix)

    if det == 0:
        return None

    inv_det = pow(det, -1, MOD)

    return [
        [(d * inv_det) % MOD, (-b * inv_det) % MOD],
        [(-c * inv_det) % MOD, (a * inv_det) % MOD],
    ]


def inverse_matrix(matrix):
    """Gauss-Jordan inverse for a square matrix modulo 29."""
    n = len(matrix)

    augmented = [
        [value % MOD for value in row]
        + [1 if i == j else 0 for j in range(n)]
        for i, row in enumerate(matrix)
    ]

    for column in range(n):

        pivot = None

        for row in range(column, n):
            if augmented[row][column] % MOD != 0:
                pivot = row
                break

        if pivot is None:
            return None

        augmented[column], augmented[pivot] = (
            augmented[pivot],
            augmented[column]
        )

        pivot_value = augmented[column][column] % MOD
        inverse_pivot = pow(pivot_value, -1, MOD)

        augmented[column] = [
            (value * inverse_pivot) % MOD
            for value in augmented[column]
        ]

        for row in range(n):

            if row == column:
                continue

            factor = augmented[row][column] % MOD

            augmented[row] = [
                (
                    augmented[row][i]
                    - factor * augmented[column][i]
                ) % MOD
                for i in range(2 * n)
            ]

    return [row[n:] for row in augmented]


def multiply_matrix_vector(matrix, vector):
    return [
        sum(
            matrix[row][column] * vector[column]
            for column in range(len(vector))
        ) % MOD
        for row in range(len(matrix))
    ]


def decrypt_blocks(values, inverse, size, alignment):
    """
    Decrypt complete blocks.

    Values before the selected alignment and any incomplete
    trailing block are retained unchanged.

    This makes alignment assumptions explicit.
    """
    result = list(values)

    start = alignment
    usable_length = ((len(values) - start) // size) * size
    end = start + usable_length

    for position in range(start, end, size):

        block = values[position:position + size]

        decrypted = multiply_matrix_vector(
            inverse,
            block
        )

        result[position:position + size] = decrypted

    return result


# ============================================================
# CANDIDATE SCORING
# ============================================================

# A simple English letter-frequency comparison.
# It is only a rough ranking aid, especially for short sequences.

ENGLISH_FREQUENCIES = {
    "A": 8.17, "B": 1.49, "C": 2.78, "D": 4.25,
    "E": 12.70, "F": 2.23, "G": 2.02, "H": 6.09,
    "I": 6.97, "J": 0.15, "K": 0.77, "L": 4.03,
    "M": 2.41, "N": 6.75, "O": 7.51, "P": 1.93,
    "Q": 0.10, "R": 5.99, "S": 6.33, "T": 9.06,
    "U": 2.76, "V": 0.98, "W": 2.36, "X": 0.15,
    "Y": 1.97, "Z": 0.07,
}


def rough_language_score(values):
    """
    Lower chi-square score means closer to broad English
    letter frequencies. This is not a reliable decoder.
    """
    known = [value for value in values if value is not None]

    if not known:
        return float("inf")

    text = "".join(GP_ALPHABET[value] for value in known)

    letters = [character for character in text if character.isalpha()]

    if not letters:
        return float("inf")

    counts = Counter(letters)
    total = len(letters)

    score = 0.0

    for letter, percentage in ENGLISH_FREQUENCIES.items():

        expected = total * percentage / 100
        observed = counts.get(letter, 0)

        if expected > 0:
            score += ((observed - expected) ** 2) / expected

    return score


def labels(values):
    return [
        "[UNKNOWN]" if value is None else GP_ALPHABET[value]
        for value in values
    ]


# ============================================================
# MATRIX GENERATORS
# ============================================================

def generate_all_2x2():
    """Generate every invertible 2x2 matrix modulo 29."""
    for a in range(MOD):
        for b in range(MOD):
            for c in range(MOD):
                for d in range(MOD):

                    matrix = [
                        [a, b],
                        [c, d],
                    ]

                    if determinant_2(matrix) != 0:
                        yield matrix


def generate_sample_3x3(sample_size, seed):
    """Generate a deterministic sample of invertible 3x3 matrices."""
    rng = random.Random(seed)

    found = set()

    while len(found) < sample_size:

        matrix = tuple(
            tuple(rng.randrange(MOD) for _ in range(3))
            for _ in range(3)
        )

        if matrix in found:
            continue

        if inverse_matrix(matrix) is not None:
            found.add(matrix)
            yield [list(row) for row in matrix]


# ============================================================
# TEST ONE MATRIX SIZE
# ============================================================

def run_matrix_search(size, matrix_generator, streams):
    """
    Test matrices against all streams and alignments.
    Retain top-ranked candidates per stream.
    """

    summaries = {}

    for stream in streams:

        key = (
            stream["system"],
            stream["sequence"],
            stream["direction"],
        )

        summaries[key] = {
            "tested_matrices": 0,
            "invertible_matrices": 0,
            "alignments_tested": 0,
            "top_results": [],
        }

    matrix_count = 0

    for matrix in matrix_generator:

        matrix_count += 1

        inverse = (
            inverse_2(matrix)
            if size == 2
            else inverse_matrix(matrix)
        )

        if inverse is None:
            continue

        for stream in streams:

            key = (
                stream["system"],
                stream["sequence"],
                stream["direction"],
            )

            summary = summaries[key]

            summary["tested_matrices"] += 1

            values = stream["values"]

            for alignment in range(size):

                output = decrypt_blocks(
                    values,
                    inverse,
                    size,
                    alignment
                )

                score = rough_language_score(output)

                summary["alignments_tested"] += 1

                candidate = {
                    "matrix": matrix,
                    "inverse_matrix": inverse,
                    "alignment": alignment,
                    "score": score,
                    "output_values": output,
                    "output_labels": labels(output),
                }

                top = summary["top_results"]

                top.append(candidate)
                top.sort(key=lambda item: item["score"])

                if len(top) > TOP_RESULTS_PER_TEST:
                    top.pop()

    return {
        "matrix_generator_count": matrix_count,
        "stream_results": summaries,
    }


# ============================================================
# PREPARE STREAMS
# ============================================================

streams = []

for system_name, sequences in SYSTEMS.items():

    for sequence_name in SEQUENCE_NAMES:

        original = sequences[sequence_name]

        # The leading unknown is retained as a marker.
        # Matrix operations run only on known numerical values.
        known_values = [
            value for value in original
            if value is not None
        ]

        unknown_prefix = len(original) - len(known_values)

        for direction in ("forward", "reverse"):

            working = (
                known_values
                if direction == "forward"
                else list(reversed(known_values))
            )

            streams.append({
                "system": system_name,
                "sequence": sequence_name,
                "direction": direction,
                "unknown_prefix_count": unknown_prefix,
                "values": working,
            })


# ============================================================
# RUN 2x2 EXHAUSTIVE SEARCH
# ============================================================

print("Starting exhaustive 2x2 matrix search...")

results_2x2 = run_matrix_search(
    2,
    generate_all_2x2(),
    streams
)


# ============================================================
# RUN 3x3 SAMPLED SEARCH
# ============================================================

print("Starting sampled 3x3 matrix search...")

results_3x3 = run_matrix_search(
    3,
    generate_sample_3x3(
        THREE_BY_THREE_SAMPLE_SIZE,
        RANDOM_SEED
    ),
    streams
)


# ============================================================
# VALIDATION
# ============================================================

expected_2x2 = (
    (MOD ** 2 - 1) * (MOD ** 2 - MOD)
)

expected_3x3_sample = THREE_BY_THREE_SAMPLE_SIZE

validation = {
    "phase75_input_valid": (
        phase75.get("all_validations_passed") is True
    ),

    "two_numerical_systems_loaded": len(SYSTEMS) == 2,

    "six_sequence_types_loaded": len(SEQUENCE_NAMES) == 3,

    "twelve_streams_created": len(streams) == 12,

    "unknown_red_symbol_not_assigned": (
        numerical["red_alphabet_indices"][0] is None
        and numerical["red_prime_values_mod29"][0] is None
    ),

    "all_2x2_matrices_tested": (
        results_2x2["matrix_generator_count"] == expected_2x2
    ),

    "all_2x2_matrices_invertible": all(
        item["tested_matrices"] == expected_2x2
        for item in results_2x2["stream_results"].values()
    ),

    "3x3_sample_count_correct": (
        results_3x3["matrix_generator_count"]
        == expected_3x3_sample
    ),

    "all_3x3_sampled_matrices_invertible": all(
        item["tested_matrices"] == expected_3x3_sample
        for item in results_3x3["stream_results"].values()
    ),

    "2x2_top_results_saved": all(
        len(item["top_results"]) == TOP_RESULTS_PER_TEST
        for item in results_2x2["stream_results"].values()
    ),

    "3x3_top_results_saved": all(
        len(item["top_results"]) == TOP_RESULTS_PER_TEST
        for item in results_3x3["stream_results"].values()
    ),
}

all_passed = all(validation.values())


# ============================================================
# SERIALIZE RESULTS
# ============================================================

def convert_keys(data):
    """Convert tuple dictionary keys into readable strings."""
    output = {}

    for key, value in data.items():

        if isinstance(key, tuple):
            readable_key = "|".join(str(part) for part in key)
        else:
            readable_key = str(key)

        output[readable_key] = value

    return output


def prepare_search_results(search_results):
    return {
        "matrix_generator_count": search_results["matrix_generator_count"],
        "stream_results": convert_keys(
            search_results["stream_results"]
        ),
    }


results = {
    "phase": 78,
    "title": "Hill Cipher Matrix Decryption",
    "researcher": "Tiffany J. Mathias Bowman",
    "created_utc": datetime.now(timezone.utc).isoformat(),

    "modulus": MOD,
    "input_file": INPUT_FILE.name,

    "methodology": {
        "2x2": {
            "search_type": "exhaustive",
            "expected_invertible_matrices": expected_2x2,
        },
        "3x3": {
            "search_type": "deterministic random sample",
            "sample_size": THREE_BY_THREE_SAMPLE_SIZE,
            "random_seed": RANDOM_SEED,
        },
        "sequences": list(SEQUENCE_NAMES),
        "systems": list(SYSTEMS.keys()),
        "directions": ["forward", "reverse"],
        "alignments": "all block offsets",
        "unknown_handling": (
            "Unknown symbol retained as marker; known values "
            "analyzed separately."
        ),
    },

    "results_2x2": prepare_search_results(results_2x2),

    "results_3x3": prepare_search_results(results_3x3),

    "validation": validation,
    "all_validations_passed": all_passed,

    "interpretation": {
        "language_score": (
            "Rough letter-frequency chi-square. "
            "Not reliable proof of plaintext, especially "
            "for short sequences."
        ),
        "automatic_decryption_claim": False,
        "historical_hill_cipher_claim": False,
        "note": (
            "2x2 matrices were exhaustively searched. "
            "3x3 matrices were sampled, not exhaustively searched. "
            "Candidate rankings are exploratory."
        ),
    },
}


# ============================================================
# SAVE JSON
# ============================================================

with open(JSON_OUTPUT, "w", encoding="utf-8") as file:
    json.dump(
        results,
        file,
        indent=4,
        ensure_ascii=False
    )


# ============================================================
# TEXT REPORT
# ============================================================

report = []

report.append("=" * 70)
report.append("PHASE 78 — HILL CIPHER MATRIX DECRYPTION")
report.append("=" * 70)

report.append("")
report.append("RESEARCHER: Tiffany J. Mathias Bowman")
report.append(f"MODULUS: {MOD}")

report.append("")
report.append("2x2 MATRIX SEARCH")
report.append("Type: Exhaustive")
report.append(f"Invertible matrices: {expected_2x2}")

report.append("")
report.append("3x3 MATRIX SEARCH")
report.append("Type: Deterministic random sample")
report.append(f"Sample size: {THREE_BY_THREE_SAMPLE_SIZE}")
report.append(f"Random seed: {RANDOM_SEED}")

for size_name, search in (
    ("2x2", results_2x2),
    ("3x3", results_3x3),
):

    report.append("")
    report.append(f"{size_name} TOP CANDIDATES")
    report.append("-" * 70)

    for key, summary in search["stream_results"].items():

        report.append("")
        report.append(key)

        report.append(
            f"Matrices tested: {summary['tested_matrices']}"
        )

        report.append(
            f"Alignments tested: {summary['alignments_tested']}"
        )

        for rank, candidate in enumerate(
            summary["top_results"][:TOP_RESULTS_PER_TEST],
            start=1
        ):

            report.append(
                f"Rank {rank}: "
                f"score={candidate['score']:.4f}, "
                f"alignment={candidate['alignment']}, "
                f"matrix={candidate['matrix']}, "
                f"output={' '.join(candidate['output_labels'])}"
            )

report.append("")
report.append("VALIDATION")
report.append("-" * 70)

for name, passed in validation.items():
    report.append(
        f"{'PASS' if passed else 'FAIL'}: {name}"
    )

report.append("")
report.append(
    "NOTE: Candidate scores are exploratory, not proof of decryption."
)

report.append("")
report.append("FILES CREATED")
report.append(JSON_OUTPUT.name)
report.append(TXT_OUTPUT.name)

report.append("")
report.append("=" * 70)

report.append(
    "PHASE 78 COMPLETED — ALL VALIDATIONS PASSED."
    if all_passed
    else "PHASE 78 COMPLETED WITH VALIDATION FAILURES."
)

report.append("=" * 70)

with open(TXT_OUTPUT, "w", encoding="utf-8") as file:
    file.write("\n".join(report))


# ============================================================
# TERMINAL OUTPUT
# ============================================================

print("=" * 70)
print("PHASE 78 — HILL CIPHER MATRIX DECRYPTION")
print("=" * 70)

print("\n2x2 INVERTIBLE MATRICES")
print(results_2x2["matrix_generator_count"])

print("\n3x3 SAMPLED MATRICES")
print(results_3x3["matrix_generator_count"])

print("\nSTREAMS TESTED")
print(len(streams))

print("\nVALIDATION RESULTS")

for name, passed in validation.items():
    print(f"{'PASS' if passed else 'FAIL'}: {name}")

print("\nFILES CREATED")
print(JSON_OUTPUT.name)
print(TXT_OUTPUT.name)

print("\n" + "=" * 70)

if all_passed:
    print("PHASE 78 COMPLETED — ALL VALIDATIONS PASSED.")
else:
    print("PHASE 78 COMPLETED WITH VALIDATION FAILURES.")

print("=" * 70)
