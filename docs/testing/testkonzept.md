# Testkonzept

## 1 Teststufen

Nach Kursbuch Kap. 8.4. Alle automatisierten Tests verwenden `unittest` aus der Standardbibliothek.

| Stufe | Ordner | Testobjekt | Abhängigkeiten | IDs |
|-------|--------|-----------|----------------|-----|
| Unit | `tests/unit/` | einzelne Klassen der Domäne und Uhr | keine | TC-01 – TC-05, TC-17, TC-17b, TC-18, TC-19 |
| Komponente | `tests/component/` | jeder Service als Ganzes, inklusive Domänenklassen | **Test-Doubles** statt Datenbank (`tests/doubles.py`), `FixedClock` | TC-06 – TC-16 |
| Integration | `tests/integration/` | Schnittstelle Services ↔ SQLite-Repositories | echte SQLite-Datenbank (In-Memory bzw. temporäre Datei) | TC-20 – TC-23 |
| System | `tests/system/` | das ganze System über die CLI (`main()` bzw. eigener Prozess), inklusive NFR | temporäre Datenbankdatei | TC-30 – TC-34 |
| Akzeptanz | `tests/acceptance/features/*.feature` | Akzeptanzkriterien der User Stories als Gherkin-Szenarien | temporäre Datenbankdatei, `FixedClock` | AT-01 – AT-07 (automatisiert), AT-08 (manuell) |

## 2 Testfallentwurf

| Technik | Quelle | Dokument |
|---------|--------|----------|
| Äquivalenzklassen, Grenzwertanalyse, Kombinationsstrategie | Spezifikation (Blackbox) | [testfallentwurf-blackbox.md](testfallentwurf-blackbox.md) |
| Kontrollflussgraph, Anweisungs- (C0) und Zweigüberdeckung (C1) | Code (Whitebox) | [testfallentwurf-whitebox.md](testfallentwurf-whitebox.md) |
| Exploratives Testen mit Test Charter | Erfahrung | [explorativer-test.md](explorativer-test.md) |
| Ableitung aus Akzeptanzkriterien (Given/When/Then) | User Stories | [akzeptanztests.md](akzeptanztests.md) |
| Statische QS: Review der Anforderungen, statische Codeanalyse, Code-Review-Checkliste | Artefakte ohne Ausführung | [statische-qs.md](statische-qs.md), [../requirements/10-validierung.md](../requirements/10-validierung.md) |

## 3 Testorakel und Testdaten
- Das **Testorakel** sind die detaillierten Anforderungen (REQ) und Akzeptanzkriterien (AC). Erwartete
  Werte sind von Hand nachgerechnet, z. B. AC-06.2: (20 h − 5 h) ÷ 10 Tage = 1,5 h/Tag.
- **Determinismus:** Das heutige Datum ist in allen Tests über `FixedClock(2027-01-10)` festgelegt
  (Strategy-Muster, ADR-04).
- **Isolation:** Jeder Test bekommt eigene Test-Doubles bzw. eine eigene temporäre Datenbank. Es gibt
  keine Reihenfolgeabhängigkeiten.

## 4 Ausführung

```bash
python -m unittest discover -s tests -t .            # alle Stufen
python -m unittest discover -s tests/component -t .  # nur eine Stufe
```

Ohne Installation vorher `PYTHONPATH=src` setzen. Die CI-Pipeline führt bei jedem Push und Pull
Request Linter und alle Tests aus.

## 5 Ende- und Abbruchkriterien
- **Ende:** Alle automatisierten Tests sind grün, `ruff` meldet 0 Befunde, die Anweisungsüberdeckung
  der Services liegt bei 100 %, AT-08 ist durchgeführt.
- **Fehler** werden als GitHub-Issue mit Label `bug` erfasst. Jeder behobene Fehler bekommt einen
  Regressionstest.
