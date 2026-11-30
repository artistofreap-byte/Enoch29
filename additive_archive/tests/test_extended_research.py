import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from enoch29.dual_gate_analysis import build_gates, COMPUTATIONAL_GATE_LENGTHS
from enoch29.calendar_comparison import fibonacci_mod, recurrence_period, summary, compare_years

class ExtendedResearchTests(unittest.TestCase):
    def test_six_computational_gates_cover_364_days(self):
        gates = build_gates()
        self.assertEqual(len(gates), 6)
        self.assertEqual(sum(g.length for g in gates), 364)
        self.assertEqual((gates[0].start_day, gates[-1].end_day), (1, 364))
        self.assertEqual(tuple(g.length for g in gates), COMPUTATIONAL_GATE_LENGTHS)

    def test_fibonacci_seed_and_modular_values(self):
        self.assertEqual(fibonacci_mod(5), [3, 5, 8, 13, 21])
        self.assertEqual(len(fibonacci_mod(364)), 364)
        self.assertTrue(all(0 <= value < 29 for value in fibonacci_mod(364)))

    def test_calendar_arithmetic(self):
        result = summary()
        self.assertEqual(result["weeks_of_seven"], 52)
        self.assertEqual(result["calendar_length_mod_29"], 16)
        self.assertEqual(result["complete_14_step_blocks"], 26)
        self.assertEqual(result["remainder_after_14_step_blocks"], 0)
        self.assertEqual(recurrence_period(), 14)

    def test_year_comparison_is_cumulative(self):
        rows = compare_years(4, 2021)
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[-1].gregorian_drift_from_364, sum(r.gregorian_days for r in rows) - 4 * 364)

if __name__ == "__main__":
    unittest.main()
