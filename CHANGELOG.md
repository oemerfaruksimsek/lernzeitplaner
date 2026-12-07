# Changelog

Format nach [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), Versionen nach
[Semantic Versioning](https://semver.org/lang/de/).

## [1.0.0] – Abgabe
### Hinzugefügt
- Traceability-Matrix (Pre-, Post- und Requirements-to-requirements-Traceability)
- Dokumentation zu Evolution und Konfigurationsmanagement (CIs, Baselines, Branching, Definition of Done)
- CI-Pipeline (GitHub Actions) und Pull-Request-Vorlage
- Reflexion
### Geändert
- README: Anleitung durchgehend mit `python -m lernzeitplaner` (Befund aus AT-08)
- CI ohne macOS, weil GitHub keine Runner bereitstellte; Actions aktualisiert
### Behoben
- Ein `|` im Modulnamen verschiebt die Tabellenausgabe nicht mehr (#7, BUG-02).
- Sehr kleine Lernziele werden als „<0.1“ statt „0.0“ angezeigt (#8, BUG-03).
- Kein Stacktrace mehr, wenn sich die Datenbankdatei nicht öffnen lässt (#13, BUG-04). Gefunden im
  explorativen Test unter Windows.

## [0.9.0] – Qualitätssicherung
### Hinzugefügt
- Integrationstests mit SQLite (TC-20 bis TC-23), Systemtests inkl. NFR (TC-30 bis TC-33)
- Akzeptanztests als Gherkin-Szenarien (AT-01 bis AT-07) mit kleinem Runner auf Basis von unittest
- Testfallentwurf Blackbox (Äquivalenzklassen, Grenzwerte, Kombinationen) und Whitebox (CFG, C0/C1)
- Exploratives Testen, statische QS, Testbericht
### Behoben
- Modulnamen sind jetzt ohne Unterscheidung von Groß-/Kleinschreibung eindeutig (#6, BUG-01).
  REQ-02 und AC-01.3 wurden präzisiert.
### Bekannt
- `|` im Modulnamen verschiebt die Tabellenausgabe (#7).
- Lernziele unter 0,05 h werden als 0.0 angezeigt (#8).

## [0.3.0] – Implementierung
### Hinzugefügt
- Lauffähige CLI `lzp` mit allen Befehlen für REQ-01 bis REQ-13
- Schichten `domain`, `repository` (SQLite), `services`, `cli`; Composition Root `bootstrap.py`
- Unit- und Komponententests mit Test-Doubles (TC-01 bis TC-17)
- Coding-Standard (PEP 8/PEP 257, ruff) und README

## [0.2.0] – Architektur und Entwurf
### Hinzugefügt
- Architekturtreiber und Utility Tree, ADD, Stilvergleich, 4+1-Sichten
- Paket-, Komponenten- und Verteilungsdiagramm; ADR-01 bis ADR-05; vereinfachte ATAM
- Klassendiagramme, Sequenzdiagramme, Datenmodell, Entwurfsprinzipien und Strategy-Muster

## [0.1.0] – Anforderungen
### Hinzugefügt
- Einleitung, Systemkontext, Stakeholder, Zielbaum
- Epics, User Stories mit Akzeptanzkriterien, detaillierte Anforderungen REQ-01 bis REQ-13
- Use-Case-Diagramm, Use-Case-Templates, Aktivitäts- und Sequenzdiagramm
- Qualitätsanforderungen NFR-01 bis NFR-05, Randbedingungen, Annahmen
- Priorisierung mit Cumulative Voting, Validierung per Review
