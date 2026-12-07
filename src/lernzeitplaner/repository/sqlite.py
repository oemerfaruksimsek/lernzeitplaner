"""SQLite-Implementierung der Repositories.

Module: sqlite.py
Description: SQLite-Implementierung der Repository-Schnittstellen
    (ADR-02). Einzige Stelle im Projekt mit SQL (Information Hiding).
Author: Ömer-Faruk Simsek (KI-gestützt, siehe docs/ki-nutzung.md)
Created on: 2026-12-07
"""

from __future__ import annotations

import sqlite3
from datetime import date

from lernzeitplaner.domain.errors import StorageError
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

SCHEMA = """
CREATE TABLE IF NOT EXISTS module (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT    NOT NULL UNIQUE COLLATE NOCASE
                  CHECK (length(trim(name)) > 0),
    ects  INTEGER NOT NULL CHECK (ects BETWEEN 1 AND 30)
);
CREATE TABLE IF NOT EXISTS exam (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    module_id    INTEGER NOT NULL UNIQUE
                 REFERENCES module(id) ON DELETE CASCADE,
    exam_date    TEXT    NOT NULL,
    target_hours REAL    NOT NULL CHECK (target_hours > 0)
);
CREATE TABLE IF NOT EXISTS study_session (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    module_id  INTEGER NOT NULL
               REFERENCES module(id) ON DELETE CASCADE,
    day        TEXT    NOT NULL,
    minutes    INTEGER NOT NULL CHECK (minutes BETWEEN 1 AND 720),
    kind       TEXT    NOT NULL CHECK (kind IN ('geplant', 'erledigt')),
    note       TEXT    NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_session_module_kind
    ON study_session(module_id, kind);
CREATE INDEX IF NOT EXISTS idx_session_day ON study_session(day);
"""


class Database:
    """
    Kapselt die SQLite-Verbindung und legt das Schema an.

    Parameters:
    - path: Pfad der Datenbankdatei; ":memory:" für Tests.
    """

    def __init__(self, path: str = ":memory:") -> None:
        """
        Öffnet bzw. erzeugt die Datenbank unter ``path``.

        Raises:
        - StorageError: Die Datei lässt sich nicht öffnen, z. B.
          weil der Ordner nicht existiert (BUG-04).
        """
        try:
            self._connection = sqlite3.connect(path)
            self._connection.execute("PRAGMA foreign_keys = ON")
            self._connection.executescript(SCHEMA)
        except sqlite3.Error as error:
            raise StorageError(
                f"Datenbank „{path}“ kann nicht geöffnet werden "
                f"({error}). Existiert der Ordner?"
            ) from error

    @property
    def connection(self) -> sqlite3.Connection:
        """Die geöffnete Verbindung (nur für Repositories)."""
        return self._connection

    def close(self) -> None:
        """Schließt die Verbindung."""
        self._connection.close()


class SqliteModuleRepository(ModuleRepository):
    """Module in der Tabelle ``module``."""

    def __init__(self, database: Database) -> None:
        """Verwendet die Verbindung der übergebenen Datenbank."""
        self._connection = database.connection

    def add(self, module: Module) -> Module:
        """Siehe ModuleRepository.add."""
        with self._connection:  # Transaktion
            cursor = self._connection.execute(
                "INSERT INTO module (name, ects) VALUES (?, ?)",
                (module.name, module.ects),
            )
        return Module(module.name, module.ects, id=cursor.lastrowid)

    def get(self, module_id: int) -> Module | None:
        """Siehe ModuleRepository.get."""
        row = self._connection.execute(
            "SELECT name, ects, id FROM module WHERE id = ?",
            (module_id,),
        ).fetchone()
        return Module(*row) if row else None

    def get_by_name(self, name: str) -> Module | None:
        """Siehe ModuleRepository.get_by_name."""
        row = self._connection.execute(
            "SELECT name, ects, id FROM module WHERE name = ? COLLATE NOCASE",
            (name,),
        ).fetchone()
        return Module(*row) if row else None

    def list_all(self) -> list[Module]:
        """Siehe ModuleRepository.list_all."""
        rows = self._connection.execute(
            "SELECT name, ects, id FROM module ORDER BY id"
        ).fetchall()
        return [Module(*row) for row in rows]

    def delete(self, module_id: int) -> bool:
        """Siehe ModuleRepository.delete."""
        with self._connection:
            cursor = self._connection.execute(
                "DELETE FROM module WHERE id = ?", (module_id,)
            )
        return cursor.rowcount > 0


class SqliteExamRepository(ExamRepository):
    """Prüfungen in der Tabelle ``exam``."""

    def __init__(self, database: Database) -> None:
        """Verwendet die Verbindung der übergebenen Datenbank."""
        self._connection = database.connection

    @staticmethod
    def _to_exam(row: tuple) -> Exam:
        module_id, exam_date, target_hours, exam_id = row
        return Exam(
            module_id,
            date.fromisoformat(exam_date),
            target_hours,
            id=exam_id,
        )

    def add(self, exam: Exam) -> Exam:
        """Siehe ExamRepository.add."""
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO exam (module_id, exam_date, target_hours) "
                "VALUES (?, ?, ?)",
                (
                    exam.module_id,
                    exam.exam_date.isoformat(),
                    exam.target_hours,
                ),
            )
        return Exam(
            exam.module_id,
            exam.exam_date,
            exam.target_hours,
            id=cursor.lastrowid,
        )

    def get_by_module(self, module_id: int) -> Exam | None:
        """Siehe ExamRepository.get_by_module."""
        row = self._connection.execute(
            "SELECT module_id, exam_date, target_hours, id FROM exam "
            "WHERE module_id = ?",
            (module_id,),
        ).fetchone()
        return self._to_exam(row) if row else None

    def list_all(self) -> list[Exam]:
        """Siehe ExamRepository.list_all."""
        rows = self._connection.execute(
            "SELECT module_id, exam_date, target_hours, id FROM exam "
            "ORDER BY exam_date"
        ).fetchall()
        return [self._to_exam(row) for row in rows]


class SqliteSessionRepository(SessionRepository):
    """Lerneinheiten in der Tabelle ``study_session``."""

    def __init__(self, database: Database) -> None:
        """Verwendet die Verbindung der übergebenen Datenbank."""
        self._connection = database.connection

    def add(self, session: StudySession) -> StudySession:
        """Siehe SessionRepository.add."""
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO study_session "
                "(module_id, day, minutes, kind, note) "
                "VALUES (?, ?, ?, ?, ?)",
                (
                    session.module_id,
                    session.day.isoformat(),
                    session.minutes,
                    session.kind.value,
                    session.note,
                ),
            )
        return StudySession(
            session.module_id,
            session.day,
            session.minutes,
            session.kind,
            session.note,
            id=cursor.lastrowid,
        )

    def sum_minutes(self, module_id: int, kind: SessionKind) -> int:
        """Siehe SessionRepository.sum_minutes."""
        (total,) = self._connection.execute(
            "SELECT COALESCE(SUM(minutes), 0) FROM study_session "
            "WHERE module_id = ? AND kind = ?",
            (module_id, kind.value),
        ).fetchone()
        return int(total)

    def planned_minutes_on(self, day: date) -> int:
        """Siehe SessionRepository.planned_minutes_on."""
        (total,) = self._connection.execute(
            "SELECT COALESCE(SUM(minutes), 0) FROM study_session "
            "WHERE day = ? AND kind = ?",
            (day.isoformat(), SessionKind.PLANNED.value),
        ).fetchone()
        return int(total)
