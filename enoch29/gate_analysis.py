
"""
ENOCH-29
Phase 3: Six-Gate Calendar Analysis

Experimental comparison of:
- The 364-day Enoch calendar
- Gematria Primus modulus 29
- Fibonacci sequence modulo 29
- Six computational calendar divisions

IMPORTANT:
These six divisions are experimental partitions.
They are NOT claimed to reproduce the historical
celestial gate arrangement in 1 Enoch.
"""

from collections import Counter

from .alphabet import MODULUS
from .cipher import (
    ENOCH_YEAR_DAYS,
    CALENDAR_OFFSET,
    fibonacci_stream,
)


# ============================================================
# 1. RESEARCH PARAMETERS
# ============================================================

DAYS = ENOCH_YEAR_DAYS
GATES = 6
PERIOD = 14

SEED = (3, 5)


# ============================================================
# 2. CALENDAR VALIDATION
# ============================================================

def validate_calendar():

    if DAYS != 364:
        raise ValueError("Unexpected calendar length.")

    if MODULUS != 29:
        raise ValueError("Unexpected alphabet modulus.")

    if DAYS % PERIOD != 0:
        raise ValueError("Calendar does not contain complete cycles.")

    print("\nCALENDAR VALIDATION")
    print("-" * 55)

    print("Calendar days:", DAYS)
    print("Alphabet modulus:", MODULUS)
    print("Calendar offset:", CALENDAR_OFFSET)
    print("Fibonacci period:", PERIOD)
    print("Complete cycles:", DAYS // PERIOD)


# ============================================================
# 3. SIX-GATE DISTRIBUTION
# ============================================================

def analyze_gates(sequence):

    print("\nSIX-GATE DISTRIBUTION")
    print("-" * 55)

    base_size, remainder = divmod(DAYS, GATES)

    current_day = 0
    analyzed_days = []

    for gate in range(GATES):

        gate_size = base_size + (
            1 if gate < remainder else 0
        )

        start = current_day
        end = start + gate_size

        values = sequence[start:end]

        analyzed_days.extend(range(start, end))

        print(f"\nGATE {gate + 1}")
        print("-" * 30)

        print("Days:", start + 1, "-", end)
        print("Number of days:", len(values))

        print("First 7 values:", values[:7])
        print("Last 7 values:", values[-7:])

        frequencies = Counter(values)

        print("Unique values:", len(frequencies))
        print("Most common value:", frequencies.most_common(1)[0])

        current_day = end

    print("\nGATE COVERAGE")
    print("-" * 55)

    print("Total analyzed days:", len(analyzed_days))
    print("Expected days:", DAYS)

    print(
        "Every day included exactly once:",
        analyzed_days == list(range(DAYS))
    )


# ============================================================
# 4. FIBONACCI PERIOD ANALYSIS
# ============================================================

def analyze_period(sequence):

    print("\nFIBONACCI PERIOD ANALYSIS")
    print("-" * 55)

    repeated = all(
        sequence[i] == sequence[i % PERIOD]
        for i in range(DAYS)
    )

    print("Sequence period:", PERIOD)
    print("Calendar cycles:", DAYS // PERIOD)

    print("14-day repetition:", repeated)

    print("\nCalendar checkpoints:")

    for day in [14, 28, 42, 182, 350, 364]:

        print(
            f"Day {day}:",
            sequence[day - 1]
        )

    return repeated


# ============================================================
# 5. FREQUENCY ANALYSIS
# ============================================================

def analyze_frequencies(sequence):

    print("\nFULL CALENDAR VALUE FREQUENCIES")
    print("-" * 55)

    frequencies = Counter(sequence)

    for value in range(MODULUS):

        count = frequencies.get(value, 0)

        print(
            f"Value {value:2}: {count:3} occurrences"
        )

    print("\nUnique numerical values:", len(frequencies))
    print("Total numerical entries:", sum(frequencies.values()))


# ============================================================
# 6. CALENDAR OFFSET ANALYSIS
# ============================================================

def analyze_offset():

    print("\nCALENDAR OFFSET ANALYSIS")
    print("-" * 55)

    calculated_offset = DAYS % MODULUS

    print("364 mod 29 =", calculated_offset)

    print("Imported offset:", CALENDAR_OFFSET)

    print(
        "Offset calculation correct:",
        calculated_offset == CALENDAR_OFFSET
    )


# ============================================================
# 7. FINAL VALIDATION
# ============================================================

def final_validation(sequence):

    print("\nFINAL VALIDATION")
    print("=" * 55)

    checks = {
        "Calendar contains 364 days":
            len(sequence) == DAYS,

        "Every value is between 0 and 28":
            all(0 <= value < MODULUS for value in sequence),

        "Calendar contains 26 complete cycles":
            DAYS // PERIOD == 26,

        "Calendar divides evenly into 14-day periods":
            DAYS % PERIOD == 0,

        "Sequence repeats every 14 days":
            all(
                sequence[i] == sequence[i % PERIOD]
                for i in range(DAYS)
            ),

        "Final calendar value matches day 14":
            sequence[DAYS - 1] == sequence[PERIOD - 1],

        "Calendar offset equals 16":
            CALENDAR_OFFSET == 16,
    }

    for description, passed in checks.items():

        status = "PASS" if passed else "FAIL"

        print(f"{status}: {description}")

    print("-" * 55)

    passed_count = sum(checks.values())

    print(
        f"VALIDATION: {passed_count}/{len(checks)} checks passed"
    )

    return all(checks.values())


# ============================================================
# 8. MASTER ANALYSIS
# ============================================================

def analyze_gates_master():

    print("\n" + "=" * 55)
    print("ENOCH-29 SIX-GATE CALENDAR ANALYSIS")
    print("=" * 55)

    validate_calendar()

    sequence = fibonacci_stream(
        DAYS,
        seed=SEED
    )

    print("\nFIBONACCI STARTING VALUES")
    print(sequence[:14])

    analyze_gates(sequence)

    repeated = analyze_period(sequence)

    analyze_frequencies(sequence)

    analyze_offset()

    success = final_validation(sequence)

    print("\n" + "=" * 55)

    if success and repeated:
        print("ANALYSIS COMPLETED SUCCESSFULLY")
    else:
        print("ANALYSIS REQUIRES INVESTIGATION")

    print("=" * 55)


# ============================================================
# 9. PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":

    analyze_gates_master()
