"""
ENOCH-29 — PHASE 25
MASTER RESEARCH ANALYSIS

Creator: Tiffany J. Mathias Bowman

Purpose:
Consolidate the mathematical findings from Phases 20–24.
Separate verified computational results from experimental
interpretations and unverified historical hypotheses.
"""

import json
from pathlib import Path
from datetime import datetime, timezone

PROJECT_DIR = Path(__file__).resolve().parent

PHASE_FILES = {
    20: "phase20_fibonacci_calendar_analysis.json",
    21: "phase21_statistical_analysis.json",
    22: "phase22_controlled_comparison.json",
    23: "phase23_independent_validation.json",
    24: "phase24_mathematical_proof.json",
}


def load_phase_file(phase_number, filename):
    path = PROJECT_DIR / filename

    if not path.exists():
        print(f"Phase {phase_number}: output file not found")
        return None

    try:
        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        print(f"Phase {phase_number}: loaded successfully")
        return data

    except (json.JSONDecodeError, OSError) as error:
        print(f"Phase {phase_number}: could not load — {error}")
        return None


def build_master_analysis():
    print("=" * 60)
    print("ENOCH-29 — PHASE 25")
    print("MASTER RESEARCH ANALYSIS")
    print("=" * 60)

    loaded_phases = {}

    for phase_number, filename in PHASE_FILES.items():
        loaded_phases[phase_number] = load_phase_file(
            phase_number,
            filename
        )

    results = {
        "project": "ENOCH-29",
        "phase": 25,
        "title": "Master Research Analysis",
        "creator": "Tiffany J. Mathias Bowman",
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "source_files": PHASE_FILES,
        "loaded_phases": {},
        "confirmed_mathematics": {
            "calendar_days": 364,
            "alphabet_modulus": 29,
            "fibonacci_seed": [3, 5],
            "sequence_period": 14,
            "complete_cycles": 26,
            "quarter_length": 91,
            "quarter_count": 4,
            "first_seven_sum": 81,
            "second_seven_sum": 35,
            "seven_term_sum_difference": 46,
            "quarter_sums": [777, 731, 777, 731],
            "offset_2_and_16_equivalent": True,
        },
        "interpretation": {
            "mathematical_pattern": (
                "The alternating quarter sums follow from the "
                "14-term sequence period and the 91-day quarter "
                "length, which equals six complete cycles plus "
                "seven additional terms."
            ),
            "historical_connection_to_cicada_3301": (
                "Not established."
            ),
            "historical_connection_to_1_enoch": (
                "Not established by these computational tests."
            ),
            "fibonacci_cipher_interpretation": (
                "Experimental mathematical model, not a confirmed "
                "historical cipher."
            ),
        },
        "limitations": [
            "Computational consistency does not establish historical use.",
            "The seed (3, 5) has not been shown to be uniquely significant.",
            "The statistical tests are exploratory and require caution.",
            "The model does not establish a connection to Cicada 3301.",
            "The model does not establish an ancient cipher system.",
        ],
    }

    for phase_number, data in loaded_phases.items():
        results["loaded_phases"][str(phase_number)] = {
            "loaded": data is not None,
            "data": data,
        }

    output_json = PROJECT_DIR / "phase25_master_analysis.json"
    output_txt = PROJECT_DIR / "phase25_master_analysis.txt"

    with output_json.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    with output_txt.open("w", encoding="utf-8") as file:
        file.write("ENOCH-29 — PHASE 25\n")
        file.write("MASTER RESEARCH ANALYSIS\n")
        file.write("=" * 60 + "\n\n")

        file.write("CREATOR\n")
        file.write("Tiffany J. Mathias Bowman\n\n")

        file.write("CONFIRMED MATHEMATICAL RESULTS\n")

        for key, value in results["confirmed_mathematics"].items():
            file.write(f"{key}: {value}\n")

        file.write("\nINTERPRETATION\n")

        for key, value in results["interpretation"].items():
            file.write(f"{key}: {value}\n")

        file.write("\nLIMITATIONS\n")

        for limitation in results["limitations"]:
            file.write(f"- {limitation}\n")

        file.write("\nPHASE FILE STATUS\n")

        for phase_number, data in loaded_phases.items():
            status = "LOADED" if data is not None else "NOT FOUND"
            file.write(f"Phase {phase_number}: {status}\n")

    print("\n" + "=" * 60)
    print("CONFIRMED MATHEMATICAL RESULTS")
    print("=" * 60)

    for key, value in results["confirmed_mathematics"].items():
        print(f"{key}: {value}")

    print("\nExports created:")
    print(output_json.name)
    print(output_txt.name)

    print("\nPhase 25 master analysis complete.")


if __name__ == "__main__":
    build_master_analysis()