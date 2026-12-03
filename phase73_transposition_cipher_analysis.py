
import json
import hashlib
from pathlib import Path
from datetime import datetime, timezone

# ============================================================
# ENOCH-29 — PHASE 73
# CLASSICAL TRANSPOSITION CIPHER ANALYSIS
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent

MASTER_FILE = PROJECT_DIR / "phase60_master_transcription.json"
OUTPUT_JSON = PROJECT_DIR / "phase73_transposition_analysis.json"
OUTPUT_TXT = PROJECT_DIR / "phase73_transposition_analysis.txt"

MODULUS = 29

# Canonical working alphabet, zero-based indices.
GP_ALPHABET = [
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
]

TOKEN_TO_VALUE = {
    token: index for index, token in enumerate(GP_ALPHABET)
}

VALUE_TO_TOKEN = {
    index: token for index, token in enumerate(GP_ALPHABET)
}

# Confirmed working transcription.
# Ambiguous labels retain their previously established
# analytical normalization for this numerical experiment.
RED_LABELS = [
    "[UNKNOWN]", "H", "E", "O", "G", "M",
    "IA/IO", "F", "S/Z", "Y", "NG/ING"
]

BLACK_LABELS = [
    "W", "J", "G", "AE", "F", "J", "OE"
]

ANALYTICAL_NORMALIZATION = {
    "IA/IO": "IA",
    "S/Z": "S",
    "NG/ING": "NG"
}


def sha256_file(path):
    digest = hashlib.sha256()

    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


def normalize_labels(labels):
    normalized = []

    for label in labels:
        if label == "[UNKNOWN]":
            continue

        token = ANALYTICAL_NORMALIZATION.get(label, label)

        if token not in TOKEN_TO_VALUE:
            raise ValueError(
                f"No numerical alphabet value available for {label}"
            )

        normalized.append(token)

    return normalized


def rail_pattern(length, rails):
    pattern = []
    rail = 0
    direction = 1

    for _ in range(length):
        pattern.append(rail)

        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1

        rail += direction

    return pattern


def rail_fence_encrypt(sequence, rails):
    pattern = rail_pattern(len(sequence), rails)

    rows = [[] for _ in range(rails)]

    for symbol, rail in zip(sequence, pattern):
        rows[rail].append(symbol)

    return [
        symbol
        for row in rows
        for symbol in row
    ]


def rail_fence_decrypt(sequence, rails):
    pattern = rail_pattern(len(sequence), rails)

    counts = [
        pattern.count(rail)
        for rail in range(rails)
    ]

    rows = []
    cursor = 0

    for count in counts:
        rows.append(sequence[cursor:cursor + count])
        cursor += count

    positions = [0] * rails
    result = []

    for rail in pattern:
        result.append(rows[rail][positions[rail]])
        positions[rail] += 1

    return result


def columnar_encrypt(sequence, width):
    columns = []

    for column in range(width):
        columns.append(sequence[column::width])

    return [
        symbol
        for column in columns
        for symbol in column
    ]


def columnar_decrypt(sequence, width):
    length = len(sequence)
    full_rows = length // width
    remainder = length % width

    column_lengths = [
        full_rows + (1 if column < remainder else 0)
        for column in range(width)
    ]

    columns = []
    cursor = 0

    for column_length in column_lengths:
        columns.append(sequence[cursor:cursor + column_length])
        cursor += column_length

    result = []

    for row in range(full_rows + (1 if remainder else 0)):
        for column in range(width):
            if row < len(columns[column]):
                result.append(columns[column][row])

    return result


def symbols_to_values(symbols):
    return [TOKEN_TO_VALUE[symbol] for symbol in symbols]


def values_to_symbols(values):
    return [VALUE_TO_TOKEN[value] for value in values]


def main():
    print("=" * 64)
    print("ENOCH-29 — PHASE 73")
    print("CLASSICAL TRANSPOSITION CIPHER ANALYSIS")
    print("=" * 64)

    if not MASTER_FILE.exists():
        raise FileNotFoundError(
            f"Phase 60 master file not found: {MASTER_FILE}"
        )

    source_hash = sha256_file(MASTER_FILE)

    red_symbols = normalize_labels(RED_LABELS)
    black_symbols = normalize_labels(BLACK_LABELS)

    combined_symbols = red_symbols + black_symbols
    original_values = symbols_to_values(combined_symbols)

    if len(combined_symbols) != 17:
        raise ValueError("Expected exactly 17 known numerical symbols.")

    results = []

    # --------------------------------------------------------
    # RAIL-FENCE TRANSPOSITION
    # --------------------------------------------------------

    for rails in range(2, 9):
        encrypted = rail_fence_encrypt(combined_symbols, rails)
        decrypted = rail_fence_decrypt(combined_symbols, rails)

        results.append({
            "family": "rail_fence",
            "rails": rails,
            "direction": "encrypt",
            "symbols": encrypted,
            "values": symbols_to_values(encrypted),
            "round_trip_valid": (
                rail_fence_decrypt(encrypted, rails)
                == combined_symbols
            )
        })

        results.append({
            "family": "rail_fence",
            "rails": rails,
            "direction": "decrypt",
            "symbols": decrypted,
            "values": symbols_to_values(decrypted),
            "round_trip_valid": (
                rail_fence_encrypt(decrypted, rails)
                == combined_symbols
            )
        })

    # --------------------------------------------------------
    # COLUMNAR TRANSPOSITION
    # Natural left-to-right column order.
    # --------------------------------------------------------

    for width in range(2, 9):
        encrypted = columnar_encrypt(combined_symbols, width)
        decrypted = columnar_decrypt(combined_symbols, width)

        results.append({
            "family": "columnar",
            "width": width,
            "direction": "encrypt",
            "column_order": list(range(width)),
            "symbols": encrypted,
            "values": symbols_to_values(encrypted),
            "round_trip_valid": (
                columnar_decrypt(encrypted, width)
                == combined_symbols
            )
        })

        results.append({
            "family": "columnar",
            "width": width,
            "direction": "decrypt",
            "column_order": list(range(width)),
            "symbols": decrypted,
            "values": symbols_to_values(decrypted),
            "round_trip_valid": (
                columnar_encrypt(decrypted, width)
                == combined_symbols
            )
        })

    # --------------------------------------------------------
    # VALIDATION
    # --------------------------------------------------------

    checks = {
        "phase60_master_file_exists": MASTER_FILE.exists(),
        "red_transcription_has_11_positions": len(RED_LABELS) == 11,
        "black_transcription_has_7_positions": len(BLACK_LABELS) == 7,
        "unknown_red_symbol_preserved_in_source": (
            RED_LABELS[0] == "[UNKNOWN]"
        ),
        "combined_known_symbols_equal_17": (
            len(combined_symbols) == 17
        ),
        "all_values_within_modulus": all(
            0 <= value < MODULUS
            for value in original_values
        ),
        "rail_fence_tests_completed": (
            sum(r["family"] == "rail_fence" for r in results) == 14
        ),
        "columnar_tests_completed": (
            sum(r["family"] == "columnar" for r in results) == 14
        ),
        "all_transposition_round_trips_valid": all(
            result["round_trip_valid"] for result in results
        ),
        "source_hash_recorded": len(source_hash) == 64,
    }

    data = {
        "phase": 73,
        "title": "Classical Transposition Cipher Analysis",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_file": MASTER_FILE.name,
        "source_sha256": source_hash,
        "alphabet_modulus": MODULUS,
        "transcription": {
            "red": RED_LABELS,
            "black": BLACK_LABELS,
            "unknown_red_position": 1,
            "known_symbols_analyzed": combined_symbols,
            "analytical_normalization": ANALYTICAL_NORMALIZATION,
            "note": (
                "Normalization is used only for numerical analysis. "
                "The master transcription remains unchanged."
            )
        },
        "original_known_sequence": {
            "symbols": combined_symbols,
            "values": original_values
        },
        "tested_families": [
            "rail_fence",
            "columnar"
        ],
        "tested_parameters": {
            "rail_fence_rails": list(range(2, 9)),
            "columnar_widths": list(range(2, 9)),
            "columnar_order": "natural left-to-right"
        },
        "candidate_count": len(results),
        "candidates": results,
        "interpretation": {
            "round_trip_tests_validate_implementation_only": True,
            "frequency_is_preserved_by_transposition": True,
            "automatic_plaintext_claim": False,
            "historical_cipher_confirmed": False,
            "note": (
                "These are candidate rearrangements, not confirmed "
                "decryptions. No language score is used to select "
                "a winner. Natural column order does not exhaust "
                "all possible keyed columnar transpositions."
            )
        },
        "validation": {
            "checks": checks,
            "passed": sum(checks.values()),
            "total": len(checks),
            "all_passed": all(checks.values())
        }
    }

    with open(OUTPUT_JSON, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    report = []

    report.append("=" * 64)
    report.append("ENOCH-29 — PHASE 73 RESULTS")
    report.append("=" * 64)
    report.append("")
    report.append("ORIGINAL KNOWN SEQUENCE")
    report.append(" ".join(combined_symbols))
    report.append("")
    report.append("ORIGINAL NUMERICAL VALUES")
    report.append(str(original_values))
    report.append("")
    report.append("TRANSPOSITION CANDIDATES")

    for result in results:
        parameter = (
            f"rails={result['rails']}"
            if result["family"] == "rail_fence"
            else f"width={result['width']}"
        )

        report.append("")
        report.append(
            f"{result['family']} | {parameter} | "
            f"{result['direction']}"
        )
        report.append(" ".join(result["symbols"]))
        report.append(f"Round trip valid: {result['round_trip_valid']}")

    report.append("")
    report.append("VALIDATION")

    for name, passed in checks.items():
        report.append(f"{'PASS' if passed else 'FAIL'}: {name}")

    report.append("")
    report.append(
        f"TOTAL: {sum(checks.values())}/{len(checks)} checks passed"
    )

    report.append("")
    report.append("SCIENTIFIC LIMITATIONS")
    report.append(
        "- A successful round trip validates code, not a historical cipher."
    )
    report.append(
        "- Transposition preserves symbol frequencies."
    )
    report.append(
        "- No candidate is automatically declared plaintext."
    )
    report.append(
        "- Only natural column order was tested for columnar transposition."
    )

    with open(OUTPUT_TXT, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    print("")
    print("VALIDATION RESULTS")

    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {name}")

    print("")
    print("Known symbols analyzed:", len(combined_symbols))
    print("Rail-fence candidates:", 14)
    print("Columnar candidates:", 14)
    print("Total candidates:", len(results))
    print(
        "Round-trip tests passed:",
        sum(result["round_trip_valid"] for result in results),
        "/",
        len(results)
    )

    print("")
    print("FILES CREATED")
    print(OUTPUT_JSON.name)
    print(OUTPUT_TXT.name)

    print("")
    if all(checks.values()):
        print("PHASE 73 COMPLETED SUCCESSFULLY.")
    else:
        print("PHASE 73 COMPLETED WITH VALIDATION FAILURES.")

    print("=" * 64)


if __name__ == "__main__":
    main()
