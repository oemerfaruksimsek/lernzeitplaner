# Changelog

Format nach [Keep a Changelog](https://keepachangelog.com/de/1.1.0/), Versionen nach
[Semantic Versioning](https://semver.org/lang/de/).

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
