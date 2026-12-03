
import hashlib
import json
import re
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

PROJECT = Path(__file__).resolve().parent

REFERENCE_URL = (
    "https://raw.githubusercontent.com/"
    "pnotisdev/cicada3301/main/scripts/image_hashes.txt"
)

OUTPUT_JSON = PROJECT / "phase85_external_hash_comparison.json"
OUTPUT_TXT = PROJECT / "phase85_external_hash_comparison.txt"

EXCLUDED_DIRS = {".venv", ".git", "__pycache__"}

def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

print("=" * 65)
print("PHASE 85 — EXTERNAL LIBER PRIMUS HASH COMPARISON")
print("=" * 65)

# Download the published reference hash list.
request = urllib.request.Request(
    REFERENCE_URL,
    headers={"User-Agent": "ENOCH29-Research/1.0"}
)

with urllib.request.urlopen(request, timeout=30) as response:
    reference_text = response.read().decode("utf-8")

reference_hashes = {}

for line in reference_text.splitlines():
    match = re.match(
        r"^\s*([0-9a-fA-F]{64})\s+\*?(.+?)\s*$",
        line
    )
    if match:
        digest = match.group(1).lower()
        filename = match.group(2).strip()
        reference_hashes[digest] = filename

print(f"\nPublished reference hashes loaded: {len(reference_hashes)}")

# Scan local project files and compare their SHA-256 values.
matches = []
scanned = 0
errors = []

for path in PROJECT.rglob("*"):
    if not path.is_file():
        continue

    relative = path.relative_to(PROJECT)

    if any(part in EXCLUDED_DIRS for part in relative.parts):
        continue

    if path.name in {OUTPUT_JSON.name, OUTPUT_TXT.name}:
        continue

    try:
        digest = sha256_file(path)
        scanned += 1

        if digest in reference_hashes:
            matches.append({
                "local_file": relative.as_posix(),
                "reference_file": reference_hashes[digest],
                "sha256": digest,
                "exact_byte_match": True
            })
            print("\nEXACT EXTERNAL MATCH!")
            print(f"Local:     {relative}")
            print(f"Reference: {reference_hashes[digest]}")
            print(f"SHA-256:   {digest}")

    except Exception as error:
        errors.append({
            "file": relative.as_posix(),
            "error": str(error)
        })

report = {
    "phase": 85,
    "title": "Independent Liber Primus Image Hash Comparison",
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "reference_url": REFERENCE_URL,
    "reference_hash_count": len(reference_hashes),
    "local_files_scanned": scanned,
    "exact_matches": matches,
    "match_count": len(matches),
    "errors": errors,
    "interpretation": (
        "Exact SHA-256 matches establish byte-for-byte identity "
        "with the corresponding files in this published reference list. "
        "They do not independently establish original authorship "
        "or dark-web provenance."
    )
}

OUTPUT_JSON.write_text(
    json.dumps(report, indent=4),
    encoding="utf-8"
)

summary = [
    "=" * 65,
    "PHASE 85 — RESULTS",
    "=" * 65,
    f"Reference hashes loaded: {len(reference_hashes)}",
    f"Local files scanned: {scanned}",
    f"Exact matches: {len(matches)}",
    f"Errors: {len(errors)}",
    ""
]

if matches:
    summary.append("MATCHES:")
    for item in matches:
        summary.append(
            f"{item['local_file']} == {item['reference_file']}"
        )
else:
    summary.append(
        "No exact matches found in the scanned project files."
    )

summary.extend([
    "",
    "A match proves byte-for-byte identity with the listed reference,",
    "not authorship or dark-web provenance.",
    "",
    f"JSON report: {OUTPUT_JSON.name}",
    f"Text report: {OUTPUT_TXT.name}",
    "",
    "PHASE 85 COMPLETE"
])

OUTPUT_TXT.write_text("\n".join(summary), encoding="utf-8")
print("\n".join(summary))
