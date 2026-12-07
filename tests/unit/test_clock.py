"""Unit-Test der Systemuhr (TC-17)."""

import unittest
from datetime import date

from lernzeitplaner.services.clock import Clock, SystemClock


class TestSystemClock(unittest.TestCase):
    def test_tc17_system_clock_returns_today(self):
        clock = SystemClock()
        self.assertIsInstance(clock, Clock)
        self.assertEqual(clock.today(), date.today())

    def test_tc17b_clock_is_abstract(self):
        with self.assertRaises(TypeError):
            Clock()


if __name__ == "__main__":
    unittest.main()
