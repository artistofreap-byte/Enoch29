"""Reproducible calendar and solar-gate data transcribed from 1 Enoch 72.

This module keeps the historical monthly itinerary separate from the user's
independent six-block partition. It does not claim the two systems are the same.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Month:
    month: int
    east_gate: int
    days: int
    verses: str
    season: int

# 1 Enoch 72:6-32, R.H. Charles-style numbering. Each 91-day quarter
# contains 30 + 30 + 31 days. The 31st day is part of the month in this table.
MONTHS = (
    Month(1,  4, 30, "72:6-10", 1),
    Month(2,  5, 30, "72:11-12", 1),
    Month(3,  6, 31, "72:13-14", 1),
    Month(4,  6, 30, "72:15-16", 2),
    Month(5,  5, 30, "72:17-18", 2),
    Month(6,  4, 31, "72:19-20", 2),
    Month(7,  3, 30, "72:21-22", 3),
    Month(8,  2, 30, "72:23-24", 3),
    Month(9,  1, 31, "72:25-26", 3),
    Month(10, 1, 30, "72:27-28", 4),
    Month(11, 2, 30, "72:29-30", 4),
    Month(12, 3, 31, "72:31-33", 4),
)

# The user's pre-existing computational partition. Preserved unchanged.
USER_GATE_LENGTHS = (61, 61, 61, 61, 60, 60)


def month_ranges():
    out, day = [], 1
    for m in MONTHS:
        out.append({"month": m.month, "east_gate": m.east_gate,
                    "days": m.days, "start_day": day,
                    "end_day": day + m.days - 1,
                    "verses": m.verses, "season": m.season})
        day += m.days
    return out


def historical_gate_totals():
    """Sum the two monthly passages assigned to each numbered solar gate."""
    totals = {g: 0 for g in range(1, 7)}
    passages = {g: [] for g in range(1, 7)}
    for m in MONTHS:
        totals[m.east_gate] += m.days
        passages[m.east_gate].append(m.month)
    return [{"gate": g, "months": passages[g], "days": totals[g]}
            for g in range(1, 7)]


def user_gate_ranges():
    out, day = [], 1
    for gate, length in enumerate(USER_GATE_LENGTHS, 1):
        out.append({"gate": gate, "days": length,
                    "start_day": day, "end_day": day + length - 1})
        day += length
    return out


def season_totals():
    return [sum(m.days for m in MONTHS if m.season == s) for s in range(1, 5)]


def validate():
    assert len(MONTHS) == 12
    assert sum(m.days for m in MONTHS) == 364
    assert season_totals() == [91, 91, 91, 91]
    assert [x["days"] for x in historical_gate_totals()] == [61, 60, 61, 61, 60, 61]
    assert sum(USER_GATE_LENGTHS) == 364
    assert [x["days"] for x in user_gate_ranges()] == list(USER_GATE_LENGTHS)
    return True
