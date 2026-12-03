
import json
import hashlib
import re
from pathlib import Path
from datetime import datetime

PROJECT = Path(__file__).resolve().parent

TARGET_HASH = (
    "fc83935f9af7c77b0456651d4047f1aff77b61f259271f164a05416223817b4d"
)

REPORTS = [
    "phase72_transcription_sensitivity.json",
    "phase73_transposition_analysis.json",
    "phase74_periodic_block_analysis.json",
]

OUTPUT_JSON = PROJECT / "phase82_third_hash_origin_trace.json"
OUTPUT_TXT = PROJECT / "phase82_third_hash_origin_trace.txt"

results = {
    "phase": 82,
    "title": "Third Hash Origin Trace",
    "target_hash": TARGET_HASH,
    "timestamp": datetime.now().isoformat(),
    "report_matches": [],
    "script_matches": [],
    "hash_generation_references": [],
    "file_hash_comparisons": [],
    "conclusion": "",
}


def inspect_json(value, path="$"):
    """Find exact target values and other 64-character hex strings."""
    matches = []

    if isinstance(value, dict):
        for key, item in value.items():
            matches.extend(inspect_json(item, f"{path}.{key}"))

    elif isinstance(value, list):
        for index, item in enumerate(value):
            matches.extend(inspect_json(item, f"{path}[{index}]"))

    elif isinstance(value, str):
        if value.lower() == TARGET_HASH:
            matches.append({
                "json_path": path,
                "value": value,
                "match_type": "EXACT_TARGET_MATCH"
            })

        elif re.fullmatch(r"[0-9a-fA-F]{64}", value):
            matches.append({
                "json_path": path,
                "value": value,
                "match_type": "OTHER_64_CHARACTER_HEX_VALUE"
            })

    return matches


print("=" * 65)
print("PHASE 82 — THIRD HASH ORIGIN TRACE")
print("=" * 65)

# ---------------------------------------------------------
# 1. Inspect the Phase 72–74 JSON reports
# ---------------------------------------------------------

print("\n[1] Inspecting research reports...")

for filename in REPORTS:
    path = PROJECT / filename

    if not path.exists():
        print(f"NOT FOUND: {filename}")
        continue

    raw_bytes = path.read_bytes()
    raw_sha256 = hashlib.sha256(raw_bytes).hexdigest()

    report_record = {
        "file": filename,
        "raw_file_sha256": raw_sha256,
        "target_embedded": False,
        "hex_values": [],
        "parse_error": None,
    }

    try:
        data = json.loads(raw_bytes.decode("utf-8"))
        matches = inspect_json(data)

        report_record["hex_values"] = matches
        report_record["target_embedded"] = any(
            item["match_type"] == "EXACT_TARGET_MATCH"
            for item in matches
        )

        # Compare the target with a canonical JSON serialization.
        canonical = json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False
        ).encode("utf-8")

        canonical_hash = hashlib.sha256(canonical).hexdigest()
        report_record["canonical_json_sha256"] = canonical_hash
        report_record["target_is_raw_file_hash"] = (
            raw_sha256 == TARGET_HASH
        )
        report_record["target_is_canonical_json_hash"] = (
            canonical_hash == TARGET_HASH
        )

    except Exception as error:
        report_record["parse_error"] = str(error)

    results["report_matches"].append(report_record)

    print(f"\n{filename}")
    print(f"  Raw file SHA-256: {raw_sha256}")
    print(f"  Target embedded: {report_record['target_embedded']}")

    for item in report_record["hex_values"]:
        print(f"  {item['match_type']}: {item['json_path']}")
        print(f"    {item['value']}")

# ---------------------------------------------------------
# 2. Search Python source files for the exact hash
# ---------------------------------------------------------

print("\n[2] Searching Python source files...")

for path in PROJECT.rglob("*.py"):
    if any(part in {".venv", ".git", "__pycache__"} for part in path.parts):
        continue

    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        continue

    for line_number, line in enumerate(content.splitlines(), start=1):
        if TARGET_HASH.lower() in line.lower():
            record = {
                "file": str(path.relative_to(PROJECT)),
                "line": line_number,
                "text": line.strip()
            }
            results["script_matches"].append(record)
            print(f"\nEXACT HASH FOUND: {record}")

# ---------------------------------------------------------
# 3. Locate hash-generation code
# ---------------------------------------------------------

print("\n[3] Locating hash-generation references...")

patterns = [
    r"hashlib\.sha256",
    r"sha256\(",
    r"\.hexdigest\(",
    r"hashlib\.sha3_256",
    r"hashlib\.blake2",
    r"hashlib\.sha1",
    r"hashlib\.md5",
]

for path in PROJECT.rglob("*.py"):
    if any(part in {".venv", ".git", "__pycache__"} for part in path.parts):
        continue

    try:
        lines = path.read_text(
            encoding="utf-8",
            errors="replace"
        ).splitlines()
    except Exception:
        continue

    for line_number, line in enumerate(lines, start=1):
        if any(re.search(pattern, line) for pattern in patterns):
            record = {
                "file": str(path.relative_to(PROJECT)),
                "line": line_number,
                "text": line.strip()
            }

            results["hash_generation_references"].append(record)

            if path.name.startswith(("phase72", "phase73", "phase74")):
                print(f"{record['file']}:{line_number}: {record['text']}")

# ---------------------------------------------------------
# 4. Check whether the value matches any actual file hash
# ---------------------------------------------------------

print("\n[4] Checking actual project file fingerprints...")

checked = 0

for path in PROJECT.rglob("*"):
    if not path.is_file():
        continue

    if any(part in {".venv", ".git", "__pycache__"} for part in path.parts):
        continue

    if path.name in {
        OUTPUT_JSON.name,
        OUTPUT_TXT.name
    }:
        continue

    try:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        checked += 1

        if digest == TARGET_HASH:
            record = {
                "file": str(path.relative_to(PROJECT)),
                "sha256": digest,
                "match": True
            }

            results["file_hash_comparisons"].append(record)
            print(f"EXACT FILE HASH MATCH: {record}")

    except Exception:
        continue

results["files_checked"] = checked

# ---------------------------------------------------------
# 5. Form a cautious conclusion
# ---------------------------------------------------------

embedded_reports = [
    item["file"]
    for item in results["report_matches"]
    if item["target_embedded"]
]

actual_file_matches = results["file_hash_comparisons"]

if actual_file_matches:
    results["conclusion"] = (
        "The target matches the SHA-256 fingerprint of at least "
        "one actual project file."
    )
elif results["script_matches"]:
    results["conclusion"] = (
        "The target appears literally in Python source code, "
        "but its generation and origin require further inspection."
    )
elif embedded_reports:
    results["conclusion"] = (
        "The target is embedded in research report data. "
        "No exact matching project-file fingerprint was found. "
        "Its original generation is not yet established."
    )
else:
    results["conclusion"] = (
        "The target was not found in the inspected reports, "
        "Python source, or actual project file fingerprints."
    )

results["validation"] = {
    "reports_inspected": len(results["report_matches"]),
    "embedded_report_count": len(embedded_reports),
    "exact_source_matches": len(results["script_matches"]),
    "actual_file_matches": len(actual_file_matches),
    "files_checked": checked,
}

OUTPUT_JSON.write_text(
    json.dumps(results, indent=4),
    encoding="utf-8"
)

summary = [
    "=" * 65,
    "PHASE 82 — THIRD HASH ORIGIN TRACE",
    "=" * 65,
    f"Target: {TARGET_HASH}",
    f"Reports inspected: {len(results['report_matches'])}",
    f"Reports containing target: {len(embedded_reports)}",
    f"Exact Python source matches: {len(results['script_matches'])}",
    f"Actual file hash matches: {len(actual_file_matches)}",
    f"Project files checked: {checked}",
    "",
    "CONCLUSION:",
    results["conclusion"],
    "",
    f"JSON saved: {OUTPUT_JSON.name}",
    f"Text saved: {OUTPUT_TXT.name}",
]

OUTPUT_TXT.write_text("\n".join(summary), encoding="utf-8")

print("\n" + "\n".join(summary))
print("\nPHASE 82 COMPLETE")
