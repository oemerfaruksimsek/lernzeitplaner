# ADR-02: Persistenz mit SQLite aus der Standardbibliothek

## Kontext
- Module, Prüfungen und Lerneinheiten müssen dauerhaft gespeichert werden. Die Daten sind
  relational: Zu einem Modul gehören eine Prüfung und viele Lerneinheiten.
- Die Daten dürfen den Rechner nicht verlassen (QS-3, NFR-03). Es soll keine zusätzliche Software
  nötig sein (QS-6, NFR-05).
- Die Auswertung muss auch bei vielen Einheiten schnell sein (QS-5, NFR-01).
- Betrachtete Optionen: JSON-Datei, SQLite, Server-Datenbank (PostgreSQL)

## Entscheidung
Wir speichern alle Daten in einer **SQLite-Datei** über das Modul `sqlite3` der Python-
Standardbibliothek. Fremdschlüssel sind aktiv (`PRAGMA foreign_keys = ON`) mit `ON DELETE CASCADE`.
Für die Summen gibt es einen Index auf `study_session(module_id, kind)`. Den Pfad bestimmt `--db`
bzw. die Umgebungsvariable `LZP_DB`.

**Begründung:** SQLite ist eingebettet. Damit gibt es keinen Server, keinen Netzwerkpfad und keine
Installation. Aggregationen per SQL sind schneller als eine JSON-Datei, die jedes Mal komplett
gelesen werden muss. Integritätsregeln (eindeutiger Modulname, höchstens eine Prüfung je Modul)
setzt die Datenbank zusätzlich durch. PostgreSQL bräuchte einen Serverprozess und widerspräche
QS-3 und QS-6.

## Status
Akzeptiert

## Konsequenzen
- \+ Kein Serverprozess, keine Abhängigkeit (NFR-03, NFR-05)
- \+ Schnelle Aggregation mit Index (NFR-01)
- \+ Tests können eine In-Memory-Datenbank (`:memory:`) verwenden.
- − Es wird SQL-Code nötig. Er bleibt in `repository/sqlite.py` gekapselt (Information Hiding).
- − Kein Mehrbenutzerbetrieb. Das ist durch A-03 bewusst ausgeschlossen.
- − Schemaänderungen bräuchten künftig Migrationen. Bisher genügt `CREATE TABLE IF NOT EXISTS`.
