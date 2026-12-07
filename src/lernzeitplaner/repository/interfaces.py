"""Schnittstellen der Datenzugriffsschicht.

Module: interfaces.py
Description: Schnittstellen der Datenzugriffsschicht als abstrakte
    Basisklassen (ADR-04). Die Services hängen nur von diesen
    Abstraktionen ab (Dependency-Inversion-Prinzip).
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date

from lernzeitplaner.domain.models import (
    Exam,
    Module,
    SessionKind,
    StudySession,
)


class ModuleRepository(ABC):
    """Speichert und lädt Module."""

    @abstractmethod
    def add(self, module: Module) -> Module:
        """
        Speichert ein neues Modul.

        Returns:
        - Das Modul mit vergebener ID.
        """

    @abstractmethod
    def get(self, module_id: int) -> Module | None:
        """Liefert das Modul mit der ID oder None."""

    @abstractmethod
    def get_by_name(self, name: str) -> Module | None:
        """
        Sucht ein Modul anhand seines Namens.

        Groß- und Kleinschreibung werden nicht unterschieden (REQ-02).

        Returns:
        - Das gefundene Modul oder None.
        """

    @abstractmethod
    def list_all(self) -> list[Module]:
        """Liefert alle Module, aufsteigend nach ID."""

    @abstractmethod
    def delete(self, module_id: int) -> bool:
        """
        Löscht ein Modul samt Prüfung und Lerneinheiten.

        Returns:
        - True, wenn ein Modul gelöscht wurde, sonst False.
        """


class ExamRepository(ABC):
    """Speichert und lädt Prüfungen."""

    @abstractmethod
    def add(self, exam: Exam) -> Exam:
        """Speichert eine neue Prüfung und liefert sie mit ID."""

    @abstractmethod
    def get_by_module(self, module_id: int) -> Exam | None:
        """Liefert die Prüfung eines Moduls oder None."""

    @abstractmethod
    def list_all(self) -> list[Exam]:
        """Liefert alle Prüfungen."""


class SessionRepository(ABC):
    """Speichert Lerneinheiten und liefert Summen."""

    @abstractmethod
    def add(self, session: StudySession) -> StudySession:
        """Speichert eine Lerneinheit und liefert sie mit ID."""

    @abstractmethod
    def sum_minutes(self, module_id: int, kind: SessionKind) -> int:
        """
        Summiert die Minuten eines Moduls für eine Art.

        Returns:
        - Summe in Minuten, 0 wenn es keine Einheiten gibt.
        """

    @abstractmethod
    def planned_minutes_on(self, day: date) -> int:
        """Summe aller geplanten Minuten eines Tages (alle Module)."""
