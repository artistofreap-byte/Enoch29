
"""Compare the six computational gates with the 364-day calendar."""

from dataclasses import dataclass

COMPUTATIONAL_GATE_LENGTHS = (61, 61, 61, 61, 60, 60)


@dataclass(frozen=True)
class Gate:
    number: int
    start_day: int
    end_day: int
    length: int


def build_gates():
    gates = []
    start = 1

    for number, length in enumerate(COMPUTATIONAL_GATE_LENGTHS, 1):
        end = start + length - 1
        gates.append(Gate(number, start, end, length))
        start = end + 1

    return gates


def validate_gates():
    gates = build_gates()

    assert len(gates) == 6
    assert sum(g.length for g in gates) == 364
    assert gates[0].start_day == 1
    assert gates[-1].end_day == 364
    assert [g.length for g in gates] == [
        61, 61, 61, 61, 60, 60
    ]

    return True


if __name__ == "__main__":
    for gate in build_gates():
        print(
            f"Gate {gate.number}: "
            f"Days {gate.start_day}-{gate.end_day} "
            f"({gate.length} days)"
        )

    print("Validation passed:", validate_gates())
