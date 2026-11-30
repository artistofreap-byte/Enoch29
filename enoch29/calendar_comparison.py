
"""Compare the 364-day model with Julian and Gregorian years."""

from dataclasses import dataclass


@dataclass(frozen=True)
class YearComparison:
    year_index: int
    enoch_day: int
    gregorian_days: int
    julian_days: int
    gregorian_drift_from_364: int
    julian_drift_from_364: int


def gregorian_leap(year):
    return year % 4 == 0 and (
        year % 100 != 0 or year % 400 == 0
    )


def compare_years(count=100, start_year=2001):
    results = []
    gregorian_drift = 0
    julian_drift = 0

    for index in range(count):
        year = start_year + index

        gregorian_days = 366 if gregorian_leap(year) else 365
        julian_days = 366 if year % 4 == 0 else 365

        gregorian_drift += gregorian_days - 364
        julian_drift += julian_days - 364

        results.append(YearComparison(
            index + 1,
            364,
            gregorian_days,
            julian_days,
            gregorian_drift,
            julian_drift
        ))

    return results


def summary():
    return {
        "enoch_calendar_days": 364,
        "weeks": 52,
        "modulus": 29,
        "calendar_offset": 364 % 29,
        "fibonacci_period_reported": 14,
        "complete_periods": 364 // 14,
        "gregorian_average_days": 365.2425,
        "julian_average_days": 365.25
    }
