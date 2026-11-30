
"""Compare the observed half-year repetition with random schedules."""

import random

from enoch29.fibonacci_analysis import generate_sequence, find_period
from enoch29.historical_gate_reconstruction import build_historical_schedule


TRIALS = 10000
SEED = 29


def observed_matches():
    schedule = build_historical_schedule()
    sequence = generate_sequence(364)

    matches = 0

    for index in range(6):
        first_day = schedule[index].start_day - 1
        second_day = schedule[index + 6].start_day - 1

        if sequence[first_day] == sequence[second_day]:
            matches += 1

    return matches


def run_random_baseline():
    random.seed(SEED)

    sequence = generate_sequence(364)
    period = find_period()

    observed = observed_matches()
    random_matches = []

    # Preserve the six first-half positions.
    first_positions = [
        item.start_day - 1
        for item in build_historical_schedule()[:6]
    ]

    # Compare against randomly selected second-half positions.
    for _ in range(TRIALS):
        second_positions = random.sample(range(182, 364), 6)

        matches = sum(
            sequence[first] == sequence[second]
            for first, second in zip(
                first_positions, second_positions
            )
        )

        random_matches.append(matches)

    average = sum(random_matches) / TRIALS
    perfect = sum(
        count == 6 for count in random_matches
    )

    print("RANDOM BASELINE ANALYSIS")
    print("------------------------")
    print("Recurrence period:", period)
    print("Observed matching pairs:", observed, "of 6")
    print("Random trials:", TRIALS)
    print("Average random matches:", round(average, 3))
    print("Random trials with 6 matches:", perfect)
    print("Random perfect-match rate:", round(perfect / TRIALS, 5))


if __name__ == "__main__":
    run_random_baseline()
