
import json
from pathlib import Path
from datetime import datetime, timezone

# ============================================================
# ENOCH-29 — PHASE 61
# BASELINE CIPHER ANALYSIS
#
# Researcher: Tiffany J. Mathias Bowman
#
# Tests:
# - Gematria Primus index conversion
# - Atbash
# - All 29 Caesar shifts
#
# No plaintext is assumed.
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

JSON_OUTPUT = BASE_DIR / "phase61_baseline_cipher_analysis.json"
TEXT_OUTPUT = BASE_DIR / "phase61_baseline_cipher_analysis.txt"

# Canonical 29-token alphabet from the project alphabet module.
GP_ALPHABET = (
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
)

MODULUS = 29

TOKEN_TO_VALUE = {
    token: index
    for index, token in enumerate(GP_ALPHABET)
}

# Preserve the researcher's original labels separately.
RED_ORIGINAL = [
    "[UNKNOWN]", "H", "E", "O", "G", "M",
    "IA/IO", "F", "S/Z", "Y", "NG/ING"
]

BLACK_ORIGINAL = [
    "W", "J", "G", "AE", "F", "J", "OE"
]

# Experimental normalization choices.
TOKEN_ALIASES = {
    "IA/IO": "IA",
    "S/Z": "S",
    "NG/ING": "NG"
}

UNKNOWN = None


# ============================================================
# TOKEN NORMALIZATION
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
                f"Token not found in GP alphabet: {normalized}"
            )

        values.append(TOKEN_TO_VALUE[normalized])

    return values


# ============================================================
# CONVERT VALUES BACK INTO TOKENS
# ============================================================

def decode_values(values):

    output = []

    for value in values:

        if value is None:
            output.append("[UNKNOWN]")
        else:
            output.append(GP_ALPHABET[value % MODULUS])

    return output


# ============================================================
# ATBASH
# ============================================================

def atbash(values):

    result = []

    for value in values:

        if value is None:
            result.append(None)
        else:
            result.append((MODULUS - 1 - value) % MODULUS)

    return result


# ============================================================
# CAESAR DECRYPTION
# ============================================================

def caesar_decrypt(values, shift):

    result = []

    for value in values:

        if value is None:
            result.append(None)
        else:
            result.append((value - shift) % MODULUS)

    return result


# ============================================================
# FORMAT OUTPUT
# ============================================================

def format_tokens(values):
    return " ".join(decode_values(values))


def analyze_section(name, original_tokens):

    values = encode_tokens(original_tokens)

    result = {
        "section": name,
        "original_tokens": original_tokens,
        "normalized_values": values,
        "atbash": decode_values(atbash(values)),
        "caesar_candidates": []
    }

    for shift in range(MODULUS):

        candidate_values = caesar_decrypt(values, shift)

        result["caesar_candidates"].append({
            "shift": shift,
            "tokens": decode_values(candidate_values)
        })

    return result


# ============================================================
# MAIN ANALYSIS
# ============================================================

def main():

    print("=" * 65)
    print("ENOCH-29 — PHASE 61")
    print("BASELINE CIPHER ANALYSIS")
    print("=" * 65)

    print("\n[1] VALIDATING ALPHABET")

    if len(GP_ALPHABET) != MODULUS:
        raise ValueError("Alphabet must contain exactly 29 tokens.")

    print("Alphabet size:", len(GP_ALPHABET))
    print("Modulus:", MODULUS)

    print("\n[2] ENCODING RED AND BLACK SYMBOLS")

    red_values = encode_tokens(RED_ORIGINAL)
    black_values = encode_tokens(BLACK_ORIGINAL)

    combined_values = red_values + black_values

    print("Red positions:", len(red_values))
    print("Black positions:", len(black_values))
    print("Combined positions:", len(combined_values))

    print("\nRed numerical values:")
    print(red_values)

    print("\nBlack numerical values:")
    print(black_values)

    print("\n[3] ATBASH ANALYSIS")

    red_atbash = atbash(red_values)
    black_atbash = atbash(black_values)
    combined_atbash = atbash(combined_values)

    print("\nRed Atbash:")
    print(format_tokens(red_atbash))

    print("\nBlack Atbash:")
    print(format_tokens(black_atbash))

    print("\nCombined Atbash:")
    print(format_tokens(combined_atbash))

    print("\n[4] TESTING ALL 29 CAESAR SHIFTS")

    red_analysis = analyze_section("RED", RED_ORIGINAL)
    black_analysis = analyze_section("BLACK", BLACK_ORIGINAL)

    combined_original = RED_ORIGINAL + BLACK_ORIGINAL

    combined_analysis = analyze_section(
        "COMBINED",
        combined_original
    )

    for candidate in combined_analysis["caesar_candidates"]:

        print(
            f"Shift {candidate['shift']:02d}: "
            f"{' '.join(candidate['tokens'])}"
        )

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    print("\n[5] VALIDATION")

    checks = {
        "29 alphabet tokens": len(GP_ALPHABET) == 29,
        "11 red positions": len(red_values) == 11,
        "7 black positions": len(black_values) == 7,
        "18 combined positions": len(combined_values) == 18,
        "1 unknown position": combined_values.count(None) == 1,
        "29 Caesar shifts tested":
            len(combined_analysis["caesar_candidates"]) == 29,
        "Atbash preserves position count":
            len(combined_atbash) == 18
    }

    for description, passed in checks.items():
        print(
            f"{'PASS' if passed else 'FAIL'}: {description}"
        )

    if not all(checks.values()):
        raise RuntimeError("Phase 61 validation failed.")

    # --------------------------------------------------------
    # BUILD REPORT
    # --------------------------------------------------------

    report = {
        "phase": 61,
        "title": "Baseline Cipher Analysis",
        "researcher": "Tiffany J. Mathias Bowman",
        "created_utc": datetime.now(timezone.utc).isoformat(),

        "alphabet": list(GP_ALPHABET),
        "modulus": MODULUS,

        "normalization_choices": TOKEN_ALIASES,

        "red": red_analysis,
        "black": black_analysis,
        "combined": combined_analysis,

        "atbash": {
            "red": decode_values(red_atbash),
            "black": decode_values(black_atbash),
            "combined": decode_values(combined_atbash)
        },

        "validation": checks,

        "limitations": [
            "One symbol remains unknown.",
            "Ambiguous labels use explicitly recorded normalization choices.",
            "Caesar and Atbash results are exploratory candidates.",
            "No plaintext has been established.",
            "No historical cipher method has been established."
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
    # TEXT REPORT
    # --------------------------------------------------------

    lines = [
        "ENOCH-29 — PHASE 61",
        "BASELINE CIPHER ANALYSIS",
        "=" * 65,
        "",
        "Researcher: Tiffany J. Mathias Bowman",
        "",
        "RED ORIGINAL:",
        " ".join(RED_ORIGINAL),
        "",
        "BLACK ORIGINAL:",
        " ".join(BLACK_ORIGINAL),
        "",
        "RED NUMERICAL VALUES:",
        str(red_values),
        "",
        "BLACK NUMERICAL VALUES:",
        str(black_values),
        "",
        "COMBINED ATBASH:",
        format_tokens(combined_atbash),
        "",
        "ALL 29 CAESAR SHIFTS",
        "-" * 65
    ]

    for candidate in combined_analysis["caesar_candidates"]:

        lines.append(
            f"Shift {candidate['shift']:02d}: "
            + " ".join(candidate["tokens"])
        )

    lines.extend([
        "",
        "VALIDATION RESULTS",
        "-" * 65
    ])

    for description, passed in checks.items():

        lines.append(
            f"{'PASS' if passed else 'FAIL'}: {description}"
        )

    lines.extend([
        "",
        "Plaintext established: NO",
        "Translation attempted: NO",
        "Historical cipher method established: NO",
        "",
        "PHASE 61 COMPLETED SUCCESSFULLY."
    ])

    TEXT_OUTPUT.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8"
    )

    print("\nFILES CREATED:")
    print(JSON_OUTPUT.name)
    print(TEXT_OUTPUT.name)

    print("\nPHASE 61 COMPLETED SUCCESSFULLY.")
    print("=" * 65)


if __name__ == "__main__":
    main()
