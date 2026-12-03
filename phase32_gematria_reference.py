
"""
ENOCH-29 — PHASE 32
GEMATRIA PRIMUS REFERENCE SYSTEM

Researcher: Tiffany J. Mathias Bowman

Source:
User-uploaded Gematria Primus reference chart.

Important:
Alphabet indices (0-28) and prime Gematria values
are separate numerical systems.
"""

import json
from pathlib import Path

MODULUS = 29

# Entries follow the order shown in the uploaded chart.
# Each entry: (letter, Gematria prime value)

GEMATRIA_ENTRIES = [
    ("F", 2),
    ("U", 3),
    ("TH", 5),
    ("O", 7),
    ("R", 11),
    ("C/K", 13),
    ("G", 17),
    ("W", 19),
    ("H", 23),
    ("N", 29),
    ("I", 31),
    ("J", 37),
    ("EO", 41),
    ("P", 43),
    ("X", 47),
    ("S/Z", 53),
    ("T", 59),
    ("B", 61),
    ("E", 67),
    ("M", 71),
    ("L", 73),
    ("NG/ING", 79),
    ("OE", 83),
    ("D", 89),
    ("A", 97),
    ("AE", 101),
    ("Y", 103),
    ("IA/IO", 107),
    ("EA", 109),
]


def build_reference():
    """Build the alphabet reference with separate index and prime values."""

    if len(GEMATRIA_ENTRIES) != MODULUS:
        raise ValueError("Reference must contain exactly 29 entries.")

    reference = []

    for index, (letter, prime_value) in enumerate(GEMATRIA_ENTRIES):
        reference.append({
            "index": index,
            "letter": letter,
            "gematria_value": prime_value
        })

    return reference


def validate_reference(reference):
    """Check the reference structure and numerical values."""

    checks = {}

    checks["29_entries"] = len(reference) == 29

    checks["indices_0_to_28"] = (
        [entry["index"] for entry in reference]
        == list(range(29))
    )

    checks["prime_values_unique"] = (
        len({
            entry["gematria_value"]
            for entry in reference
        }) == 29
    )

    checks["first_entry_F"] = (
        reference[0]["letter"] == "F"
        and reference[0]["gematria_value"] == 2
    )

    checks["last_entry_EA"] = (
        reference[-1]["letter"] == "EA"
        and reference[-1]["gematria_value"] == 109
    )

    checks["index_and_prime_values_separate"] = all(
        entry["index"] != entry["gematria_value"]
        for entry in reference
    )

    return checks


def print_reference(reference):
    print("\nGEMATRIA PRIMUS REFERENCE")
    print("-" * 55)
    print(f"{'INDEX':<10}{'LETTER':<15}{'PRIME VALUE':<15}")
    print("-" * 55)

    for entry in reference:
        print(
            f"{entry['index']:<10}"
            f"{entry['letter']:<15}"
            f"{entry['gematria_value']:<15}"
        )


def export_reference(reference, checks):
    output = {
        "project": "ENOCH-29",
        "phase": 32,
        "researcher": "Tiffany J. Mathias Bowman",
        "source": "User-uploaded Gematria Primus chart",
        "alphabet_modulus": MODULUS,
        "index_range": [0, 28],
        "numerical_systems": {
            "index": "Zero-based alphabet position",
            "gematria_value": "Prime number from reference chart"
        },
        "entries": reference,
        "validation": checks,
        "all_checks_passed": all(checks.values())
    }

    output_path = (
        Path(__file__).resolve().parent
        / "phase32_gematria_reference.json"
    )

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(output, file, indent=4)

    return output_path


def main():
    print("=" * 60)
    print("ENOCH-29 — PHASE 32")
    print("GEMATRIA PRIMUS REFERENCE SYSTEM")
    print("=" * 60)

    reference = build_reference()

    print_reference(reference)

    checks = validate_reference(reference)

    print("\nVALIDATION")
    print("-" * 55)

    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {name}")

    output_path = export_reference(reference, checks)

    print("\nSUMMARY")
    print("-" * 55)
    print(f"Entries: {len(reference)}")
    print(f"Checks passed: {sum(checks.values())}/{len(checks)}")
    print("All checks passed:", all(checks.values()))
    print("Exported:", output_path.name)

    print("=" * 60)


if __name__ == "__main__":
    main()
