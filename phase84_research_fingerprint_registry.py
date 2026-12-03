
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT = Path(__file__).resolve().parent

OUTPUT_JSON = PROJECT / "phase84_fingerprint_registry.json"
OUTPUT_TXT = PROJECT / "phase84_fingerprint_registry.txt"

EXCLUDED_DIRS = {
    ".venv",
    ".git",
    "__pycache__",
}

PREVIOUS_MASTER_HASH = (
    "fc83935f9af7c77b0456651d4047f1aff77b61f259271f164a05416223817b4d"
)


def sha256_file(path):
    digest = hashlib.sha256()

    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


print("=" * 65)
print("PHASE 84 — RESEARCH FINGERPRINT REGISTRY")
print("=" * 65)

records = []

for path in sorted(PROJECT.rglob("*")):
    if not path.is_file():
        continue

    relative = path.relative_to(PROJECT)

    if any(part in EXCLUDED_DIRS for part in relative.parts):
        continue

    if path.name in {
        OUTPUT_JSON.name,
        OUTPUT_TXT.name,
    }:
        continue

    try:
        stat = path.stat()

        record = {
            "file": relative.as_posix(),
            "size_bytes": stat.st_size,
            "modified_utc": datetime.fromtimestamp(
                stat.st_mtime,
                timezone.utc
            ).isoformat(),
            "sha256": sha256_file(path),
        }

        records.append(record)

    except Exception as error:
        print(f"Could not read {relative}: {error}")

master_record = next(
    (
        item for item in records
        if item["file"] == "phase60_master_transcription.json"
    ),
    None
)

master_match = (
    master_record is not None
    and master_record["sha256"] == PREVIOUS_MASTER_HASH
)

registry = {
    "phase": 84,
    "title": "ENOCH-29 Research Fingerprint Registry",
    "created_utc": datetime.now(timezone.utc).isoformat(),
    "project_directory": PROJECT.name,
    "hash_algorithm": "SHA-256",
    "previous_master_hash": PREVIOUS_MASTER_HASH,
    "master_fingerprint_match": master_match,
    "files_recorded": len(records),
    "files": records,
    "limitations": [
        "A file hash verifies byte-level integrity, not authenticity.",
        "File timestamps are filesystem metadata and may be changed.",
        "This registry does not establish a Cicada 3301 connection.",
        "This registry does not establish dark-web provenance."
    ]
}

OUTPUT_JSON.write_text(
    json.dumps(registry, indent=4),
    encoding="utf-8"
)

registry_hash = sha256_file(OUTPUT_JSON)

summary = [
    "=" * 65,
    "PHASE 84 — RESEARCH FINGERPRINT REGISTRY",
    "=" * 65,
    f"Files recorded: {len(records)}",
    f"Hash algorithm: SHA-256",
    f"Master transcription found: {master_record is not None}",
    f"Master fingerprint matches: {master_match}",
    f"Registry SHA-256: {registry_hash}",
    "",
    "FIRST 15 FILES:"
]

for item in records[:15]:
    summary.append(
        f"{item['file']} | {item['sha256']}"
    )

summary.extend([
    "",
    f"JSON registry: {OUTPUT_JSON.name}",
    f"Text report: {OUTPUT_TXT.name}",
    "",
    "PHASE 84 COMPLETE"
])

OUTPUT_TXT.write_text("\n".join(summary), encoding="utf-8")

print("\n".join(summary))
