"""Unit-Test der Stundenformatierung (TC-18, Regressionstest BUG-03)."""

import unittest

from lernzeitplaner.cli.app import format_hours


class TestFormatHours(unittest.TestCase):
    def test_tc18_format_hours(self):
        cases = [
            (None, "–"),
            (0.0, "0.0"),
            (0.01, "<0.1"),
            (0.049, "<0.1"),
            (0.05, "0.1"),
            (1.5, "1.5"),
        ]
        for hours, expected in cases:
            with self.subTest(hours=hours):
                self.assertEqual(format_hours(hours), expected)


if __name__ == "__main__":
    unittest.main()
