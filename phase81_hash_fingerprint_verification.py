
"""
PHASE 81 — HASH FINGERPRINT VERIFICATION

Researcher: Tiffany J. Mathias Bowman

Objectives:
1. Load Phase 80 findings.
2. Extract the three unique hexadecimal candidates.
3. Recalculate SHA-256 fingerprints of their source files.
4. Compare candidates against actual file fingerprints.
5. Identify exact matches and unmatched values.
6. Inspect candidate locations in original reports.
7. Preserve all earlier research files.

No external websites are accessed.
No original project files are modified.
"""

import json
import hashlib
import re

from pathlib import Path
from datetime import datetime, timezone
from collections import defaultdict


# ============================================================
# CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent

INPUT_FILE = ROOT / "phase80_hash_origin_analysis.json"

OUTPUT_JSON = ROOT / "phase81_hash_fingerprint_verification.json"
OUTPUT_TXT = ROOT / "phase81_hash_fingerprint_verification.txt"

HASH_PATTERN = re.compile(
    r"(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])"
)

SOURCE_FILES_TO_CHECK = [
    "phase34_source_verification.json",
    "phase35_rune_image_analysis.json",
    "phase72_transcription_sensitivity.json",
    "phase73_transposition_analysis.json",
    "phase74_periodic_block_analysis.json",
]


# ============================================================
# LOAD PHASE 80
# ============================================================

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        "Phase 80 report not found. Run Phase 80 first."
    )

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    phase80 = json.load(file)

if phase80.get("phase") != 80:
    raise ValueError("Invalid Phase 80 report.")


# ============================================================
# EXTRACT UNIQUE CANDIDATES
# ============================================================

candidate_records = phase80.get("candidate_records", [])

unique_candidates = {}

for record in candidate_records:

    value = record.get("value", "").lower()

    if len(value) == 64 and all(
        character in "0123456789abcdef"
        for character in value
    ):

        if value not in unique_candidates:
            unique_candidates[value] = []

        unique_candidates[value].append({
            "file": record.get("file"),
            "line": record.get("line"),
            "classification": record.get("classification"),
        })

candidate_values = list(unique_candidates.keys())


# ============================================================
# SHA-256 CALCULATION
# ============================================================

def calculate_sha256(path):

    digest = hashlib.sha256()

    with open(path, "rb") as file:

        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


# ============================================================
# SEARCH ORIGINAL SOURCE FILES
# ============================================================

file_fingerprints = []
embedded_values = []

for filename in SOURCE_FILES_TO_CHECK:

    path = ROOT / filename

    if not path.exists():
        continue

    fingerprint = calculate_sha256(path)

    file_fingerprints.append({
        "filename": filename,
        "sha256": fingerprint,
        "file_size_bytes": path.stat().st_size,
    })

    try:

        content = path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        for line_number, line in enumerate(
            content.splitlines(),
            start=1
        ):

            for match in HASH_PATTERN.finditer(line):

                embedded_values.append({
                    "filename": filename,
                    "line": line_number,
                    "value": match.group(0).lower(),
                })

    except OSError:
        pass


# ============================================================
# COMPARE CANDIDATES AGAINST FILE FINGERPRINTS
# ============================================================

fingerprint_lookup = {
    item["sha256"]: item["filename"]
    for item in file_fingerprints
}

candidate_comparisons = []

for value in candidate_values:

    matching_files = []

    if value in fingerprint_lookup:
        matching_files.append(fingerprint_lookup[value])

    candidate_comparisons.append({
        "candidate": value,
        "source_locations": unique_candidates[value],
        "matches_recalculated_file_sha256": bool(matching_files),
        "matching_files": matching_files,
        "embedded_occurrences": [
            item for item in embedded_values
            if item["value"] == value
        ],
    })


# ============================================================
# COMPARE WITH PHASE 80 IMAGE HASHES
# ============================================================

image_hashes = phase80.get("image_file_hashes", [])

image_comparisons = []

for candidate in candidate_values:

    matching_images = [
        image
        for image in image_hashes
        if image.get("sha256", "").lower() == candidate
    ]

    image_comparisons.append({
        "candidate": candidate,
        "matches_image_sha256": bool(matching_images),
        "matching_images": [
            image.get("filename")
            for image in matching_images
        ],
    })


# ============================================================
# CLASSIFICATION
# ============================================================

for comparison in candidate_comparisons:

    if comparison["matches_recalculated_file_sha256"]:
        comparison["result"] = "EXACT_FILE_SHA256_MATCH"

    elif comparison["embedded_occurrences"]:
        comparison["result"] = "EMBEDDED_HEXADECIMAL_VALUE"

    else:
        comparison["result"] = "UNMATCHED_CANDIDATE"


# ============================================================
# SUMMARY
# ============================================================

exact_file_matches = sum(
    item["matches_recalculated_file_sha256"]
    for item in candidate_comparisons
)

embedded_count = sum(
    bool(item["embedded_occurrences"])
    for item in candidate_comparisons
)

unmatched_count = sum(
    item["result"] == "UNMATCHED_CANDIDATE"
    for item in candidate_comparisons
)


# ============================================================
# VALIDATION
# ============================================================

validation = {
    "phase80_report_loaded": phase80.get("phase") == 80,

    "unique_candidates_extracted": (
        len(candidate_values) == 3
    ),

    "all_candidates_are_64_character_hex": all(
        len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
        for value in candidate_values
    ),

    "source_files_examined": len(file_fingerprints) > 0,

    "all_file_fingerprints_are_sha256": all(
        len(item["sha256"]) == 64
        for item in file_fingerprints
    ),

    "all_candidates_compared": (
        len(candidate_comparisons) == len(candidate_values)
    ),

    "all_image_comparisons_completed": (
        len(image_comparisons) == len(candidate_values)
    ),
}

all_passed = all(validation.values())


# ============================================================
# BUILD RESULTS
# ============================================================

results = {
    "phase": 81,
    "title": "Hash Fingerprint Verification",
    "researcher": "Tiffany J. Mathias Bowman",
    "created_utc": datetime.now(timezone.utc).isoformat(),

    "input_file": INPUT_FILE.name,

    "summary": {
        "unique_candidates": len(candidate_values),
        "exact_file_sha256_matches": exact_file_matches,
        "embedded_values": embedded_count,
        "unmatched_candidates": unmatched_count,
        "source_files_examined": len(file_fingerprints),
    },

    "candidate_comparisons": candidate_comparisons,

    "image_comparisons": image_comparisons,

    "recalculated_file_fingerprints": file_fingerprints,

    "validation": validation,

    "all_validations_passed": all_passed,

    "interpretation": {
        "dark_web_association_established": False,
        "cipher_relationship_established": False,
        "note": (
            "A matching SHA-256 value confirms that two "
            "representations have the same digest. An unmatched "
            "hexadecimal string is not automatically a hash."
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
# TEXT REPORT
# ============================================================

report = []

report.append("=" * 65)
report.append("PHASE 81 — HASH FINGERPRINT VERIFICATION")
report.append("=" * 65)

report.append("")
report.append("UNIQUE CANDIDATES")
report.append(str(len(candidate_values)))

report.append("")
report.append("EXACT FILE SHA-256 MATCHES")
report.append(str(exact_file_matches))

report.append("")
report.append("EMBEDDED HEXADECIMAL VALUES")
report.append(str(embedded_count))

report.append("")
report.append("UNMATCHED CANDIDATES")
report.append(str(unmatched_count))

report.append("")
report.append("CANDIDATE INVESTIGATION")
report.append("-" * 65)

for item in candidate_comparisons:

    report.append("")
    report.append("VALUE: " + item["candidate"])
    report.append("RESULT: " + item["result"])

    report.append(
        "SOURCE LOCATIONS: "
        + str(item["source_locations"])
    )

    report.append(
        "MATCHING FILES: "
        + str(item["matching_files"])
    )

    report.append(
        "EMBEDDED OCCURRENCES: "
        + str(item["embedded_occurrences"])
    )

report.append("")
report.append("IMAGE FINGERPRINT COMPARISONS")
report.append("-" * 65)

for item in image_comparisons:

    report.append(item["candidate"])

    report.append(
        "IMAGE MATCH: "
        + str(item["matching_images"])
    )

report.append("")
report.append("RECALCULATED FILE FINGERPRINTS")
report.append("-" * 65)

for item in file_fingerprints:

    report.append(item["filename"])
    report.append(item["sha256"])

report.append("")
report.append("VALIDATION RESULTS")
report.append("-" * 65)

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
    "PHASE 81 COMPLETED — ALL VALIDATIONS PASSED."
    if all_passed
    else "PHASE 81 COMPLETED WITH VALIDATION FAILURES."
)

report.append("=" * 65)

with open(OUTPUT_TXT, "w", encoding="utf-8") as file:
    file.write("\n".join(report))


# ============================================================
# TERMINAL OUTPUT
# ============================================================

print("=" * 65)
print("PHASE 81 — HASH FINGERPRINT VERIFICATION")
print("=" * 65)

print("\nUNIQUE CANDIDATES:", len(candidate_values))
print("EXACT FILE SHA-256 MATCHES:", exact_file_matches)
print("EMBEDDED VALUES:", embedded_count)
print("UNMATCHED CANDIDATES:", unmatched_count)

print("\nCANDIDATE RESULTS")

for item in candidate_comparisons:

    print("\n", item["candidate"])
    print("RESULT:", item["result"])

print("\nVALIDATION RESULTS")

for name, passed in validation.items():
    print(f"{'PASS' if passed else 'FAIL'}: {name}")

print("\nFILES CREATED")
print(OUTPUT_JSON.name)
print(OUTPUT_TXT.name)

print("\n" + "=" * 65)

if all_passed:
    print("PHASE 81 COMPLETED — ALL VALIDATIONS PASSED.")
else:
    print("PHASE 81 COMPLETED WITH VALIDATION FAILURES.")

print("=" * 65)
