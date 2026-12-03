
"""
PHASE 79 — HASH DISCOVERY AND CODE FINGERPRINTING

Researcher: Tiffany J. Mathias Bowman

Functions:
1. Search project source files for hash-related code.
2. Detect strings that look like hexadecimal hashes.
3. Calculate SHA-256 for every Python source file.
4. Calculate a reproducible combined project fingerprint.
5. Export a JSON and text report.

This script does not modify existing project files.
"""

import hashlib
import json
import re
from pathlib import Path
from datetime import datetime, timezone


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent

JSON_OUTPUT = ROOT / "phase79_hash_discovery.json"
TXT_OUTPUT = ROOT / "phase79_hash_discovery.txt"

EXCLUDED_DIRECTORIES = {
    ".venv",
    "venv",
    "__pycache__",
    ".git",
    ".idea",
    "node_modules",
}

SOURCE_EXTENSIONS = {
    ".py",
    ".txt",
    ".md",
    ".json",
    ".toml",
    ".ini",
    ".yaml",
    ".yml",
}

HASH_TERMS = [
    "hashlib",
    "sha256",
    "sha512",
    "sha1",
    "md5",
    "hexdigest",
    "digest",
    "checksum",
    "hash_value",
    "file_hash",
]

HEX_PATTERNS = {
    "MD5_length_32": re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{32}(?![0-9a-fA-F])"),
    "SHA1_length_40": re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{40}(?![0-9a-fA-F])"),
    "SHA256_length_64": re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{64}(?![0-9a-fA-F])"),
    "SHA384_length_96": re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{96}(?![0-9a-fA-F])"),
    "SHA512_length_128": re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{128}(?![0-9a-fA-F])"),
}


# ============================================================
# FIND PROJECT SOURCE FILES
# ============================================================

def get_source_files():

    files = []

    for path in ROOT.rglob("*"):

        if not path.is_file():
            continue

        relative = path.relative_to(ROOT)

        if any(part in EXCLUDED_DIRECTORIES for part in relative.parts):
            continue

        if path.suffix.lower() not in SOURCE_EXTENSIONS:
            continue

        if path in (JSON_OUTPUT, TXT_OUTPUT):
            continue

        files.append(path)

    return sorted(files)


# ============================================================
# SHA-256 FILE HASH
# ============================================================

def calculate_sha256(path):

    digest = hashlib.sha256()

    with open(path, "rb") as file:

        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)

    return digest.hexdigest()


# ============================================================
# SEARCH SOURCE FOR HASH REFERENCES
# ============================================================

def inspect_source(path):

    findings = {
        "file": str(path.relative_to(ROOT)),
        "hash_related_terms": [],
        "hexadecimal_candidates": [],
        "read_error": None,
    }

    try:

        content = path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        for line_number, line in enumerate(content.splitlines(), start=1):

            lower_line = line.lower()

            for term in HASH_TERMS:

                if term in lower_line:

                    findings["hash_related_terms"].append({
                        "line": line_number,
                        "term": term,
                        "text": line.strip()[:300],
                    })

            for hash_type, pattern in HEX_PATTERNS.items():

                for match in pattern.finditer(line):

                    findings["hexadecimal_candidates"].append({
                        "line": line_number,
                        "possible_format": hash_type,
                        "value": match.group(0),
                    })

    except Exception as error:

        findings["read_error"] = str(error)

    return findings


# ============================================================
# CALCULATE PROJECT FINGERPRINT
# ============================================================

def calculate_project_fingerprint(files):

    digest = hashlib.sha256()

    for path in files:

        relative_path = path.relative_to(ROOT).as_posix()

        file_digest = calculate_sha256(path)

        digest.update(relative_path.encode("utf-8"))
        digest.update(b"\0")
        digest.update(file_digest.encode("ascii"))
        digest.update(b"\n")

    return digest.hexdigest()


# ============================================================
# EXECUTE DISCOVERY
# ============================================================

print("=" * 65)
print("PHASE 79 — HASH DISCOVERY")
print("=" * 65)

source_files = get_source_files()

print("\nSOURCE FILES FOUND:", len(source_files))

file_hashes = []
source_findings = []

for path in source_files:

    file_hashes.append({
        "file": str(path.relative_to(ROOT)),
        "sha256": calculate_sha256(path),
    })

    source_findings.append(inspect_source(path))


project_fingerprint = calculate_project_fingerprint(source_files)


# ============================================================
# SUMMARIZE FINDINGS
# ============================================================

hash_term_count = sum(
    len(item["hash_related_terms"])
    for item in source_findings
)

hex_candidate_count = sum(
    len(item["hexadecimal_candidates"])
    for item in source_findings
)

files_with_hash_terms = [
    item["file"]
    for item in source_findings
    if item["hash_related_terms"]
]

files_with_hex_candidates = [
    item["file"]
    for item in source_findings
    if item["hexadecimal_candidates"]
]


# ============================================================
# VALIDATION
# ============================================================

validation = {
    "project_directory_exists": ROOT.exists(),
    "source_files_discovered": len(source_files) > 0,
    "all_python_files_hashed": all(
        item["sha256"] and len(item["sha256"]) == 64
        for item in file_hashes
        if Path(item["file"]).suffix.lower() == ".py"
    ),
    "project_fingerprint_created": len(project_fingerprint) == 64,
    "excluded_virtual_environment": not any(
        ".venv" in item["file"].split("/")
        for item in file_hashes
    ),
}

all_passed = all(validation.values())


# ============================================================
# BUILD REPORT
# ============================================================

results = {
    "phase": 79,
    "title": "Hash Discovery and Code Fingerprinting",
    "researcher": "Tiffany J. Mathias Bowman",
    "created_utc": datetime.now(timezone.utc).isoformat(),

    "project_directory": str(ROOT),

    "source_file_count": len(source_files),

    "hash_related_term_count": hash_term_count,

    "hexadecimal_candidate_count": hex_candidate_count,

    "project_sha256_fingerprint": project_fingerprint,

    "individual_file_hashes": file_hashes,

    "source_inspection": source_findings,

    "files_with_hash_terms": files_with_hash_terms,

    "files_with_hex_candidates": files_with_hex_candidates,

    "validation": validation,

    "all_validations_passed": all_passed,

    "interpretation": {
        "hexadecimal_candidates_are_confirmed_hashes": False,
        "note": (
            "A hexadecimal string of a familiar hash length "
            "is only a candidate. Its origin and algorithm "
            "must be established separately."
        ),
        "project_fingerprint_method": (
            "SHA-256 over sorted relative file paths and "
            "individual file SHA-256 digests."
        ),
        "excluded_directories": sorted(EXCLUDED_DIRECTORIES),
    },
}


# ============================================================
# SAVE JSON
# ============================================================

with open(JSON_OUTPUT, "w", encoding="utf-8") as file:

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
report.append("PHASE 79 — HASH DISCOVERY REPORT")
report.append("=" * 65)

report.append("")
report.append("SOURCE FILES")
report.append(str(len(source_files)))

report.append("")
report.append("HASH-RELATED CODE REFERENCES")
report.append(str(hash_term_count))

report.append("")
report.append("POSSIBLE HEXADECIMAL HASH STRINGS")
report.append(str(hex_candidate_count))

report.append("")
report.append("PROJECT SHA-256 FINGERPRINT")
report.append(project_fingerprint)

report.append("")
report.append("FILES CONTAINING HASH REFERENCES")

for filename in files_with_hash_terms:
    report.append(filename)

report.append("")
report.append("FILES CONTAINING HEXADECIMAL CANDIDATES")

for filename in files_with_hex_candidates:
    report.append(filename)

report.append("")
report.append("INDIVIDUAL FILE SHA-256 HASHES")

for item in file_hashes:

    report.append(item["file"])
    report.append(item["sha256"])

report.append("")
report.append("VALIDATION")

for name, passed in validation.items():

    report.append(
        f"{'PASS' if passed else 'FAIL'}: {name}"
    )

report.append("")
report.append("FILES CREATED")
report.append(JSON_OUTPUT.name)
report.append(TXT_OUTPUT.name)

report.append("")
report.append("=" * 65)

report.append(
    "PHASE 79 COMPLETED — ALL VALIDATIONS PASSED."
    if all_passed
    else "PHASE 79 COMPLETED WITH VALIDATION FAILURES."
)

report.append("=" * 65)

with open(TXT_OUTPUT, "w", encoding="utf-8") as file:
    file.write("\n".join(report))


# ============================================================
# TERMINAL OUTPUT
# ============================================================

print("\nHASH-RELATED REFERENCES:", hash_term_count)

print("POSSIBLE HEX HASH STRINGS:", hex_candidate_count)

print("\nPROJECT SHA-256:")
print(project_fingerprint)

print("\nFILES CONTAINING HASH REFERENCES:")

for filename in files_with_hash_terms:
    print(filename)

print("\nFILES CONTAINING HEX CANDIDATES:")

for filename in files_with_hex_candidates:
    print(filename)

print("\nVALIDATION RESULTS:")

for name, passed in validation.items():
    print(f"{'PASS' if passed else 'FAIL'}: {name}")

print("\nFILES CREATED:")
print(JSON_OUTPUT.name)
print(TXT_OUTPUT.name)

print("\n" + "=" * 65)

if all_passed:
    print("PHASE 79 COMPLETED — ALL VALIDATIONS PASSED.")
else:
    print("PHASE 79 COMPLETED WITH VALIDATION FAILURES.")

print("=" * 65)
