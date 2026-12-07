# Datenmodell

## ER-Diagramm

```mermaid
erDiagram
    MODULE ||--o| EXAM : "hat höchstens eine"
    MODULE ||--o{ STUDY_SESSION : "hat beliebig viele"

    MODULE {
        INTEGER id PK
        TEXT name UK "nicht leer, eindeutig"
        INTEGER ects "1 bis 30"
    }
    EXAM {
        INTEGER id PK
        INTEGER module_id FK "UNIQUE, ON DELETE CASCADE"
        TEXT exam_date "ISO 8601"
        REAL target_hours "größer 0"
    }
    STUDY_SESSION {
        INTEGER id PK
        INTEGER module_id FK "ON DELETE CASCADE"
        TEXT day "ISO 8601"
        INTEGER minutes "1 bis 720"
        TEXT kind "geplant oder erledigt"
        TEXT note "optional"
    }
```

## Relationales Schema (SQLite, `repository/sqlite.py`)

```sql
CREATE TABLE IF NOT EXISTS module (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT    NOT NULL UNIQUE COLLATE NOCASE
                  CHECK (length(trim(name)) > 0),
    ects  INTEGER NOT NULL CHECK (ects BETWEEN 1 AND 30)
);
CREATE TABLE IF NOT EXISTS exam (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    module_id    INTEGER NOT NULL UNIQUE
                 REFERENCES module(id) ON DELETE CASCADE,
    exam_date    TEXT    NOT NULL,
    target_hours REAL    NOT NULL CHECK (target_hours > 0)
);
CREATE TABLE IF NOT EXISTS study_session (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    module_id  INTEGER NOT NULL
               REFERENCES module(id) ON DELETE CASCADE,
    day        TEXT    NOT NULL,
    minutes    INTEGER NOT NULL CHECK (minutes BETWEEN 1 AND 720),
    kind       TEXT    NOT NULL CHECK (kind IN ('geplant', 'erledigt')),
    note       TEXT    NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_session_module_kind
    ON study_session(module_id, kind);
CREATE INDEX IF NOT EXISTS idx_session_day ON study_session(day);
```

## Entwurfsentscheidungen
- **Eine Tabelle für geplante und erledigte Einheiten**, unterschieden durch `kind`. Beide haben
  dieselben Attribute (DRY). Summen braucht es nur über einen Index (NFR-01).
- **`exam.module_id` ist `UNIQUE`**: Die Datenbank sichert die Annahme A-01 (höchstens eine
  Prüfung je Modul) zusätzlich zum Code ab.
- **Datumswerte als ISO-Text** (`JJJJ-MM-TT`): Sie lassen sich lexikographisch sortieren und von
  Menschen lesen. Im Code werden sie als `date` behandelt. So wird der Code Smell *Primitive
  Obsession* (Datum als String) vermieden.
- **Regeln doppelt abgesichert**: Im Code gibt es verständliche Fehlermeldungen, in der Datenbank
  `CHECK` und `UNIQUE` für die Integrität, auch wenn die Datei von außen geändert wird.

- **`COLLATE NOCASE`** beim Modulnamen: Eindeutigkeit ohne Unterscheidung der Groß- und
  Kleinschreibung (REQ-02, Korrektur zu BUG-01). Einschränkung: SQLite behandelt so nur
  ASCII-Buchstaben, „Ä“ und „ä“ gelten weiterhin als verschieden.
