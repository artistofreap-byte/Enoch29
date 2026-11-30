from enoch29.dual_gate_analysis import build_gates
from enoch29.historical_gate_reconstruction import summarize_gate_days


def compare_gate_totals():
    computational = {
        gate.number: gate.length
        for gate in build_gates()
    }

    historical = summarize_gate_days()

    print("HISTORICAL VS COMPUTATIONAL GATES")
    print("---------------------------------")

    for gate in range(1, 7):
        historical_days = historical[gate]
        computational_days = computational[gate]
        difference = computational_days - historical_days

        print(
            f"Gate {gate}: "
            f"Historical={historical_days}, "
            f"Computational={computational_days}, "
            f"Difference={difference:+d}"
        )


if __name__ == "__main__":
    compare_gate_totals()