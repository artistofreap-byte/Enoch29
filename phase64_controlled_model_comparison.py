
import json
from pathlib import Path

# ============================================================
# ENOCH-29 — PHASE 64
# CONTROLLED MODEL COMPARISON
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

RED_VALUES = [
    None, 8, 18, 3, 6, 19, 27, 0, 15, 26, 21
]

BLACK_VALUES = [
    7, 11, 6, 25, 0, 11, 23
]

CIPHERTEXT = RED_VALUES + BLACK_VALUES


# ============================================================
# FIBONACCI CYCLE
# ============================================================

def fibonacci_cycle(seed, modulus):
    a, b = seed
    start_pair = (a % modulus, b % modulus)
    values = []

    while True:
        values.append(a % modulus)
        a, b = b % modulus, (a + b) % modulus

        if (a, b) == start_pair:
            break

    return values


# ============================================================
# TOKEN DECODING
# ============================================================

def decode_tokens(values):
    return [
        "[UNKNOWN]" if value is None else GP_ALPHABET[value]
        for value in values
    ]


# ============================================================
# CONTROLLED DECRYPTION
# ============================================================

def decrypt_model(ciphertext, key, fib_cycle, phase, offset):

    plaintext = []

    for i, cipher_value in enumerate(ciphertext):

        if cipher_value is None:
            plaintext.append(None)
            continue

        if key:
            key_value = key[i % len(key)]
        else:
            key_value = 0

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
# MAIN
# ============================================================

def main():

    print("=" * 70)
    print("ENOCH-29 — PHASE 64")
    print("CONTROLLED MODEL COMPARISON")
    print("=" * 70)

    fib_cycle = fibonacci_cycle(SEED, MODULUS)

    models = [
        {
            "name": "MODEL_1_KEY_OFFSET_16",
            "description": "Repeating key [3, 5], calendar offset 16",
            "key": REPEATING_KEY,
            "offset": CALENDAR_OFFSET
        },
        {
            "name": "MODEL_2_KEY_OFFSET_0",
            "description": "Repeating key [3, 5], no calendar offset",
            "key": REPEATING_KEY,
            "offset": 0
        },
        {
            "name": "MODEL_3_NO_KEY_OFFSET_16",
            "description": "No repeating key, calendar offset 16",
            "key": [],
            "offset": CALENDAR_OFFSET
        }
    ]

    print("\n[1] FIXED PARAMETERS")
    print("Alphabet modulus:", MODULUS)
    print("Fibonacci seed:", SEED)
    print("Fibonacci cycle:", fib_cycle)
    print("Fibonacci period:", len(fib_cycle))
    print("Calendar days:", CALENDAR_DAYS)
    print("Calendar offset:", CALENDAR_OFFSET)
    print("Ciphertext positions:", len(CIPHERTEXT))
    print("Unknown positions:", CIPHERTEXT.count(None))

    all_results = []

    # ========================================================
    # RUN ALL MODELS AND PHASES
    # ========================================================

    print("\n[2] CONTROLLED MODEL EXPERIMENTS")

    for model in models:

        print("\n" + "=" * 70)
        print(model["name"])
        print(model["description"])
        print("=" * 70)

        model_results = []

        for phase in range(len(fib_cycle)):

            decrypted = decrypt_model(
                CIPHERTEXT,
                model["key"],
                fib_cycle,
                phase,
                model["offset"]
            )

            tokens = decode_tokens(decrypted)

            red_tokens = tokens[:len(RED_VALUES)]
            black_tokens = tokens[len(RED_VALUES):]

            result = {
                "model": model["name"],
                "phase": phase,
                "fibonacci_start_value": fib_cycle[phase],
                "plaintext_values": decrypted,
                "plaintext_tokens": tokens,
                "red_tokens": red_tokens,
                "black_tokens": black_tokens
            }

            model_results.append(result)
            all_results.append(result)

            print(
                f"\nPhase {phase:02d} "
                f"(start value {fib_cycle[phase]}):"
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

        "Fibonacci period equals 14":
            len(fib_cycle) == 14,

        "Fibonacci cycle matches expected sequence":
            fib_cycle == [
                3, 5, 8, 13, 21, 5, 26,
                2, 28, 1, 0, 1, 1, 2
            ],

        "Ciphertext contains 18 positions":
            len(CIPHERTEXT) == 18,

        "One unknown symbol is preserved":
            CIPHERTEXT.count(None) == 1,

        "Calendar offset equals 16":
            CALENDAR_OFFSET == 16,

        "Three models tested":
            len(models) == 3,

        "Fourteen phases tested per model":
            all(
                sum(
                    1 for item in all_results
                    if item["model"] == model["name"]
                ) == 14
                for model in models
            ),

        "Forty-two total experiments completed":
            len(all_results) == 42,

        "All outputs preserve 18 positions":
            all(
                len(item["plaintext_tokens"]) == 18
                for item in all_results
            ),

        "All outputs preserve red and black lengths":
            all(
                len(item["red_tokens"]) == 11
                and len(item["black_tokens"]) == 7
                for item in all_results
            )
    }

    for description, passed in checks.items():
        print(
            ("PASS" if passed else "FAIL")
            + ": "
            + description
        )

    if not all(checks.values()):
        raise RuntimeError("Phase 64 validation failed.")

    # ========================================================
    # SAVE JSON
    # ========================================================

    report = {
        "phase": 64,
        "title": "Controlled Model Comparison",
        "alphabet_modulus": MODULUS,
        "seed": list(SEED),
        "fibonacci_cycle": fib_cycle,
        "fibonacci_period": len(fib_cycle),
        "calendar_days": CALENDAR_DAYS,
        "calendar_offset": CALENDAR_OFFSET,
        "red_values": RED_VALUES,
        "black_values": BLACK_VALUES,
        "models": models,
        "experiments_completed": len(all_results),
        "results": all_results,
        "validation": checks,
        "interpretation": (
            "Exploratory comparison of three model configurations. "
            "The experiment does not establish a plaintext, "
            "historical cipher, or connection to Cicada 3301."
        )
    }

    json_path = Path(
        "phase64_controlled_model_comparison.json"
    )

    txt_path = Path(
        "phase64_controlled_model_comparison.txt"
    )

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    # ========================================================
    # SAVE TEXT REPORT
    # ========================================================

    lines = [
        "ENOCH-29 — PHASE 64",
        "CONTROLLED MODEL COMPARISON",
        "=" * 70,
        f"Fibonacci cycle: {fib_cycle}",
        f"Fibonacci period: {len(fib_cycle)}",
        f"Calendar offset: {CALENDAR_OFFSET}",
        f"Total experiments: {len(all_results)}",
        ""
    ]

    for model in models:

        lines.append("=" * 70)
        lines.append(model["name"])
        lines.append(model["description"])
        lines.append("=" * 70)

        for item in all_results:

            if item["model"] != model["name"]:
                continue

            lines.append(
                f"\nPhase {item['phase']:02d} "
                f"(start {item['fibonacci_start_value']}):"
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
        lines.append(
            ("PASS" if passed else "FAIL")
            + ": "
            + description
        )

    lines.append("")
    lines.append("Interpretation: exploratory results only.")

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

    print("\nPHASE 64 COMPLETED SUCCESSFULLY.")

    print("=" * 70)


if __name__ == "__main__":
    main()
