
import json
import hashlib
from pathlib import Path
from datetime import datetime

PROJECT = Path(__file__).resolve().parent

MASTER_FILE = PROJECT / "phase60_master_transcription.json"
OUTPUT_JSON = PROJECT / "phase83_master_verification.json"
OUTPUT_TXT = PROJECT / "phase83_master_verification.txt"

EXPECTED_HASH = (
    "fc83935f9af7c77b0456651d4047f1aff77b61f259271f164a05416223817b4d"
)

APPROVED_RED = [
    "[UNKNOWN]", "H", "E", "O", "G", "M",
    "IA/IO", "F", "S/Z", "Y", "NG/ING"
]

APPROVED_BLACK = [
    "W", "J", "G", "AE", "F", "J", "OE"
]


def collect_strings(value):
    """Collect all string values stored in the JSON."""
    found = []

    if isinstance(value, dict):
        for key, item in value.items():
            found.extend(collect_strings(key))
            found.extend(collect_strings(item))

    elif isinstance(value, list):
        for item in value:
            found.extend(collect_strings(item))

    elif isinstance(value, str):
        found.append(value)

    return found


print("=" * 65)
print("PHASE 83 — MASTER TRANSCRIPTION VERIFICATION")
print("=" * 65)

if not MASTER_FILE.exists():
    raise FileNotFoundError(
        f"Master transcription not found: {MASTER_FILE}"
    )

# Read original bytes without modifying the file.
raw_bytes = MASTER_FILE.read_bytes()

actual_hash = hashlib.sha256(raw_bytes).hexdigest()
hash_matches = actual_hash == EXPECTED_HASH

# Parse JSON.
data = json.loads(raw_bytes.decode("utf-8"))

all_strings = collect_strings(data)
serialized = json.dumps(data, ensure_ascii=False)

# Check approved labels in the stored JSON.
red_checks = {
    token: token in all_strings or token in serialized
    for token in APPROVED_RED
}

black_checks = {
    token: token in all_strings or token in serialized
    for token in APPROVED_BLACK
}

red_passed = sum(red_checks.values())
black_passed = sum(black_checks.values())

# Check unknown marker and total approved symbol count.
unknown_present = (
    "[UNKNOWN]" in all_strings or "[UNKNOWN]" in serialized
)

total_expected = len(APPROVED_RED) + len(APPROVED_BLACK)
total_found = red_passed + black_passed

report = {
    "phase": 83,
    "title": "Master Transcription Verification",
    "timestamp": datetime.now().isoformat(),
    "source_file": MASTER_FILE.name,
    "expected_sha256": EXPECTED_HASH,
    "actual_sha256": actual_hash,
    "hash_match": hash_matches,
    "approved_red_symbols": APPROVED_RED,
    "approved_black_symbols": APPROVED_BLACK,
    "red_symbol_checks": red_checks,
    "black_symbol_checks": black_checks,
    "red_checks_passed": red_passed,
    "black_checks_passed": black_passed,
    "total_expected_labels": total_expected,
    "total_labels_found": total_found,
    "unknown_marker_present": unknown_present,
    "original_file_modified": False,
}

# Determine verification status.
if hash_matches and total_found == total_expected:
    report["status"] = "PASS"
    report["conclusion"] = (
        "The master file matches the Phase 82 SHA-256 fingerprint, "
        "and all approved transcription labels were found."
    )
elif hash_matches:
    report["status"] = "HASH_MATCH_LABEL_REVIEW"
    report["conclusion"] = (
        "The file fingerprint matches Phase 82, but not every "
        "approved label was found using the current JSON text check."
    )
else:
    report["status"] = "HASH_MISMATCH"
    report["conclusion"] = (
        "The current master file does not match the Phase 82 "
        "fingerprint. The file may have changed since Phase 82."
    )

# Save separate reports; do not overwrite the master file.
OUTPUT_JSON.write_text(
    json.dumps(report, indent=4, ensure_ascii=False),
    encoding="utf-8"
)

summary = [
    "=" * 65,
    "PHASE 83 — MASTER TRANSCRIPTION VERIFICATION",
    "=" * 65,
    f"Source file: {MASTER_FILE.name}",
    f"Expected SHA-256: {EXPECTED_HASH}",
    f"Actual SHA-256:   {actual_hash}",
    f"Hash match: {hash_matches}",
    "",
    f"Red labels found: {red_passed}/{len(APPROVED_RED)}",
    f"Black labels found: {black_passed}/{len(APPROVED_BLACK)}",
    f"Total labels found: {total_found}/{total_expected}",
    f"Unknown marker present: {unknown_present}",
    "",
    f"STATUS: {report['status']}",
    f"CONCLUSION: {report['conclusion']}",
    "",
    f"JSON report: {OUTPUT_JSON.name}",
    f"Text report: {OUTPUT_TXT.name}",
]

OUTPUT_TXT.write_text("\n".join(summary), encoding="utf-8")

print("\n".join(summary))
print("\nPHASE 83 COMPLETE")
