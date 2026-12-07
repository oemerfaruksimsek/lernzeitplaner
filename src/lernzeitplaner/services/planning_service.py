"""Service für Use Cases UC-02 bis UC-04.

Module: planning_service.py
Description: Use Cases UC-02 „Prüfung erfassen“, UC-03 „Lerneinheit
    planen“ und UC-04 „Gelernte Zeit erfassen“ (REQ-06 bis REQ-11).
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from lernzeitplaner.domain.errors import (
    ConflictError,
    NotFoundError,
    ValidationError,
)
from lernzeitplaner.domain.models import (
    DAILY_PLAN_LIMIT_MINUTES,
    MINUTES_PER_HOUR,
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


@dataclass(frozen=True)
class PlanResult:
    """
    Ergebnis einer Planung (REQ-08, REQ-09).

    Parameters:
    - session: die gespeicherte Lerneinheit.
    - warning: Überplanungswarnung oder None.
    """

    session: StudySession
    warning: str | None = None


class PlanningService:
    """
    Erfasst Prüfungen sowie geplante und erledigte Lerneinheiten.

    Parameters:
    - modules, exams, sessions: Repositories (Dependency Injection).
    - clock: liefert das heutige Datum.
    """

    def __init__(
        self,
        modules: ModuleRepository,
        exams: ExamRepository,
        sessions: SessionRepository,
        clock: Clock,
    ) -> None:
        """Speichert die übergebenen Abhängigkeiten."""
        self._modules = modules
        self._exams = exams
        self._sessions = sessions
        self._clock = clock

    def _require_module(self, module_id: int) -> Module:
        module = self._modules.get(module_id)
        if module is None:
            raise NotFoundError(f"Modul {module_id} nicht gefunden.")
        return module

    def add_exam(
        self, module_id: int, exam_date: date, target_hours: float
    ) -> Exam:
        """
        Erfasst die Prüfung eines Moduls (REQ-06, REQ-07).

        Parameters:
        - module_id: ID des Moduls.
        - exam_date: Prüfungsdatum, frühestens heute.
        - target_hours: Lernziel in Stunden, größer als 0.

        Returns:
        - Die gespeicherte Prüfung.

        Raises:
        - NotFoundError: Das Modul existiert nicht.
        - ValidationError: Datum vor heute oder Lernziel <= 0.
        - ConflictError: Das Modul hat bereits eine Prüfung.
        """
        self._require_module(module_id)
        exam = Exam(module_id, exam_date, target_hours)
        if exam_date < self._clock.today():
            raise ValidationError("Prüfungsdatum liegt in der Vergangenheit.")
        if self._exams.get_by_module(module_id) is not None:
            raise ConflictError(f"Modul {module_id} hat bereits eine Prüfung.")
        return self._exams.add(exam)

    def plan_session(
        self, module_id: int, day: date, minutes: int
    ) -> PlanResult:
        """
        Plant eine Lerneinheit und prüft auf Überplanung.

        Die Einheit wird auch bei Überplanung gespeichert; dann gibt
        es zusätzlich eine Warnung (REQ-09, Konflikt Z-2.1/Z-5.1).

        Parameters:
        - module_id: ID des Moduls.
        - day: geplanter Tag.
        - minutes: Dauer in Minuten.

        Returns:
        - PlanResult mit Lerneinheit und ggf. Warnung.

        Raises:
        - NotFoundError: Das Modul existiert nicht.
        - ValidationError: Dauer ungültig.
        """
        self._require_module(module_id)
        session = self._sessions.add(
            StudySession(module_id, day, minutes, SessionKind.PLANNED)
        )
        planned_total = self._sessions.planned_minutes_on(day)
        warning = None
        if planned_total > DAILY_PLAN_LIMIT_MINUTES:
            warning = (
                f"Für {day.isoformat()} sind "
                f"{planned_total / MINUTES_PER_HOUR:.1f} h geplant "
                f"(mehr als "
                f"{DAILY_PLAN_LIMIT_MINUTES // MINUTES_PER_HOUR} h)."
            )
        return PlanResult(session, warning)

    def log_session(
        self,
        module_id: int,
        minutes: int,
        day: date | None = None,
        note: str = "",
    ) -> StudySession:
        """
        Erfasst tatsächlich gelernte Zeit (REQ-10, REQ-11).

        Parameters:
        - module_id: ID des Moduls.
        - minutes: Dauer in Minuten.
        - day: Lerndatum; None bedeutet heute.
        - note: optionale Notiz.

        Returns:
        - Die gespeicherte Lerneinheit.

        Raises:
        - ValidationError: Datum in der Zukunft oder Dauer ungültig.
        - NotFoundError: Das Modul existiert nicht.
        """
        today = self._clock.today()
        if day is None:
            day = today
        if day > today:
            raise ValidationError(
                "Datum liegt in der Zukunft – für künftige Lernzeit "
                "bitte 'planen' verwenden."
            )
        self._require_module(module_id)
        return self._sessions.add(
            StudySession(module_id, day, minutes, SessionKind.DONE, note)
        )
