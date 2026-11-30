
"""ENOCH-29: Historical monthly-start Fibonacci phase analysis.

Analyzes all 12 monthly starts in the reconstructed 364-day schedule.
The Fibonacci-like recurrence uses seeds 3 and 5 modulo 29.

This is a computational comparison, not evidence of historical intent.
"""

from enoch29.historical_gate_reconstruction import (
    build_historical_schedule,
)
from enoch29.fibonacci_analysis import (
    generate_sequence,
    find_period,
)

MODULUS = 29


def analyze_month_starts():
    """Calculate the Fibonacci phase and value at every month start."""

    schedule = build_historical_schedule()
    sequence = generate_sequence(364)
    period = find_period()

    results = []

    for month in schedule:
        day_index = month.start_day - 1

        results.append({
            "month": month.month,
            "start_day": month.start_day,
            "gate": month.eastern_gate,
            "days": month.days,
            "direction": month.direction,
            "phase": day_index % period,
            "sequence_value": sequence[day_index],
        })

    return results


def print_month_start_table(results):
    """Display all 12 monthly starting positions."""

    print("\nALL 12 HISTORICAL MONTH STARTS")
    print("=" * 75)

    print(
        f"{'Month':<8}"
        f"{'Day':<8}"
        f"{'Gate':<8}"
        f"{'Days':<8}"
        f"{'Direction':<14}"
        f"{'Phase':<8}"
        f"{'Value':<8}"
    )

    print("-" * 75)

    for item in results:
        print(
            f"{item['month']:<8}"
            f"{item['start_day']:<8}"
            f"{item['gate']:<8}"
            f"{item['days']:<8}"
            f"{item['direction']:<14}"
            f"{item['phase']:<8}"
            f"{item['sequence_value']:<8}"
        )


def analyze_month_length_effects(results):
    """Show how each monthly length changes the recurrence phase."""

    print("\nMONTH LENGTH AND PHASE MOVEMENT")
    print("=" * 55)

    period = find_period()

    for index, item in enumerate(results):
        next_index = (index + 1) % len(results)
        next_item = results[next_index]

        phase_change = (
            next_item["phase"] - item["phase"]
        ) % period

        expected_change = item["days"] % period

        print(
            f"Month {item['month']:2}: "
            f"{item['days']} days | "
            f"Expected phase change: {expected_change:2} | "
            f"Observed: {phase_change:2}"
        )


def compare_half_years(results):
    """Compare the first six months with the next six months."""

    print("\nFIRST HALF VS SECOND HALF")
    print("=" * 55)

    first_half = results[:6]
    second_half = results[6:]

    identical = True

    for first, second in zip(first_half, second_half):
        phase_match = first["phase"] == second["phase"]
        value_match = (
            first["sequence_value"] == second["sequence_value"]
        )

        if not phase_match or not value_match:
            identical = False

        print(
            f"Month {first['month']:2} vs "
            f"Month {second['month']:2}: "
            f"Phase {first['phase']:2}/{second['phase']:2} | "
            f"Value {first['sequence_value']}/"
            f"{second['sequence_value']} | "
            f"Match: {phase_match and value_match}"
        )

    print("\nHalf-year phase/value repetition:", identical)

    return identical


def validate_analysis(results):
    """Check schedule and recurrence assumptions."""

    period = find_period()

    assert len(results) == 12
    assert sum(item["days"] for item in results) == 364
    assert period == 14
    assert results[0]["start_day"] == 1
    assert results[-1]["start_day"] == 334

    for item in results:
        assert 0 <= item["phase"] < period
        assert 0 <= item["sequence_value"] < MODULUS

    return True


def main():
    results = analyze_month_starts()

    print("ENOCH-29 HISTORICAL PHASE ANALYSIS")
    print("=" * 55)

    print(f"Calendar length: 364 days")
    print(f"Alphabet modulus: {MODULUS}")
    print(f"Recurrence period: {find_period()}")

    print_month_start_table(results)
    analyze_month_length_effects(results)
    compare_half_years(results)

    print("\nVALIDATION")
    print("=" * 55)
    print("All 12 months analyzed:", len(results) == 12)
    print("Total calendar days:", sum(x["days"] for x in results))
    print("Validation passed:", validate_analysis(results))


if __name__ == "__main__":
    main()
