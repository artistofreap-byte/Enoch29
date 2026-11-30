import unittest
from enoch29.phase11_gate_verification import months, report, recurrence_mod29, pair_state_period, solar_position

class Phase11Tests(unittest.TestCase):
    def test_364_days(self):
        self.assertEqual(sum(x.days for x in months()), 364)
    def test_quarters(self):
        self.assertEqual([x["days"] for x in report()["quarters"]], [91,91,91,91])
    def test_gate_route(self):
        self.assertEqual([x.gate for x in months()], [4,5,6,6,5,4,3,2,1,1,2,3])
    def test_mod29(self):
        self.assertEqual(pair_state_period(), 14)
        self.assertEqual(recurrence_mod29(14), [3,5,8,13,21,5,26,2,28,1,0,1,1,2])
    def test_solar_seasons(self):
        self.assertGreater(solar_position(172).daylight_hours, solar_position(355).daylight_hours)
    def test_all_checks(self):
        self.assertTrue(report()["all_checks_pass"])

if __name__ == "__main__":
    unittest.main()
