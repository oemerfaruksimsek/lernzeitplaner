# Statische Qualitätssicherung

Statische QS prüft Artefakte, ohne sie auszuführen. Sie findet Defekte direkt an ihrer Stelle.

## 1 Review der Anforderungen
Checklistenbasiertes Review (für Anforderungen besser geeignet als perspektivenbasiertes Lesen).
Befunde F-1 bis F-6: siehe [../requirements/10-validierung.md](../requirements/10-validierung.md).

## 2 Statische Codeanalyse mit ruff
`ruff` prüft PEP 8, Pyflakes (z. B. undefinierte Namen, ungenutzte Importe), Docstrings (PEP 257),
Import-Reihenfolge, Namenskonventionen, typische Fehlerquellen (flake8-bugbear) und
Vereinfachungen. Die Regeln sind in `pyproject.toml` konfiguriert. Jede Warnung wurde bewertet,
bevor eine Maßnahme festgelegt wurde.

| Regel | Befund während der Entwicklung | Bewertung | Maßnahme |
|-------|--------------------------------|-----------|----------|
| `D205`/`D400` | Modulkommentare im Format des Kursbuchs (`Module:`, `Description:` …) haben keine Kurzbeschreibung als erste Zeile. | berechtigt (PEP 257) | Kurzbeschreibung vorangestellt, Felder des Kursbuchs beibehalten |
| `W505` | Kommentarzeilen länger als 72 Zeichen | berechtigt (PEP 8) | gekürzt |
| `B905` | `zip()` ohne `strict=` in `print_table` | berechtigt: Ungleich lange Zeilen würden still abgeschnitten. | `strict=True` |
| `SIM117` | verschachtelte `with`-Blöcke in Tests | Lesbarkeit | zusammengefasst |
| `D401` | Docstring soll im Imperativ beginnen. | **False Positive**: Die Regel prüft englische Grammatik, die Docstrings sind deutsch. | Regel in `pyproject.toml` deaktiviert, mit Begründung im Kommentar |

**Ergebnis:** `ruff check .` → *All checks passed*, `ruff format --check .` → alle Dateien
formatiert. Die CI-Pipeline prüft beides bei jedem Push.

## 3 Code-Review mit Checkliste
Informelles Review vor dem Release v0.3, Timebox 45 Minuten. Checkliste nach Vorlesung QS I,
ergänzt um Punkte aus der Architektur:

| Prüffrage | Ergebnis |
|-----------|----------|
| Folgt der Code PEP 8 und hat jede öffentliche Klasse/Methode einen Docstring? | ✅ ruff |
| Ist jede Variable vor der ersten Nutzung initialisiert? | ✅ |
| Werden Ressourcen (Dateien, Verbindungen) sicher freigegeben? | ✅ `finally: database.close()` in `main()`; Transaktionen mit `with connection:` |
| Werden konkrete statt nackter `except`-Blöcke verwendet? | ✅ nur `except LernzeitplanerError` bzw. `except ValueError` |
| Gibt es Sicherheitslücken, z. B. SQL-Injection oder hartkodierte Passwörter? | ✅ ausschließlich parametrisierte Abfragen (`?`), keine Zugangsdaten |
| Wird die strikte Schichtung eingehalten (kein SQL außerhalb von `repository/`, keine CLI-Importe in Services)? | ✅ geprüft per `grep` nach `sqlite3` und `cli` in `services/` |
| Gibt es magische Zahlen? | ✅ als Konstanten (siehe Coding-Standard, Abschnitt 5) |
| Ist jede Anforderung im Code auffindbar (REQ-ID im Docstring)? | ✅ Grundlage der Traceability-Matrix |
