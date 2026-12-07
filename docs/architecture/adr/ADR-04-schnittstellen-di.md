# ADR-04: Abstrakte Basisklassen als Schnittstellen und Dependency Injection

## Kontext
- Die Services brauchen Datenzugriff und das heutige Datum. Würden sie SQLite und `date.today()`
  direkt verwenden, wären Unit-Tests langsam und datumsabhängig. Ein Test für „Prüfung in 10 Tagen“
  hätte dann nicht jeden Tag dasselbe Ergebnis (QS-1).
- Die Services sollen nicht von konkreten Klassen der darunterliegenden Schicht abhängen (QS-2).
- Python kennt kein Schlüsselwort `interface`. Das Kursbuch bildet Schnittstellen über **abstrakte
  Basisklassen** (`abc.ABC`, `@abstractmethod`) nach (Kap. 5.1.5).

## Entscheidung
- Für jede Abhängigkeit gibt es eine abstrakte Basisklasse: `ModuleRepository`, `ExamRepository`,
  `SessionRepository` (`repository/interfaces.py`) und `Clock` (`services/clock.py`).
- Die Services bekommen ihre Abhängigkeiten über den Konstruktor (**Constructor Injection**).
- Die konkreten Klassen (`Sqlite…Repository`, `SystemClock`) werden ausschließlich in
  `bootstrap.create_services()` erzeugt (**Composition Root**).
- Tests verwenden In-Memory-Test-Doubles (Fakes) und `FixedClock`.

**Begründung:** So gilt das Dependency-Inversion-Prinzip (SOLID): Die Services hängen von
Abstraktionen ab, nicht von Details. ABCs verhindern zudem, dass eine unvollständige
Implementierung instanziiert wird. Fehlt eine Methode, gibt es beim Erzeugen einen `TypeError`.

## Status
Akzeptiert

## Konsequenzen
- \+ Die Tests der Services laufen ohne Datenbank in Millisekunden und deterministisch (QS-1).
- \+ Eine neue Speicherung braucht nur neue Unterklassen der ABCs (Open/Closed-Prinzip).
- − Schnittstellen und Test-Doubles sind zusätzliche Klassen, die mitgepflegt werden müssen.
- − Mehr Indirektion: Beim Lesen des Codes muss man erst in `bootstrap.py` nachsehen, welche
  Implementierung zur Laufzeit verwendet wird.
