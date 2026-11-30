"""Arithmetic comparison of 364-day, Julian, and Gregorian year lengths."""
from datetime import date

TROPICAL_YEAR_DAYS = 365.2422  # approximate mean tropical year; not a civil calendar


def gregorian_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def gregorian_year_days(year):
    return 366 if gregorian_leap(year) else 365


def comparison(start_year=2000, years=28):
    rows = []
    enoch_cumulative = julian_cumulative = gregorian_cumulative = 0
    for offset in range(years):
        year = start_year + offset
        g = gregorian_year_days(year)
        enoch_cumulative += 364
        julian_cumulative += 365.25
        gregorian_cumulative += g
        tropical_cumulative = (offset + 1) * TROPICAL_YEAR_DAYS
        rows.append({
            "year": year,
            "enoch_year_days": 364,
            "julian_year_average": 365.25,
            "gregorian_year_days": g,
            "enoch_cumulative_days": enoch_cumulative,
            "julian_cumulative_days": round(julian_cumulative, 4),
            "gregorian_cumulative_days": gregorian_cumulative,
            "enoch_minus_tropical_days": round(enoch_cumulative - tropical_cumulative, 4),
            "julian_minus_tropical_days": round(julian_cumulative - tropical_cumulative, 4),
            "gregorian_minus_tropical_days": round(gregorian_cumulative - tropical_cumulative, 4),
        })
    return rows
