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

## Session 2

| Feld | Inhalt |
|------|--------|
| **Charter (Mission)** | Grenzfälle bei Eingaben und beim Datenbankpfad untersuchen: lange Namen, negative Werte, nicht existierender Ordner |
| **Explorationsstufe** | Mittel |
| **Testobjekt** | Release v0.9 unter Windows, Python 3.14.3 (`python -m lernzeitplaner`) |
| **Timebox** | 15 Minuten |
| **Durchgeführt von** | Ömer-Faruk Simsek |

| # | Idee / Eingabe | Beobachtung | Bewertung |
|---|----------------|-------------|-----------|
| 1 | `--db test.db modul-neu "Mathe" --ects 5` | Modul angelegt (ID 1) | ok |
| 2 | sehr langer Modulname (50 Zeichen) | Wird angelegt. In `module` passt sich die Spaltenbreite an. | ok |
| 3 | `lernen 1 -5` (negative Dauer) | `Fehler: Dauer muss zwischen 1 und 720 Minuten liegen.` | ok |
| 4 | `--db C:\gibtsnicht\x.db module` (Ordner existiert nicht) | **Absturz mit Stacktrace** (`sqlite3.OperationalError: unable to open database file`) | **Failure → BUG-04**, verletzt NFR-02b |
| 5 | `--db test.db module` | Tabelle mit beiden Modulen | ok |

### Ergebnis
BUG-04 wurde als Issue #13 erfasst und für v1.0 behoben: `Database` übersetzt Fehler beim Öffnen in
einen `StorageError`, und `main()` fängt auch Fehler beim Erzeugen der Services ab. Ausgabe jetzt:
`Fehler: Datenbank „…“ kann nicht geöffnet werden (…). Existiert der Ordner?`. Regressionstest:
TC-34. In der Architekturbewertung (ATAM, QS-4) war genau dieser Fall als akzeptiertes Restrisiko
notiert. Die Session hat gezeigt, dass er realistisch ist.
