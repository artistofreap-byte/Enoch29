"""Compare the existing six computational groups with a six-part year.

This module deliberately does not claim that 60/61-day computational blocks
are the historical solar-gate schedule in 1 Enoch 72. Historical gate
transitions must be transcribed from a specified translation before they can
be compared day-for-day.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

COMPUTATIONAL_GATE_LENGTHS = (61, 61, 61, 61, 60, 60)

@dataclass(frozen=True)
class Gate:
    number: int
    start_day: int
    end_day: int
    length: int


def build_gates(lengths: Iterable[int] = COMPUTATIONAL_GATE_LENGTHS) -> list[Gate]:
    values = tuple(lengths)
    if len(values) != 6 or any(not isinstance(x, int) or x <= 0 for x in values):
        raise ValueError("Exactly six positive integer gate lengths are required.")
    gates, cursor = [], 1
    for number, size in enumerate(values, 1):
        gates.append(Gate(number, cursor, cursor + size - 1, size))
        cursor += size
    return gates


def compare_gate_partitions(historical_lengths: Iterable[int], computational_lengths=COMPUTATIONAL_GATE_LENGTHS) -> dict:
    historical = tuple(historical_lengths)
    computational = tuple(computational_lengths)
    if len(historical) != 6 or len(computational) != 6:
        raise ValueError("Both partitions must contain six values.")
    return {
        "historical_total": sum(historical),
        "computational_total": sum(computational),
        "same_total": sum(historical) == sum(computational),
        "same_order": historical == computational,
        "same_sorted_distribution": sorted(historical) == sorted(computational),
        "historical_lengths": list(historical),
        "computational_lengths": list(computational),
        "differences_by_position": [c - h for h, c in zip(historical, computational)],
        "interpretation": "A matching distribution is a structural resemblance, not evidence of historical derivation.",
    }


def main() -> None:
    print("ENOCH-29 COMPUTATIONAL SIX-GATE PARTITION")
    print("These are experimental blocks, not a transcription of 1 Enoch 72.")
    for gate in build_gates():
        print(f"Gate {gate.number}: days {gate.start_day}-{gate.end_day} ({gate.length} days)")
    print("Total:", sum(COMPUTATIONAL_GATE_LENGTHS))

if __name__ == "__main__":
    main()
