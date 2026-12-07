"""Führt alle Gherkin-Szenarien unter features/ als unittest aus."""

import tempfile
import unittest
from datetime import date
from pathlib import Path

import tests.acceptance.steps  # noqa: F401  (registriert die Steps)
from tests.acceptance.gherkin import parse_feature, run_step
from tests.doubles import TODAY, FixedClock

FEATURE_DIR = Path(__file__).parent / "features"


class ScenarioContext:
    """Zustand eines Szenarios: eigene Datenbank und feste Uhr."""

    def __init__(self, test, db_path):
        self.test = test
        self.db_path = db_path
        self.clock = FixedClock(TODAY)

    def set_today(self, iso_date):
        self.clock = FixedClock(date.fromisoformat(iso_date))


class TestAcceptance(unittest.TestCase):
    def test_all_feature_files(self):
        feature_files = sorted(FEATURE_DIR.glob("*.feature"))
        self.assertTrue(feature_files, "keine .feature-Dateien gefunden")
        for path in feature_files:
            feature = parse_feature(path)
            for scenario in feature.scenarios:
                with (
                    self.subTest(feature=feature.name, scenario=scenario.name),
                    tempfile.TemporaryDirectory() as tmp,
                ):
                    context = ScenarioContext(self, str(Path(tmp) / "at.db"))
                    for text in scenario.steps:
                        run_step(context, text)


if __name__ == "__main__":
    unittest.main()
