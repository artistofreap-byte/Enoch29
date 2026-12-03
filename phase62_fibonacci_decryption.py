
import json
from pathlib import Path
from datetime import datetime, timezone

# ============================================================
# ENOCH-29 — PHASE 62
# FIBONACCI DECRYPTION EXPERIMENT
#
# Researcher: Tiffany J. Mathias Bowman
#
# Model formula:
# P[i] = (C[i] - K[i] + F[i] - O) mod 29
#
# Key hypothesis: [3, 5]
# Fibonacci seed: (3, 5)
# Modulus: 29
# Calendar offset: 364 mod 29 = 16
#
# The unknown symbol remains in its original position.
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

JSON_OUTPUT = BASE_DIR / "phase62_fibonacci_decryption.json"
TEXT_OUTPUT = BASE_DIR / "phase62_fibonacci_decryption.txt"

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)

MODULUS = 29
FIBONACCI_SEED = (3, 5)
KEY = [3, 5]

CALENDAR_DAYS = 364
CALENDAR_OFFSET = CALENDAR_DAYS % MODULUS

UNKNOWN = None

TOKEN_TO_VALUE = {
    token: index
    for index, token in enumerate(GP_ALPHABET)
}

# Original user-approved provisional transcription.
RED_TOKENS = [
    "[UNKNOWN]", "H", "E", "O", "G", "M",
    "IA/IO", "F", "S/Z", "Y", "NG/ING"
]

BLACK_TOKENS = [
    "W", "J", "G", "AE", "F", "J", "OE"
]

# Explicit experimental normalization choices.
TOKEN_ALIASES = {
    "IA/IO": "IA",
    "S/Z": "S",
    "NG/ING": "NG"
}


# ============================================================
# 1. TOKEN ENCODING
# ============================================================

def normalize_token(token):

    if token == "[UNKNOWN]":
        return UNKNOWN

    return TOKEN_ALIASES.get(token, token)


def encode_tokens(tokens):

    values = []

    for token in tokens:

        normalized = normalize_token(token)

        if normalized is UNKNOWN:
            values.append(None)
            continue

        if normalized not in TOKEN_TO_VALUE:
            raise ValueError(
                f"Unknown Gematria Primus token: {normalized}"
            )

        values.append(TOKEN_TO_VALUE[normalized])

    return values


# ============================================================
# 2. FIBONACCI STREAM
# ============================================================

def fibonacci_stream(length, seed=FIBONACCI_SEED):

    if length < 0:
        raise ValueError("Length cannot be negative.")

    a, b = seed
    stream = []

    for _ in range(length):
        stream.append(a % MODULUS)
        a, b = b, (a + b) % MODULUS

    return stream


# ============================================================
# 3. DECRYPTION
# ============================================================

def decrypt_values(ciphertext, key, offset):

    if not key:
        raise ValueError("Key cannot be empty.")

    fib = fibonacci_stream(len(ciphertext))
    plaintext = []

    for i, value in enumerate(ciphertext):

        if value is None:
            plaintext.append(None)
            continue

        result = (
            value
            - key[i % len(key)]
            + fib[i]
            - offset
        ) % MODULUS

        plaintext.append(result)

    return plaintext


# ============================================================
# 4. UNKNOWN-SYMBOL ANALYSIS
# ============================================================

def test_unknown_candidates(ciphertext, key, offset):

    if not ciphertext or ciphertext[0] is not None:
        raise ValueError(
            "Expected the first combined position to be unknown."
        )

    candidates = []

    for possible_value in range(MODULUS):

        test_ciphertext = ciphertext.copy()
        test_ciphertext[0] = possible_value

        decrypted = decrypt_values(
            test_ciphertext,
            key,
            offset
        )

        candidates.append({
            "assumed_ciphertext_value": possible_value,
            "decrypted_first_token": GP_ALPHABET[decrypted[0]],
            "remaining_plaintext": [
                GP_ALPHABET[value]
                for value in decrypted[1:]
            ]
        })

    return candidates


# ============================================================
# 5. TOKEN FORMATTING
# ============================================================

def format_values(values):

    return " ".join(
        "[UNKNOWN]" if value is None else GP_ALPHABET[value]
        for value in values
    )


# ============================================================
# 6. RUN ONE DECRYPTION EXPERIMENT
# ============================================================

def run_experiment(name, ciphertext, offset):

    plaintext = decrypt_values(
        ciphertext,
        KEY,
        offset
    )

    return {
        "experiment": name,
        "key": KEY,
        "fibonacci_seed": FIBONACCI_SEED,
        "offset": offset,
        "ciphertext_values": ciphertext,
        "plaintext_values": plaintext,
        "plaintext_tokens": [
            "[UNKNOWN]" if value is None else GP_ALPHABET[value]
            for value in plaintext
        ],
        "plaintext_display": format_values(plaintext)
    }


# ============================================================
# 7. MAIN ANALYSIS
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 62")
    print("FIBONACCI DECRYPTION EXPERIMENT")
    print("=" * 70)

    # --------------------------------------------------------
    # ENCODE INPUT
    # --------------------------------------------------------

    print("\n[1] ENCODING TRANSCRIPTION")

    red_values = encode_tokens(RED_TOKENS)
    black_values = encode_tokens(BLACK_TOKENS)

    combined_values = red_values + black_values

    print("Red positions:", len(red_values))
    print("Black positions:", len(black_values))
    print("Combined positions:", len(combined_values))
    print("Unknown positions:", combined_values.count(None))

    # --------------------------------------------------------
    # VALIDATE PARAMETERS
    # --------------------------------------------------------

    print("\n[2] VALIDATING MODEL PARAMETERS")

    print("Alphabet modulus:", MODULUS)
    print("Calendar days:", CALENDAR_DAYS)
    print("Calendar offset:", CALENDAR_OFFSET)
    print("Fibonacci seed:", FIBONACCI_SEED)
    print("Repeating key:", KEY)

    if MODULUS != 29:
        raise ValueError("Unexpected alphabet modulus.")

    if CALENDAR_OFFSET != 16:
        raise ValueError("Unexpected calendar offset.")

    # --------------------------------------------------------
    # CONTINUOUS STREAM EXPERIMENTS
    # --------------------------------------------------------

    print("\n[3] CONTINUOUS 18-POSITION EXPERIMENT")

    continuous_with_offset = run_experiment(
        "CONTINUOUS_OFFSET_16",
        combined_values,
        CALENDAR_OFFSET
    )

    continuous_without_offset = run_experiment(
        "CONTINUOUS_OFFSET_0",
        combined_values,
        0
    )

    print("\nWith calendar offset 16:")
    print(continuous_with_offset["plaintext_display"])

    print("\nWithout calendar offset:")
    print(continuous_without_offset["plaintext_display"])

    # --------------------------------------------------------
    # SEPARATE SECTION EXPERIMENTS
    # --------------------------------------------------------

    print("\n[4] SEPARATE RED AND BLACK EXPERIMENTS")

    red_with_offset = run_experiment(
        "RED_RESET_OFFSET_16",
        red_values,
        CALENDAR_OFFSET
    )

    black_with_offset = run_experiment(
        "BLACK_RESET_OFFSET_16",
        black_values,
        CALENDAR_OFFSET
    )

    print("\nRed, stream starts at position 1:")
    print(red_with_offset["plaintext_display"])

    print("\nBlack, stream resets at position 1:")
    print(black_with_offset["plaintext_display"])

    # --------------------------------------------------------
    # UNKNOWN SYMBOL TEST
    # --------------------------------------------------------

    print("\n[5] TESTING ALL 29 UNKNOWN-SYMBOL VALUES")

    unknown_candidates = test_unknown_candidates(
        combined_values,
        KEY,
        CALENDAR_OFFSET
    )

    for candidate in unknown_candidates:

        print(
            f"Assumed value "
            f"{candidate['assumed_ciphertext_value']:02d} "
            f"-> first plaintext token "
            f"{candidate['decrypted_first_token']}"
        )

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    print("\n[6] VALIDATION")

    checks = {
        "29-token alphabet": len(GP_ALPHABET) == 29,
        "18 combined positions": len(combined_values) == 18,
        "One unknown preserved": combined_values.count(None) == 1,
        "Calendar offset equals 16": CALENDAR_OFFSET == 16,
        "Fibonacci stream length is 18":
            len(fibonacci_stream(18)) == 18,
        "29 unknown candidates tested":
            len(unknown_candidates) == 29,
        "Continuous output preserves 18 positions":
            len(continuous_with_offset["plaintext_values"]) == 18,
        "Separate red output preserves 11 positions":
            len(red_with_offset["plaintext_values"]) == 11,
        "Separate black output preserves 7 positions":
            len(black_with_offset["plaintext_values"]) == 7
    }

    for description, passed in checks.items():

        print(
            f"{'PASS' if passed else 'FAIL'}: {description}"
        )

    if not all(checks.values()):
        raise RuntimeError("Phase 62 validation failed.")

    # --------------------------------------------------------
    # EXPORT JSON
    # --------------------------------------------------------

    report = {
        "phase": 62,
        "title": "ENOCH-29 Fibonacci Decryption Experiment",
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(timezone.utc).isoformat(),

        "model": {
            "formula": "P[i] = (C[i] - K[i] + F[i] - O) mod 29",
            "modulus": MODULUS,
            "fibonacci_seed": FIBONACCI_SEED,
            "key": KEY,
            "calendar_days": CALENDAR_DAYS,
            "calendar_offset": CALENDAR_OFFSET
        },

        "normalization_choices": TOKEN_ALIASES,

        "experiments": {
            "continuous_offset_16": continuous_with_offset,
            "continuous_offset_0": continuous_without_offset,
            "red_reset_offset_16": red_with_offset,
            "black_reset_offset_16": black_with_offset
        },

        "unknown_symbol_candidates": unknown_candidates,

        "validation": checks,

        "limitations": [
            "The cipher model is experimental.",
            "The repeating key [3, 5] is a hypothesis.",
            "The Fibonacci seed (3, 5) is a hypothesis.",
            "The calendar offset 16 is a tested parameter, "
            "not an established historical cipher rule.",
            "The unknown first symbol has 29 possible values.",
            "Ambiguous transcription labels were normalized "
            "for this experiment only.",
            "No plaintext has been established."
        ]
    }

    with JSON_OUTPUT.open("w", encoding="utf-8") as file:
        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    # --------------------------------------------------------
    # EXPORT TEXT REPORT
    # --------------------------------------------------------

    lines = [
        "ENOCH-29 — PHASE 62",
        "FIBONACCI DECRYPTION EXPERIMENT",
        "=" * 70,
        "",
        "Researcher: Tiffany J. Mathias Bowman",
        "",
        "FORMULA:",
        "P[i] = (C[i] - K[i] + F[i] - O) mod 29",
        "",
        f"Key: {KEY}",
        f"Fibonacci seed: {FIBONACCI_SEED}",
        f"Calendar offset: {CALENDAR_OFFSET}",
        "",
        "CONTINUOUS — OFFSET 16:",
        continuous_with_offset["plaintext_display"],
        "",
        "CONTINUOUS — OFFSET 0:",
        continuous_without_offset["plaintext_display"],
        "",
        "RED RESET — OFFSET 16:",
        red_with_offset["plaintext_display"],
        "",
        "BLACK RESET — OFFSET 16:",
        black_with_offset["plaintext_display"],
        "",
        "UNKNOWN SYMBOL CANDIDATES:"
    ]

    for candidate in unknown_candidates:
        lines.append(
            f"Value {candidate['assumed_ciphertext_value']:02d}: "
            f"{candidate['decrypted_first_token']}"
        )

    lines.extend([
        "",
        "VALIDATION RESULTS:"
    ])

    for description, passed in checks.items():
        lines.append(
            f"{'PASS' if passed else 'FAIL'}: {description}"
        )

    lines.extend([
        "",
        "Plaintext established: NO",
        "Historical cipher rule established: NO",
        "",
        "PHASE 62 COMPLETED SUCCESSFULLY."
    ])

    TEXT_OUTPUT.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8"
    )

    # --------------------------------------------------------
    # FINAL OUTPUT
    # --------------------------------------------------------

    print("\nFILES CREATED:")
    print(JSON_OUTPUT.name)
    print(TEXT_OUTPUT.name)

    print("\nPHASE 62 COMPLETED SUCCESSFULLY.")
    print("=" * 70)


if __name__ == "__main__":
    main()
