"""Minimaler Gherkin-Runner auf Basis von unittest.

Das Kursbuch führt Akzeptanztests als Gherkin-Szenarien (.feature) aus,
z. B. mit behave. Um ohne Fremdpakete auszukommen (NFR-05), liest dieser
Runner die deutschen Schlüsselwörter ``Funktionalität``, ``Szenario``,
``Angenommen``, ``Wenn``, ``Dann`` und ``Und`` und ordnet jeden Schritt
per regulärem Ausdruck einer Python-Funktion (Step Definition) zu.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

STEP_KEYWORDS = ("Angenommen", "Wenn", "Dann", "Und")
_steps: list[tuple[re.Pattern[str], Callable[..., None]]] = []


def step(pattern: str) -> Callable:
    """Registriert eine Step Definition für einen Schritt-Text."""

    def register(function: Callable[..., None]) -> Callable[..., None]:
        _steps.append((re.compile(f"^{pattern}$"), function))
        return function

    return register


@dataclass
class Scenario:
    name: str
    steps: list[str] = field(default_factory=list)


@dataclass
class Feature:
    name: str
    scenarios: list[Scenario] = field(default_factory=list)


def parse_feature(path: Path) -> Feature:
    """Liest eine .feature-Datei (Kommentare mit # werden ignoriert)."""
    feature = Feature(name=path.stem)
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("Funktionalität:"):
            feature.name = line.split(":", 1)[1].strip()
        elif line.startswith("Szenario:"):
            name = line.split(":", 1)[1].strip()
            feature.scenarios.append(Scenario(name))
        elif line.startswith(STEP_KEYWORDS):
            text = line.split(" ", 1)[1]
            feature.scenarios[-1].steps.append(text)
    return feature


def run_step(context: object, text: str) -> None:
    """Führt den Schritt aus, dessen Muster auf ``text`` passt."""
    for pattern, function in _steps:
        match = pattern.match(text)
        if match:
            function(context, *match.groups())
            return
    raise LookupError(f"Keine Step Definition für: {text!r}")
