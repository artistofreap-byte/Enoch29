
import json
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 63
# FIBONACCI PHASE-ALIGNMENT ANALYSIS
# ============================================================

GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)

MODULUS = 29
SEED = (3, 5)
REPEATING_KEY = [3, 5]

CALENDAR_DAYS = 364
CALENDAR_OFFSET = CALENDAR_DAYS % MODULUS

# Provisional transcription encoded as zero-based GP values.
# None represents the unidentified first red symbol.

RED_VALUES = [
    None, 8, 18, 3, 6, 19, 27, 0, 15, 26, 21
]

BLACK_VALUES = [
    7, 11, 6, 25, 0, 11, 23
]

CIPHERTEXT = RED_VALUES + BLACK_VALUES


# ============================================================
# FIBONACCI CYCLE GENERATOR
# ============================================================

def fibonacci_cycle(seed, modulus):
    """
    Generate the modular Fibonacci cycle.

    The cycle ends when the pair of consecutive values
    returns to its original starting pair.

    Repeated individual values do not end the cycle.
    """

    a, b = seed

    start_pair = (
        a % modulus,
        b % modulus
    )

    values = []

    while True:
        values.append(a % modulus)

        a, b = (
            b % modulus,
            (a + b) % modulus
        )

        if (a, b) == start_pair:
            break

    return values


# ============================================================
# DECRYPTION
# ============================================================

def decrypt_with_phase(
    ciphertext,
    key,
    fib_cycle,
    phase,
    offset
):
    """
    Apply the ENOCH-29 experimental Fibonacci decryption model.

    P[i] = (C[i] - K[i] + F[i] - O) mod 29

    Unknown symbols remain None.
    """

    plaintext = []

    for i, cipher_value in enumerate(ciphertext):

        if cipher_value is None:
            plaintext.append(None)
            continue

        key_value = key[i % len(key)]

        fib_value = fib_cycle[
            (phase + i) % len(fib_cycle)
        ]

        plain_value = (
            cipher_value
            - key_value
            + fib_value
            - offset
        ) % MODULUS

        plaintext.append(plain_value)

    return plaintext


# ============================================================
# TOKEN DECODING
# ============================================================

def decode_tokens(values):

    return [
        "[UNKNOWN]"
        if value is None
        else GP_ALPHABET[value]
        for value in values
    ]


# ============================================================
# MAIN ANALYSIS
# ============================================================

def main():

    print("=" * 69)
    print("ENOCH-29 — PHASE 63")
    print("FIBONACCI PHASE-ALIGNMENT ANALYSIS")
    print("=" * 69)

    fib_cycle = fibonacci_cycle(
        SEED,
        MODULUS
    )

    print("\n[1] MODEL PARAMETERS")

    print("Alphabet modulus:", MODULUS)
    print("Calendar days:", CALENDAR_DAYS)
    print("Calendar offset:", CALENDAR_OFFSET)
    print("Fibonacci seed:", SEED)
    print("Fibonacci period:", len(fib_cycle))
    print("Fibonacci cycle:", fib_cycle)
    print("Repeating key:", REPEATING_KEY)
    print("Ciphertext positions:", len(CIPHERTEXT))

    results = []

    print("\n[2] TESTING ALL FIBONACCI STARTING PHASES")

    for phase in range(len(fib_cycle)):

        decrypted = decrypt_with_phase(
            CIPHERTEXT,
            REPEATING_KEY,
            fib_cycle,
            phase,
            CALENDAR_OFFSET
        )

        tokens = decode_tokens(decrypted)

        red_tokens = tokens[:len(RED_VALUES)]
        black_tokens = tokens[len(RED_VALUES):]

        result = {
            "phase": phase,
            "fibonacci_start_value": fib_cycle[phase],
            "plaintext_values": decrypted,
            "plaintext_tokens": tokens,
            "red_tokens": red_tokens,
            "black_tokens": black_tokens
        }

        results.append(result)

        print(
            f"\nPhase {phase:02d} "
            f"— Fibonacci start: {fib_cycle[phase]}"
        )

        print("Combined:", " ".join(tokens))
        print("Red:     ", " ".join(red_tokens))
        print("Black:   ", " ".join(black_tokens))

    # ========================================================
    # VALIDATION
    # ========================================================

    print("\n[3] VALIDATION")

    checks = {
        "Alphabet contains 29 tokens":
            len(GP_ALPHABET) == 29,

        "Fibonacci cycle has 14 phases":
            len(fib_cycle) == 14,

        "Fibonacci cycle matches expected sequence":
            fib_cycle == [
                3, 5, 8, 13, 21, 5, 26,
                2, 28, 1, 0, 1, 1, 2
            ],

        "Ciphertext contains 18 positions":
            len(CIPHERTEXT) == 18,

        "One unknown position preserved":
            CIPHERTEXT.count(None) == 1,

        "Calendar offset equals 16":
            CALENDAR_OFFSET == 16,

        "All 14 phases tested":
            len(results) == 14,

        "Every result preserves 18 positions":
            all(
                len(item["plaintext_tokens"]) == 18
                for item in results
            ),

        "Every result preserves red and black lengths":
            all(
                len(item["red_tokens"]) == 11
                and len(item["black_tokens"]) == 7
                for item in results
            )
    }

    for description, passed in checks.items():

        status = "PASS" if passed else "FAIL"

        print(f"{status}: {description}")

    if not all(checks.values()):

        raise RuntimeError(
            "Phase 63 validation failed."
        )

    # ========================================================
    # JSON REPORT
    # ========================================================

    report = {
        "phase": 63,
        "title": "Fibonacci Phase-Alignment Analysis",
        "alphabet_modulus": MODULUS,
        "calendar_days": CALENDAR_DAYS,
        "calendar_offset": CALENDAR_OFFSET,
        "seed": list(SEED),
        "fibonacci_cycle": fib_cycle,
        "fibonacci_period": len(fib_cycle),
        "repeating_key": REPEATING_KEY,
        "red_values": RED_VALUES,
        "black_values": BLACK_VALUES,
        "unknown_positions": [
            i
            for i, value in enumerate(CIPHERTEXT)
            if value is None
        ],
        "results": results,
        "validation": checks,
        "interpretation": (
            "Exploratory phase-alignment experiment. "
            "The tested Fibonacci model is a hypothesis. "
            "No plaintext or historical cipher relationship "
            "is established by these results."
        )
    }

    json_path = Path(
        "phase63_fibonacci_phase_alignment.json"
    )

    txt_path = Path(
        "phase63_fibonacci_phase_alignment.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    # ========================================================
    # TEXT REPORT
    # ========================================================

    lines = [
        "ENOCH-29 — PHASE 63",
        "FIBONACCI PHASE-ALIGNMENT ANALYSIS",
        "=" * 69,
        f"Alphabet modulus: {MODULUS}",
        f"Calendar offset: {CALENDAR_OFFSET}",
        f"Fibonacci seed: {SEED}",
        f"Fibonacci period: {len(fib_cycle)}",
        f"Fibonacci cycle: {fib_cycle}",
        f"Repeating key: {REPEATING_KEY}",
        ""
    ]

    for item in results:

        lines.append(
            f"PHASE {item['phase']:02d} "
            f"(start value {item['fibonacci_start_value']}):"
        )

        lines.append(
            "Combined: "
            + " ".join(item["plaintext_tokens"])
        )

        lines.append(
            "Red: "
            + " ".join(item["red_tokens"])
        )

        lines.append(
            "Black: "
            + " ".join(item["black_tokens"])
        )

        lines.append("")

    lines.append("[VALIDATION]")

    for description, passed in checks.items():

        status = "PASS" if passed else "FAIL"

        lines.append(
            f"{status}: {description}"
        )

    lines.append("")
    lines.append(
        "Interpretation: exploratory results only."
    )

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

    print("\nPHASE 63 COMPLETED SUCCESSFULLY.")

    print("=" * 69)


if __name__ == "__main__":
    main()
