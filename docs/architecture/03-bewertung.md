# Architekturbewertung (vereinfachte ATAM)

ATAM ist für ein großes Bewertungsteam gedacht. Hier wird **Phase 1, Schritt 6 (Ansätze analysieren)**
vereinfacht durchgeführt: Die Architekturentscheidungen werden gegen die Szenarien des Utility Trees
([01-architekturtreiber.md](01-architekturtreiber.md)) geprüft, das wichtigste Szenario zuerst. Jede
Entscheidung wird als **Sensitivitätspunkt**, **Trade-off**, **Risiko** oder **Non-Risk** eingeordnet.

## Szenario QS-1 (H,M): Logik ohne Datenbank und datumsunabhängig testen

| Kategorie | ADR-04 (ABC + DI) | ADR-01 (Schichten) |
|-----------|-------------------|--------------------|
| Sensitivität | Die Testbarkeit hängt davon ab, dass *kein* Service `date.today()` oder `sqlite3` direkt verwendet. | Die Testbarkeit hängt von der strikten Trennung ab. |
| Trade-off | Testbarkeit vs. Einfachheit (zusätzliche Schnittstellen und Fakes) | Wartbarkeit vs. Durchreich-Code |
| Risiko | Fakes können vom echten Verhalten der Datenbank abweichen (z. B. bei Eindeutigkeitsprüfungen oder Sortierung). **Gegenmaßnahme:** Integrationstests mit echtem SQLite. | Gering |
| Non-Risk | Die Laufzeit der Unit-Tests ist mit Fakes unkritisch. | – |

## Szenario QS-3 (H,N): keine Netzwerkverbindung

| Kategorie | ADR-02 (SQLite) |
|-----------|-----------------|
| Sensitivität | Vertraulichkeit hängt an der Wahl einer eingebetteten Datenbank. |
| Trade-off | Datenschutz vs. Mehrgerätenutzung (keine Synchronisation möglich) |
| Risiko | – |
| Non-Risk | Die Standardbibliothek wird nur für Datei-I/O genutzt. TC-33 prüft das. |

## Szenario QS-4 (H,N): Fehleingabe ohne Stacktrace

| Kategorie | ADR-03 (argparse) + zentrale Fehlerbehandlung |
|-----------|-----------------------------------------------|
| Sensitivität | Nur Fehler vom Typ `LernzeitplanerError` werden in Meldungen übersetzt. |
| Trade-off | Bewusst kein `except Exception`: Programmierfehler sollen sichtbar bleiben statt verschluckt zu werden (Analysierbarkeit vs. Bedienkomfort). |
| Risiko | Unerwartete Ausnahmen (z. B. eine nicht beschreibbare Datei) zeigen einen Stacktrace. Als Restrisiko akzeptiert. *Nachtrag v1.0:* Das Risiko ist im explorativen Test eingetreten (BUG-04). Fehler beim Öffnen der Datenbank werden jetzt als `StorageError` gemeldet. |
| Non-Risk | argparse meldet Typfehler (z. B. Buchstaben statt Zahl) selbst ohne Stacktrace. |

## Szenario QS-5 (M,N): Antwortzeit < 1 s bei 1 000 Einheiten

| Kategorie | ADR-02 (Aggregation in SQL) |
|-----------|-----------------------------|
| Sensitivität | Die Antwortzeit hängt davon ab, dass Summen per Index in der Datenbank gebildet werden. |
| Trade-off | Leistung vs. SQL-Abhängigkeit des Repositories |
| Risiko | Die Anzahl der Abfragen wächst linear mit der Zahl der Module (2 je Modul). Bei realistischen ≤ 15 Modulen unkritisch. |
| Non-Risk | Gemessen etwa 1 ms für 1 000 Einheiten (TC-30) |

## Ergebnis
Keine Entscheidung gefährdet ein Szenario mit hoher Wichtigkeit. Wichtigster Trade-off ist
**Testbarkeit vs. Einfachheit** (ADR-04). Er wird bewusst zugunsten der Testbarkeit entschieden.
Wichtigstes Risiko ist die **Abweichung zwischen Fakes und SQLite**. Ihm begegnen die
Integrationstests TC-20 bis TC-23.
