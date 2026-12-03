
"""
PHASE 76 — CROSS-SYSTEM PATTERN ANALYSIS

Researcher: Tiffany J. Mathias Bowman

Purpose:
Compare three numerical representations of the
Phase 60 master transcription.

Systems:
1. Gematria Primus alphabet indices
2. Gematria Primus prime values
3. Prime values modulo 29

Analysis:
- Position-by-position comparisons
- Modular differences
- Repeated values
- Transition differences
- Red, black, and combined sequences

The original Phase 75 files are read-only.
Unknown symbols remain None.
"""

import json
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter


# ============================================================
# CONFIGURATION
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent

INPUT_FILE = PROJECT_DIR / "phase75_dual_system_decoding.json"

JSON_OUTPUT = PROJECT_DIR / "phase76_cross_system_pattern_analysis.json"
TXT_OUTPUT = PROJECT_DIR / "phase76_cross_system_pattern_analysis.txt"

MODULUS = 29


# ============================================================
# LOAD PHASE 75
# ============================================================

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        "Phase 75 JSON file was not found. "
        "Run Phase 75 before Phase 76."
    )

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    phase75 = json.load(file)

if phase75.get("phase") != 75:
    raise ValueError("Input file is not a valid Phase 75 report.")

if not phase75.get("all_validations_passed", False):
    raise ValueError(
        "Phase 75 validation did not pass. "
        "Resolve Phase 75 issues before continuing."
    )


# ============================================================
# LOAD NUMERICAL SYSTEMS
# ============================================================

numerical = phase75["numerical_values"]

systems = {
    "alphabet_indices": {
        "red": numerical["red_alphabet_indices"],
        "black": numerical["black_alphabet_indices"],
    },
    "prime_values": {
        "red": numerical["red_prime_values"],
        "black": numerical["black_prime_values"],
    },
    "prime_values_mod29": {
        "red": numerical["red_prime_values_mod29"],
        "black": numerical["black_prime_values_mod29"],
    },
}


# ============================================================
# BUILD SEQUENCES
# ============================================================

for system_name in systems:
    red = systems[system_name]["red"]
    black = systems[system_name]["black"]

    systems[system_name]["combined"] = red + black


SEQUENCE_NAMES = ["red", "black", "combined"]


# ============================================================
# MATHEMATICAL HELPERS
# ============================================================

def modular_difference(a, b):
    """Calculate a minus b modulo 29."""
    if a is None or b is None:
        return None

    return (a - b) % MODULUS


def ordinary_difference(a, b):
    """Calculate an ordinary numerical difference."""
    if a is None or b is None:
        return None

    return a - b


def transition_differences(values):
    """Calculate consecutive differences modulo 29."""
    differences = []

    for index in range(len(values) - 1):
        differences.append(
            modular_difference(
                values[index + 1],
                values[index]
            )
        )

    return differences


def repeated_values(values):
    """Find repeated known values."""
    known = [value for value in values if value is not None]

    counts = Counter(known)

    return {
        str(value): count
        for value, count in sorted(counts.items())
        if count > 1
    }


def unique_value_count(values):
    """Count distinct known values."""
    return len(set(value for value in values if value is not None))


def known_value_count(values):
    """Count values excluding unknown positions."""
    return sum(value is not None for value in values)


def compare_sequences(first, second):
    """Compare two numerical sequences position by position."""
    if len(first) != len(second):
        raise ValueError("Cannot compare sequences of different lengths.")

    return [
        {
            "position": index + 1,
            "first": first[index],
            "second": second[index],
            "difference_mod29": modular_difference(
                first[index],
                second[index]
            ),
            "ordinary_difference": ordinary_difference(
                first[index],
                second[index]
            ),
        }
        for index in range(len(first))
    ]


# ============================================================
# CROSS-SYSTEM COMPARISONS
# ============================================================

comparisons = {}

SYSTEM_PAIRS = [
    ("alphabet_indices", "prime_values"),
    ("alphabet_indices", "prime_values_mod29"),
    ("prime_values", "prime_values_mod29"),
]

for sequence_name in SEQUENCE_NAMES:

    comparisons[sequence_name] = {}

    for first_name, second_name in SYSTEM_PAIRS:

        first = systems[first_name][sequence_name]
        second = systems[second_name][sequence_name]

        pair_name = f"{first_name}_vs_{second_name}"

        comparisons[sequence_name][pair_name] = compare_sequences(
            first,
            second
        )


# ============================================================
# TRANSITION ANALYSIS
# ============================================================

transitions = {}

for system_name in systems:

    transitions[system_name] = {}

    for sequence_name in SEQUENCE_NAMES:

        values = systems[system_name][sequence_name]

        transitions[system_name][sequence_name] = (
            transition_differences(values)
        )


# ============================================================
# FREQUENCY ANALYSIS
# ============================================================

frequencies = {}

for system_name in systems:

    frequencies[system_name] = {}

    for sequence_name in SEQUENCE_NAMES:

        values = systems[system_name][sequence_name]

        frequencies[system_name][sequence_name] = {
            "known_values": known_value_count(values),
            "unique_values": unique_value_count(values),
            "repeated_values": repeated_values(values),
        }


# ============================================================
# POSITION-BY-POSITION MODULAR RELATIONSHIPS
# ============================================================

modular_relationships = {}

for sequence_name in SEQUENCE_NAMES:

    index_values = systems["alphabet_indices"][sequence_name]
    prime_values = systems["prime_values"][sequence_name]
    prime_mod_values = systems["prime_values_mod29"][sequence_name]

    rows = []

    for position in range(len(index_values)):

        index_value = index_values[position]
        prime_value = prime_values[position]
        prime_mod_value = prime_mod_values[position]

        rows.append({
            "position": position + 1,
            "alphabet_index": index_value,
            "prime_value": prime_value,
            "prime_mod29": prime_mod_value,

            "prime_minus_index_mod29": modular_difference(
                prime_value,
                index_value
            ),

            "prime_mod29_minus_index_mod29": modular_difference(
                prime_mod_value,
                index_value
            ),

            "prime_minus_prime_mod29": ordinary_difference(
                prime_value,
                prime_mod_value
            ),
        })

    modular_relationships[sequence_name] = rows


# ============================================================
# VALIDATION
# ============================================================

validation = {}

validation["phase75_input_exists"] = INPUT_FILE.exists()

validation["phase75_validation_passed"] = (
    phase75.get("all_validations_passed") is True
)

validation["red_length_correct"] = (
    len(systems["alphabet_indices"]["red"]) == 11
)

validation["black_length_correct"] = (
    len(systems["alphabet_indices"]["black"]) == 7
)

validation["combined_length_correct"] = (
    len(systems["alphabet_indices"]["combined"]) == 18
)

validation["three_systems_loaded"] = len(systems) == 3

validation["unknown_red_symbol_preserved"] = (
    systems["alphabet_indices"]["red"][0] is None
    and systems["prime_values"]["red"][0] is None
    and systems["prime_values_mod29"]["red"][0] is None
)

validation["unknown_symbol_preserved_in_combined"] = (
    systems["alphabet_indices"]["combined"][0] is None
    and systems["prime_values"]["combined"][0] is None
    and systems["prime_values_mod29"]["combined"][0] is None
)

validation["all_sequence_lengths_match"] = all(
    len(systems[system_name][sequence_name])
    == len(systems["alphabet_indices"][sequence_name])
    for system_name in systems
    for sequence_name in SEQUENCE_NAMES
)

validation["all_modular_values_in_range"] = all(
    0 <= value < MODULUS
    for value in (
        systems["prime_values_mod29"]["red"]
        + systems["prime_values_mod29"]["black"]
    )
    if value is not None
)

validation["all_comparison_positions_present"] = all(
    len(comparisons[sequence_name][pair_name])
    == len(systems["alphabet_indices"][sequence_name])
    for sequence_name in SEQUENCE_NAMES
    for pair_name in comparisons[sequence_name]
)

validation["all_transition_lengths_correct"] = all(
    len(transitions[system_name][sequence_name])
    == len(systems[system_name][sequence_name]) - 1
    for system_name in systems
    for sequence_name in SEQUENCE_NAMES
)

validation["all_frequency_reports_present"] = all(
    sequence_name in frequencies[system_name]
    for system_name in systems
    for sequence_name in SEQUENCE_NAMES
)

all_passed = all(validation.values())


# ============================================================
# INTERPRETATION NOTES
# ============================================================

interpretation = {
    "automatic_pattern_selection": False,
    "automatic_plaintext_selection": False,
    "historical_cipher_claim": False,

    "notes": [
        "Alphabet indices and prime values are separate numerical systems.",
        "Prime values modulo 29 are an experimental transformation.",
        "Position-by-position relationships do not establish encryption.",
        "Repeated values and transition patterns require statistical context.",
        "Unknown transcription positions were excluded from numerical calculations.",
        "No plaintext was selected or assumed."
    ]
}


# ============================================================
# BUILD RESULTS
# ============================================================

results = {
    "phase": 76,
    "title": "Cross-System Pattern Analysis",
    "researcher": "Tiffany J. Mathias Bowman",
    "created_utc": datetime.now(timezone.utc).isoformat(),

    "input_file": INPUT_FILE.name,
    "modulus": MODULUS,

    "numerical_systems": systems,

    "cross_system_comparisons": comparisons,

    "modular_relationships": modular_relationships,

    "transition_differences_mod29": transitions,

    "frequency_analysis": frequencies,

    "validation": validation,
    "all_validations_passed": all_passed,

    "interpretation": interpretation,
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
# BUILD TEXT REPORT
# ============================================================

report = []

report.append("=" * 65)
report.append("PHASE 76 — CROSS-SYSTEM PATTERN ANALYSIS")
report.append("=" * 65)

report.append("")
report.append("RESEARCHER")
report.append("Tiffany J. Mathias Bowman")

report.append("")
report.append("INPUT")
report.append(INPUT_FILE.name)

report.append("")
report.append("NUMERICAL SYSTEMS")
report.append("1. Alphabet indices")
report.append("2. Gematria Primus prime values")
report.append("3. Prime values modulo 29")

report.append("")
report.append("SEQUENCE LENGTHS")
report.append("Red: 11")
report.append("Black: 7")
report.append("Combined: 18")

report.append("")
report.append("POSITION-BY-POSITION RELATIONSHIPS")
report.append("-" * 65)

for sequence_name in SEQUENCE_NAMES:

    report.append("")
    report.append(sequence_name.upper())

    for row in modular_relationships[sequence_name]:

        report.append(
            f"Position {row['position']:02d} | "
            f"Index={str(row['alphabet_index']):>4} | "
            f"Prime={str(row['prime_value']):>4} | "
            f"Prime mod29={str(row['prime_mod29']):>4} | "
            f"Prime-index mod29="
            f"{str(row['prime_minus_index_mod29']):>4}"
        )

report.append("")
report.append("TRANSITION DIFFERENCES MODULO 29")
report.append("-" * 65)

for system_name in systems:

    report.append("")
    report.append(system_name.upper())

    for sequence_name in SEQUENCE_NAMES:

        report.append(
            f"{sequence_name}: "
            f"{transitions[system_name][sequence_name]}"
        )

report.append("")
report.append("FREQUENCY ANALYSIS")
report.append("-" * 65)

for system_name in systems:

    report.append("")
    report.append(system_name.upper())

    for sequence_name in SEQUENCE_NAMES:

        item = frequencies[system_name][sequence_name]

        report.append(
            f"{sequence_name}: "
            f"known={item['known_values']}, "
            f"unique={item['unique_values']}, "
            f"repeated={item['repeated_values']}"
        )

report.append("")
report.append("VALIDATION RESULTS")
report.append("-" * 65)

for check_name, passed in validation.items():

    status = "PASS" if passed else "FAIL"

    report.append(f"{status}: {check_name}")

report.append("")
report.append("INTERPRETATION")

for note in interpretation["notes"]:
    report.append("- " + note)

report.append("")
report.append("=" * 65)

if all_passed:
    report.append("PHASE 76 COMPLETED — ALL VALIDATIONS PASSED.")
else:
    report.append("PHASE 76 COMPLETED WITH VALIDATION FAILURES.")

report.append("=" * 65)


with open(TXT_OUTPUT, "w", encoding="utf-8") as file:
    file.write("\n".join(report))


# ============================================================
# TERMINAL OUTPUT
# ============================================================

print("=" * 65)
print("PHASE 76 — CROSS-SYSTEM PATTERN ANALYSIS")
print("=" * 65)

print("\nINPUT FILE")
print(INPUT_FILE.name)

print("\nSYSTEMS ANALYZED")
for system_name in systems:
    print(system_name)

print("\nSEQUENCE LENGTHS")
print("Red:", len(RED := systems["alphabet_indices"]["red"]))
print("Black:", len(systems["alphabet_indices"]["black"]))
print("Combined:", len(systems["alphabet_indices"]["combined"]))

print("\nVALIDATION RESULTS")

for check_name, passed in validation.items():

    status = "PASS" if passed else "FAIL"

    print(f"{status}: {check_name}")

print("\nFILES CREATED")
print(JSON_OUTPUT.name)
print(TXT_OUTPUT.name)

print("\n" + "=" * 65)

if all_passed:
    print("PHASE 76 COMPLETED — ALL VALIDATIONS PASSED.")
else:
    print("PHASE 76 COMPLETED WITH VALIDATION FAILURES.")

print("=" * 65)
