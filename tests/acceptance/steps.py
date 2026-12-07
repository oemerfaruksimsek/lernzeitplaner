"""Step Definitions der Akzeptanztests.

Jeder Schritt bedient den Lernzeitplaner ausschließlich über die
Kommandozeile (main), also so, wie es die Nutzerin tut.
"""

from __future__ import annotations

import contextlib
import io
import shlex

from lernzeitplaner.cli.app import main
from tests.acceptance.gherkin import step


def run_command(context, command_line: str) -> None:
    """Führt einen lzp-Befehl aus und merkt sich die Ausgaben."""
    out, err = io.StringIO(), io.StringIO()
    argv = shlex.split(command_line)
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        context.exit_code = main(
            ["--db", context.db_path, *argv], clock=context.clock
        )
    context.stdout, context.stderr = out.getvalue(), err.getvalue()


def table_rows(output: str) -> list[str]:
    """Normalisiert Tabellenzeilen zu 'a | b | c' ohne Auffüllung."""
    return [
        " | ".join(cell.strip() for cell in line.split("|"))
        for line in output.splitlines()
    ]


@step(r'heute ist der "(\d{4}-\d{2}-\d{2})"')
def given_today(context, iso_date):
    context.set_today(iso_date)


@step(r'das Modul "([^"]*)" mit (\d+) ECTS existiert')
def given_module(context, name, ects):
    run_command(context, f'modul-neu "{name}" --ects {ects}')
    context.test.assertEqual(context.exit_code, 0, context.stderr)


@step(
    r'für Modul (\d+) ist eine Prüfung am "([^"]+)" mit (\S+) Stunden erfasst'
)
def given_exam(context, module_id, iso_date, hours):
    run_command(
        context, f"pruefung-neu {module_id} {iso_date} --stunden {hours}"
    )
    context.test.assertEqual(context.exit_code, 0, context.stderr)


@step(r'für Modul (\d+) am "([^"]+)" (\d+) Minuten geplant sind')
def given_planned(context, module_id, iso_date, minutes):
    run_command(context, f"planen {module_id} {iso_date} {minutes}")
    context.test.assertEqual(context.exit_code, 0, context.stderr)


@step(r"für Modul (\d+) heute (\d+) Minuten gelernt wurden")
def given_done(context, module_id, minutes):
    run_command(context, f"lernen {module_id} {minutes}")
    context.test.assertEqual(context.exit_code, 0, context.stderr)


@step(r"ich `lzp (.*)` ausführe")
def when_command(context, command_line):
    run_command(context, command_line)


@step(r"ist der Vorgang erfolgreich")
def then_success(context):
    context.test.assertEqual(context.exit_code, 0, context.stderr)


@step(r'lautet die Fehlermeldung "([^"]*)"')
def then_error_equals(context, message):
    context.test.assertEqual(context.exit_code, 1)
    context.test.assertEqual(context.stderr.strip(), message)


@step(r'erscheint eine Fehlermeldung mit "([^"]*)"')
def then_error_contains(context, text):
    context.test.assertEqual(context.exit_code, 1)
    context.test.assertIn(text, context.stderr)


@step(r'enthält die Ausgabe "([^"]*)"')
def then_output_contains(context, text):
    context.test.assertIn(text, context.stdout)


@step(r'enthält die Ausgabe nicht "([^"]*)"')
def then_output_not_contains(context, text):
    context.test.assertNotIn(text, context.stdout)


@step(r'zeigt `lzp (.*)` die Zeile "([^"]*)"')
def then_table_row(context, command_line, expected_row):
    run_command(context, command_line)
    context.test.assertIn(expected_row, table_rows(context.stdout))


@step(r'zeigt `lzp (.*)` die Module in der Reihenfolge "([^"]*)"')
def then_order(context, command_line, expected_order):
    run_command(context, command_line)
    names = [row.split(" | ")[0] for row in table_rows(context.stdout)[1:]]
    context.test.assertEqual(names, expected_order.split(", "))
