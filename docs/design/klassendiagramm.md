# Klassendiagramm (logische Sicht)

UML-Notation nach Kursbuch Kap. 4.2: Sichtbarkeit `+` public, `-` private, `#` protected,
Attribute `name: Typ`, Operationen `name(parameter): Rückgabetyp`, Stereotypen «entity»,
«control», «boundary», «interface», «enumeration». In Python entspricht ein führender Unterstrich
(`_modules`) der Sichtbarkeit *protected* bzw. „nur intern“ (PEP 8).

## Fachklassen und Services

```mermaid
classDiagram
    direction LR

    class Module {
        <<entity>>
        +name: str
        +ects: int
        +id: int [0..1]
    }
    class Exam {
        <<entity>>
        +module_id: int
        +exam_date: date
        +target_hours: float
        +id: int [0..1]
    }
    class StudySession {
        <<entity>>
        +module_id: int
        +day: date
        +minutes: int
        +kind: SessionKind
        +note: str = ""
        +id: int [0..1]
    }
    class SessionKind {
        <<enumeration>>
        PLANNED
        DONE
    }
    class ModuleProgress {
        +module_name: str
        +target_hours: float [0..1]
        +planned_hours: float
        +done_hours: float
        +/fulfillment_percent: int [0..1]
    }
    class ExamOverview {
        +module_name: str
        +exam_date: date
        +days_left: int
        +open_hours: float
        +hours_per_day: float
    }

    class ModuleService {
        <<control>>
        #modules: ModuleRepository
        +create_module(name: str, ects: int) Module
        +list_modules() Module[*]
        +delete_module(module_id: int)
    }
    class PlanningService {
        <<control>>
        #modules: ModuleRepository
        #exams: ExamRepository
        #sessions: SessionRepository
        #clock: Clock
        +add_exam(module_id: int, exam_date: date, target_hours: float) Exam
        +plan_session(module_id: int, day: date, minutes: int) PlanResult
        +log_session(module_id: int, minutes: int, day: date, note: str) StudySession
        #require_module(module_id: int) Module
    }
    class PlanResult {
        +session: StudySession
        +warning: str [0..1]
    }
    class ProgressService {
        <<control>>
        #modules: ModuleRepository
        #exams: ExamRepository
        #sessions: SessionRepository
        #clock: Clock
        +module_progress() ModuleProgress[*]
        +exam_overview() ExamOverview[*]
        #hours(module_id: int, kind: SessionKind) float
    }

    Exam "0..1" --> "1" Module : prüft
    StudySession "*" --> "1" Module : gehört zu
    StudySession --> SessionKind
    PlanningService ..> PlanResult : «create»
    PlanResult --> "1" StudySession
    ProgressService ..> ModuleProgress : «create»
    ProgressService ..> ExamOverview : «create»
```

Die Multiplizitäten bilden die Annahme A-01 ab: Ein Modul hat höchstens eine Prüfung (`0..1`) und
beliebig viele Lerneinheiten (`*`). Die Beziehung ist als Assoziation über die `module_id`
umgesetzt. Eine Komposition (◆) wäre fachlich ebenso vertretbar, weil Prüfung und Lerneinheiten
mit dem Modul gelöscht werden (REQ-05). Den Lebenszyklus sichert hier aber die Datenbank
(`ON DELETE CASCADE`), nicht das Objekt `Module`. Deshalb wird die Beziehung als Assoziation
modelliert. `/fulfillment_percent` ist ein **abgeleitetes Attribut**, berechnet aus `done_hours`
und `target_hours`.

## Schnittstellen und Realisierungen (Dependency Inversion)

```mermaid
classDiagram
    direction TB

    class ModuleRepository {
        <<interface>>
        +add(module: Module) Module
        +get(module_id: int) Module [0..1]
        +get_by_name(name: str) Module [0..1]
        +list_all() Module[*]
        +delete(module_id: int) bool
    }
    class ExamRepository {
        <<interface>>
        +add(exam: Exam) Exam
        +get_by_module(module_id: int) Exam [0..1]
        +list_all() Exam[*]
    }
    class SessionRepository {
        <<interface>>
        +add(session: StudySession) StudySession
        +sum_minutes(module_id: int, kind: SessionKind) int
        +planned_minutes_on(day: date) int
    }
    class Clock {
        <<interface>>
        +today() date
    }
    class SystemClock
    class Database {
        +connection: Connection «readOnly»
        +close()
    }
    class SqliteModuleRepository
    class SqliteExamRepository
    class SqliteSessionRepository
    class ModuleService {
        <<control>>
    }
    class PlanningService {
        <<control>>
    }
    class ProgressService {
        <<control>>
    }
    class CliApp {
        <<boundary>>
        +main(argv: str[*], clock: Clock) int
        +build_parser() ArgumentParser
    }
    class Services {
        +database: Database
        +modules: ModuleService
        +planning: PlanningService
        +progress: ProgressService
    }

    SqliteModuleRepository ..|> ModuleRepository
    SqliteExamRepository ..|> ExamRepository
    SqliteSessionRepository ..|> SessionRepository
    SystemClock ..|> Clock
    SqliteModuleRepository --> "1" Database
    SqliteExamRepository --> "1" Database
    SqliteSessionRepository --> "1" Database

    ModuleService --> "1" ModuleRepository
    PlanningService --> "1" ModuleRepository
    PlanningService --> "1" ExamRepository
    PlanningService --> "1" SessionRepository
    PlanningService --> "1" Clock
    ProgressService --> "1" ModuleRepository
    ProgressService --> "1" ExamRepository
    ProgressService --> "1" SessionRepository
    ProgressService --> "1" Clock

    Services o-- "1" ModuleService
    Services o-- "1" PlanningService
    Services o-- "1" ProgressService
    Services o-- "1" Database
    CliApp ..> Services : «use»
```

Die Services hängen nur von den Schnittstellen ab (gerichtete Assoziationen zu «interface»). Die
SQLite-Klassen realisieren sie (gestrichelte Linie mit leerer Pfeilspitze). Python bildet die
Schnittstellen als abstrakte Basisklassen nach (`abc.ABC`, ADR-04). `CliApp` steht für das Modul
`cli/app.py`, das aus Funktionen besteht.

## Fehlerklassen (Generalisierung)

```mermaid
classDiagram
    class Exception
    class LernzeitplanerError
    class ValidationError
    class NotFoundError
    class ConflictError
    class StorageError
    Exception <|-- LernzeitplanerError
    LernzeitplanerError <|-- ValidationError
    LernzeitplanerError <|-- NotFoundError
    LernzeitplanerError <|-- ConflictError
    LernzeitplanerError <|-- StorageError
```

Die CLI fängt ausschließlich `LernzeitplanerError` ab. Dank der Generalisierung genügt dafür ein
`except`-Zweig für alle fachlichen Fehler (Liskov-Substitutionsprinzip).
