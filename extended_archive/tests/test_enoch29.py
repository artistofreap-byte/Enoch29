import unittest
from enoch29.calendar_model import validate, historical_gate_totals, user_gate_ranges, season_totals
from enoch29.fibonacci29 import stream, pair_period, summary
from enoch29.calendar_comparison import gregorian_leap, gregorian_year_days

class Enoch29Tests(unittest.TestCase):
    def test_calendar_invariants(self):
        self.assertTrue(validate())
        self.assertEqual(season_totals(), [91, 91, 91, 91])

    def test_historical_gate_totals_are_not_user_partition(self):
        self.assertEqual([r['days'] for r in historical_gate_totals()], [61,60,61,61,60,61])
        self.assertEqual([r['days'] for r in user_gate_ranges()], [61,61,61,61,60,60])

    def test_fibonacci_sequence_and_period(self):
        self.assertEqual(stream(5), [3,5,8,13,21])
        self.assertEqual(pair_period(), 14)
        s = summary()
        self.assertEqual(s['complete_periods'], 26)
        self.assertEqual(s['remainder_steps'], 0)
        self.assertEqual(s['calendar_mod_29'], 16)
        self.assertEqual(s['unique_count'], 10)

    def test_gregorian_leap_rules(self):
        self.assertTrue(gregorian_leap(2000))
        self.assertFalse(gregorian_leap(1900))
        self.assertTrue(gregorian_leap(2024))
        self.assertEqual(gregorian_year_days(2025), 365)

if __name__ == '__main__':
    unittest.main()
