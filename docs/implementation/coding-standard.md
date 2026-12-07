# Coding-Standard und Implementierungsrichtlinien

Der Standard folgt Kapitel 5 des Kursbuchs. Geprüft wird er automatisch mit **ruff** (Konfiguration
in `pyproject.toml`), lokal und in der CI-Pipeline (`.github/workflows/ci.yml`).

## 1 Formatierung (PEP 8)

| Regel | Festlegung | Prüfung |
|-------|------------|---------|
| Zeilenlänge Code | max. **79 Zeichen** | ruff `E501` |
| Zeilenlänge Kommentare und Docstrings | max. **72 Zeichen** | ruff `W505` |
| Einrückung | 4 Leerzeichen | ruff format |
| Imports | einer pro Zeile bzw. gruppiert und sortiert (Standardbibliothek, Fremdpakete, eigenes Paket) | ruff `I` |
| Formatierung | einheitlich mit `ruff format` | `ruff format --check` |

## 2 Namenskonventionen

| Element | Schreibweise | Beispiel |
|---------|--------------|----------|
| Module und Pakete | snake_case | `planning_service.py` |
| Klassen | PascalCase, Substantiv im Singular, fachlicher Begriff | `StudySession`, `ProgressService` |
| Methoden und Funktionen | snake_case, Verb + Objekt | `create_module`, `sum_minutes`, `log_session` |
| Variablen | snake_case, beschreibend, Einheit im Namen bei Zahlen | `target_hours`, `planned_total`, `days_left` |
| Konstanten | UPPER_SNAKE_CASE statt magischer Zahlen | `DAILY_PLAN_LIMIT_MINUTES = 480` |
| Wahrheitswerte | Präfix `is_`/`has_` bzw. sprechende Prüfmethoden | `exists()` |
| Interne Attribute | ein führender Unterstrich (protected/intern nach PEP 8) | `self._modules` |

**Sprache:** Bezeichner sind englisch, weil sie zu Python und der Standardbibliothek passen.
Ausgaben an Nutzerinnen, Docstrings und Kommentare sind deutsch, weil Zielgruppe und
Dokumentation deutsch sind. CLI-Befehle sind deutsch (`pruefung-neu`), damit sie zur Zielgruppe
passen.

## 3 Kommentare (Kursbuch 5.2)

| Art | Verwendung im Projekt |
|-----|-----------------------|
| **Modulkommentar** | Jede Quelldatei beginnt mit einem Docstring: Kurzbeschreibung (PEP 257) sowie `Module`, `Description`, `Author`, `Created on`. |
| **Docstring** | Jede öffentliche Klasse und Methode: Zweck, dann bei Bedarf `Parameters:`, `Returns:`, `Raises:` als Aufzählung (Stil des Kursbuchs, PEP 257). |
| **Blockkommentar** | Erklärt ein *Warum*, z. B. warum `main()` bewusst nur `LernzeitplanerError` abfängt. |
| **Inline-Kommentar** | Sparsam, z. B. an Konstanten mit Verweis auf die Anforderung (`# 8 Stunden, Annahme A-04 / REQ-09`) |

Kommentare erklären das *Warum*, nicht das *Was*. Verständliche Namen machen Was-Kommentare
überflüssig.

## 4 Objektorientierte Umsetzung

- **Schnittstellen** als abstrakte Basisklassen (`abc.ABC`, `@abstractmethod`), wie im Kursbuch
  Kap. 5.1.5 (ADR-04)
- **Komposition vor Vererbung:** Services *haben* Repositories (Aggregation über den Konstruktor),
  statt von ihnen zu erben. Vererbung gibt es nur für echte ist-ein-Beziehungen
  (Fehlerhierarchie, Realisierung der ABCs).
- **Unveränderliche Fachobjekte** (`@dataclass(frozen=True)`) verhindern den Smell *Mutable Data*.
- **Kapselung:** Abhängigkeiten werden nur intern verwendet. Die Datenbankverbindung ist über eine
  Property nur lesbar.

## 5 Selbstprüfung auf Code Smells

Vor dem Release v0.3 wurde der Code anhand der Smell-Liste der Vorlesung geprüft.

| Smell | Ergebnis | Maßnahme |
|-------|----------|----------|
| Magic Numbers | Grenzwerte 480, 720, 1, 30, 60 | als benannte Konstanten in `domain/models.py` |
| Primitive Obsession (Datum als String) | Datumswerte sind im Code immer `date`. Text gibt es nur an der Systemgrenze (CLI, Datenbank). | `parse_date()`, `date.fromisoformat` |
| Duplicated Code | Stundenumrechnung wurde zweimal benötigt. | Hilfsmethode `ProgressService._hours()` |
| Long Method | `build_parser()` ist lang (ein Block je Befehl), aber gleichförmig und ohne Verzweigungen | bewusst akzeptiert; Aufteilung würde die Übersicht verschlechtern |
| Large Class / Divergent Change | keine: drei kleine Services mit je einem Zweck | – |
| Speculative Generality | `FixedClock` gehört nur in die Tests. | nach `tests/doubles.py` verschoben |
| Data Class | Die Domänenklassen sind überwiegend Daten, enthalten aber ihre Validierung bzw. abgeleitete Werte (`fulfillment_percent`). | akzeptiert |
| Dead Code | Anweisungsüberdeckung 100 % (siehe Testbericht), also kein unerreichter Code | – |

## 6 Werkzeuge

```bash
python -m pip install -e ".[dev]"      # installiert ruff
ruff check .                           # Linter (PEP 8, Pyflakes, Docstrings, Imports …)
ruff format --check .                  # Formatierung
```
