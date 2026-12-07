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

Jeder Befehl beginnt mit **`python -m lernzeitplaner`**. Diese Schreibweise funktioniert auf jedem
Betriebssystem. Den ganzen Befehl einschließlich dieses Anfangs kopieren:

```bash
python -m lernzeitplaner modul-neu "Software Engineering" --ects 5   # 1. Modul anlegen (ID 1)
python -m lernzeitplaner pruefung-neu 1 2027-02-10 --stunden 30      # 2. Prüfung + Lernziel
python -m lernzeitplaner planen 1 2027-01-20 90                      # 3. Lernzeit einplanen (Minuten)
python -m lernzeitplaner lernen 1 60 --notiz "UML-Diagramme"         # 4. Gelernte Zeit erfassen
python -m lernzeitplaner auswertung                                  # 5. Soll-Ist-Vergleich
```

Nach Schritt 5 erscheint eine Tabelle, z. B.:

```
Modul                | Ziel (h) | geplant (h) | gelernt (h) | Erfüllt
Software Engineering | 30.0     | 1.5         | 1.0         | 3 %
```

**Kurzform:** Nach `pip install -e .` gibt es auf vielen Systemen den Befehl `lzp`, z. B.
`lzp auswertung`. Unter Windows wird er oft nicht gefunden (Ordner `Scripts` fehlt im PATH). Dann
die lange Form oben verwenden. **Nur `python modul-neu …` ohne `-m lernzeitplaner` funktioniert
nicht.**

| Weitere Befehle | Zweck |
|-----------------|-------|
| `lzp pruefungen` | Anstehende Prüfungen mit Resttagen und nötigen Stunden pro Tag |
| `lzp module` | Alle Module anzeigen |
| `lzp modul-loeschen <id>` | Modul samt Prüfung und Lerneinheiten löschen |
| `lzp <befehl> --help` | Hilfe zu jedem Befehl |

(Unter Windows jeweils `python -m lernzeitplaner` statt `lzp`.)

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
| Evolution und Konfigurationsmanagement | [docs/konfigurationsmanagement.md](docs/konfigurationsmanagement.md), [CHANGELOG.md](CHANGELOG.md) |
| Traceability-Matrix | [docs/traceability.md](docs/traceability.md) |
| Reflexion | [docs/reflexion.md](docs/reflexion.md) |
**Änderungsanforderung:** Laut Mitteilung von Prof. Petersen vom 01.12.2026 wurden keine
Änderungsanforderungen gestellt. Sie sind auch nicht Teil der Bewertung. Deshalb gibt es keine
`change-request.md`. Die Änderung einer Anforderung über alle Artefakte zeigt stattdessen BUG-01
(REQ-02, siehe [docs/requirements/10-validierung.md](docs/requirements/10-validierung.md)).

## Abgabe-Checkliste
- [x] Alle Artefakte in der empfohlenen Struktur
- [x] Jede Anforderung hat eine ID und ist bis zum Test verfolgbar
- [x] Die Software startet mit den Schritten aus diesem README
- [x] Alle automatisierten Tests laufen durch; alle gefundenen Fehler sind als Issues dokumentiert und behoben (#6, #7, #8, #13)
- [x] Tags v0.1, v0.2, v0.3, v0.9 und v1.0 existieren
- [x] Änderungsanforderung: entfällt (siehe oben)
- [x] reflexion.md und ki-nutzung.md vorhanden (`docs/anhang/ki-nutzung.md`)
- [ ] Repository-Link in Moodle eingereicht
