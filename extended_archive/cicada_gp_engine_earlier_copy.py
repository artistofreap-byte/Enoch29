#!/usr/bin/env python3
"""
Experimental Gematria Primus-inspired cryptanalysis engine.

IMPORTANT:
- The included TEST_KEY is a placeholder used to make the pipeline executable.
- Results produced with TEST_KEY are demonstrations, not a verified Cicada 3301 decryption.
- The supplied ciphertext is a hard-coded research sample; its provenance is not established here.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

# =============================================================================
# GEMATRIA PRIMUS-INSPIRED ALPHABET
# =============================================================================
GP_ALPHABET = [
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA",
]
MODULUS = len(GP_ALPHABET)
CHAR_TO_INDEX = {token: idx for idx, token in enumerate(GP_ALPHABET)}

# Deliberately artificial key. It is not asserted to be Cicada's key.
# Replace only when you have a documented key hypothesis to test.
TEST_KEY = list(range(MODULUS))

DEFAULT_CIPHERTEXT = (
    "NGEOYPOHEEAWIRIHUHHYNXBJGJPUNEAFNIEDYBGRDBJYOMIFTJTHOERGPWNIESTBEMLNGDOEAEIAEREPNWO"
    "EMNGEPNEIBENCTHFLLMREAADNCWREAARAEORALBSGGBTHYDLWOCTHYDTHOEUTHDESPRRTHNOERGPWNIESTB"
    "EMLNGDOEAEIAEAFUTHORDHNEIJPXSTBEMLNGAEIAEAFUTHORKJIHGFDSAZXCVBNMTHOERGPWNIESTBEMLNG"
    "DOEAEIAEREPNWOEMNGEPNEIBENCTHFLLMREAADNCWREAARAEORALBSGGBTHYDLWOCTHYDTHOEUTHDESPRRT"
    "HNOERGPWNIESTBEMLNGDOEAEIAEAFUTHORDHNEIJPXSTBEMLNGAEIAEAFUTHORKJIHGFDSAZ"
)

TARGET_LEXICON = ["SYNTHE", "THE", "WEB", "WELCOME", "WISDOM", "PILGRIM", "REASON", "KNOW"]
IGNORED_CHARACTERS = set(" \t\r\n-.,;:!?_'\"")


def generate_fibonacci_stream(length: int, seed1: int = 3, seed2: int = 5) -> list[int]:
    """Generate a Fibonacci-like stream modulo 29."""
    if length < 0:
        raise ValueError("length must be non-negative")
    if length == 0:
        return []
    fib = [seed1 % MODULUS]
    if length == 1:
        return fib
    fib.append(seed2 % MODULUS)
    while len(fib) < length:
        fib.append((fib[-1] + fib[-2]) % MODULUS)
    return fib


def parse_input_indices(content: str) -> list[int]:
    """
    Convert a string of token labels into indices using a greedy two-character match.

    Caution: because token labels such as TH, EO, NG, OE, AE, and IA are written
    without separators, concatenated labels can be ambiguous. This parser chooses
    a two-character token whenever one is available; it does not resolve ambiguity.
    Unknown characters are skipped, matching the original script's behavior.
    """
    indices: list[int] = []
    i = 0
    while i < len(content):
        if content[i] in IGNORED_CHARACTERS:
            i += 1
            continue
        pair = content[i:i + 2]
        if len(pair) == 2 and pair in CHAR_TO_INDEX:
            indices.append(CHAR_TO_INDEX[pair])
            i += 2
        elif content[i] in CHAR_TO_INDEX:
            indices.append(CHAR_TO_INDEX[content[i]])
            i += 1
        else:
            i += 1
    return indices


def transpose_indices(indices: list[int], num_cols: int) -> list[int]:
    """Read a rectangular token grid column-by-column; leave incomplete grids unchanged."""
    if num_cols <= 0:
        raise ValueError("num_cols must be greater than zero")
    if not indices or len(indices) % num_cols != 0:
        return indices.copy()
    num_rows = len(indices) // num_cols
    grid = [indices[row * num_cols:(row + 1) * num_cols] for row in range(num_rows)]
    return [grid[row][col] for col in range(num_cols) for row in range(num_rows)]


def decode_indices(indices: Iterable[int]) -> str:
    """Convert numeric indices back into alphabet token labels."""
    return "".join(GP_ALPHABET[value % MODULUS] for value in indices)


def count_lexicon_matches(candidate: str, lexicon: Iterable[str]) -> list[str]:
    """Return lexicon terms found as substrings in a candidate string."""
    return [word for word in lexicon if word in candidate]


def decrypt_candidates(
    tokens: list[int],
    key: list[int],
    fib_stream: list[int],
    num_cols: int = 5,
) -> dict[str, dict[str, object]]:
    """Run the two experimental dynamic modes and a repeating-key baseline."""
    if not key:
        raise ValueError("key must contain at least one integer")
    if any(not isinstance(value, int) for value in key):
        raise ValueError("key values must be integers")

    working = transpose_indices(tokens, num_cols)
    candidates: dict[str, dict[str, object]] = {}

    # Mode 1: key index uses the token position plus Fibonacci offset.
    mode1 = []
    for idx, cipher_value in enumerate(working):
        f_offset = fib_stream[idx]
        key_index = (idx + f_offset) % len(key)
        key_shift = key[key_index] % MODULUS
        total_shift = (key_shift - f_offset) % MODULUS
        mode1.append((cipher_value - total_shift) % MODULUS)
    candidates["Interlocking Fibonacci Key Index"] = {
        "text": decode_indices(mode1),
        "indices": mode1,
    }

    # Mode 2: key index is affected by a running sum of ciphertext token values.
    mode2 = []
    running_modifier = 0
    for idx, cipher_value in enumerate(working):
        f_offset = fib_stream[idx]
        key_index = (idx + running_modifier) % len(key)
        key_shift = key[key_index] % MODULUS
        total_shift = (key_shift - f_offset) % MODULUS
        mode2.append((cipher_value - total_shift) % MODULUS)
        running_modifier = (running_modifier + cipher_value) % len(key)
    candidates["Value-Based Ciphertext Feedback Progression"] = {
        "text": decode_indices(mode2),
        "indices": mode2,
    }

    # Baseline: repeat the key in sequence, retaining the original formula.
    baseline = []
    for idx, cipher_value in enumerate(working):
        key_shift = key[idx % len(key)] % MODULUS
        f_offset = fib_stream[idx]
        total_shift = (key_shift - f_offset) % MODULUS
        baseline.append((cipher_value - total_shift) % MODULUS)
    candidates["Repeating-Key Baseline"] = {
        "text": decode_indices(baseline),
        "indices": baseline,
    }

    return candidates


def run_master_engine(
    ciphertext: str = DEFAULT_CIPHERTEXT,
    key: list[int] | None = None,
    num_cols: int = 5,
    report_path: Path | None = None,
) -> str:
    """Run the experimental pipeline, print a report, and optionally save it."""
    active_key = TEST_KEY.copy() if key is None else key.copy()
    tokens = parse_input_indices(ciphertext)
    fib_stream = generate_fibonacci_stream(len(tokens), seed1=3, seed2=5)
    candidates = decrypt_candidates(tokens, active_key, fib_stream, num_cols)

    lines = [
        "=" * 72,
        "EXPERIMENTAL GEMATRIA PRIMUS-INSPIRED CRYPTANALYSIS REPORT",
        "=" * 72,
        f"Input characters: {len(ciphertext)}",
        f"Parsed tokens: {len(tokens)}",
        f"Columns: {num_cols}",
        f"Key label: {'TEST_KEY (placeholder)' if key is None else 'user-supplied key'}",
        "WARNING: output is exploratory and is not a verified Cicada 3301 decryption.",
        "WARNING: greedy token parsing may be ambiguous when token labels are concatenated.",
        "",
    ]

    ranked = []
    for mode, result in candidates.items():
        text = str(result["text"])
        matches = count_lexicon_matches(text, TARGET_LEXICON)
        ranked.append((len(matches), mode, text, matches))
        lines.extend([
            f"--- {mode} ---",
            f"Lexicon matches ({len(matches)}): {', '.join(matches) if matches else 'none'}",
            text,
            "",
        ])

    ranked.sort(key=lambda item: item[0], reverse=True)
    lines.extend([
        "--- SCORING NOTE ---",
        "Candidates are listed for comparison; lexicon substring counts are only a weak heuristic.",
        "A candidate is not validated unless it is supported by an independently known plaintext,",
        "reproducible cryptographic evidence, and a documented source for the ciphertext/key.",
    ])
    report = "\n".join(lines)
    print(report)

    if report_path is not None:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(report + "\n", encoding="utf-8")
        print(f"\nReport saved to: {report_path}")

    return report


def run_self_tests() -> None:
    """Small deterministic tests for the utility functions."""
    assert len(GP_ALPHABET) == 29
    assert len(generate_fibonacci_stream(0)) == 0
    assert generate_fibonacci_stream(5) == [3, 5, 8, 13, 21]
    assert parse_input_indices("F U TH") == [CHAR_TO_INDEX["F"], CHAR_TO_INDEX["U"], CHAR_TO_INDEX["TH"]]
    assert transpose_indices([0, 1, 2, 3, 4, 5], 2) == [0, 2, 4, 1, 3, 5]
    assert transpose_indices([0, 1, 2], 2) == [0, 1, 2]
    assert decode_indices([0, 1, 2]) == "FUTH"
    print("All self-tests passed.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Experimental Gematria Primus-inspired analysis engine")
    parser.add_argument("--test", action="store_true", help="run built-in self-tests and exit")
    parser.add_argument("--report", type=Path, default=Path("master_report.txt"), help="report output path")
    parser.add_argument("--columns", type=int, default=5, help="transposition column count (default: 5)")
    args = parser.parse_args()

    if args.test:
        run_self_tests()
        return
    run_master_engine(num_cols=args.columns, report_path=args.report)


if __name__ == "__main__":
    main()
