"""Compare fixed 364-day research years with Gregorian and Julian year lengths."""
from __future__ import annotations

from dataclasses import dataclass

MODULUS = 29
FIBONACCI_SEEDS = (3, 5)

@dataclass(frozen=True)
class YearComparison:
    year_index: int
    enoch_day: int
    gregorian_days: int
    julian_days: int
    gregorian_drift_from_364: int
    julian_drift_from_364: int


def fibonacci_mod(length: int, modulus: int = MODULUS, seed1: int = 3, seed2: int = 5) -> list[int]:
    if length < 0 or modulus <= 0:
        raise ValueError("length must be nonnegative and modulus must be positive")
    if length == 0:
        return []
    seq = [seed1 % modulus]
    if length == 1:
        return seq
    seq.append(seed2 % modulus)
    while len(seq) < length:
        seq.append((seq[-1] + seq[-2]) % modulus)
    return seq


def recurrence_period(modulus: int = MODULUS, seed1: int = 3, seed2: int = 5) -> int:
    """Return first repeat of the initial ordered pair; detects a finite state cycle."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    start = (seed1 % modulus, seed2 % modulus)
    a, b = start
    for steps in range(1, modulus * modulus + 1):
        a, b = b, (a + b) % modulus
        if (a, b) == start:
            return steps
    raise RuntimeError("No recurrence found within the finite state bound")


def compare_years(count: int = 100, start_gregorian_year: int = 2001) -> list[YearComparison]:
    if count < 1:
        raise ValueError("count must be at least one")
    rows = []
    cumulative_gregorian = cumulative_julian = 0
    for index in range(1, count + 1):
        year = start_gregorian_year + index - 1
        gregorian = 366 if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)) else 365
        julian = 366 if year % 4 == 0 else 365
        cumulative_gregorian += gregorian
        cumulative_julian += julian
        enoch_total = 364 * index
        rows.append(YearComparison(index, 364, gregorian, julian,
                                   cumulative_gregorian - enoch_total,
                                   cumulative_julian - enoch_total))
    return rows


def summary() -> dict:
    fib = fibonacci_mod(364)
    return {
        "enoch_year_days": 364,
        "weeks_of_seven": 364 // 7,
        "gregorian_common_year_days": 365,
        "gregorian_leap_year_days": 366,
        "julian_common_year_days": 365,
        "julian_leap_year_days": 366,
        "modulus": MODULUS,
        "seed_values": list(FIBONACCI_SEEDS),
        "recurrence_period_for_this_seed_pair": recurrence_period(),
        "fibonacci_values_in_first_364_terms": len(fib),
        "distinct_residues_in_first_364_terms": len(set(fib)),
        "calendar_length_mod_29": 364 % 29,
        "complete_14_step_blocks": 364 // 14,
        "remainder_after_14_step_blocks": 364 % 14,
        "note": "The Gregorian and Julian comparison is a fixed-year-length model; the 364-day year is not automatically seasonally synchronized.",
    }

if __name__ == "__main__":
    import json
    print(json.dumps(summary(), indent=2))
