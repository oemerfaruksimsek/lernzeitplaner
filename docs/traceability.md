# Traceability-Matrix

Traceability-Arten nach Kursbuch Kap. 2.9.1:
- **Pre-Traceability** (Abschnitt 1): Ziel → Epic → User Story → Anforderung (woher kommt eine
  Anforderung, warum gibt es sie?)
- **Post-Traceability** (Abschnitte 2 und 3): Anforderung → Architektur/Entwurf → Code → Test (wo ist
  sie umgesetzt und geprüft?)
- **Requirements-to-requirements** (Abschnitt 4): Abhängigkeiten zwischen Anforderungen

Code-Pfade beziehen sich auf `src/lernzeitplaner/`, Tests auf `tests/`.

## 1 Pre-Traceability

| Ziel | Epic | User Story | Detaillierte Anforderungen | Use Case |
|------|------|------------|----------------------------|----------|
| Z-1 | EP-01 | US-01 Module verwalten | REQ-01, REQ-02, REQ-03, REQ-04, REQ-05 | UC-01 |
| Z-1 | EP-01 | US-02 Prüfung erfassen | REQ-06, REQ-07 | UC-02 |
| Z-2 | EP-02 | US-03 Lerneinheit planen | REQ-08 | UC-03 |
| Z-2.1 | EP-02 | US-07 Überplanungswarnung | REQ-09 | UC-03 (include/extend) |
| Z-3, Z-5 | EP-02 | US-04 Gelernte Zeit erfassen | REQ-10, REQ-11 | UC-04 |
| Z-3.1 | EP-03 | US-05 Soll-Ist-Auswertung | REQ-12 | UC-05 |
| Z-3.2 | EP-03 | US-06 Prüfungsübersicht | REQ-13 | UC-05 |
| Z-4 | – | – | NFR-03 | – |
| Z-5 | – | – | NFR-02 | – |

## 2 Post-Traceability funktionaler Anforderungen

| REQ | Architektur / Entwurf | Code | Tests |
|-----|-----------------------|------|-------|
| REQ-01 Modul anlegen | ADR-01; `Module` «entity», `ModuleService` | `domain/models.py::Module`, `services/module_service.py::create_module`, `repository/sqlite.py::SqliteModuleRepository.add`, `cli/app.py::cmd_module_new` | TC-01, TC-20, AT-01.1 |
| REQ-02 Name leer/doppelt | Tabelle `module` (UNIQUE COLLATE NOCASE) | `Module.__post_init__`, `ModuleService.create_module`, `SqliteModuleRepository.get_by_name` | TC-01, TC-06, TC-06b, TC-23, AT-01.2, AT-01.3, AT-01.3b |
| REQ-03 ECTS 1–30 | Konstanten `MIN_ECTS`/`MAX_ECTS` | `Module.__post_init__` | TC-02 |
| REQ-04 Module auflisten | `ModuleRepository.list_all` | `ModuleService.list_modules`, `cli/app.py::cmd_module_list` | TC-07, TC-19, AT-01.1 |
| REQ-05 Modul löschen inkl. Daten | `ON DELETE CASCADE` (Datenmodell) | `ModuleService.delete_module`, `SqliteModuleRepository.delete`, `cmd_module_delete` | TC-07, TC-21, AT-01.4 |
| REQ-06 Prüfung erfassen | `Exam` «entity», `PlanningService`, Tabelle `exam` | `PlanningService.add_exam`, `SqliteExamRepository`, `cmd_exam_new` | TC-08, TC-20, AT-02.1 |
| REQ-07 Prüfung ablehnen | `Clock` (ADR-04), `exam.module_id UNIQUE` | `Exam.__post_init__`, `PlanningService.add_exam` | TC-04, TC-08, TC-09, TC-10, AT-02.2 – AT-02.5 |
| REQ-08 Lerneinheit planen | SD-01; `StudySession`, `SessionKind.PLANNED` | `PlanningService.plan_session`, `cmd_plan` | TC-03, TC-11, TC-11b, AT-03.1, AT-03.2a/b |
| REQ-09 Überplanungswarnung | SD-01; `PlanResult`, `DAILY_PLAN_LIMIT_MINUTES` | `PlanningService.plan_session`, `SqliteSessionRepository.planned_minutes_on` | TC-11, TC-20, AT-07.1, AT-07.2 |
| REQ-10 Lernzeit erfassen | AD-01 (UC-04), `SessionKind.DONE`, `Clock` | `PlanningService.log_session`, `cmd_log` | TC-03, TC-12, TC-13b, TC-22, AT-04.1 |
| REQ-11 Zukunftsdatum ablehnen | AD-01, CFG in Whitebox-Entwurf | `PlanningService.log_session` | TC-13, AT-04.2 |
| REQ-12 Soll-Ist-Auswertung | `ModuleProgress`, `ProgressService` | `ProgressService.module_progress`, `ModuleProgress.fulfillment_percent`, `cmd_progress` | TC-05, TC-14, TC-14b, TC-18, TC-22, AT-05.1, AT-05.2 |
| REQ-13 Prüfungsübersicht | SD-02; `ExamOverview`, CFG in Whitebox-Entwurf | `ProgressService.exam_overview`, `cmd_exams` | TC-15, TC-16, AT-06.1, AT-06.1b, AT-06.2, AT-06.3 |

## 3 Post-Traceability der Qualitätsanforderungen

| NFR | Szenario | Architekturentscheidung | Umsetzung | Nachweis |
|-----|----------|-------------------------|-----------|----------|
| NFR-01 Zeitverhalten | QS-5 | ADR-02 | SQL-`SUM`, Index `idx_session_module_kind` | TC-30 |
| NFR-02 Usability | QS-4 | ADR-03, ADR-01 | `build_parser()` (Hilfe), `main()` (zentrale Fehlerbehandlung), `Database` (`StorageError`) | TC-31, TC-32, TC-32b, TC-34, AT-08 |
| NFR-03 Vertraulichkeit | QS-3 | ADR-02 | nur `sqlite3`, Pfad über `--db`/`LZP_DB` | TC-33 |
| NFR-04 Wartbarkeit | QS-1, QS-2 | ADR-01, ADR-04 | ABCs in `repository/interfaces.py`, `services/clock.py`; ruff-Konfiguration | Komponententests mit Test-Doubles, ruff in CI |
| NFR-05 Portabilität | QS-6 | ADR-02, ADR-03, ADR-05 | `dependencies = []` in `pyproject.toml` | CI-Matrix, README |

## 4 Requirements-to-requirements

| Anforderung | hängt ab von | Grund |
|-------------|--------------|-------|
| REQ-02 bis REQ-05 | REQ-01 | betreffen angelegte Module |
| REQ-06, REQ-08, REQ-10 | REQ-01 | brauchen ein existierendes Modul |
| REQ-07 | REQ-06 | Prüfregeln für das Erfassen |
| REQ-09 | REQ-08 | Prüfung nach dem Planen |
| REQ-11 | REQ-10 | Prüfregel für das Erfassen |
| REQ-12 | REQ-06, REQ-08, REQ-10 | Ziel, Plan und Ist als Datenbasis |
| REQ-13 | REQ-06, REQ-10 | Prüfungstermin und gelernte Zeit |

## Rückwärts-Prüfung (Backward to requirements)
Jede Klasse im Code nennt in ihrem Docstring die Anforderung oder den Use Case, den sie umsetzt.
Jeder Test trägt eine TC- bzw. AT-ID. Es gibt keinen Service-Code ohne zugehörige Anforderung und
keine Anforderung ohne Test.
