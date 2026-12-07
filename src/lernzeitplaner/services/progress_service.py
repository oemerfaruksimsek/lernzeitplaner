"""Service für Use Case UC-05.

Module: progress_service.py
Description: Use Case UC-05 „Fortschritt auswerten“ (REQ-12, REQ-13).
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""

from __future__ import annotations

from lernzeitplaner.domain.models import (
    MINUTES_PER_HOUR,
    ExamOverview,
    ModuleProgress,
    SessionKind,
)
from lernzeitplaner.repository.interfaces import (
    ExamRepository,
    ModuleRepository,
    SessionRepository,
)
from lernzeitplaner.services.clock import Clock


class ProgressService:
    """
    Berechnet Soll-Ist-Auswertung und Prüfungsübersicht.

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

    def _hours(self, module_id: int, kind: SessionKind) -> float:
        minutes = self._sessions.sum_minutes(module_id, kind)
        return minutes / MINUTES_PER_HOUR

    def module_progress(self) -> list[ModuleProgress]:
        """
        Berechnet den Soll-Ist-Stand je Modul (REQ-12).

        Returns:
        - Eine ModuleProgress-Zeile je Modul in Anlagereihenfolge.
        """
        result = []
        for module in self._modules.list_all():
            exam = self._exams.get_by_module(module.id)
            result.append(
                ModuleProgress(
                    module_name=module.name,
                    target_hours=exam.target_hours if exam else None,
                    planned_hours=self._hours(module.id, SessionKind.PLANNED),
                    done_hours=self._hours(module.id, SessionKind.DONE),
                )
            )
        return result

    def exam_overview(self) -> list[ExamOverview]:
        """
        Berechnet die Übersicht der anstehenden Prüfungen (REQ-13).

        Prüfungen vor heute werden ausgelassen. Bei 0 Resttagen
        (Prüfung heute) entsprechen die Stunden pro Tag den offenen
        Stunden.

        Returns:
        - ExamOverview-Zeilen, aufsteigend nach Prüfungsdatum.
        """
        today = self._clock.today()
        upcoming = sorted(
            (e for e in self._exams.list_all() if e.exam_date >= today),
            key=lambda exam: exam.exam_date,
        )
        result = []
        for exam in upcoming:
            module = self._modules.get(exam.module_id)
            done_hours = self._hours(exam.module_id, SessionKind.DONE)
            open_hours = max(0.0, exam.target_hours - done_hours)
            days_left = (exam.exam_date - today).days
            if days_left > 0:
                hours_per_day = open_hours / days_left
            else:
                hours_per_day = open_hours
            result.append(
                ExamOverview(
                    module_name=module.name,
                    exam_date=exam.exam_date,
                    days_left=days_left,
                    open_hours=open_hours,
                    hours_per_day=hours_per_day,
                )
            )
        return result
