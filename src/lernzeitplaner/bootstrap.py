"""Composition Root der Anwendung.

Module: bootstrap.py
Description: Composition Root (ADR-04): einzige Stelle, an der die
    Services mit den konkreten SQLite-Repositories und der Systemuhr
    verbunden werden.
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""

from __future__ import annotations

from dataclasses import dataclass

from lernzeitplaner.repository.sqlite import (
    Database,
    SqliteExamRepository,
    SqliteModuleRepository,
    SqliteSessionRepository,
)
from lernzeitplaner.services.clock import Clock, SystemClock
from lernzeitplaner.services.module_service import ModuleService
from lernzeitplaner.services.planning_service import PlanningService
from lernzeitplaner.services.progress_service import ProgressService


@dataclass
class Services:
    """Alle Services, die die Präsentationsschicht verwendet."""

    database: Database
    modules: ModuleService
    planning: PlanningService
    progress: ProgressService


def create_services(db_path: str, clock: Clock | None = None) -> Services:
    """
    Öffnet die Datenbank und erzeugt alle Services.

    Parameters:
    - db_path: Pfad der SQLite-Datei.
    - clock: Uhr; ohne Angabe die Systemuhr.

    Returns:
    - Services mit geöffneter Datenbank (danach close() aufrufen).
    """
    clock = clock or SystemClock()
    database = Database(db_path)
    module_repo = SqliteModuleRepository(database)
    exam_repo = SqliteExamRepository(database)
    session_repo = SqliteSessionRepository(database)
    return Services(
        database=database,
        modules=ModuleService(module_repo),
        planning=PlanningService(module_repo, exam_repo, session_repo, clock),
        progress=ProgressService(module_repo, exam_repo, session_repo, clock),
    )
