
"""
ENOCH-29 PHASE 9: CORRECTED ALTERNATIVE CALENDAR ANALYSIS

Tests all 495 possible arrangements of:
- Eight 30-day months
- Four 31-day months
- 364 total calendar days

Compares monthly-start Fibonacci phases and values modulo 29.
"""

from itertools import combinations

from enoch29.fibonacci_analysis import (
    generate_sequence,
    find_period,
)

from enoch29.historical_gate_reconstruction import (
    build_historical_schedule,
)


YEAR_LENGTH = 364
TOTAL_MONTHS = 12
LONG_MONTHS = 4
SHORT_MONTHS = 8
MODULUS = 29


def get_historical_lengths():
    """Retrieve the existing historical monthly schedule."""
    return [
        month.days
        for month in build_historical_schedule()
    ]


def get_month_starts(lengths):
    """Calculate zero-based starting positions for each month."""
    starts = []
    current_day = 0

    for length in lengths:
        starts.append(current_day)
        current_day += length

    return starts


def calculate_phases(starts, period):
    """Calculate recurrence phase at each monthly start."""
    return [
        day % period
        for day in starts
    ]


def calculate_values(starts, sequence):
    """Retrieve recurrence values at each monthly start."""
    return [
        sequence[day]
        for day in starts
    ]


def generate_alternative_calendars():
    """
    Generate every arrangement of four 31-day months
    and eight 30-day months.

    Total possible arrangements: 495.
    """

    for long_positions in combinations(
        range(TOTAL_MONTHS),
        LONG_MONTHS,
    ):
        long_positions = set(long_positions)

        lengths = [
            31 if month in long_positions else 30
            for month in range(TOTAL_MONTHS)
        ]

        assert len(lengths) == TOTAL_MONTHS
        assert sum(lengths) == YEAR_LENGTH

        yield lengths


def analyze():
    """Compare every valid calendar with the historical schedule."""

    historical_lengths = get_historical_lengths()

    # Validate historical calendar structure.
    assert len(historical_lengths) == TOTAL_MONTHS
    assert sum(historical_lengths) == YEAR_LENGTH
    assert historical_lengths.count(31) == LONG_MONTHS
    assert historical_lengths.count(30) == SHORT_MONTHS

    sequence = generate_sequence(YEAR_LENGTH)
    period = find_period()

    historical_starts = get_month_starts(
        historical_lengths
    )

    historical_phases = calculate_phases(
        historical_starts,
        period,
    )

    historical_values = calculate_values(
        historical_starts,
        sequence,
    )

    total_calendars = 0
    exact_phase_matches = 0
    exact_value_matches = 0

    phase_match_counts = []
    value_match_counts = []

    historical_arrangement_tested = False

    for lengths in generate_alternative_calendars():

        total_calendars += 1

        starts = get_month_starts(lengths)

        phases = calculate_phases(
            starts,
            period,
        )

        values = calculate_values(
            starts,
            sequence,
        )

        phase_matches = sum(
            first == second
            for first, second in zip(
                phases,
                historical_phases,
            )
        )

        value_matches = sum(
            first == second
            for first, second in zip(
                values,
                historical_values,
            )
        )

        phase_match_counts.append(phase_matches)
        value_match_counts.append(value_matches)

        if phase_matches == TOTAL_MONTHS:
            exact_phase_matches += 1

        if value_matches == TOTAL_MONTHS:
            exact_value_matches += 1

        if lengths == historical_lengths:
            historical_arrangement_tested = True

    return {
        "total_calendars": total_calendars,
        "historical_lengths": historical_lengths,
        "historical_phases": historical_phases,
        "historical_values": historical_values,
        "exact_phase_matches": exact_phase_matches,
        "exact_value_matches": exact_value_matches,
        "average_phase_matches": (
            sum(phase_match_counts) / total_calendars
        ),
        "average_value_matches": (
            sum(value_match_counts) / total_calendars
        ),
        "maximum_phase_matches": max(phase_match_counts),
        "maximum_value_matches": max(value_match_counts),
        "historical_arrangement_tested": (
            historical_arrangement_tested
        ),
    }


def main():
    results = analyze()

    print("ENOCH-29 PHASE 9: CORRECTED ANALYSIS")
    print("=" * 55)

    print("\nHISTORICAL MONTH LENGTHS")
    print(results["historical_lengths"])

    print("\nHISTORICAL MONTHLY-START PHASES")
    print(results["historical_phases"])

    print("\nHISTORICAL MONTHLY-START VALUES")
    print(results["historical_values"])

    print("\nVALID CALENDAR CONFIGURATION")
    print("-" * 55)

    print("Total days:", YEAR_LENGTH)

    print(
        "30-day months:",
        results["historical_lengths"].count(30),
    )

    print(
        "31-day months:",
        results["historical_lengths"].count(31),
    )

    print("Alphabet modulus:", MODULUS)
    print("Recurrence period:", find_period())

    print("\nALTERNATIVE CALENDAR RESULTS")
    print("-" * 55)

    print(
        "Valid calendars tested:",
        results["total_calendars"],
    )

    print(
        "Historical arrangement included:",
        results["historical_arrangement_tested"],
    )

    print(
        "Exact phase matches:",
        results["exact_phase_matches"],
    )

    print(
        "Exact value matches:",
        results["exact_value_matches"],
    )

    print(
        "Average phase matches:",
        round(results["average_phase_matches"], 3),
    )

    print(
        "Average value matches:",
        round(results["average_value_matches"], 3),
    )

    print(
        "Maximum phase matches:",
        results["maximum_phase_matches"],
    )

    print(
        "Maximum value matches:",
        results["maximum_value_matches"],
    )

    # Final validation.
    assert results["total_calendars"] == 495
    assert results["historical_arrangement_tested"]
    assert results["exact_phase_matches"] >= 1
    assert results["exact_value_matches"] >= 1

    print("\nVALIDATION")
    print("-" * 55)
    print("All 495 calendars valid: True")
    print("Historical calendar included: True")
    print("Validation passed: True")


if __name__ == "__main__":
    main()
