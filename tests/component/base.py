"""Testumgebung: Services mit Test-Doubles, ohne Datenbank."""

import unittest

from lernzeitplaner.services.module_service import ModuleService
from lernzeitplaner.services.planning_service import PlanningService
from lernzeitplaner.services.progress_service import ProgressService
from tests.doubles import (
    FakeExamRepository,
    FakeModuleRepository,
    FakeSessionRepository,
    FixedClock,
)


class ServiceTestCase(unittest.TestCase):
    def setUp(self):
        self.module_repo = FakeModuleRepository()
        self.exam_repo = FakeExamRepository()
        self.session_repo = FakeSessionRepository()
        self.clock = FixedClock()
        self.modules = ModuleService(self.module_repo)
        self.planning = PlanningService(
            self.module_repo, self.exam_repo, self.session_repo, self.clock
        )
        self.progress = ProgressService(
            self.module_repo, self.exam_repo, self.session_repo, self.clock
        )
