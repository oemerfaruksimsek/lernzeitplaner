"""Unit-Tests der Ausgabeformatierung (TC-18, TC-19).

Regressionstests für BUG-03 und BUG-02.
"""

import contextlib
import io
import unittest

from lernzeitplaner.cli.app import format_hours, print_table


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


class TestPrintTable(unittest.TestCase):
    def test_tc19_separator_in_cell_is_replaced(self):
        """Regressionstest BUG-02 (Issue #7)."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            print_table(["ID", "Modul"], [["1", "A | B"]])
        lines = out.getvalue().splitlines()
        self.assertEqual(lines[1], "1  | A ¦ B")
        self.assertEqual(lines[1].count("|"), 1)


if __name__ == "__main__":
    unittest.main()
