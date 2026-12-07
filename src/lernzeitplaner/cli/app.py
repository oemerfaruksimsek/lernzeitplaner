"""Kommandozeilenoberfläche.

Module: app.py
Description: Kommandozeilenoberfläche. Liest Befehle mit argparse ein,
    ruft die Services auf und formatiert die Ausgabe. Fachliche Fehler
    werden zentral in main() abgefangen (NFR-02).
Author: Ömer-Faruk Simsek
Created on: 2026-12-07
"""

from __future__ import annotations

import argparse
import os
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from lernzeitplaner import __version__
from lernzeitplaner.bootstrap import Services, create_services
from lernzeitplaner.domain.errors import (
    LernzeitplanerError,
    ValidationError,
)
from lernzeitplaner.services.clock import Clock

DEFAULT_DB_PATH = str(Path.home() / ".lernzeitplaner.db")
EMPTY_VALUE = "–"
TINY_HOURS_LABEL = "<0.1"  # BUG-03: statt irreführendem "0.0"
COLUMN_SEPARATOR = "|"
SEPARATOR_REPLACEMENT = "¦"  # BUG-02: Trenner in Zellen ersetzen
EXIT_OK = 0
EXIT_DOMAIN_ERROR = 1


def parse_date(text: str) -> date:
    """
    Wandelt einen Text im Format JJJJ-MM-TT in ein Datum um.

    Raises:
    - ValidationError: Der Text ist kein gültiges Datum.
    """
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise ValidationError(
            f"Ungültiges Datum „{text}“ – erwartet JJJJ-MM-TT."
        ) from exc


def format_hours(hours: float | None) -> str:
    """
    Formatiert Stunden mit einer Nachkommastelle.

    Returns:
    - Strich für None, "<0.1" für Werte über 0, die gerundet 0.0
      ergäben (BUG-03), sonst z. B. "1.5".
    """
    if hours is None:
        return EMPTY_VALUE
    if 0 < hours < 0.05:
        return TINY_HOURS_LABEL
    return f"{hours:.1f}"


def print_table(header: Sequence[str], rows: list[Sequence[str]]) -> None:
    """
    Gibt eine Tabelle mit ``|`` als Spaltentrenner aus.

    Ein ``|`` in einer Zelle (z. B. im Modulnamen) wird durch ``¦``
    ersetzt, damit die Spalten nicht verrutschen (BUG-02).
    """
    header = [
        cell.replace(COLUMN_SEPARATOR, SEPARATOR_REPLACEMENT)
        for cell in header
    ]
    rows = [
        [cell.replace(COLUMN_SEPARATOR, SEPARATOR_REPLACEMENT) for cell in row]
        for row in rows
    ]
    widths = [
        max(len(row[i]) for row in [header, *rows]) for i in range(len(header))
    ]
    for row in [header, *rows]:
        cells = (
            cell.ljust(width) for cell, width in zip(row, widths, strict=True)
        )
        print(f" {COLUMN_SEPARATOR} ".join(cells).rstrip())


# --- Befehle (je Use Case eine Funktion) ---


def cmd_module_new(services: Services, args: argparse.Namespace) -> None:
    """``modul-neu``: Modul anlegen (UC-01)."""
    module = services.modules.create_module(args.name, args.ects)
    print(f"Modul angelegt: [{module.id}] {module.name} ({module.ects} ECTS)")


def cmd_module_list(services: Services, args: argparse.Namespace) -> None:
    """``module``: Module auflisten (UC-01)."""
    modules = services.modules.list_modules()
    if not modules:
        print("Noch keine Module angelegt.")
        return
    rows = [[str(m.id), m.name, str(m.ects)] for m in modules]
    print_table(["ID", "Modul", "ECTS"], rows)


def cmd_module_delete(services: Services, args: argparse.Namespace) -> None:
    """``modul-loeschen``: Modul löschen (UC-01)."""
    services.modules.delete_module(args.modul_id)
    print(f"Modul {args.modul_id} gelöscht.")


def cmd_exam_new(services: Services, args: argparse.Namespace) -> None:
    """``pruefung-neu``: Prüfung erfassen (UC-02)."""
    exam = services.planning.add_exam(
        args.modul_id, parse_date(args.datum), args.stunden
    )
    print(
        f"Prüfung erfasst: Modul {exam.module_id} am "
        f"{exam.exam_date.isoformat()}, "
        f"Ziel {format_hours(exam.target_hours)} h"
    )


def cmd_plan(services: Services, args: argparse.Namespace) -> None:
    """``planen``: Lerneinheit planen (UC-03)."""
    result = services.planning.plan_session(
        args.modul_id, parse_date(args.datum), args.minuten
    )
    session = result.session
    print(
        f"Lerneinheit geplant: Modul {session.module_id} am "
        f"{session.day.isoformat()}, {session.minutes} min"
    )
    if result.warning:
        print(f"Warnung: {result.warning}")


def cmd_log(services: Services, args: argparse.Namespace) -> None:
    """``lernen``: gelernte Zeit erfassen (UC-04)."""
    day = parse_date(args.datum) if args.datum else None
    session = services.planning.log_session(
        args.modul_id, args.minuten, day, args.notiz
    )
    print(
        f"Lernzeit erfasst: Modul {session.module_id} am "
        f"{session.day.isoformat()}, {session.minutes} min"
    )


def cmd_progress(services: Services, args: argparse.Namespace) -> None:
    """``auswertung``: Soll-Ist-Vergleich je Modul (UC-05)."""
    progress = services.progress.module_progress()
    if not progress:
        print("Noch keine Module angelegt.")
        return
    rows = []
    for item in progress:
        percent = item.fulfillment_percent
        rows.append(
            [
                item.module_name,
                format_hours(item.target_hours),
                format_hours(item.planned_hours),
                format_hours(item.done_hours),
                EMPTY_VALUE if percent is None else f"{percent} %",
            ]
        )
    print_table(
        ["Modul", "Ziel (h)", "geplant (h)", "gelernt (h)", "Erfüllt"],
        rows,
    )


def cmd_exams(services: Services, args: argparse.Namespace) -> None:
    """``pruefungen``: Übersicht der anstehenden Prüfungen (UC-05)."""
    overview = services.progress.exam_overview()
    if not overview:
        print("Keine anstehenden Prüfungen.")
        return
    rows = [
        [
            line.module_name,
            line.exam_date.isoformat(),
            str(line.days_left),
            format_hours(line.open_hours),
            format_hours(line.hours_per_day),
        ]
        for line in overview
    ]
    print_table(["Modul", "Datum", "Resttage", "offen (h)", "h/Tag"], rows)


# --- Parser ---


def build_parser() -> argparse.ArgumentParser:
    """
    Erzeugt den Parser mit allen Unterbefehlen.

    Returns:
    - Parser, der für jeden Befehl --help anbietet (NFR-02a).
    """
    parser = argparse.ArgumentParser(
        prog="lzp",
        description="Lernzeitplaner – Prüfungen erfassen, Lernzeit "
        "planen und auswerten.",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.add_argument(
        "--db",
        default=os.environ.get("LZP_DB", DEFAULT_DB_PATH),
        help="Pfad zur Datenbankdatei "
        "(Standard: $LZP_DB oder ~/.lernzeitplaner.db)",
    )
    commands = parser.add_subparsers(
        dest="befehl", required=True, metavar="BEFEHL"
    )

    cmd = commands.add_parser(
        "modul-neu", help="Modul anlegen", description="Modul anlegen."
    )
    cmd.add_argument("name", help='Modulname, z. B. "Mathematik 1"')
    cmd.add_argument(
        "--ects", type=int, required=True, help="ECTS-Punkte (1–30)"
    )
    cmd.set_defaults(handler=cmd_module_new)

    cmd = commands.add_parser(
        "module", help="Module auflisten", description="Module anzeigen."
    )
    cmd.set_defaults(handler=cmd_module_list)

    cmd = commands.add_parser(
        "modul-loeschen",
        help="Modul löschen",
        description="Modul samt Prüfung und Lerneinheiten löschen.",
    )
    cmd.add_argument("modul_id", type=int, help="ID des Moduls")
    cmd.set_defaults(handler=cmd_module_delete)

    cmd = commands.add_parser(
        "pruefung-neu",
        help="Prüfung erfassen",
        description="Prüfung mit Lernziel zu einem Modul erfassen.",
    )
    cmd.add_argument("modul_id", type=int, help="ID des Moduls")
    cmd.add_argument("datum", help="Prüfungsdatum JJJJ-MM-TT")
    cmd.add_argument(
        "--stunden", type=float, required=True, help="Lernziel in Stunden"
    )
    cmd.set_defaults(handler=cmd_exam_new)

    cmd = commands.add_parser(
        "planen",
        help="Lerneinheit planen",
        description="Lernzeit für einen Tag einplanen.",
    )
    cmd.add_argument("modul_id", type=int, help="ID des Moduls")
    cmd.add_argument("datum", help="Datum JJJJ-MM-TT")
    cmd.add_argument("minuten", type=int, help="Dauer in Minuten (1–720)")
    cmd.set_defaults(handler=cmd_plan)

    cmd = commands.add_parser(
        "lernen",
        help="Gelernte Zeit erfassen",
        description="Tatsächlich gelernte Zeit erfassen.",
    )
    cmd.add_argument("modul_id", type=int, help="ID des Moduls")
    cmd.add_argument("minuten", type=int, help="Dauer in Minuten (1–720)")
    cmd.add_argument("--datum", help="Datum JJJJ-MM-TT (Standard: heute)")
    cmd.add_argument("--notiz", default="", help="Optionale Notiz")
    cmd.set_defaults(handler=cmd_log)

    cmd = commands.add_parser(
        "auswertung",
        help="Soll-Ist-Vergleich",
        description="Ziel, geplante und gelernte Stunden je Modul.",
    )
    cmd.set_defaults(handler=cmd_progress)

    cmd = commands.add_parser(
        "pruefungen",
        help="Prüfungsübersicht",
        description="Anstehende Prüfungen mit nötigen Stunden pro Tag.",
    )
    cmd.set_defaults(handler=cmd_exams)

    return parser


def main(argv: Sequence[str] | None = None, clock: Clock | None = None) -> int:
    """
    Einstiegspunkt der Anwendung.

    Parameters:
    - argv: Befehlszeilenargumente; None bedeutet sys.argv.
    - clock: Uhr für Tests; None bedeutet Systemuhr.

    Returns:
    - Exit-Code: 0 bei Erfolg, 1 bei fachlichem Fehler.
    """
    args = build_parser().parse_args(argv)
    try:
        services = create_services(args.db, clock)
    except LernzeitplanerError as error:
        print(f"Fehler: {error}", file=sys.stderr)
        return EXIT_DOMAIN_ERROR
    try:
        args.handler(services, args)
    except LernzeitplanerError as error:
        # Bewusst nur fachliche Fehler: Programmierfehler sollen
        # sichtbar bleiben (siehe docs/architecture/03-bewertung.md).
        print(f"Fehler: {error}", file=sys.stderr)
        return EXIT_DOMAIN_ERROR
    finally:
        services.database.close()
    return EXIT_OK
