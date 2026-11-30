from enoch29.dual_gate_analysis import build_gates
from enoch29.historical_gate_reconstruction import build_historical_schedule


def get_historical_boundaries():
    schedule = build_historical_schedule()
    boundaries = {}

    for gate in range(1, 7):
        months = [
            item for item in schedule
            if item.eastern_gate == gate
        ]

        boundaries[gate] = [
            (item.start_day, item.end_day)
            for item in months
        ]

    return boundaries


def get_computational_boundaries():
    return {
        gate.number: (gate.start_day, gate.end_day)
        for gate in build_gates()
    }


def analyze_boundaries():
    historical = get_historical_boundaries()
    computational = get_computational_boundaries()

    print("HISTORICAL MONTHLY VISITS VS COMPUTATIONAL BLOCKS")
    print("------------------------------------------------")

    for gate in range(1, 7):
        print(f"\nGate {gate}")
        print(f"Historical visits: {historical[gate]}")
        print(f"Computational block: {computational[gate]}")


if __name__ == "__main__":
    analyze_boundaries()