"""Systemtests über die Kommandozeile inkl. NFR-Prüfungen (TC-30-33).

Das System wird als Black Box über main() bzw. als eigener Prozess
angesprochen, so wie eine Nutzerin es im Terminal tut.
"""

import contextlib
import io
import os
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import timedelta
from pathlib import Path
from unittest import mock

from lernzeitplaner.bootstrap import create_services
from lernzeitplaner.cli.app import build_parser, main
from tests.doubles import TODAY, FixedClock

SRC_DIR = str(Path(__file__).resolve().parents[2] / "src")
COMMANDS = [
    "modul-neu",
    "module",
    "modul-loeschen",
    "pruefung-neu",
    "planen",
    "lernen",
    "auswertung",
    "pruefungen",
]


class TempDbTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.db_path = str(Path(self._tmp.name) / "system.db")

    def tearDown(self):
        self._tmp.cleanup()

    def run_cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["--db", self.db_path, *argv], clock=FixedClock())
        return code, out.getvalue(), err.getvalue()


class TestPerformance(TempDbTestCase):
    def test_tc30_nfr01_1000_sessions_under_one_second(self):
        services = create_services(self.db_path, FixedClock())
        for i in range(5):
            module = services.modules.create_module(f"Modul {i}", 5)
            services.planning.add_exam(
                module.id, TODAY + timedelta(days=30 + i), 40
            )
            for j in range(200):
                services.planning.log_session(
                    module.id, 30, TODAY - timedelta(days=j % 60)
                )
        start = time.perf_counter()
        progress = services.progress.module_progress()
        overview = services.progress.exam_overview()
        elapsed = time.perf_counter() - start
        services.database.close()
        self.assertEqual((len(progress), len(overview)), (5, 5))
        self.assertEqual(progress[0].done_hours, 100.0)
        self.assertLess(elapsed, 1.0, f"Dauer {elapsed:.3f} s")


class TestUsability(TempDbTestCase):
    def test_tc31_every_command_has_help(self):
        for command in COMMANDS:
            out = io.StringIO()
            with (
                self.subTest(command=command),
                contextlib.redirect_stdout(out),
                self.assertRaises(SystemExit) as exit_info,
            ):
                build_parser().parse_args([command, "--help"])
            self.assertEqual(exit_info.exception.code, 0)
            self.assertIn(f"lzp {command}", out.getvalue())

    def test_tc32_error_is_one_line_without_traceback(self):
        env = {**os.environ, "PYTHONPATH": SRC_DIR, "LZP_DB": self.db_path}
        argv = ["pruefung-neu", "7", "2099-01-01", "--stunden", "5"]
        process = subprocess.run(
            [sys.executable, "-m", "lernzeitplaner", *argv],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        self.assertEqual(process.returncode, 1)
        self.assertEqual(
            process.stderr.strip(), "Fehler: Modul 7 nicht gefunden."
        )
        self.assertNotIn("Traceback", process.stderr)

    def test_tc34_missing_db_folder_without_traceback(self):
        """Regressionstest BUG-04 (Issue #13)."""
        missing = str(Path(self._tmp.name) / "gibtsnicht" / "x.db")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["--db", missing, "module"], clock=FixedClock())
        self.assertEqual(code, 1)
        self.assertTrue(err.getvalue().startswith("Fehler: Datenbank"))
        self.assertEqual(len(err.getvalue().strip().splitlines()), 1)

    def test_tc32b_invalid_date_format(self):
        self.run_cli("modul-neu", "SE", "--ects", "5")
        code, _, err = self.run_cli("planen", "1", "20.01.2027", "60")
        self.assertEqual(code, 1)
        self.assertIn("Ungültiges Datum", err)


class TestPrivacy(TempDbTestCase):
    def test_tc33_nfr03_no_network_access(self):
        def forbidden(*args, **kwargs):
            raise AssertionError("Netzwerkzugriff verboten (NFR-03)")

        commands = [
            ["modul-neu", "SE", "--ects", "5"],
            ["pruefung-neu", "1", "2099-01-01", "--stunden", "5"],
            ["planen", "1", "2099-01-01", "60"],
            ["lernen", "1", "30"],
            ["auswertung"],
            ["pruefungen"],
            ["module"],
            ["modul-loeschen", "1"],
        ]
        with (
            mock.patch.object(socket, "socket", forbidden),
            mock.patch.object(socket, "create_connection", forbidden),
        ):
            for argv in commands:
                with self.subTest(argv=argv):
                    self.assertEqual(self.run_cli(*argv)[0], 0)
        self.assertTrue(Path(self.db_path).exists())


if __name__ == "__main__":
    unittest.main()
