"""Historical solar-gate schedule based on 1 Enoch 72."""

from dataclasses import dataclass
import csv
from pathlib import Path


@dataclass(frozen=True)
class SolarMonth:
    month: int
    eastern_gate: int
    days: int
    direction: str
    start_day: int
    end_day: int


# Monthly sequence transcribed from 1 Enoch 72.
MONTH_DATA = [
    (4, 30, "northward"),
    (5, 30, "northward"),
    (6, 31, "northward"),
    (6, 30, "southward"),
    (5, 30, "southward"),
    (4, 31, "southward"),
    (3, 30, "southward"),
    (2, 30, "southward"),
    (1, 31, "southward"),
    (1, 30, "northward"),
    (2, 30, "northward"),
    (3, 31, "northward"),
]


def build_historical_schedule():
    schedule = []
    start_day = 1

    for month, (gate, days, direction) in enumerate(
        MONTH_DATA, start=1
    ):
        end_day = start_day + days - 1

        schedule.append(
            SolarMonth(
                month=month,
                eastern_gate=gate,
                days=days,
                direction=direction,
                start_day=start_day,
                end_day=end_day,
            )
        )

        start_day = end_day + 1

    return schedule


def summarize_gate_days():
    totals = {gate: 0 for gate in range(1, 7)}

    for month in build_historical_schedule():
        totals[month.eastern_gate] += month.days

    return totals


def validate_schedule():
    schedule = build_historical_schedule()

    assert len(schedule) == 12
    assert sum(month.days for month in schedule) == 364
    assert schedule[0].start_day == 1
    assert schedule[-1].end_day == 364

    expected = {
        1: 61,
        2: 60,
        3: 61,
        4: 61,
        5: 60,
        6: 61,
    }

    assert summarize_gate_days() == expected

    return True


def save_results():
    root = Path(__file__).resolve().parent.parent
    results_folder = root / "results"
    results_folder.mkdir(exist_ok=True)

    output_file = results_folder / "historical_solar_gates.csv"

    with output_file.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)

        writer.writerow([
            "month",
            "eastern_gate",
            "days",
            "direction",
            "start_day",
            "end_day",
        ])

        for item in build_historical_schedule():
            writer.writerow([
                item.month,
                item.eastern_gate,
                item.days,
                item.direction,
                item.start_day,
                item.end_day,
            ])

    return output_file


if __name__ == "__main__":
    print("HISTORICAL SOLAR-GATE RECONSTRUCTION")
    print("-----------------------------------")

    for item in build_historical_schedule():
        print(
            f"Month {item.month:2}: "
            f"Gate {item.eastern_gate} | "
            f"Days {item.start_day}-{item.end_day} | "
            f"{item.days} days | {item.direction}"
        )

    print("\nTotal days by eastern gate:")

    for gate, days in summarize_gate_days().items():
        print(f"Gate {gate}: {days} days")

    print("\nValidation passed:", validate_schedule())
    print("Saved:", save_results())