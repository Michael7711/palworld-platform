import unittest

from examples.base_records import Record, latest_absence, net_change


class BaseRecords(unittest.TestCase):
    def setUp(self):
        self.left = Record(1, "login 1", {"Wheat": 100, "Berries": 50})
        self.morning = Record(9, "login 1", {"Wheat": 400, "Berries": 10, "Flour": 5})
        self.back = Record(10, "login 2", {"Wheat": 0})

    def test_finds_the_last_long_absence(self):
        self.assertEqual(latest_absence([self.left, self.morning, self.back]), (self.left, self.morning))

    def test_ignores_short_breaks(self):
        self.assertIsNone(latest_absence([self.left, Record(1.5, "login 1")]))
        self.assertIsNone(latest_absence([]))

    def test_net_change_shows_gains_and_losses(self):
        self.assertEqual(net_change(self.left, self.morning), {"Wheat": 300, "Berries": -40, "Flour": 5})

    def test_unchanged_items_are_left_out(self):
        self.assertEqual(net_change(self.left, self.left), {})


if __name__ == "__main__":
    unittest.main()
