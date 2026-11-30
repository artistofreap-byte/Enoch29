
"""Fibonacci recurrence analysis modulo 29."""

MODULUS = 29


def generate_sequence(length, seed1=3, seed2=5):
    if length < 0:
        raise ValueError("Length cannot be negative")

    if length == 0:
        return []

    sequence = [seed1 % MODULUS]

    if length == 1:
        return sequence

    sequence.append(seed2 % MODULUS)

    while len(sequence) < length:
        sequence.append(
            (sequence[-1] + sequence[-2]) % MODULUS
        )

    return sequence


def find_period(seed1=3, seed2=5):
    state = (seed1 % MODULUS, seed2 % MODULUS)
    current = state
    period = 0

    while True:
        current = (
            current[1],
            (current[0] + current[1]) % MODULUS
        )
        period += 1

        if current == state:
            return period


def analyze():
    sequence = generate_sequence(364)
    period = find_period()

    return {
        "modulus": MODULUS,
        "seeds": [3, 5],
        "period": period,
        "calendar_days": len(sequence),
        "complete_periods": len(sequence) // period,
        "remainder": len(sequence) % period,
        "unique_values": len(set(sequence)),
        "values": sequence
    }


if __name__ == "__main__":
    results = analyze()

    for key, value in results.items():
        print(f"{key}: {value}")
