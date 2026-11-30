#!/usr/bin/env python3
"""
Tenviora Technologies
Experimental Gematria Primus-Inspired Cryptanalysis Engine

Research disclaimer:
- The default key is artificial, not a recovered Cicada 3301 key.
- The included ciphertext sample has not been independently authenticated.
- The methods are experimental hypotheses, not a verified Cicada solution.
- Parameter rankings are heuristic and do not establish a correct decryption.
"""

import argparse
from pathlib import Path

# ============================================================
# 1. ALPHABET AND DEFAULT SAMPLE
# ============================================================

GP_ALPHABET = [
    "F", "U", "TH", "O", "R", "C", "G", "W", "H", "N",
    "I", "J", "EO", "P", "X", "S", "T", "B", "E", "M",
    "L", "NG", "D", "OE", "A", "AE", "Y", "IA", "EA"
]
MODULUS = len(GP_ALPHABET)
CHAR_TO_INDEX = {token: index for index, token in enumerate(GP_ALPHABET)}
TEST_KEY = list(range(MODULUS))  # Artificial demonstration key only.

DEFAULT_CIPHERTEXT = (
    "NGEOYPOHEEAWIRIHUHHYNXBJGJPUNEAFNIEDYBGRDBJYOMIFTJTHOERGPWNIESTBEMLNGDOEAEIAEREPNWO"
    "EMNGEPNEIBENCTHFLLMREAADNCWREAARAEORALBSGGBTHYDLWOCTHYDTHOEUTHDESPRRTHNOERGPWNIESTB"
    "EMLNGDOEAEIAEAFUTHORDHNEIJPXSTBEMLNGAEIAEAFUTHORKJIHGFDSAZXCVBNMTHOERGPWNIESTBEMLNG"
    "DOEAEIAEREPNWOEMNGEPNEIBENCTHFLLMREAADNCWREAARAEORALBSGGBTHYDLWOCTHYDTHOEUTHDESPRRT"
    "HNOERGPWNIESTBEMLNGDOEAEIAEAFUTHORDHNEIJPXSTBEMLNGAEIAEAFUTHORKJIHGFDSAZ"
)

TARGET_LEXICON = [
    "SYNTHE", "THE", "WEB", "WELCOME", "WISDOM", "PILGRIM", "REASON", "KNOW"
]
COMMON_FRAGMENTS = [
    "THE", "AND", "ING", "ION", "ENT", "TH", "HE", "ER", "AN", "RE",
    "ON", "AT", "EN", "ND", "TI", "ES", "OR", "TE", "OF", "ED"
]
IGNORED_CHARACTERS = set(" \t\r\n-.,;:!?_'\"")


# ============================================================
# 2. CORE FUNCTIONS
# ============================================================

def generate_fibonacci_stream(length, seed1=3, seed2=5):
    """Generate a Fibonacci-like stream modulo 29."""
    if length < 0:
        raise ValueError("Length cannot be negative.")
    if length == 0:
        return []
    fib = [seed1 % MODULUS]
    if length == 1:
        return fib
    fib.append(seed2 % MODULUS)
    while len(fib) < length:
        fib.append((fib[-1] + fib[-2]) % MODULUS)
    return fib


def parse_input_indices(content):
    """
    Parse alphabet labels using greedy two-character matching.
    Concatenated labels can be ambiguous; this is a documented limitation.
    """
    indices = []
    position = 0
    content = content.upper()
    while position < len(content):
        char = content[position]
        if char in IGNORED_CHARACTERS:
            position += 1
            continue
        pair = content[position:position + 2]
        if pair in CHAR_TO_INDEX:
            indices.append(CHAR_TO_INDEX[pair])
            position += 2
        elif char in CHAR_TO_INDEX:
            indices.append(CHAR_TO_INDEX[char])
            position += 1
        else:
            position += 1
    return indices


def parse_custom_key(key_text):
    """Parse a comma-separated numerical key."""
    if key_text is None:
        return None
    try:
        values = [int(part.strip()) for part in key_text.split(",") if part.strip()]
    except ValueError as exc:
        raise ValueError(
            "Key must be comma-separated integers, e.g. 0,1,2,3,4"
        ) from exc
    if not values:
        raise ValueError("The custom key cannot be empty.")
    return values


def transpose_indices(indices, num_cols):
    """Read a complete rectangular grid column by column."""
    if num_cols <= 0:
        raise ValueError("Number of columns must be positive.")
    if not indices or len(indices) % num_cols != 0:
        return indices.copy()
    rows = len(indices) // num_cols
    grid = [indices[r * num_cols:(r + 1) * num_cols] for r in range(rows)]
    return [grid[row][col] for col in range(num_cols) for row in range(rows)]


def decode_indices(indices):
    """Convert numerical indices into concatenated alphabet token labels."""
    return "".join(GP_ALPHABET[index % MODULUS] for index in indices)


def find_lexicon_matches(candidate):
    """Find configured target strings appearing as substrings."""
    return [word for word in TARGET_LEXICON if word in candidate]


def heuristic_score(candidate):
    """
    Transparent, intentionally weak ranking heuristic.
    Counts common fragments and target words; it is NOT a plaintext detector.
    """
    target_hits = find_lexicon_matches(candidate)
    fragment_hits = sum(candidate.count(fragment) for fragment in COMMON_FRAGMENTS)
    return len(target_hits) * 10 + fragment_hits, target_hits, fragment_hits


# ============================================================
# 3. DECRYPTION CANDIDATES
# ============================================================

def decrypt_candidates(tokens, key, fib_stream, num_cols=5):
    """Run two experimental methods and a repeating-key baseline."""
    if not key:
        raise ValueError("The key cannot be empty.")
    if any(not isinstance(value, int) for value in key):
        raise ValueError("All key values must be integers.")
    working = transpose_indices(tokens, num_cols)
    if len(fib_stream) < len(working):
        raise ValueError("Fibonacci stream is shorter than the token stream.")

    candidates = {}

    mode1 = []
    for i, cipher_value in enumerate(working):
        fib_offset = fib_stream[i]
        key_shift = key[(i + fib_offset) % len(key)] % MODULUS
        total_shift = (key_shift - fib_offset) % MODULUS
        mode1.append((cipher_value - total_shift) % MODULUS)
    candidates["Interlocking Fibonacci Key Index"] = decode_indices(mode1)

    mode2 = []
    running_modifier = 0
    for i, cipher_value in enumerate(working):
        fib_offset = fib_stream[i]
        key_shift = key[(i + running_modifier) % len(key)] % MODULUS
        total_shift = (key_shift - fib_offset) % MODULUS
        mode2.append((cipher_value - total_shift) % MODULUS)
        running_modifier = (running_modifier + cipher_value) % len(key)
    candidates["Value-Based Ciphertext Feedback Progression"] = decode_indices(mode2)

    baseline = []
    for i, cipher_value in enumerate(working):
        key_shift = key[i % len(key)] % MODULUS
        fib_offset = fib_stream[i]
        total_shift = (key_shift - fib_offset) % MODULUS
        baseline.append((cipher_value - total_shift) % MODULUS)
    candidates["Repeating-Key Baseline"] = decode_indices(baseline)

    return candidates


def analyze_configuration(tokens, key, columns, seed1, seed2):
    """Evaluate one combination of columns and Fibonacci seeds."""
    stream = generate_fibonacci_stream(len(tokens), seed1, seed2)
    candidates = decrypt_candidates(tokens, key, stream, num_cols=columns)
    results = []
    for method, candidate in candidates.items():
        score, target_hits, fragment_hits = heuristic_score(candidate)
        results.append({
            "score": score,
            "method": method,
            "candidate": candidate,
            "target_hits": target_hits,
            "fragment_hits": fragment_hits,
            "columns": columns,
            "seed1": seed1,
            "seed2": seed2,
        })
    return results


# ============================================================
# 4. REPORTING
# ============================================================

def format_report(ciphertext, tokens, key, columns, seed1, seed2, candidates):
    using_test_key = key is None
    key_values = TEST_KEY.copy() if using_test_key else key.copy()
    lines = [
        "=" * 76,
        "TENVIORA TECHNOLOGIES",
        "EXPERIMENTAL GEMATRIA PRIMUS CRYPTANALYSIS REPORT",
        "=" * 76,
        f"Input characters: {len(ciphertext)}",
        f"Parsed tokens: {len(tokens)}",
        f"Transposition columns: {columns}",
        f"Fibonacci seed 1: {seed1}",
        f"Fibonacci seed 2: {seed2}",
        f"Key length: {len(key_values)}",
        "Key type: " + ("ARTIFICIAL TEST KEY" if using_test_key else "USER-SUPPLIED NUMERICAL KEY"),
        "",
        "IMPORTANT RESEARCH LIMITATIONS:",
        "This output is NOT verified Cicada 3301 plaintext.",
        "The ciphertext source and key have not been independently verified.",
        "Greedy multi-character token parsing may be ambiguous.",
        "The candidate ranking is a weak heuristic, not proof of plaintext.",
        "",
    ]
    for item in candidates:
        matches = item.get("target_hits", [])
        lines.extend([
            "-" * 76,
            f"METHOD: {item['method']}",
            f"Heuristic score: {item['score']}",
            f"Target-word matches: {len(matches)}",
            "Matched words: " + (", ".join(matches) if matches else "None"),
            f"Common-fragment hits: {item.get('fragment_hits', 0)}",
            "",
            "CANDIDATE OUTPUT:",
            item["candidate"],
            "",
        ])
    lines.extend([
        "-" * 76,
        "VALIDATION NOTES",
        "Word and fragment matches alone do not establish successful decryption.",
        "Use authenticated ciphertext, a documented cipher hypothesis, and",
        "independent validation before making claims about a solution.",
        "=" * 76,
    ])
    return "\n".join(lines)


def save_text(path, content):
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(content.rstrip() + "\n", encoding="utf-8")
    return output_path.resolve()


# ============================================================
# 5. AUTOMATIC PARAMETER SEARCH
# ============================================================

def run_parameter_search(
    ciphertext,
    key,
    columns_values,
    seed_values,
    report_path,
    top_n=10
):
    """
    Search selected column counts and seed pairs.
    Ranking is heuristic only; it cannot verify a decryption.
    """
    tokens = parse_input_indices(ciphertext)
    active_key = TEST_KEY.copy() if key is None else key.copy()
    results = []

    for columns in columns_values:
        if columns <= 0:
            raise ValueError("All column counts must be positive.")
        for seed1 in seed_values:
            for seed2 in seed_values:
                results.extend(
                    analyze_configuration(
                        tokens, active_key, columns, seed1, seed2
                    )
                )

    results.sort(key=lambda item: item["score"], reverse=True)
    top_n = max(1, top_n)
    chosen = results[:top_n]

    lines = [
        "=" * 76,
        "TENVIORA TECHNOLOGIES",
        "AUTOMATED PARAMETER SEARCH REPORT",
        "=" * 76,
        f"Parsed tokens: {len(tokens)}",
        f"Columns tested: {', '.join(map(str, columns_values))}",
        f"Seed values tested: {', '.join(map(str, seed_values))}",
        f"Parameter combinations: {len(columns_values) * len(seed_values) ** 2}",
        f"Candidate methods evaluated: {len(results)}",
        f"Key type: {'ARTIFICIAL TEST KEY' if key is None else 'USER-SUPPLIED NUMERICAL KEY'}",
        "",
        "WARNING: Scores are heuristic rankings only. A high score does not",
        "prove the candidate is plaintext or that Cicada 3301 has been solved.",
        "The search may favor common fragments by chance.",
        "",
        "TOP CANDIDATES",
        "-" * 76,
    ]

    for rank, item in enumerate(chosen, start=1):
        matches = item["target_hits"]
        lines.extend([
            f"RANK {rank}",
            f"Score: {item['score']}",
            f"Method: {item['method']}",
            f"Columns: {item['columns']}",
            f"Seed 1: {item['seed1']}",
            f"Seed 2: {item['seed2']}",
            "Target matches: " + (", ".join(matches) if matches else "None"),
            f"Common-fragment hits: {item['fragment_hits']}",
            "Candidate:",
            item["candidate"],
            "",
        ])

    lines.append("=" * 76)
    report = "\n".join(lines)
    print(report)
    if report_path:
        saved = save_text(report_path, report)
        print(f"\nSearch report saved to: {saved}")
    return results


# ============================================================
# 6. SELF-TESTS
# ============================================================

def run_self_tests():
    assert len(GP_ALPHABET) == 29
    assert generate_fibonacci_stream(0) == []
    assert generate_fibonacci_stream(1) == [3]
    assert generate_fibonacci_stream(5) == [3, 5, 8, 13, 21]
    assert parse_input_indices("F U TH") == [
        CHAR_TO_INDEX["F"], CHAR_TO_INDEX["U"], CHAR_TO_INDEX["TH"]
    ]
    assert transpose_indices([0, 1, 2, 3, 4, 5], 2) == [0, 2, 4, 1, 3, 5]
    assert transpose_indices([0, 1, 2], 2) == [0, 1, 2]
    assert decode_indices([0, 1, 2]) == "FUTH"
    assert parse_custom_key("0,1,2") == [0, 1, 2]
    assert parse_custom_key(None) is None
    sample = analyze_configuration([0, 1, 2, 3, 4], TEST_KEY, 1, 3, 5)
    assert len(sample) == 3
    assert all("candidate" in item and "score" in item for item in sample)
    print("All self-tests passed.")


# ============================================================
# 7. COMMAND-LINE INTERFACE
# ============================================================

def parse_int_list(value, argument_name):
    try:
        numbers = [int(part.strip()) for part in value.split(",") if part.strip()]
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"{argument_name} must be comma-separated integers."
        ) from exc
    if not numbers:
        raise argparse.ArgumentTypeError(f"{argument_name} cannot be empty.")
    return numbers


def main():
    parser = argparse.ArgumentParser(
        description="Experimental Gematria Primus-inspired cryptanalysis engine"
    )
    parser.add_argument("--test", action="store_true", help="Run self-tests and exit.")
    parser.add_argument("--search", action="store_true", help="Run automatic parameter search.")
    parser.add_argument("--report", default="master_report.txt", help="Report output path.")
    parser.add_argument("--columns", type=int, default=5, help="Columns for normal analysis.")
    parser.add_argument("--seed1", type=int, default=3, help="First Fibonacci seed.")
    parser.add_argument("--seed2", type=int, default=5, help="Second Fibonacci seed.")
    parser.add_argument("--key", default=None, help="Optional comma-separated numerical key.")
    parser.add_argument(
        "--search-columns", default="3,4,5,6,7,8",
        help="Columns to test in search, e.g. 3,4,5,6,7,8."
    )
    parser.add_argument(
        "--search-seeds", default="0,1,2,3,4,5,8,13",
        help="Seed values to test in search, e.g. 0,1,2,3,5,8,13."
    )
    parser.add_argument("--top", type=int, default=10, help="Top candidates to include in search report.")
    parser.add_argument(
        "--ciphertext-file", default=None,
        help="Optional UTF-8 text file containing ciphertext to analyze."
    )

    args = parser.parse_args()

    if args.test:
        run_self_tests()
        return

    try:
        key = parse_custom_key(args.key)
        ciphertext = DEFAULT_CIPHERTEXT
        if args.ciphertext_file:
            ciphertext = Path(args.ciphertext_file).read_text(encoding="utf-8")

        if args.search:
            columns_values = parse_int_list(args.search_columns, "--search-columns")
            seed_values = parse_int_list(args.search_seeds, "--search-seeds")
            if any(value <= 0 for value in columns_values):
                parser.error("All --search-columns values must be positive.")
            run_parameter_search(
                ciphertext=ciphertext,
                key=key,
                columns_values=columns_values,
                seed_values=seed_values,
                report_path=args.report,
                top_n=args.top
            )
        else:
            if args.columns <= 0:
                parser.error("--columns must be positive.")
            tokens = parse_input_indices(ciphertext)
            active_key = TEST_KEY.copy() if key is None else key.copy()
            stream = generate_fibonacci_stream(len(tokens), args.seed1, args.seed2)
            candidate_map = decrypt_candidates(tokens, active_key, stream, args.columns)
            records = []
            for method, candidate in candidate_map.items():
                score, target_hits, fragment_hits = heuristic_score(candidate)
                records.append({
                    "method": method,
                    "candidate": candidate,
                    "score": score,
                    "target_hits": target_hits,
                    "fragment_hits": fragment_hits,
                })
            report = format_report(
                ciphertext, tokens, key, args.columns, args.seed1, args.seed2, records
            )
            print(report)
            if args.report:
                saved = save_text(args.report, report)
                print(f"\nReport saved to: {saved}")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
