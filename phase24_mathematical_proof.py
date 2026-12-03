
"""
ENOCH-29 PHASE 24
MATHEMATICAL PROOF AND DOCUMENTATION

Documents mathematical properties of the
Fibonacci-like recurrence modulo 29.

Recurrence:
    x(n) = (x(n-1) + x(n-2)) mod 29

Seed: (3, 5)
Calendar: 364 days
Quarter length: 91 days

This is computational research, not evidence
of a historical Cicada 3301 connection.
"""

import json

# ============================================================
# CONFIGURATION
# ============================================================

MODULUS = 29
SEED = (3, 5)
DAYS = 364
QUARTER_LENGTH = 91
PERIOD = 14

OUTPUT_JSON = "phase24_mathematical_proof.json"
OUTPUT_REPORT = "phase24_mathematical_proof.txt"


# ============================================================
# GENERATE SEQUENCE
# ============================================================

def generate_sequence(length):
    first, second = SEED

    sequence = [
        first % MODULUS,
        second % MODULUS,
    ]

    while len(sequence) < length:
        next_value = (
            sequence[-1] + sequence[-2]
        ) % MODULUS

        sequence.append(next_value)

    return sequence[:length]


# ============================================================
# FIND PAIR PERIOD
# ============================================================

def find_period():
    initial = (
        SEED[0] % MODULUS,
        SEED[1] % MODULUS,
    )

    state = initial
    period = 0

    while True:
        state = (
            state[1],
            (state[0] + state[1]) % MODULUS,
        )

        period += 1

        if state == initial:
            return period

        if period > MODULUS * MODULUS:
            raise RuntimeError("Period search exceeded limit.")


# ============================================================
# CYCLE ANALYSIS
# ============================================================

def analyze_cycle(cycle):
    first_half = cycle[:7]
    second_half = cycle[7:14]

    first_sum = sum(first_half)
    second_sum = sum(second_half)

    difference = abs(first_sum - second_sum)

    return {
        "cycle": cycle,
        "first_seven_values": first_half,
        "second_seven_values": second_half,
        "first_seven_sum": first_sum,
        "second_seven_sum": second_sum,
        "absolute_sum_difference": difference,
        "half_cycle_sums_equal": first_sum == second_sum,
        "half_cycle_sums_differ_by_46": difference == 46,
    }


# ============================================================
# QUARTER ANALYSIS
# ============================================================

def analyze_quarters(sequence):
    results = []

    for quarter in range(4):
        start = quarter * QUARTER_LENGTH
        end = start + QUARTER_LENGTH

        section = sequence[start:end]

        results.append({
            "quarter": quarter + 1,
            "days": len(section),
            "sum": sum(section),
        })

    return results


# ============================================================
# OFFSET EQUIVALENCE
# ============================================================

def analyze_offsets():
    cycle = generate_sequence(PERIOD)

    results = []

    reference = [
        cycle[(2 + index) % PERIOD]
        for index in range(PERIOD)
    ]

    for offset in [0, 2, 14, 16, 28]:

        shifted = [
            cycle[(offset + index) % PERIOD]
            for index in range(PERIOD)
        ]

        results.append({
            "offset": offset,
            "first_14_values": shifted,
            "equivalent_to_offset_2": shifted == reference,
        })

    return results


# ============================================================
# CALENDAR IDENTITIES
# ============================================================

def analyze_calendar():
    return {
        "calendar_days": DAYS,
        "modulus": MODULUS,
        "period": PERIOD,
        "quarter_length": QUARTER_LENGTH,
        "complete_cycles": DAYS // PERIOD,
        "calendar_remainder": DAYS % PERIOD,
        "quarter_complete_cycles": QUARTER_LENGTH // PERIOD,
        "quarter_remainder": QUARTER_LENGTH % PERIOD,
        "calendar_remainder_mod_29": DAYS % MODULUS,
        "offset_difference": 16 - 2,
    }


# ============================================================
# MAIN ANALYSIS
# ============================================================

def main():

    sequence = generate_sequence(DAYS)
    cycle = sequence[:PERIOD]

    period = find_period()

    cycle_analysis = analyze_cycle(cycle)
    quarters = analyze_quarters(sequence)
    offsets = analyze_offsets()
    calendar = analyze_calendar()

    quarter_sums = [
        quarter["sum"] for quarter in quarters
    ]

    assertions = {
        "period_is_14": period == 14,

        "364_days_equal_26_cycles":
            DAYS == 26 * PERIOD,

        "91_days_equal_6_cycles_plus_7":
            QUARTER_LENGTH == 6 * PERIOD + 7,

        "half_cycle_sums_differ_by_46":
            cycle_analysis["half_cycle_sums_differ_by_46"],

        "offsets_2_and_16_equivalent":
            offsets[1]["first_14_values"]
            == offsets[3]["first_14_values"],

        "quarters_alternate":
            quarter_sums[0] == quarter_sums[2]
            and quarter_sums[1] == quarter_sums[3],

        "quarter_sum_difference_is_46":
            abs(quarter_sums[0] - quarter_sums[1]) == 46,
    }

    summary = {
        "project": "ENOCH-29",
        "phase": 24,
        "recurrence": (
            "x(n) = (x(n-1) + x(n-2)) mod 29"
        ),
        "seed": list(SEED),
        "period": period,
        "cycle_analysis": cycle_analysis,
        "calendar_analysis": calendar,
        "quarter_results": quarters,
        "offset_analysis": offsets,
        "validation": assertions,
        "all_checks_passed": all(assertions.values()),
        "historical_connection_established": False,
    }

    # ========================================================
    # JSON EXPORT
    # ========================================================

    with open(
        OUTPUT_JSON,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(summary, file, indent=4)

    # ========================================================
    # TEXT REPORT
    # ========================================================

    report = [
        "ENOCH-29 PHASE 24",
        "MATHEMATICAL PROOF REPORT",
        "=" * 55,
        "",
        "RECURRENCE",
        summary["recurrence"],
        "",
        f"Seed: {SEED}",
        f"Period: {period}",
        f"Calendar days: {DAYS}",
        f"Complete cycles: {DAYS // PERIOD}",
        "",
        "FIRST SEVEN VALUES",
        str(cycle_analysis["first_seven_values"]),
        f"Sum: {cycle_analysis['first_seven_sum']}",
        "",
        "SECOND SEVEN VALUES",
        str(cycle_analysis["second_seven_values"]),
        f"Sum: {cycle_analysis['second_seven_sum']}",
        "",
        f"Absolute difference: {cycle_analysis['absolute_sum_difference']}",
        "",
        "QUARTER RESULTS",
    ]

    for quarter in quarters:
        report.append(str(quarter))

    report.extend([
        "",
        "CALENDAR IDENTITIES",
        str(calendar),
        "",
        "VALIDATION",
    ])

    for name, passed in assertions.items():
        report.append(f"{name}: {passed}")

    report.extend([
        "",
        f"All checks passed: {all(assertions.values())}",
        "",
        "Historical connection established: False",
        "",
        "These mathematical results do not establish",
        "a historical connection to Cicada 3301.",
    ])

    with open(
        OUTPUT_REPORT,
        "w",
        encoding="utf-8",
    ) as file:

        file.write("\n".join(report))

    # ========================================================
    # TERMINAL OUTPUT
    # ========================================================

    print("=" * 55)
    print("ENOCH-29 PHASE 24")
    print("MATHEMATICAL PROOF")
    print("=" * 55)

    print("Period:", period)

    print(
        "First seven values:",
        cycle_analysis["first_seven_values"],
    )

    print(
        "First seven sum:",
        cycle_analysis["first_seven_sum"],
    )

    print(
        "Second seven values:",
        cycle_analysis["second_seven_values"],
    )

    print(
        "Second seven sum:",
        cycle_analysis["second_seven_sum"],
    )

    print(
        "Absolute difference:",
        cycle_analysis["absolute_sum_difference"],
    )

    print("\nQUARTER SUMS")

    for quarter in quarters:
        print(quarter)

    print("\nMATHEMATICAL CHECKS")

    for name, passed in assertions.items():
        print(f"{name}: {passed}")

    print("\nAll checks passed:", all(assertions.values()))

    print("\nEXPORTED FILES")
    print(OUTPUT_JSON)
    print(OUTPUT_REPORT)

    print("\nPhase 24 analysis complete.")


if __name__ == "__main__":
    main()
