# Lernzeitplaner

Kommandozeilen-Werkzeug für Studierende: Module und Prüfungen erfassen, Lernzeit planen und die
tatsächlich gelernte Zeit gegenüberstellen.

Software Engineering Projektaufgabe, WS 2026/27, HS Flensburg – Ömer-Faruk Simsek

## Installation

Voraussetzung: **Python 3.10 oder neuer**. Weitere Pakete werden nicht benötigt.

```bash
git clone <REPO-URL> lernzeitplaner && cd lernzeitplaner
python -m pip install -e .        # stellt den Befehl lzp bereit
```

## Bedienung in 5 Schritten

```bash
lzp modul-neu "Software Engineering" --ects 5   # 1. Modul anlegen (bekommt ID 1)
lzp pruefung-neu 1 2027-02-10 --stunden 30      # 2. Prüfung + Lernziel erfassen
lzp planen 1 2027-01-20 90                      # 3. Lernzeit einplanen (Minuten)
lzp lernen 1 60 --notiz "UML-Diagramme"         # 4. Gelernte Zeit erfassen (heute)
lzp auswertung                                  # 5. Soll-Ist-Vergleich ansehen
```

| Weitere Befehle | Zweck |
|-----------------|-------|
| `lzp pruefungen` | Anstehende Prüfungen mit Resttagen und nötigen Stunden pro Tag |
| `lzp module` | Alle Module anzeigen |
| `lzp modul-loeschen <id>` | Modul samt Prüfung und Lerneinheiten löschen |
| `lzp <befehl> --help` | Hilfe zu jedem Befehl |

Die Daten liegen lokal in `~/.lernzeitplaner.db`. Einen anderen Speicherort legen `--db pfad.db` oder
die Umgebungsvariable `LZP_DB` fest. Ohne Installation funktioniert auch
`PYTHONPATH=src python -m lernzeitplaner …`.

## Entwicklung

```bash
python -m pip install -e ".[dev]"            # ruff (Linter/Formatierer)
python -m unittest discover -s tests -t .    # alle Tests: Unit bis Akzeptanz
ruff check . && ruff format --check .        # Coding-Standard prüfen
```

## Dokumentation

| Artefakt | Ort |
|----------|-----|
| Anforderungen | [docs/requirements/](docs/requirements/README.md) |
| Architektur | [docs/architecture/](docs/architecture/README.md) |
| Detailentwurf | [docs/design/](docs/design/README.md) |
| Implementierung (Coding-Standard) | [docs/implementation/coding-standard.md](docs/implementation/coding-standard.md), Code in [src/](src/) |
| Tests | [docs/testing/](docs/testing/testkonzept.md), Code in [tests/](tests/) |
