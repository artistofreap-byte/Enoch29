"""ENOCH-29 Phase 10: Identify exact alternative calendar matches."""

from itertools import combinations

from enoch29.fibonacci_analysis import generate_sequence, find_period
from enoch29.historical_gate_reconstruction import build_historical_schedule

YEAR_LENGTH = 364
TOTAL_MONTHS = 12
LONG_MONTHS = 4


def get_starts(lengths):
    starts = []
    day = 0
    for length in lengths:
        starts.append(day)
        day += length
    return starts


def analyze():
    historical_lengths = [month.days for month in build_historical_schedule()]
    sequence = generate_sequence(YEAR_LENGTH)
    period = find_period()

    historical_starts = get_starts(historical_lengths)
    historical_phases = [day % period for day in historical_starts]
    historical_values = [sequence[day] for day in historical_starts]

    exact_phase_matches = []
    exact_value_matches = []

    for long_positions in combinations(range(TOTAL_MONTHS), LONG_MONTHS):
        long_positions = set(long_positions)
        lengths = [
            31 if month in long_positions else 30
            for month in range(TOTAL_MONTHS)
        ]
        starts = get_starts(lengths)
        phases = [day % period for day in starts]
        values = [sequence[day] for day in starts]

        if phases == historical_phases:
            exact_phase_matches.append(lengths)

        if values == historical_values:
            exact_value_matches.append({
                "lengths": lengths,
                "phases": phases,
                "values": values,
                "is_historical": lengths == historical_lengths,
            })

    return {
        "historical_lengths": historical_lengths,
        "historical_phases": historical_phases,
        "historical_values": historical_values,
        "exact_phase_matches": exact_phase_matches,
        "exact_value_matches": exact_value_matches,
    }


def main():
    results = analyze()
    print("ENOCH-29 EXACT MATCH DETAILS")
    print("=" * 55)
    print("\nHISTORICAL ARRANGEMENT")
    print(results["historical_lengths"])

    print("\nEXACT PHASE MATCHES")
    print("Count:", len(results["exact_phase_matches"]))
    for arrangement in results["exact_phase_matches"]:
        print(arrangement)

    print("\nEXACT FIBONACCI VALUE MATCHES")
    print("Count:", len(results["exact_value_matches"]))
    for index, result in enumerate(results["exact_value_matches"], start=1):
        print(f"\nMatch {index}")
        print("Month lengths:", result["lengths"])
        print("Phases:", result["phases"])
        print("Values:", result["values"])
        print("Historical arrangement:", result["is_historical"])

    assert len(results["exact_phase_matches"]) == 1
    assert len(results["exact_value_matches"]) == 4
    print("\nVALIDATION PASSED")


if __name__ == "__main__":
    main()
