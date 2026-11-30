
"""Test all 364 circular starting offsets.

Compares the six first-half monthly starts with their
corresponding second-half monthly starts.

This tests offset sensitivity, not historical intent.
"""

from enoch29.historical_gate_reconstruction import build_historical_schedule
from enoch29.fibonacci_analysis import generate_sequence, find_period


def analyze_offsets():
    schedule = build_historical_schedule()
    sequence = generate_sequence(364)
    period = find_period()

    first_positions = [
        item.start_day - 1
        for item in schedule[:6]
    ]

    second_positions = [
        item.start_day - 1
        for item in schedule[6:]
    ]

    results = []

    for offset in range(364):
        matches = 0

        for first, second in zip(
            first_positions, second_positions
        ):
            first_value = sequence[(first + offset) % 364]
            second_value = sequence[(second + offset) % 364]

            if first_value == second_value:
                matches += 1

        results.append((offset, matches))

    perfect_offsets = [
        offset for offset, matches in results
        if matches == 6
    ]

    print("OFFSET SENSITIVITY ANALYSIS")
    print("---------------------------")
    print("Tested offsets:", len(results))
    print("Recurrence period:", period)
    print("Original offset matches:", results[0][1], "of 6")
    print("Offsets with six matches:", len(perfect_offsets))
    print("Perfect-match offsets:", perfect_offsets)

    print(
        "Average matches:",
        round(sum(matches for _, matches in results) / len(results), 3)
    )


if __name__ == "__main__":
    analyze_offsets()
