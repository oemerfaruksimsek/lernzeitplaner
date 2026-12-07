# Entwurfsprinzipien und Entwurfsmuster

## 1 Bewertung des Entwurfs Prinzip für Prinzip

Vorgehen wie in der Vorlesung („Bewerten heißt: den Entwurf Prinzip für Prinzip prüfen“).

| Prinzip | Befund im Entwurf | Umsetzung |
|---------|-------------------|-----------|
| **Modularität** | Das System ist in vier Pakete mit klarer Funktion zerlegt (`domain`, `repository`, `services`, `cli`). | Paketdiagramm, ADR-01 |
| **Abstraktion** | Datenzugriff und Uhr sind hinter Schnittstellen verborgen. Die Services kennen nur `add`, `get`, `sum_minutes`, `today` …, keine Tabellen. | `repository/interfaces.py`, `services/clock.py` |
| **Separation of Concerns** | Validierung von Einzelwerten liegt in den Domänenklassen, Regeln mit Datumsbezug in den Services, Formatierung und Fehlermeldungen in der CLI, SQL im Repository. | Klassendiagramm |
| **Information Hiding** | SQL steht ausschließlich in `repository/sqlite.py`. Abhängigkeiten der Services sind intern (`_modules`). `Database` kapselt das Öffnen der Verbindung und das Schema. | Code |
| **Hohe Kohäsion** | Ein Service je fachlichem Bereich: Stammdaten (`ModuleService`), Erfassen (`PlanningService`), Auswerten (`ProgressService`). | Klassendiagramm |
| **Lose Kopplung** | Die Services hängen von abstrakten Basisklassen ab. Konkrete Klassen verbindet nur `bootstrap.py`. | ADR-04 |
| **DRY** | Grenzwerte stehen als Konstanten an einer Stelle (`MAX_SESSION_MINUTES`, `DAILY_PLAN_LIMIT_MINUTES`). Die Stundenumrechnung gibt es einmal (`ProgressService._hours`). Geplante und erledigte Einheiten teilen sich eine Klasse. | `domain/models.py` |
| **KISS / YAGNI** | Keine Vererbungshierarchie für Lerneinheiten (nur ein `kind`-Feld), keine Konfigurationsdateien, keine Plugin-Mechanismen | – |

### SOLID

| Prinzip | Anwendung |
|---------|-----------|
| **S**ingle Responsibility | Jede Klasse hat genau einen Grund zur Änderung, z. B. ändert sich `ProgressService` nur, wenn sich die Auswertungsregeln ändern. |
| **O**pen/Closed | Eine neue Speicherung (z. B. JSON) entsteht durch neue Unterklassen der Repository-ABCs. Die Services bleiben unverändert. |
| **L**iskov Substitution | Fakes, SQLite-Repositories, `SystemClock` und `FixedClock` sind gegenseitig austauschbar. Die Tests nutzen genau das. |
| **I**nterface Segregation | Drei kleine Repository-Schnittstellen statt einer großen „Datenbank“-Schnittstelle. `ModuleService` braucht nur `ModuleRepository`. |
| **D**ependency Inversion | Die Services und die SQLite-Klassen hängen beide von den Abstraktionen ab (vgl. Beispiel *LightSwitch/ISwitchable* der Vorlesung). |

## 2 Entwurfsmuster: Strategy (Systemuhr)

Beschreibung nach dem Schema von Gamma u. a. (1995):

| Element | Inhalt |
|---------|--------|
| **Pattern Name** | Strategy (Verhaltensmuster) |
| **Intent** | Das Ermitteln des „heutigen Datums“ austauschbar machen, ohne die Services zu ändern |
| **Motivation** | `PlanningService` und `ProgressService` brauchen das heutige Datum (Resttage, Datum nicht in der Zukunft). Mit `date.today()` direkt im Code wäre z. B. TC-15 („Prüfung in 10 Tagen → 1,5 h/Tag“) jeden Tag anders und damit nicht reproduzierbar. |
| **Applicability** | Wenn ein Algorithmus oder Teilverhalten (hier: Datumsquelle) zur Laufzeit oder im Test ausgetauscht werden soll |
| **Structure** | siehe Diagramm unten |
| **Participants** | `Clock` (Strategy, abstrakte Basisklasse), `SystemClock` und `FixedClock` (konkrete Strategien), `PlanningService` und `ProgressService` (Context) |
| **Collaboration** | Der Context ruft `clock.today()` auf. Welche Strategie verwendet wird, entscheidet die Composition Root (Produktion) bzw. der Test. |
| **Consequences** | ➕ deterministische Tests, ➕ Szenario „Zeit vergeht“ testbar (TC-16), ➖ eine zusätzliche Abstraktion |
| **Implementation** | `FixedClock` liegt bewusst nur in `tests/doubles.py`, damit Testcode nicht im Produktivcode landet (vermeidet den Smell *Speculative Generality*). |
| **Known Uses** | Uhren-Abstraktionen wie `java.time.Clock` in Java |
| **Related Patterns** | Dependency Injection (Übergabe der Strategie im Konstruktor), Repository |

```mermaid
classDiagram
    class Clock {
        <<interface>>
        +today() date
    }
    class SystemClock {
        +today() date
    }
    class FixedClock {
        -fixed_date: date
        +today() date
    }
    class PlanningService
    class ProgressService
    Clock <|.. SystemClock
    Clock <|.. FixedClock
    PlanningService --> "1" Clock : clock
    ProgressService --> "1" Clock : clock
```

## 3 Weitere verwendete Muster (Kurzbeschreibung)

| Muster | Kategorie | Einsatz |
|--------|-----------|---------|
| **Repository** | Architektur/Datenzugriff | `Sqlite…Repository` kapseln den Datenzugriff hinter einer sammlungsähnlichen Schnittstelle. |
| **Dependency Injection / Composition Root** | Erzeugung | Abhängigkeiten werden von außen übergeben. Zusammengebaut wird nur in `bootstrap.create_services()`. |
| **Facade** (leichtgewichtig) | Struktur | `Services` bündelt die drei Services als einen Zugriffspunkt für die CLI. |

**Warum nicht MVC?** MVC ist für interaktive Oberflächen gedacht, deren View auf Änderungen im
Model reagiert. Ein CLI-Aufruf ist dagegen ein einmaliger Request-Response-Ablauf. Die Trennung von
Darstellung und Logik wird hier durch die Schichten erreicht (ADR-01).
