import unittest

from enoch29.alphabet import MODULUS, GP_ALPHABET
from enoch29.fibonacci_analysis import generate_sequence, find_period
from enoch29.dual_gate_analysis import build_gates, validate_gates
from enoch29.historical_gate_reconstruction import (
    build_historical_schedule,
    summarize_gate_days,
    validate_schedule,
)
from enoch29.phase9_exact_match_details import analyze


class TestEnoch29(unittest.TestCase):
    def test_alphabet_has_29_tokens(self):
        self.assertEqual(MODULUS, 29)
        self.assertEqual(len(GP_ALPHABET), 29)

    def test_recurrence_period(self):
        self.assertEqual(generate_sequence(14), [
            3, 5, 8, 13, 21, 5, 26, 2, 28, 1, 0, 1, 1, 2
        ])
        self.assertEqual(find_period(), 14)

    def test_computational_gates_cover_year(self):
        self.assertTrue(validate_gates())
        gates = build_gates()
        self.assertEqual(sum(g.length for g in gates), 364)
        self.assertEqual((gates[0].start_day, gates[-1].end_day), (1, 364))

    def test_historical_schedule_covers_year(self):
        self.assertTrue(validate_schedule())
        schedule = build_historical_schedule()
        self.assertEqual(len(schedule), 12)
        self.assertEqual(sum(m.days for m in schedule), 364)
        self.assertEqual(summarize_gate_days(), {
            1: 61, 2: 60, 3: 61, 4: 61, 5: 60, 6: 61
        })

    def test_phase9_enumeration(self):
        results = analyze()
        self.assertEqual(len(results["exact_phase_matches"]), 1)
        self.assertEqual(len(results["exact_value_matches"]), 4)


if __name__ == "__main__":
    unittest.main()
