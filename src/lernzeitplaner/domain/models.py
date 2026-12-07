"""Fachobjekte des Lernzeitplaners.

Module: models.py
Description: Fachobjekte des Lernzeitplaners (logische Sicht). Regeln
    ohne Datumsbezug werden beim Erzeugen geprüft; Regeln, die das
    heutige Datum brauchen, prüfen die Services.
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from enum import Enum

from lernzeitplaner.domain.errors import ValidationError

MIN_ECTS = 1
MAX_ECTS = 30
MIN_SESSION_MINUTES = 1
MAX_SESSION_MINUTES = 720  # 12 Stunden, REQ-08/REQ-10
DAILY_PLAN_LIMIT_MINUTES = 480  # 8 Stunden, Annahme A-04 / REQ-09
MINUTES_PER_HOUR = 60


@dataclass(frozen=True)
class Module:
    """
    Ein Studienmodul (REQ-01 bis REQ-03).

    Parameters:
    - name: Modulname; Leerzeichen am Rand werden entfernt.
    - ects: ECTS-Punkte zwischen MIN_ECTS und MAX_ECTS.
    - id: Datenbank-ID oder None, solange nicht gespeichert.

    Raises:
    - ValidationError: Name leer oder ECTS außerhalb des Bereichs.
    """

    name: str
    ects: int
    id: int | None = None

    def __post_init__(self) -> None:
        """Prüft die Werte und normalisiert den Namen."""
        cleaned_name = self.name.strip()
        if not cleaned_name:
            raise ValidationError("Name darf nicht leer sein.")
        if not MIN_ECTS <= self.ects <= MAX_ECTS:
            raise ValidationError(
                f"ECTS müssen zwischen {MIN_ECTS} und {MAX_ECTS} liegen."
            )
        # frozen=True verbietet Zuweisungen, daher object.__setattr__
        object.__setattr__(self, "name", cleaned_name)


@dataclass(frozen=True)
class Exam:
    """
    Die Prüfung eines Moduls mit Lernziel in Stunden (REQ-06).

    Parameters:
    - module_id: ID des zugehörigen Moduls.
    - exam_date: Prüfungsdatum.
    - target_hours: Lernziel in Stunden, größer als 0.
    - id: Datenbank-ID oder None.

    Raises:
    - ValidationError: Lernziel ist nicht größer als 0.
    """

    module_id: int
    exam_date: date
    target_hours: float
    id: int | None = None

    def __post_init__(self) -> None:
        """Prüft, dass das Lernziel positiv ist."""
        if self.target_hours <= 0:
            raise ValidationError("Lernziel (Stunden) muss größer als 0 sein.")


class SessionKind(Enum):
    """Art einer Lerneinheit: im Voraus geplant oder erledigt."""

    PLANNED = "geplant"
    DONE = "erledigt"


@dataclass(frozen=True)
class StudySession:
    """
    Eine geplante oder erledigte Lerneinheit (REQ-08, REQ-10).

    Parameters:
    - module_id: ID des zugehörigen Moduls.
    - day: Datum der Lerneinheit.
    - minutes: Dauer zwischen MIN_SESSION_MINUTES und
      MAX_SESSION_MINUTES.
    - kind: SessionKind.PLANNED oder SessionKind.DONE.
    - note: optionale Notiz.
    - id: Datenbank-ID oder None.

    Raises:
    - ValidationError: Dauer außerhalb des erlaubten Bereichs.
    """

    module_id: int
    day: date
    minutes: int
    kind: SessionKind
    note: str = ""
    id: int | None = None

    def __post_init__(self) -> None:
        """Prüft die Dauer."""
        if not MIN_SESSION_MINUTES <= self.minutes <= MAX_SESSION_MINUTES:
            raise ValidationError(
                f"Dauer muss zwischen {MIN_SESSION_MINUTES} und "
                f"{MAX_SESSION_MINUTES} Minuten liegen."
            )


@dataclass(frozen=True)
class ModuleProgress:
    """
    Soll-Ist-Stand eines Moduls (REQ-12).

    Parameters:
    - module_name: Name des Moduls.
    - target_hours: Lernziel in Stunden oder None ohne Prüfung.
    - planned_hours: Summe der geplanten Stunden.
    - done_hours: Summe der gelernten Stunden.
    """

    module_name: str
    target_hours: float | None
    planned_hours: float
    done_hours: float

    @property
    def fulfillment_percent(self) -> int | None:
        """
        Gelernte Stunden in Prozent des Lernziels.

        Returns:
        - Auf ganze Prozent gerundeter Wert oder None ohne Prüfung.
        """
        if self.target_hours is None:
            return None
        return round(self.done_hours / self.target_hours * 100)


@dataclass(frozen=True)
class ExamOverview:
    """
    Eine Zeile der Prüfungsübersicht (REQ-13).

    Parameters:
    - module_name: Name des Moduls.
    - exam_date: Prüfungsdatum.
    - days_left: Tage von heute bis zur Prüfung.
    - open_hours: noch offene Lernstunden (nie negativ).
    - hours_per_day: nötige Lernstunden pro Resttag.
    """

    module_name: str
    exam_date: date
    days_left: int
    open_hours: float
    hours_per_day: float
