# Testfallentwurf Whitebox: Kontrollflussgraph und Überdeckung

Für die beiden Methoden mit den meisten Verzweigungen wird der Kontrollflussgraph (CFG) erstellt.
Anschließend wird geprüft, welche Testfälle Anweisungsüberdeckung (C0) und Zweigüberdeckung (C1)
erreichen.

## 1 `PlanningService.log_session` (REQ-10, REQ-11)

```python
def log_session(self, module_id, minutes, day=None, note=""):
    today = self._clock.today()                    # n0
    if day is None:                                # n1 (Entscheidung)
        day = today                                # n2
    if day > today:                                # n3 (Entscheidung)
        raise ValidationError(...)                 # n4
    self._require_module(module_id)                # n5 (kann NotFoundError werfen)
    return self._sessions.add(StudySession(...))   # n6 (kann ValidationError werfen)
```

```mermaid
flowchart TD
    n0["n0: today = clock.today()"] --> n1{"n1: day is None?"}
    n1 -- wahr --> n2["n2: day = today"]
    n1 -- falsch --> n3
    n2 --> n3{"n3: day > today?"}
    n3 -- wahr --> n4["n4: raise ValidationError"]
    n3 -- falsch --> n5["n5: _require_module(...)"]
    n5 --> n6["n6: sessions.add(...)"]
    n4 --> e(("Ende"))
    n6 --> e
```

| Testfall | Eingabe | Pfad | Kanten |
|----------|---------|------|--------|
| TC-12 | `day=None` | n0 n1 n2 n3 n5 n6 | n1→n2 (wahr), n3→n5 (falsch) |
| TC-13 (heute) | `day=heute` | n0 n1 n3 n5 n6 | n1→n3 (falsch), n3→n5 |
| TC-13 (morgen) | `day=morgen` | n0 n1 n3 n4 | n3→n4 (wahr) |

- **C0 (Anweisungen):** TC-12 und TC-13 (morgen) führen alle Knoten n0–n6 aus → **100 %**.
- **C1 (Zweige):** Beide Entscheidungen werden je einmal wahr (TC-12 an n1, TC-13 morgen an n3) und
  einmal falsch (TC-13 heute an n1, TC-12 an n3) → **4/4 Kanten = 100 %**.
- Zusätzlich deckt TC-13b die Ausnahme in n5 ab (Modul unbekannt).

## 2 `ProgressService.exam_overview` (REQ-13)

```mermaid
flowchart TD
    a["a: today, upcoming = sorted(filter(exam_date >= today))"] --> b{"b: weitere Prüfung<br/>in upcoming?"}
    b -- ja --> c["c: module, done_hours,<br/>open_hours = max(0, Ziel - gelernt),<br/>days_left"]
    c --> d{"d: days_left > 0?"}
    d -- wahr --> e["e: hours_per_day = open / days_left"]
    d -- falsch --> f["f: hours_per_day = open"]
    e --> g["g: Zeile anhängen"]
    f --> g
    g --> b
    b -- nein --> h["h: return result"]
```

Die Filterbedingung in `a` (`exam_date >= today`) und `max(0, …)` in `c` sind weitere
Entscheidungen innerhalb eines Ausdrucks.

| Testfall | deckt ab |
|----------|----------|
| AT-01.4 (keine Prüfungen vorhanden) | b → h ohne Schleifendurchlauf |
| TC-15 a/b | d wahr; `max` einmal mit positivem (a), einmal mit negativem Wert (b) |
| TC-15 c/d | d falsch (Prüfung heute) |
| TC-16 | Filter in a: Prüfung vor heute fällt heraus; Schleife mehrfach durchlaufen; Sortierung |

- **C0:** 100 % (alle Knoten a–h)
- **C1:** Alle Kanten von b und d sind abgedeckt, auch die Schleife mit 0, 1 und mehreren
  Durchläufen. Die Bedingungen im Filter und in `max` werden jeweils wahr und falsch.

## 3 Gemessene Anweisungsüberdeckung

Gemessen mit dem Modul `trace` aus der Standardbibliothek. Es zählt ausgeführte Zeilen ohne
Fremdpaket:

```bash
PYTHONPATH=src python -m trace --count --missing --summary -C .trace \
    --ignore-dir="$(python -c 'import sys; print(sys.prefix)')" \
    --module unittest discover -s tests -t .
```

| Modul | Zeilen | Überdeckung (alle Tests) | nur Komponententests |
|-------|--------|--------------------------|----------------------|
| `services/planning_service.py` | 69 | 100 % | 100 % |
| `services/progress_service.py` | 53 | 100 % | 100 % |
| `services/module_service.py` | 19 | 100 % | 100 % |
| `services/clock.py` | 11 | 100 % | – |
| `domain/models.py` | 74 | 100 % | 100 % |
| `repository/sqlite.py` | 119 | 100 % | – |
| `cli/app.py` | 173 | 100 % | – |
| `bootstrap.py` | 26 | 100 % | – |

Anweisungsüberdeckung allein findet wenige Fehler (siehe Vorlesung). Sie zeigt hier vor allem,
dass es **keinen toten Code** gibt. Die eigentliche Fehlersuche leisten die Grenzwerttests und
die Zweigüberdeckung oben.
