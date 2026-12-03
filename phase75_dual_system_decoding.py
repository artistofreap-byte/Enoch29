
"""
PHASE 75 — DUAL-SYSTEM DECODING ANALYSIS
Researcher: Tiffany J. Mathias Bowman

Compares:
1. Gematria Primus alphabet indices
2. Gematria Primus prime values
3. Gematria Primus prime values modulo 29

Tests:
- Red sequence
- Black sequence
- Combined sequence
- Forward and reverse directions
- All 29 Caesar shifts
- Atbash

Unknown symbols remain unknown.
No plaintext is assumed or automatically selected.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent

JSON_OUTPUT = PROJECT_DIR / "phase75_dual_system_decoding.json"
TXT_OUTPUT = PROJECT_DIR / "phase75_dual_system_decoding.txt"

MODULUS = 29


# ============================================================
# GEMATRIA PRIMUS ALPHABET
# ============================================================

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)

TOKEN_TO_INDEX = {
    token: index
    for index, token in enumerate(GP_ALPHABET)
}


# ============================================================
# GEMATRIA PRIMUS PRIME VALUES
# ============================================================

PRIME_VALUES = {
    "F": 2,
    "U": 3,
    "TH": 5,
    "O": 7,
    "R": 11,
    "C": 13,
    "G": 17,
    "W": 19,
    "H": 23,
    "N": 29,
    "I": 31,
    "J": 37,
    "EO": 41,
    "P": 43,
    "X": 47,
    "S": 53,
    "T": 59,
    "B": 61,
    "E": 67,
    "M": 71,
    "L": 73,
    "NG": 79,
    "OE": 83,
    "D": 89,
    "A": 97,
    "AE": 101,
    "Y": 103,
    "IA": 107,
    "EA": 109,
}


# ============================================================
# PHASE 60 MASTER TRANSCRIPTION
# ============================================================

# Red Symbol 1 remains unknown.
# IA/IO, S/Z, and NG/ING retain the selected working
# normalizations for this numerical experiment.

RED_TOKENS = [
    None,
    "H",
    "E",
    "O",
    "G",
    "M",
    "IA",
    "F",
    "S",
    "Y",
    "NG",
]

BLACK_TOKENS = [
    "W",
    "J",
    "G",
    "AE",
    "F",
    "J",
    "OE",
]


# ============================================================
# NUMERICAL CONVERSION
# ============================================================

def convert_to_indices(tokens):
    """Convert tokens to zero-based alphabet indices."""
    result = []

    for token in tokens:
        if token is None:
            result.append(None)
        else:
            result.append(TOKEN_TO_INDEX[token])

    return result


def convert_to_primes(tokens):
    """Convert tokens to Gematria Primus prime values."""
    result = []

    for token in tokens:
        if token is None:
            result.append(None)
        else:
            result.append(PRIME_VALUES[token])

    return result


def convert_to_prime_mod29(tokens):
    """Convert prime values to residues modulo 29."""
    result = []

    for token in tokens:
        if token is None:
            result.append(None)
        else:
            result.append(PRIME_VALUES[token] % MODULUS)

    return result


# ============================================================
# CIPHER TRANSFORMATIONS
# ============================================================

def caesar_decrypt(values, shift):
    """
    Apply a Caesar subtraction modulo 29.

    Unknown positions remain None.
    """
    result = []

    for value in values:
        if value is None:
            result.append(None)
        else:
            result.append((value - shift) % MODULUS)

    return result


def atbash_transform(values):
    """
    Apply Atbash using the 29-symbol index space.

    Unknown positions remain None.
    """
    result = []

    for value in values:
        if value is None:
            result.append(None)
        else:
            result.append((MODULUS - 1 - value) % MODULUS)

    return result


def reverse_sequence(values):
    """Reverse a sequence without changing its values."""
    return list(reversed(values))


# ============================================================
# TOKEN LABEL CONVERSION
# ============================================================

def values_to_labels(values):
    """Convert numerical results back to alphabet labels."""
    result = []

    for value in values:
        if value is None:
            result.append("[UNKNOWN]")
        else:
            result.append(GP_ALPHABET[value])

    return result


# ============================================================
# BUILD NUMERICAL SYSTEMS
# ============================================================

RED_INDEX = convert_to_indices(RED_TOKENS)
BLACK_INDEX = convert_to_indices(BLACK_TOKENS)

RED_PRIME = convert_to_primes(RED_TOKENS)
BLACK_PRIME = convert_to_primes(BLACK_TOKENS)

RED_PRIME_MOD29 = convert_to_prime_mod29(RED_TOKENS)
BLACK_PRIME_MOD29 = convert_to_prime_mod29(BLACK_TOKENS)


SYSTEMS = {
    "alphabet_indices": {
        "red": RED_INDEX,
        "black": BLACK_INDEX,
    },
    "prime_values": {
        "red": RED_PRIME,
        "black": BLACK_PRIME,
    },
    "prime_values_mod29": {
        "red": RED_PRIME_MOD29,
        "black": BLACK_PRIME_MOD29,
    },
}


# ============================================================
# GENERATE ALL CANDIDATES
# ============================================================

candidates = []


for system_name, sequences in SYSTEMS.items():

    red = sequences["red"]
    black = sequences["black"]

    combined = red + black

    sequence_sets = {
        "red": red,
        "black": black,
        "combined": combined,
    }

    for sequence_name, original_values in sequence_sets.items():

        for direction in ("forward", "reverse"):

            if direction == "forward":
                working_values = list(original_values)
            else:
                working_values = reverse_sequence(original_values)

            # Test all 29 Caesar shifts.
            for shift in range(MODULUS):

                transformed = caesar_decrypt(
                    working_values,
                    shift
                )

                candidates.append({
                    "system": system_name,
                    "sequence": sequence_name,
                    "direction": direction,
                    "method": "caesar",
                    "shift": shift,
                    "input_values": working_values,
                    "output_values": transformed,
                    "output_labels": values_to_labels(transformed),
                })

            # Test Atbash.
            transformed = atbash_transform(working_values)

            candidates.append({
                "system": system_name,
                "sequence": sequence_name,
                "direction": direction,
                "method": "atbash",
                "shift": None,
                "input_values": working_values,
                "output_values": transformed,
                "output_labels": values_to_labels(transformed),
            })


# ============================================================
# VALIDATION
# ============================================================

expected_red_prime = [
    None, 23, 67, 7, 17, 71, 107, 2, 53, 103, 79
]

expected_black_prime = [
    19, 37, 17, 101, 2, 37, 83
]

expected_red_prime_mod29 = [
    None, 23, 9, 7, 17, 13, 20, 2, 24, 16, 21
]

expected_black_prime_mod29 = [
    19, 8, 17, 14, 2, 8, 25
]

expected_candidate_count = (
    3 * 3 * 2 * (MODULUS + 1)
)

validation = {
    "red_token_count_correct": len(RED_TOKENS) == 11,

    "black_token_count_correct": len(BLACK_TOKENS) == 7,

    "combined_token_count_correct": (
        len(RED_TOKENS) + len(BLACK_TOKENS) == 18
    ),

    "unknown_red_symbol_preserved": RED_TOKENS[0] is None,

    "red_prime_values_correct": (
        RED_PRIME == expected_red_prime
    ),

    "black_prime_values_correct": (
        BLACK_PRIME == expected_black_prime
    ),

    "red_prime_mod29_correct": (
        RED_PRIME_MOD29 == expected_red_prime_mod29
    ),

    "black_prime_mod29_correct": (
        BLACK_PRIME_MOD29 == expected_black_prime_mod29
    ),

    "all_29_caesar_shifts_tested": all(
        sum(
            1 for candidate in candidates
            if candidate["system"] == system_name
            and candidate["sequence"] == sequence_name
            and candidate["direction"] == direction
            and candidate["method"] == "caesar"
        ) == 29
        for system_name in SYSTEMS
        for sequence_name in ("red", "black", "combined")
        for direction in ("forward", "reverse")
    ),

    "atbash_tests_completed": sum(
        1 for candidate in candidates
        if candidate["method"] == "atbash"
    ) == 18,

    "candidate_count_correct": (
        len(candidates) == expected_candidate_count
    ),

    "all_candidate_outputs_preserve_length": all(
        len(candidate["input_values"])
        == len(candidate["output_values"])
        for candidate in candidates
    ),

    "all_unknown_positions_preserved": all(
        (
            candidate["input_values"][0] is None
            and candidate["output_values"][0] is None
        )
        for candidate in candidates
        if (
            candidate["sequence"] in ("red", "combined")
            and candidate["direction"] == "forward"
        )
    ),
}

all_passed = all(validation.values())


# ============================================================
# RESULTS DATA
# ============================================================

results = {
    "phase": 75,
    "title": "Dual-System Decoding Analysis",
    "researcher": "Tiffany J. Mathias Bowman",
    "created_utc": datetime.now(timezone.utc).isoformat(),

    "methodology": {
        "modulus": MODULUS,
        "systems_tested": list(SYSTEMS.keys()),
        "sequences_tested": [
            "red",
            "black",
            "combined",
        ],
        "directions_tested": [
            "forward",
            "reverse",
        ],
        "caesar_shifts": list(range(MODULUS)),
        "additional_method": "Atbash",
        "expected_candidate_count": expected_candidate_count,
        "actual_candidate_count": len(candidates),
    },

    "transcription": {
        "red_tokens": RED_TOKENS,
        "black_tokens": BLACK_TOKENS,
        "unknown_positions": {
            "red": [1],
            "black": [],
        },
    },

    "numerical_values": {
        "red_alphabet_indices": RED_INDEX,
        "black_alphabet_indices": BLACK_INDEX,
        "red_prime_values": RED_PRIME,
        "black_prime_values": BLACK_PRIME,
        "red_prime_values_mod29": RED_PRIME_MOD29,
        "black_prime_values_mod29": BLACK_PRIME_MOD29,
    },

    "validation": validation,
    "all_validations_passed": all_passed,

    "candidate_results": candidates,

    "interpretation": {
        "automatic_plaintext_selection": False,
        "translation_attempted": False,
        "historical_cipher_method_established": False,
        "note": (
            "This phase compares experimental numerical systems. "
            "A transformed sequence is not proof of a historical "
            "cipher or a valid plaintext."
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
# BUILD TEXT REPORT
# ============================================================

report_lines = []

report_lines.append("=" * 60)
report_lines.append("PHASE 75 — DUAL-SYSTEM DECODING ANALYSIS")
report_lines.append("=" * 60)

report_lines.append("")
report_lines.append("RESEARCHER")
report_lines.append("Tiffany J. Mathias Bowman")

report_lines.append("")
report_lines.append("RED PRIME VALUES")
report_lines.append(str(RED_PRIME))

report_lines.append("")
report_lines.append("BLACK PRIME VALUES")
report_lines.append(str(BLACK_PRIME))

report_lines.append("")
report_lines.append("RED PRIME VALUES MODULO 29")
report_lines.append(str(RED_PRIME_MOD29))

report_lines.append("")
report_lines.append("BLACK PRIME VALUES MODULO 29")
report_lines.append(str(BLACK_PRIME_MOD29))

report_lines.append("")
report_lines.append("ALPHABET INDEX VALUES")
report_lines.append("Red: " + str(RED_INDEX))
report_lines.append("Black: " + str(BLACK_INDEX))

report_lines.append("")
report_lines.append("EXPERIMENT DESIGN")
report_lines.append("Numerical systems: 3")
report_lines.append("Sequences: 3")
report_lines.append("Directions: 2")
report_lines.append("Caesar shifts per test: 29")
report_lines.append("Atbash tests: 18")

report_lines.append("")
report_lines.append("EXPECTED CANDIDATES")
report_lines.append(str(expected_candidate_count))

report_lines.append("")
report_lines.append("ACTUAL CANDIDATES")
report_lines.append(str(len(candidates)))

report_lines.append("")
report_lines.append("VALIDATION RESULTS")
report_lines.append("-" * 60)

for check_name, passed in validation.items():
    status = "PASS" if passed else "FAIL"
    report_lines.append(f"{status}: {check_name}")

report_lines.append("")
report_lines.append("CANDIDATE OUTPUTS")
report_lines.append("-" * 60)

for candidate in candidates:
    output_text = " ".join(candidate["output_labels"])

    report_lines.append(
        f'{candidate["system"]} | '
        f'{candidate["sequence"]} | '
        f'{candidate["direction"]} | '
        f'{candidate["method"]} | '
        f'shift={candidate["shift"]} | '
        f'{output_text}'
    )

report_lines.append("")
report_lines.append("=" * 60)

if all_passed:
    report_lines.append("PHASE 75 COMPLETED — ALL VALIDATIONS PASSED.")
else:
    report_lines.append("PHASE 75 COMPLETED WITH VALIDATION FAILURES.")

report_lines.append("=" * 60)

with open(TXT_OUTPUT, "w", encoding="utf-8") as file:
    file.write("\n".join(report_lines))


# ============================================================
# TERMINAL OUTPUT
# ============================================================

print("=" * 60)
print("PHASE 75 — DUAL-SYSTEM DECODING ANALYSIS")
print("=" * 60)

print("\nRED PRIME VALUES")
print(RED_PRIME)

print("\nBLACK PRIME VALUES")
print(BLACK_PRIME)

print("\nRED PRIME VALUES MODULO 29")
print(RED_PRIME_MOD29)

print("\nBLACK PRIME VALUES MODULO 29")
print(BLACK_PRIME_MOD29)

print("\nCANDIDATE COUNT")
print(len(candidates))

print("\nVALIDATION RESULTS")

for check_name, passed in validation.items():
    status = "PASS" if passed else "FAIL"
    print(f"{status}: {check_name}")

print("\nFILES CREATED")
print(JSON_OUTPUT.name)
print(TXT_OUTPUT.name)

print("\n" + "=" * 60)

if all_passed:
    print("PHASE 75 COMPLETED — ALL VALIDATIONS PASSED.")
else:
    print("PHASE 75 COMPLETED WITH VALIDATION FAILURES.")

print("=" * 60)
