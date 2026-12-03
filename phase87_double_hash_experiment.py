
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT = Path(__file__).resolve().parent

OUTPUT_JSON = PROJECT / "phase87_hash_experiment.json"
OUTPUT_TXT = PROJECT / "phase87_hash_experiment.txt"

# Original Phase 86B transcription fingerprint
FIRST_HASH = (
    "2f9ea0d52814ee9e518860be8aae5ba0330738765156d80fef2973ab461c8fde"
)

# Independently calculated hash of the first hash as text
EXPECTED_SECOND_HASH = (
    "12b7fe5d3c881a2a1992b2dbe034aeacc379058b15e92385034a4fdd90c996b1"
)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


print("=" * 65)
print("PHASE 87 — DOUBLE SHA-256 EXPERIMENT")
print("=" * 65)

# Test 1: Hash the original hexadecimal fingerprint as UTF-8 text.
test1_input = FIRST_HASH.encode("utf-8")
test1_result = sha256(test1_input)

# Test 2: Hash the hexadecimal fingerprint as raw decoded bytes.
test2_input = bytes.fromhex(FIRST_HASH)
test2_result = sha256(test2_input)

# Test 3: Hash the first fingerprint again as text.
# This independently confirms the online calculator result.
test3_input = test1_result.encode("utf-8")
test3_result = sha256(test3_input)

results = [
    {
        "test": 1,
        "name": "Original hash as UTF-8 text",
        "input": FIRST_HASH,
        "input_encoding": "UTF-8",
        "input_bytes": len(test1_input),
        "sha256": test1_result
    },
    {
        "test": 2,
        "name": "Original hash decoded into raw bytes",
        "input": FIRST_HASH,
        "input_encoding": "Hex decoded to bytes",
        "input_bytes": len(test2_input),
        "sha256": test2_result
    },
    {
        "test": 3,
        "name": "Double hash as UTF-8 text",
        "input": test1_result,
        "input_encoding": "UTF-8",
        "input_bytes": len(test3_input),
        "sha256": test3_result
    }
]

for item in results:
    print(f"\nTEST {item['test']}: {item['name']}")
    print(f"Encoding: {item['input_encoding']}")
    print(f"Input bytes: {item['input_bytes']}")
    print(f"SHA-256: {item['sha256']}")

online_match = test1_result == EXPECTED_SECOND_HASH

print("\n" + "=" * 65)
print("COMPARISON")
print("=" * 65)

print(f"Online calculator match: {online_match}")
print(f"Text hash differs from raw-byte hash: {test1_result != test2_result}")
print(f"Double hash result: {test3_result}")

report = {
    "phase": 87,
    "title": "Double SHA-256 and Binary Hash Experiment",
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "original_fingerprint": FIRST_HASH,
    "tests": results,
    "online_calculator_expected": EXPECTED_SECOND_HASH,
    "online_calculator_match": online_match,
    "text_and_binary_results_differ": test1_result != test2_result,
    "limitations": [
        "Hashing is not decryption.",
        "Different input encodings produce different fingerprints.",
        "These experiments do not establish external provenance.",
        "No hidden message is inferred from the hash values."
    ]
}

OUTPUT_JSON.write_text(
    json.dumps(report, indent=4),
    encoding="utf-8"
)

summary = [
    "PHASE 87 — HASH EXPERIMENT RESULTS",
    "=" * 55,
    f"Online calculator match: {online_match}",
    f"Text versus binary results differ: {test1_result != test2_result}",
    "",
]

for item in results:
    summary.append(
        f"Test {item['test']}: {item['name']}\n"
        f"SHA-256: {item['sha256']}\n"
    )

summary.extend([
    f"JSON report: {OUTPUT_JSON.name}",
    f"Text report: {OUTPUT_TXT.name}",
    "",
    "PHASE 87 COMPLETE"
])

OUTPUT_TXT.write_text("\n".join(summary), encoding="utf-8")

print("\n" + "\n".join(summary))
