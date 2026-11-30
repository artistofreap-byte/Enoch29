
"""Investigate Fibonacci phase alignment across six gates."""

import csv
from pathlib import Path

from enoch29.dual_gate_analysis import build_gates
from enoch29.fibonacci_analysis import generate_sequence

PERIOD = 14


def analyze_phases():
    sequence = generate_sequence(364)
    results = []

    for gate in build_gates():
        start_index = gate.start_day - 1
        phase = start_index % PERIOD

        complete_cycles = gate.length // PERIOD
        remainder = gate.length % PERIOD

        values = sequence[start_index:gate.end_day]

        extra_values = [
            sequence[start_index + i]
            for i in range(complete_cycles * PERIOD,
                           gate.length)
        ]

        results.append({
            "gate": gate.number,
            "days": gate.length,
            "starting_phase": phase,
            "complete_cycles": complete_cycles,
            "remainder": remainder,
            "extra_values": extra_values,
            "unique_values": len(set(values))
        })

    return results


def save_phases(results):
    root = Path(__file__).resolve().parent.parent
    output = root / "results"
    output.mkdir(exist_ok=True)

    path = output / "gate_phase_analysis.csv"

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)


if __name__ == "__main__":
    results = analyze_phases()

    for gate in results:
        print(f"\nGATE {gate['gate']}")
        print(f"Starting phase: {gate['starting_phase']}")
        print(f"Complete cycles: {gate['complete_cycles']}")
        print(f"Remaining positions: {gate['remainder']}")
        print(f"Extra values: {gate['extra_values']}")

    save_phases(results)
    print("\nGate phase analysis saved.")
