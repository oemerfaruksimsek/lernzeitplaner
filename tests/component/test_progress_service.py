"""Komponententests ProgressService (TC-14 bis TC-16)."""

from datetime import date, timedelta

from lernzeitplaner.services.progress_service import ProgressService
from tests.component.base import ServiceTestCase
from tests.doubles import TODAY, FixedClock


class TestModuleProgress(ServiceTestCase):
    def test_tc14_progress_per_module(self):
        se = self.modules.create_module("SE", 5)
        self.modules.create_module("Mathe", 6)
        self.planning.add_exam(se.id, date(2027, 2, 10), 20)
        self.planning.plan_session(se.id, date(2027, 1, 20), 180)
        self.planning.log_session(se.id, 300)
        se_row, math_row = self.progress.module_progress()
        self.assertEqual(
            (se_row.target_hours, se_row.planned_hours, se_row.done_hours),
            (20, 3.0, 5.0),
        )
        self.assertEqual(se_row.fulfillment_percent, 25)
        self.assertIsNone(math_row.target_hours)
        self.assertEqual(self.progress.module_progress()[1].done_hours, 0)

    def test_tc14b_no_modules(self):
        self.assertEqual(self.progress.module_progress(), [])


class TestExamOverview(ServiceTestCase):
    def test_tc15_combinations_days_left_and_open_hours(self):
        """All Combinations: Resttage {0, >0} x offen {0, >0}."""
        cases = [
            # (Resttage, Ziel h, gelernt min, offen, h/Tag)
            (10, 20, 300, 15.0, 1.5),  # >0 Tage, offen > 0
            (5, 1, 120, 0.0, 0.0),  # >0 Tage, Ziel erreicht
            (0, 4, 60, 3.0, 3.0),  # Prüfung heute, offen > 0
            (0, 1, 60, 0.0, 0.0),  # Prüfung heute, Ziel erreicht
        ]
        for i, (days, target, done_min, open_h, per_day) in enumerate(cases):
            with self.subTest(days=days, target=target):
                self.setUp()
                module = self.modules.create_module(f"M{i}", 5)
                self.planning.add_exam(
                    module.id, TODAY + timedelta(days=days), target
                )
                self.planning.log_session(module.id, done_min)
                [row] = self.progress.exam_overview()
                self.assertEqual(
                    (row.days_left, row.open_hours, row.hours_per_day),
                    (days, open_h, per_day),
                )

    def test_tc16_sorted_and_past_exams_excluded(self):
        a = self.modules.create_module("A", 5)
        b = self.modules.create_module("B", 5)
        c = self.modules.create_module("C", 5)
        self.planning.add_exam(a.id, TODAY + timedelta(days=20), 10)
        self.planning.add_exam(b.id, TODAY + timedelta(days=1), 10)
        self.planning.add_exam(c.id, TODAY + timedelta(days=5), 10)
        names = [row.module_name for row in self.progress.exam_overview()]
        self.assertEqual(names, ["B", "C", "A"])
        # zwei Tage später liegt die Prüfung von B in der Vergangenheit
        later = ProgressService(
            self.module_repo,
            self.exam_repo,
            self.session_repo,
            FixedClock(TODAY + timedelta(days=2)),
        )
        names = [row.module_name for row in later.exam_overview()]
        self.assertEqual(names, ["C", "A"])
