
"""
PHASE 80 — HASH ORIGIN INVESTIGATION

Researcher: Tiffany J. Mathias Bowman

Objectives:
1. Extract hexadecimal candidates from Phase 79.
2. Trace each candidate to its source file and line.
3. Compare candidates against known image SHA-256 values.
4. Identify duplicate candidates.
5. Search Phase 34 and Phase 35 reports for known fingerprints.
6. Check whether the original image file is available.
7. Export a complete investigation report.

Original project files are read-only.
"""

import json
import hashlib
from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict


# ============================================================
# CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent

PHASE79_FILE = ROOT / "phase79_hash_discovery.json"

OUTPUT_JSON = ROOT / "phase80_hash_origin_analysis.json"
OUTPUT_TXT = ROOT / "phase80_hash_origin_analysis.txt"

KNOWN_REPORTS = [
    ROOT / "phase34_source_verification.json",
    ROOT / "phase35_rune_image_analysis.json",
]

KNOWN_IMAGE_NAMES = [
    "liberprimus_0.jpeg",
    "liberprimus_0.jpg",
    "liberprimus_0.jpg.webp",
]


# ============================================================
# LOAD PHASE 79
# ============================================================

if not PHASE79_FILE.exists():
    raise FileNotFoundError(
        "Phase 79 report not found. Run Phase 79 first."
    )

with open(PHASE79_FILE, "r", encoding="utf-8") as file:
    phase79 = json.load(file)

if phase79.get("phase") != 79:
    raise ValueError("Invalid Phase 79 report.")


# ============================================================
# EXTRACT CANDIDATES
# ============================================================

candidate_records = []

for source in phase79.get("source_inspection", []):

    filename = source.get("file", "")

    for item in source.get("hexadecimal_candidates", []):

        candidate_records.append({
            "file": filename,
            "line": item.get("line"),
            "format": item.get("possible_format"),
            "value": item.get("value", "").lower(),
        })


# ============================================================
# DUPLICATE ANALYSIS
# ============================================================

candidate_locations = defaultdict(list)

for item in candidate_records:
    candidate_locations[item["value"]].append({
        "file": item["file"],
        "line": item["line"],
        "format": item["format"],
    })

duplicates = {
    value: locations
    for value, locations in candidate_locations.items()
    if len(locations) > 1
}


# ============================================================
# RECURSIVE HASH EXTRACTION FROM KNOWN REPORTS
# ============================================================

def extract_hex_strings(data, location="root"):
    """Find hexadecimal strings inside nested JSON data."""

    found = []

    if isinstance(data, dict):

        for key, value in data.items():
            found.extend(
                extract_hex_strings(value, f"{location}.{key}")
            )

    elif isinstance(data, list):

        for index, value in enumerate(data):
            found.extend(
                extract_hex_strings(value, f"{location}[{index}]")
            )

    elif isinstance(data, str):

        text = data.strip()

        if len(text) in (32, 40, 64, 96, 128):

            try:
                int(text, 16)

                found.append({
                    "location": location,
                    "value": text.lower(),
                    "length": len(text),
                })

            except ValueError:
                pass

    return found


known_hash_records = []

for report_path in KNOWN_REPORTS:

    if not report_path.exists():
        continue

    try:

        with open(report_path, "r", encoding="utf-8") as file:
            report_data = json.load(file)

        for record in extract_hex_strings(report_data):

            known_hash_records.append({
                "source_report": report_path.name,
                **record,
            })

    except (json.JSONDecodeError, OSError) as error:

        known_hash_records.append({
            "source_report": report_path.name,
            "error": str(error),
        })


# ============================================================
# COMPARE CANDIDATES AGAINST KNOWN HASHES
# ============================================================

known_values = {
    item["value"]
    for item in known_hash_records
    if "value" in item
}

comparisons = []

for candidate in candidate_records:

    value = candidate["value"]

    matching_records = [
        record
        for record in known_hash_records
        if record.get("value") == value
    ]

    comparisons.append({
        **candidate,
        "matches_known_report": bool(matching_records),
        "matching_reports": [
            record["source_report"]
            for record in matching_records
        ],
    })


# ============================================================
# CHECK ORIGINAL IMAGE FILES
# ============================================================

def sha256_file(path):

    digest = hashlib.sha256()

    with open(path, "rb") as file:

        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


image_checks = []

for image_name in KNOWN_IMAGE_NAMES:

    image_path = ROOT / "research_sources" / image_name

    if not image_path.exists():
        image_path = ROOT / image_name

    if image_path.exists() and image_path.is_file():

        image_checks.append({
            "filename": image_path.name,
            "path": str(image_path),
            "sha256": sha256_file(image_path),
            "exists": True,
        })


# ============================================================
# COMPARE ORIGINAL IMAGE HASHES AGAINST CANDIDATES
# ============================================================

candidate_values = {
    item["value"]
    for item in candidate_records
}

image_comparisons = []

for image in image_checks:

    image_comparisons.append({
        "filename": image["filename"],
        "sha256": image["sha256"],
        "matches_candidate": image["sha256"] in candidate_values,
    })


# ============================================================
# CLASSIFICATION
# ============================================================

classified_candidates = []

for item in comparisons:

    if item["matches_known_report"]:

        classification = "MATCHES_KNOWN_REPORT"

    elif item["value"] in candidate_values:

        classification = "UNMATCHED_HEXADECIMAL_CANDIDATE"

    else:

        classification = "UNCLASSIFIED"

    classified_candidates.append({
        **item,
        "classification": classification,
    })


# ============================================================
# SUMMARY
# ============================================================

matching_count = sum(
    item["matches_known_report"]
    for item in comparisons
)

unmatched_count = len(comparisons) - matching_count

duplicate_value_count = len(duplicates)

unique_candidate_count = len(candidate_values)


# ============================================================
# VALIDATION
# ============================================================

validation = {
    "phase79_report_loaded": phase79.get("phase") == 79,

    "candidate_records_extracted": (
        len(candidate_records)
        == phase79.get("hexadecimal_candidate_count")
    ),

    "candidate_values_are_hexadecimal": all(
        all(character in "0123456789abcdef" for character in item["value"])
        for item in candidate_records
    ),

    "candidate_lengths_valid": all(
        len(item["value"]) in (32, 40, 64, 96, 128)
        for item in candidate_records
    ),

    "known_reports_examined": len(known_hash_records) > 0,

    "duplicate_analysis_completed": isinstance(duplicates, dict),

    "image_comparison_completed": isinstance(image_comparisons, list),
}

all_passed = all(validation.values())


# ============================================================
# RESULTS
# ============================================================

results = {
    "phase": 80,
    "title": "Hash Origin Investigation",
    "researcher": "Tiffany J. Mathias Bowman",
    "created_utc": datetime.now(timezone.utc).isoformat(),

    "input_file": PHASE79_FILE.name,

    "summary": {
        "candidate_occurrences": len(candidate_records),
        "unique_candidate_values": unique_candidate_count,
        "matches_known_reports": matching_count,
        "unmatched_occurrences": unmatched_count,
        "duplicate_values": duplicate_value_count,
        "image_files_found": len(image_checks),
    },

    "candidate_records": classified_candidates,

    "duplicate_candidates": duplicates,

    "known_report_hashes": known_hash_records,

    "image_file_hashes": image_checks,

    "image_comparisons": image_comparisons,

    "validation": validation,

    "all_validations_passed": all_passed,

    "interpretation": {
        "dark_web_origin_established": False,
        "cryptographic_purpose_established": False,
        "note": (
            "A hexadecimal candidate is not automatically a "
            "cryptographic hash. Matching a known report establishes "
            "a local record match, not a dark-web association."
        ),
    },
}


# ============================================================
# SAVE JSON
# ============================================================

with open(OUTPUT_JSON, "w", encoding="utf-8") as file:

    json.dump(
        results,
        file,
        indent=4,
        ensure_ascii=False
    )


# ============================================================
# SAVE TEXT REPORT
# ============================================================

report = []

report.append("=" * 65)
report.append("PHASE 80 — HASH ORIGIN INVESTIGATION")
report.append("=" * 65)

report.append("")
report.append("CANDIDATE OCCURRENCES")
report.append(str(len(candidate_records)))

report.append("")
report.append("UNIQUE CANDIDATE VALUES")
report.append(str(unique_candidate_count))

report.append("")
report.append("MATCHES AGAINST KNOWN REPORTS")
report.append(str(matching_count))

report.append("")
report.append("UNMATCHED CANDIDATES")
report.append(str(unmatched_count))

report.append("")
report.append("DUPLICATE VALUES")
report.append(str(duplicate_value_count))

report.append("")
report.append("CANDIDATE DETAILS")
report.append("-" * 65)

for item in classified_candidates:

    report.append(
        f"{item['file']} | "
        f"Line {item['line']} | "
        f"{item['format']} | "
        f"{item['value']} | "
        f"{item['classification']}"
    )

report.append("")
report.append("ORIGINAL IMAGE HASHES")
report.append("-" * 65)

for item in image_checks:

    report.append(item["filename"])
    report.append(item["sha256"])

report.append("")
report.append("IMAGE COMPARISONS")

for item in image_comparisons:

    report.append(
        f"{item['filename']}: "
        f"{'MATCH' if item['matches_candidate'] else 'NO MATCH'}"
    )

report.append("")
report.append("DUPLICATES")
report.append("-" * 65)

if duplicates:

    for value, locations in duplicates.items():

        report.append(value)

        for location in locations:
            report.append(
                f"  {location['file']} line {location['line']}"
            )

else:
    report.append("No duplicate values found.")

report.append("")
report.append("VALIDATION")

for name, passed in validation.items():

    report.append(
        f"{'PASS' if passed else 'FAIL'}: {name}"
    )

report.append("")
report.append("FILES CREATED")
report.append(OUTPUT_JSON.name)
report.append(OUTPUT_TXT.name)

report.append("")
report.append("=" * 65)

report.append(
    "PHASE 80 COMPLETED — ALL VALIDATIONS PASSED."
    if all_passed
    else "PHASE 80 COMPLETED WITH VALIDATION FAILURES."
)

report.append("=" * 65)

with open(OUTPUT_TXT, "w", encoding="utf-8") as file:
    file.write("\n".join(report))


# ============================================================
# TERMINAL OUTPUT
# ============================================================

print("=" * 65)
print("PHASE 80 — HASH ORIGIN INVESTIGATION")
print("=" * 65)

print("\nCANDIDATE OCCURRENCES:", len(candidate_records))
print("UNIQUE CANDIDATE VALUES:", unique_candidate_count)
print("KNOWN REPORT MATCHES:", matching_count)
print("UNMATCHED CANDIDATES:", unmatched_count)
print("DUPLICATE VALUES:", duplicate_value_count)
print("IMAGE FILES FOUND:", len(image_checks))

print("\nCANDIDATE CLASSIFICATIONS")

for item in classified_candidates:

    print(
        item["file"],
        "| Line",
        item["line"],
        "|",
        item["classification"],
    )

print("\nVALIDATION RESULTS")

for name, passed in validation.items():

    print(f"{'PASS' if passed else 'FAIL'}: {name}")

print("\nFILES CREATED")
print(OUTPUT_JSON.name)
print(OUTPUT_TXT.name)

print("\n" + "=" * 65)

if all_passed:
    print("PHASE 80 COMPLETED — ALL VALIDATIONS PASSED.")
else:
    print("PHASE 80 COMPLETED WITH VALIDATION FAILURES.")

print("=" * 65)
