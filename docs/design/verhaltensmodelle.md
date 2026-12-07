# Verhaltensmodelle (Detailentwurf)

Sequenzdiagramme für zwei zentrale Use Cases. Objekte werden wie im Kursbuch als `:Klasse`
benannt. Synchrone Aufrufe sind als durchgezogener Pfeil gezeichnet, Antworten gestrichelt.

## SD-01 Lerneinheit planen mit Überplanungsprüfung (UC-03; REQ-08, REQ-09)

```mermaid
sequenceDiagram
    title sd Lerneinheit planen
    actor S as :Studierende
    participant CLI as :cli.app
    participant PS as :PlanningService
    participant MR as :SqliteModuleRepository
    participant SR as :SqliteSessionRepository

    S->>CLI: lzp planen 1 2027-01-20 90
    CLI->>CLI: parse_date("2027-01-20")
    CLI->>PS: plan_session(1, 2027-01-20, 90)
    PS->>MR: get(1)
    alt Modul nicht vorhanden
        MR-->>PS: None
        PS-->>CLI: raise NotFoundError
        CLI-->>S: "Fehler: Modul 1 nicht gefunden." (Exit-Code 1)
    else Modul vorhanden
        MR-->>PS: module
        PS->>PS: StudySession(..., PLANNED) prüft 1..720 min
        PS->>SR: add(session)
        SR-->>PS: session (mit id)
        PS->>SR: planned_minutes_on(2027-01-20)
        SR-->>PS: 510
        opt planned_total > 480
            PS->>PS: warning erzeugen
        end
        PS-->>CLI: PlanResult(session, warning)
        CLI-->>S: "Lerneinheit geplant: …"
        opt warning vorhanden
            CLI-->>S: "Warnung: Für 2027-01-20 sind 8.5 h geplant …"
        end
    end
```

## SD-02 Prüfungsübersicht anzeigen (UC-05; REQ-13)

```mermaid
sequenceDiagram
    title sd Prüfungsübersicht
    actor S as :Studierende
    participant CLI as :cli.app
    participant PRS as :ProgressService
    participant C as :SystemClock
    participant ER as :SqliteExamRepository
    participant MR as :SqliteModuleRepository
    participant SR as :SqliteSessionRepository

    S->>CLI: lzp pruefungen
    CLI->>PRS: exam_overview()
    PRS->>C: today()
    C-->>PRS: heute
    PRS->>ER: list_all()
    ER-->>PRS: exams
    PRS->>PRS: filtern (exam_date >= heute), sortieren nach Datum
    loop für jede anstehende Prüfung
        PRS->>MR: get(exam.module_id)
        MR-->>PRS: module
        PRS->>SR: sum_minutes(module_id, DONE)
        SR-->>PRS: Minuten
        PRS->>PRS: open_hours = max(0, Ziel - gelernt)
        alt days_left > 0
            PRS->>PRS: hours_per_day = open_hours / days_left
        else Prüfung heute
            PRS->>PRS: hours_per_day = open_hours
        end
    end
    PRS-->>CLI: ExamOverview[*]
    alt Liste leer
        CLI-->>S: "Keine anstehenden Prüfungen."
    else
        CLI-->>S: Tabelle Modul | Datum | Resttage | offen (h) | h/Tag
    end
```

## Zustandsübergänge
Die Fachobjekte sind unveränderlich (`frozen`). Eine Lerneinheit wechselt **nicht** von „geplant“
zu „erledigt“. Stattdessen wird eine neue erledigte Einheit erfasst. Das hält das Modell einfach.
Planung und Ist-Erfassung bleiben getrennt nachvollziehbar (REQ-12 zeigt beide Summen). Ein
Zustandsdiagramm ist daher nicht nötig.
