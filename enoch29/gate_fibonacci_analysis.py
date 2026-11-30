
"""Map Fibonacci modulo-29 values onto six calendar gates."""

import csv
from pathlib import Path

from enoch29.fibonacci_analysis import generate_sequence
from enoch29.dual_gate_analysis import build_gates


def analyze_gates():
    sequence = generate_sequence(364)
    results = []

    for gate in build_gates():
        # Calendar day 1 corresponds to sequence index 0.
        values = sequence[gate.start_day - 1:gate.end_day]

        results.append({
            "gate": gate.number,
            "start_day": gate.start_day,
            "end_day": gate.end_day,
            "days": len(values),
            "unique_values": len(set(values)),
            "values": values,
            "value_counts": {
                value: values.count(value)
                for value in sorted(set(values))
            }
        })

    return results


def save_results(results):
    root = Path(__file__).resolve().parent.parent
    output = root / "results"
    output.mkdir(exist_ok=True)

    with (output / "gate_fibonacci_values.csv").open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow([
            "gate", "start_day", "end_day",
            "days", "unique_values", "sequence"
        ])

        for result in results:
            writer.writerow([
                result["gate"],
                result["start_day"],
                result["end_day"],
                result["days"],
                result["unique_values"],
                " ".join(map(str, result["values"]))
            ])


if __name__ == "__main__":
    results = analyze_gates()

    for gate in results:
        print(f"\nGATE {gate['gate']}")
        print(f"Days: {gate['start_day']}-{gate['end_day']}")
        print(f"Unique values: {gate['unique_values']}")
        print(f"Value counts: {gate['value_counts']}")

    save_results(results)
    print("\nGate Fibonacci analysis saved.")
