"""Test-Doubles (Fakes) für Repositories und Uhr (ADR-04).

Die Fakes implementieren dieselben abstrakten Basisklassen wie die
SQLite-Repositories, speichern aber nur im Arbeitsspeicher. So laufen
Unit- und Komponententests ohne Datenbank und unabhängig vom Datum.
"""

from __future__ import annotations

from dataclasses import replace
from datetime import date

from lernzeitplaner.domain.models import (
    Exam,
    Module,
    SessionKind,
    StudySession,
)
from lernzeitplaner.repository.interfaces import (
    ExamRepository,
    ModuleRepository,
    SessionRepository,
)
from lernzeitplaner.services.clock import Clock

TODAY = date(2027, 1, 10)


class FixedClock(Clock):
    """Uhr mit festem Datum."""

    def __init__(self, fixed_date: date = TODAY) -> None:
        self._fixed_date = fixed_date

    def today(self) -> date:
        return self._fixed_date


class FakeModuleRepository(ModuleRepository):
    def __init__(self) -> None:
        self.items: dict[int, Module] = {}
        self._next_id = 1

    def add(self, module: Module) -> Module:
        stored = replace(module, id=self._next_id)
        self.items[self._next_id] = stored
        self._next_id += 1
        return stored

    def get(self, module_id: int) -> Module | None:
        return self.items.get(module_id)

    def get_by_name(self, name: str) -> Module | None:
        wanted = name.casefold()
        for module in self.items.values():
            if module.name.casefold() == wanted:
                return module
        return None

    def list_all(self) -> list[Module]:
        return list(self.items.values())

    def delete(self, module_id: int) -> bool:
        return self.items.pop(module_id, None) is not None


class FakeExamRepository(ExamRepository):
    def __init__(self) -> None:
        self.items: list[Exam] = []

    def add(self, exam: Exam) -> Exam:
        stored = replace(exam, id=len(self.items) + 1)
        self.items.append(stored)
        return stored

    def get_by_module(self, module_id: int) -> Exam | None:
        for exam in self.items:
            if exam.module_id == module_id:
                return exam
        return None

    def list_all(self) -> list[Exam]:
        return list(self.items)


class FakeSessionRepository(SessionRepository):
    def __init__(self) -> None:
        self.items: list[StudySession] = []

    def add(self, session: StudySession) -> StudySession:
        stored = replace(session, id=len(self.items) + 1)
        self.items.append(stored)
        return stored

    def sum_minutes(self, module_id: int, kind: SessionKind) -> int:
        return sum(
            s.minutes
            for s in self.items
            if s.module_id == module_id and s.kind == kind
        )

    def planned_minutes_on(self, day: date) -> int:
        return sum(
            s.minutes
            for s in self.items
            if s.day == day and s.kind == SessionKind.PLANNED
        )
