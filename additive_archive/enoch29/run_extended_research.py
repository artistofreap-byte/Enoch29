"""Run the additive ENOCH-29 calendar research modules."""
from __future__ import annotations
import csv
import json
from pathlib import Path
from .calendar_comparison import summary, compare_years
from .dual_gate_analysis import build_gates

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

(RESULTS / "calendar_summary.json").write_text(json.dumps(summary(), indent=2) + "\n", encoding="utf-8")
with (RESULTS / "computational_gates.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["gate", "start_day", "end_day", "days"])
    for g in build_gates():
        writer.writerow([g.number, g.start_day, g.end_day, g.length])
with (RESULTS / "year_drift_100_years.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["year_index", "enoch_days_this_year", "gregorian_days_this_year", "julian_days_this_year", "cumulative_gregorian_drift_days", "cumulative_julian_drift_days"])
    for row in compare_years(100):
        writer.writerow([row.year_index, row.enoch_day, row.gregorian_days, row.julian_days, row.gregorian_drift_from_364, row.julian_drift_from_364])
print("ENOCH-29 additive research outputs written to:", RESULTS)
print(json.dumps(summary(), indent=2))
