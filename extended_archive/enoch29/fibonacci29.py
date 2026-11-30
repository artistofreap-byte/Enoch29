"""Fibonacci-like recurrence modulo 29 using the existing seeds 3 and 5."""
MODULUS = 29
SEED_1 = 3
SEED_2 = 5


def stream(length, seed1=SEED_1, seed2=SEED_2, modulus=MODULUS):
    if length < 0:
        raise ValueError("length must be non-negative")
    if modulus <= 1:
        raise ValueError("modulus must be greater than 1")
    if length == 0:
        return []
    values = [seed1 % modulus]
    if length == 1:
        return values
    values.append(seed2 % modulus)
    while len(values) < length:
        values.append((values[-1] + values[-2]) % modulus)
    return values


def pair_period(seed1=SEED_1, seed2=SEED_2, modulus=MODULUS):
    """Return the first positive period of the ordered recurrence state."""
    initial = (seed1 % modulus, seed2 % modulus)
    a, b, n = initial[0], initial[1], 0
    while True:
        a, b = b, (a + b) % modulus
        n += 1
        if (a, b) == initial:
            return n
        if n > modulus * modulus:
            raise RuntimeError("State did not repeat within modulus squared steps")


def summary(days=364):
    period = pair_period()
    one_period = stream(period)
    return {
        "modulus": MODULUS,
        "seeds": [SEED_1, SEED_2],
        "period": period,
        "period_values": one_period,
        "unique_values_per_period": sorted(set(one_period)),
        "unique_count": len(set(one_period)),
        "calendar_days": days,
        "complete_periods": days // period,
        "remainder_steps": days % period,
        "calendar_mod_29": days % MODULUS,
        "values_over_calendar": stream(days),
    }
