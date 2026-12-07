"""Komponententests PlanningService (TC-08 bis TC-13)."""

from datetime import date, timedelta

from lernzeitplaner.domain.errors import (
    ConflictError,
    NotFoundError,
    ValidationError,
)
from lernzeitplaner.domain.models import SessionKind
from tests.component.base import ServiceTestCase
from tests.doubles import TODAY


class TestAddExam(ServiceTestCase):
    def setUp(self):
        super().setUp()
        self.module = self.modules.create_module("SE", 5)

    def test_tc08_exam_date_boundary_today(self):
        with self.assertRaisesRegex(ValidationError, "Vergangenheit"):
            self.planning.add_exam(
                self.module.id, TODAY - timedelta(days=1), 10
            )
        exam = self.planning.add_exam(self.module.id, TODAY, 10)
        self.assertEqual(exam.exam_date, TODAY)

    def test_tc09_unknown_module(self):
        with self.assertRaisesRegex(NotFoundError, "nicht gefunden"):
            self.planning.add_exam(42, TODAY, 10)

    def test_tc10_only_one_exam_per_module(self):
        self.planning.add_exam(self.module.id, date(2027, 2, 10), 30)
        with self.assertRaisesRegex(ConflictError, "bereits eine Prüfung"):
            self.planning.add_exam(self.module.id, date(2027, 2, 20), 10)


class TestPlanSession(ServiceTestCase):
    def test_tc11_overplanning_boundary_480(self):
        a = self.modules.create_module("A", 5)
        b = self.modules.create_module("B", 5)
        day = date(2027, 1, 20)
        self.assertIsNone(self.planning.plan_session(a.id, day, 420).warning)
        # Grenzwert: genau 480 Minuten -> keine Warnung
        self.assertIsNone(self.planning.plan_session(b.id, day, 60).warning)
        # 481 Minuten -> Warnung, Einheit trotzdem gespeichert
        result = self.planning.plan_session(b.id, day, 1)
        self.assertIn("8.0 h", result.warning)
        self.assertIs(result.session.kind, SessionKind.PLANNED)
        self.assertEqual(len(self.session_repo.items), 3)
        # anderer Tag zählt getrennt
        other_day = day + timedelta(days=1)
        self.assertIsNone(
            self.planning.plan_session(a.id, other_day, 60).warning
        )

    def test_tc11b_unknown_module_saves_nothing(self):
        with self.assertRaises(NotFoundError):
            self.planning.plan_session(99, TODAY, 60)
        self.assertEqual(self.session_repo.items, [])


class TestLogSession(ServiceTestCase):
    def setUp(self):
        super().setUp()
        self.module = self.modules.create_module("SE", 5)

    def test_tc12_default_date_is_today(self):
        session = self.planning.log_session(self.module.id, 60, note="UML")
        self.assertEqual(
            (session.day, session.kind, session.note),
            (TODAY, SessionKind.DONE, "UML"),
        )

    def test_tc13_date_boundary_today(self):
        self.assertEqual(
            self.planning.log_session(self.module.id, 60, TODAY).day, TODAY
        )
        with self.assertRaisesRegex(ValidationError, "planen"):
            self.planning.log_session(
                self.module.id, 60, TODAY + timedelta(days=1)
            )
        self.assertEqual(len(self.session_repo.items), 1)

    def test_tc13b_unknown_module(self):
        with self.assertRaises(NotFoundError):
            self.planning.log_session(99, 60)
