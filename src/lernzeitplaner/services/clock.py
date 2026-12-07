"""Abstraktion der Systemuhr.

Module: clock.py
Description: Abstraktion der Systemuhr (Strategy-Muster, ADR-04), damit
    datumsabhängige Logik deterministisch testbar ist.
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""

from abc import ABC, abstractmethod
from datetime import date


class Clock(ABC):
    """Liefert das heutige Datum (sekundärer Akteur „Systemuhr“)."""

    @abstractmethod
    def today(self) -> date:
        """Heutiges Datum."""


class SystemClock(Clock):
    """Produktionsuhr: lokales Systemdatum (Annahme A-02)."""

    def today(self) -> date:
        """Heutiges Datum laut Betriebssystem."""
        return date.today()
