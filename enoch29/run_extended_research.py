
"""Generate ENOCH-29 extended research results."""

import csv
import json
from pathlib import Path

from enoch29.dual_gate_analysis import build_gates, validate_gates
from enoch29.calendar_comparison import summary, compare_years

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)


def main():
    assert validate_gates()

    with (RESULTS / "computational_gates.csv").open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["gate", "start_day", "end_day", "days"])

        for gate in build_gates():
            writer.writerow([
                gate.number,
                gate.start_day,
                gate.end_day,
                gate.length
            ])

    (RESULTS / "calendar_summary.json").write_text(
        json.dumps(summary(), indent=2),
        encoding="utf-8"
    )

    with (RESULTS / "year_drift_100_years.csv").open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow([
            "year",
            "gregorian_days",
            "julian_days",
            "gregorian_cumulative_drift",
            "julian_cumulative_drift"
        ])

        for row in compare_years(100):
            writer.writerow([
                row.year_index,
                row.gregorian_days,
                row.julian_days,
                row.gregorian_drift_from_364,
                row.julian_drift_from_364
            ])

    print("ENOCH-29 research results generated.")
    print(json.dumps(summary(), indent=2))


if __name__ == "__main__":
    main()
