"""Integrationstests Services/Repositories mit echtem SQLite (TC-20-23).

Geprüft wird die Schnittstelle zwischen Geschäftslogik und
Datenzugriff, die die Test-Doubles der Komponententests ersetzen.
"""

import tempfile
import unittest
from datetime import date
from pathlib import Path

from lernzeitplaner.bootstrap import create_services
from lernzeitplaner.domain.errors import ConflictError
from lernzeitplaner.domain.models import (
    Exam,
    Module,
    SessionKind,
    StudySession,
)
from lernzeitplaner.repository.sqlite import (
    Database,
    SqliteExamRepository,
    SqliteModuleRepository,
    SqliteSessionRepository,
)
from tests.doubles import TODAY, FixedClock


class RepositoryTestCase(unittest.TestCase):
    def setUp(self):
        self.database = Database(":memory:")
        self.modules = SqliteModuleRepository(self.database)
        self.exams = SqliteExamRepository(self.database)
        self.sessions = SqliteSessionRepository(self.database)

    def tearDown(self):
        self.database.close()


class TestSqliteRepositories(RepositoryTestCase):
    def test_tc20_roundtrip_and_sums(self):
        module = self.modules.add(Module("SE", 5))
        self.assertEqual(self.modules.get(module.id), module)
        exam = self.exams.add(Exam(module.id, date(2027, 2, 10), 30))
        self.assertEqual(self.exams.get_by_module(module.id), exam)
        day = date(2027, 1, 20)
        for minutes, kind in [
            (90, SessionKind.PLANNED),
            (30, SessionKind.PLANNED),
            (45, SessionKind.DONE),
        ]:
            self.sessions.add(StudySession(module.id, day, minutes, kind))
        self.assertEqual(
            self.sessions.sum_minutes(module.id, SessionKind.PLANNED), 120
        )
        self.assertEqual(
            self.sessions.sum_minutes(module.id, SessionKind.DONE), 45
        )
        self.assertEqual(self.sessions.planned_minutes_on(day), 120)
        self.assertEqual(self.sessions.planned_minutes_on(TODAY), 0)

    def test_tc21_delete_cascades(self):
        module = self.modules.add(Module("SE", 5))
        self.exams.add(Exam(module.id, date(2027, 2, 10), 30))
        self.sessions.add(StudySession(module.id, TODAY, 45, SessionKind.DONE))
        self.assertTrue(self.modules.delete(module.id))
        self.assertIsNone(self.exams.get_by_module(module.id))
        self.assertEqual(
            self.sessions.sum_minutes(module.id, SessionKind.DONE), 0
        )
        self.assertFalse(self.modules.delete(module.id))

    def test_tc23_name_lookup_ignores_case(self):
        """Regressionstest BUG-01: Fake und SQLite gleich."""
        module = self.modules.add(Module("SE", 5))
        self.assertEqual(self.modules.get_by_name("se"), module)


class TestServicesWithDatabase(unittest.TestCase):
    def test_tc22_data_persists_between_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = str(Path(tmp) / "lzp.db")
            services = create_services(path, FixedClock())
            module = services.modules.create_module("SE", 5)
            services.planning.log_session(module.id, 60)
            services.database.close()

            services = create_services(path, FixedClock())
            [progress] = services.progress.module_progress()
            self.assertEqual(
                (progress.module_name, progress.done_hours), ("SE", 1.0)
            )
            with self.assertRaises(ConflictError):
                services.modules.create_module("se", 5)  # BUG-01
            services.database.close()


if __name__ == "__main__":
    unittest.main()
