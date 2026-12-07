# Evolution und Konfigurationsmanagement

Konfigurationsmanagement (KM) umfasst nach Vorlesung die Aktivitäten **Select, Control, Audit und
Report** und wird hier mit Git und GitHub umgesetzt.

## 1 Select: Konfigurationselemente (CIs)

| Art | Konfigurationselemente |
|-----|------------------------|
| Anforderungen | `docs/requirements/*.md` |
| Architektur und Entwurf | `docs/architecture/**`, `docs/design/*.md`, Diagrammquellen `*.dot` |
| Code | `src/lernzeitplaner/**` |
| Tests | `tests/**` inkl. `*.feature`, Testdokumentation `docs/testing/*.md` |
| Umgebung und Build | `pyproject.toml` (Version, Linter-Regeln), `.github/workflows/ci.yml` |
| Projektdokumente | `README.md`, `CHANGELOG.md`, `docs/traceability.md`, `docs/reflexion.md`, `docs/ki-nutzung.md` |

**Keine CIs** (in `.gitignore`): generierte Dateien wie `__pycache__/`, Datenbankdateien `*.db`,
Trace-Ausgaben `.trace/`. Die SVG-Diagramme werden aus den `.dot`-Quellen erzeugt, aber trotzdem
versioniert, weil GitHub sie direkt anzeigt.

## 2 Baselines (Releases)
Jede Baseline ist ein Git-Tag mit GitHub-Release. Gewertet wird `v1.0`.

| Tag | Meilenstein (Wochenplan) | Inhalt der Baseline | Issue |
|-----|--------------------------|---------------------|-------|
| v0.1 | Requirements (Woche 2–3) | Anforderungsdokument vollständig und reviewt | #1 |
| v0.2 | Architektur und Design (Woche 4–6) | Architektur, ADRs, Detailentwurf | #2 |
| v0.3 | Implementierung (Woche 7) | lauffähige CLI, Unit- und Komponententests, Coding-Standard | #3 |
| v0.9 | Qualitätssicherung (Woche 8–9) | Integrations-, System- und Akzeptanztests, Testentwurf, Review, Behebung BUG-01 | #4 |
| v1.0 | Abgabe (Woche 13) | Traceability, KM-Doku, Reflexion, KI-Offenlegung | #5 |

Versionsnummern folgen Semantic Versioning (`MAJOR.MINOR.PATCH`) und stehen auch in
`pyproject.toml` und `lernzeitplaner.__version__`.

## 3 Control: Branches, Commits, Pull Requests

**Branching-Strategie:** `main` enthält nur geprüfte Stände. Gearbeitet wird in kurzlebigen Branches,
die per Pull Request mit einem Merge-Commit integriert werden.

| Branch-Typ | Schema | Beispiel |
|------------|--------|----------|
| Feature | `feature/<issue>-<thema>` | `feature/3-implementierung` |
| Bugfix | `bugfix/<issue>-<thema>` | `bugfix/6-modulname-schreibweise` |

**Commit-Nachrichten:** kurz, im **Imperativ**, eine logische Änderung pro Commit, mit Issue-Bezug
(`#3`). Ein schließender Commit oder Pull Request enthält `Closes #<nr>`.
Beispiel: `Behebe doppelte Modulnamen bei anderer Schreibweise (Closes #6)`.

**Pull Requests** referenzieren ihr Issue und erfüllen die Definition of Done (Vorlage in
`.github/pull_request_template.md`).

### Definition of Done
Ein Issue ist erledigt, wenn …
1. die betroffenen Artefakte mit IDs aktualisiert und in der Traceability-Matrix verknüpft sind,
2. neue Funktionen bzw. Korrekturen durch Tests abgesichert sind (Bugfix: Regressionstest),
3. alle Tests und `ruff` in der CI grün sind,
4. der CHANGELOG ergänzt ist.

## 4 Audit
- **Automatisiert:** Die CI-Pipeline prüft bei jedem Push und Pull Request Linter und alle Teststufen
  auf drei Betriebssystemen.
- **Manuell:** Review der Anforderungen (v0.1), Code-Review mit Checkliste (v0.3), explorativer
  Test (v0.9), Abgabe-Checkliste der Aufgabenstellung (v1.0, siehe README).

## 5 Report
- `CHANGELOG.md`: Änderungen je Baseline
- `git log --oneline --graph`: Verlauf mit Branches und Merges
- GitHub Issues und das Projekt-Board: Status der Arbeitspakete und Fehler
- [testing/testbericht.md](testing/testbericht.md): Teststatus und offene Fehler
