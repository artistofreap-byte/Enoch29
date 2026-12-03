
import json
import hashlib
from pathlib import Path
from datetime import datetime

PROJECT = Path(__file__).resolve().parent

MASTER_FILE = PROJECT / "phase60_master_transcription.json"
OUTPUT_JSON = PROJECT / "phase83b_sequence_verification.json"
OUTPUT_TXT = PROJECT / "phase83b_sequence_verification.txt"

EXPECTED_HASH = (
    "fc83935f9af7c77b0456651d4047f1aff77b61f259271f164a05416223817b4d"
)

EXPECTED_RED = [
    "[UNKNOWN]", "H", "E", "O", "G", "M",
    "IA/IO", "F", "S/Z", "Y", "NG/ING"
]

EXPECTED_BLACK = [
    "W", "J", "G", "AE", "F", "J", "OE"
]


def find_string_sequences(value, path="$"):
    """Find lists containing strings and preserve their positions."""
    found = []

    if isinstance(value, dict):
        for key, item in value.items():
            found.extend(
                find_string_sequences(item, f"{path}.{key}")
            )

    elif isinstance(value, list):
        if all(isinstance(item, str) for item in value):
            found.append({
                "path": path,
                "sequence": value
            })
        else:
            for index, item in enumerate(value):
                found.extend(
                    find_string_sequences(item, f"{path}[{index}]")
                )

    return found


def find_contiguous_sequence(expected, sequences):
    """Find an exact, ordered sequence inside stored string lists."""
    matches = []

    for entry in sequences:
        actual = entry["sequence"]
        length = len(expected)

        for start in range(len(actual) - length + 1):
            if actual[start:start + length] == expected:
                matches.append({
                    "path": entry["path"],
                    "start_position": start,
                    "matched_sequence": actual[start:start + length]
                })

    return matches


print("=" * 65)
print("PHASE 83B — SEQUENCE POSITION VERIFICATION")
print("=" * 65)

if not MASTER_FILE.exists():
    raise FileNotFoundError(MASTER_FILE)

raw = MASTER_FILE.read_bytes()
actual_hash = hashlib.sha256(raw).hexdigest()

with MASTER_FILE.open("r", encoding="utf-8") as file:
    data = json.load(file)

hash_match = actual_hash == EXPECTED_HASH

sequences = find_string_sequences(data)

red_matches = find_contiguous_sequence(EXPECTED_RED, sequences)
black_matches = find_contiguous_sequence(EXPECTED_BLACK, sequences)

# Count occurrences across all stored string arrays.
all_tokens = [
    token
    for entry in sequences
    for token in entry["sequence"]
]

red_counts = {
    token: all_tokens.count(token)
    for token in sorted(set(EXPECTED_RED))
}

black_counts = {
    token: all_tokens.count(token)
    for token in sorted(set(EXPECTED_BLACK))
}

# Report every discovered string-array path for manual inspection.
discovered_arrays = [
    {
        "path": entry["path"],
        "length": len(entry["sequence"]),
        "sequence": entry["sequence"]
    }
    for entry in sequences
]

report = {
    "phase": "83B",
    "title": "Sequence Position Verification",
    "timestamp": datetime.now().isoformat(),
    "source_file": MASTER_FILE.name,
    "expected_sha256": EXPECTED_HASH,
    "actual_sha256": actual_hash,
    "hash_match": hash_match,
    "expected_red_sequence": EXPECTED_RED,
    "expected_black_sequence": EXPECTED_BLACK,
    "red_exact_sequence_matches": red_matches,
    "black_exact_sequence_matches": black_matches,
    "red_sequence_verified": bool(red_matches),
    "black_sequence_verified": bool(black_matches),
    "red_token_occurrence_counts": red_counts,
    "black_token_occurrence_counts": black_counts,
    "discovered_string_arrays": discovered_arrays,
    "original_file_modified": False
}

if hash_match and red_matches and black_matches:
    report["status"] = "PASS"
    report["conclusion"] = (
        "Both approved sequences were found in exact order, "
        "and the master file fingerprint matches."
    )
elif hash_match:
    report["status"] = "HASH_MATCH_SEQUENCE_REVIEW"
    report["conclusion"] = (
        "The master fingerprint matches, but one or both complete "
        "sequences were not found as contiguous string arrays. "
        "Review the discovered arrays before drawing conclusions."
    )
else:
    report["status"] = "HASH_MISMATCH"
    report["conclusion"] = (
        "The master file fingerprint differs from the Phase 82 value."
    )

OUTPUT_JSON.write_text(
    json.dumps(report, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

summary = [
    "=" * 65,
    "PHASE 83B — SEQUENCE POSITION VERIFICATION",
    "=" * 65,
    f"Master file: {MASTER_FILE.name}",
    f"Expected SHA-256: {EXPECTED_HASH}",
    f"Actual SHA-256:   {actual_hash}",
    f"Hash match: {hash_match}",
    "",
    f"Red sequence: {bool(red_matches)}",
    f"Red exact matches: {len(red_matches)}",
    f"Black sequence: {bool(black_matches)}",
    f"Black exact matches: {len(black_matches)}",
    "",
    "Black symbol occurrence counts:",
]

for token, count in black_counts.items():
    summary.append(f"  {token}: {count}")

summary.extend([
    "",
    f"String arrays discovered: {len(discovered_arrays)}",
    f"STATUS: {report['status']}",
    f"CONCLUSION: {report['conclusion']}",
    "",
    f"JSON report: {OUTPUT_JSON.name}",
    f"Text report: {OUTPUT_TXT.name}"
])

OUTPUT_TXT.write_text("\n".join(summary), encoding="utf-8")

print("\n".join(summary))

print("\nDISCOVERED STRING ARRAYS:")
for entry in discovered_arrays:
    print(f"\n{entry['path']}:")
    print(entry["sequence"])

print("\nPHASE 83B COMPLETE")
