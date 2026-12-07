# Exploratives Testen

Exploratives Testen ergänzt die systematischen Techniken. Lernen, Testentwurf und Ausführung
laufen dabei parallel, gesteuert über eine **Test Charter** (Vorlesung QS II).

## Session 1

| Feld | Inhalt |
|------|--------|
| **Charter (Mission)** | Die Eingabevalidierung der CLI mit ungewöhnlichen, aber realistischen Eingaben untersuchen: Schreibweisen, Sonderzeichen, sehr kleine und große Zahlen |
| **Explorationsstufe** | Mittel (Ziel und Fokusbereiche vorgegeben, keine festen Schritte) |
| **Testobjekt** | Release v0.3, Befehle `modul-neu`, `module`, `pruefung-neu`, `pruefungen` |
| **Timebox** | 60 Minuten |
| **Durchgeführt von** | KI-Assistent im Auftrag des Entwicklers (siehe [../ki-nutzung.md](../ki-nutzung.md)) |

### Protokoll (Auszug)

| # | Idee / Eingabe | Beobachtung | Bewertung |
|---|----------------|-------------|-----------|
| 1 | `modul-neu "SE"`, danach `modul-neu "se"` | Beide Module werden angelegt (ID 1 und 2). | **Failure → BUG-01** |
| 2 | `modul-neu " SE "` nach „SE“ | Wird abgelehnt (Name wird getrimmt). | ok |
| 3 | `modul-neu "A \| B"` | Das Modul wird angelegt. In `module` verschiebt das `\|` die Spalten. | **BUG-02** (kosmetisch) |
| 4 | `pruefung-neu 1 <heute> --stunden 0.01` | Wird gespeichert, angezeigt als „Ziel 0.0 h“. | **BUG-03** (Anzeige) |
| 5 | `planen 1 20.01.2027 60` (deutsches Datumsformat) | `Fehler: Ungültiges Datum …` | ok (danach als TC-32b automatisiert) |
| 6 | `lernen 1 abc` | argparse meldet `invalid int value`, kein Stacktrace. | ok |
| 7 | `modul-loeschen 99` | `Fehler: Modul 99 nicht gefunden.` | ok |
| 8 | Prüfung heute, nichts gelernt → `pruefungen` | 0 Resttage, h/Tag = offene Stunden (keine Division durch 0) | ok |

### Ergebnis
Drei Auffälligkeiten wurden als Issues erfasst (siehe [testbericht.md](testbericht.md)). BUG-01
widerspricht der Absicht von REQ-02 und hat seine Ursache in einer Mehrdeutigkeit der Anforderung
(Befund F-6 in [../requirements/10-validierung.md](../requirements/10-validierung.md)).

## Session 2 (eigene Durchführung)

> ✏️ Eine eigene Session mit neuer Charter durchführen und hier protokollieren, z. B.
> „Datenbankpfad und Dateirechte untersuchen“ (`--db` auf einen nicht beschreibbaren Ordner,
> nicht existierender Ordner, gleiche Datei aus zwei Terminals).
