"""Unit-Tests der Domänenklassen (TC-01 bis TC-05).

Testfallentwurf: Äquivalenzklassen und Grenzwerte, siehe
docs/testing/testfallentwurf-blackbox.md.
"""

import unittest
from datetime import date

from lernzeitplaner.domain.errors import ValidationError
from lernzeitplaner.domain.models import (
    Exam,
    Module,
    ModuleProgress,
    SessionKind,
    StudySession,
)


class TestModule(unittest.TestCase):
    def test_tc01_name_equivalence_classes(self):
        # N1 gültig (mit Rand-Leerzeichen), Na leer, Nb nur Leerzeichen
        self.assertEqual(Module("  Mathe 1 ", 5).name, "Mathe 1")
        for invalid_name in ["", "   "]:
            with (
                self.subTest(name=invalid_name),
                self.assertRaisesRegex(
                    ValidationError, "Name darf nicht leer sein"
                ),
            ):
                Module(invalid_name, 5)

    def test_tc02_ects_boundaries(self):
        for ects, valid in [
            (0, False),
            (1, True),
            (2, True),
            (29, True),
            (30, True),
            (31, False),
        ]:
            with self.subTest(ects=ects):
                if valid:
                    self.assertEqual(Module("SE", ects).ects, ects)
                else:
                    with self.assertRaisesRegex(ValidationError, "ECTS"):
                        Module("SE", ects)


class TestStudySession(unittest.TestCase):
    def test_tc03_duration_boundaries(self):
        for minutes, valid in [
            (0, False),
            (1, True),
            (2, True),
            (719, True),
            (720, True),
            (721, False),
        ]:
            with self.subTest(minutes=minutes):

                def make(m=minutes):
                    return StudySession(
                        1, date(2027, 1, 1), m, SessionKind.DONE
                    )

                if valid:
                    self.assertEqual(make().minutes, minutes)
                else:
                    with self.assertRaisesRegex(ValidationError, "Dauer"):
                        make()


class TestExam(unittest.TestCase):
    def test_tc04_target_hours_classes_and_boundary(self):
        self.assertEqual(Exam(1, date(2027, 2, 1), 0.5).target_hours, 0.5)
        for hours in [0, -1]:
            with (
                self.subTest(hours=hours),
                self.assertRaisesRegex(ValidationError, "Lernziel"),
            ):
                Exam(1, date(2027, 2, 1), hours)


class TestModuleProgress(unittest.TestCase):
    def test_tc05_fulfillment_percent(self):
        self.assertEqual(
            ModuleProgress("SE", 20.0, 3.0, 5.0).fulfillment_percent, 25
        )
        # Rundung: 1/3 = 33,3 % -> 33
        self.assertEqual(
            ModuleProgress("SE", 3.0, 0.0, 1.0).fulfillment_percent, 33
        )
        # Übererfüllung ist erlaubt
        self.assertEqual(
            ModuleProgress("SE", 2.0, 0.0, 3.0).fulfillment_percent, 150
        )
        self.assertIsNone(
            ModuleProgress("SE", None, 1.0, 1.0).fulfillment_percent
        )


if __name__ == "__main__":
    unittest.main()
