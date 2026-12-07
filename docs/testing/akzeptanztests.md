# Akzeptanztests

Die Akzeptanztests sind aus den Akzeptanzkriterien der User Stories abgeleitet. Wie im Kursbuch
(Kap. 8.4.5) sind sie als **Gherkin-Szenarien** mit Gegeben/Wenn/Dann geschrieben
(`tests/acceptance/features/*.feature`, deutsche Schlüsselwörter). Ein kleiner Runner führt sie aus
(`tests/acceptance/gherkin.py`, Step Definitions in `steps.py`). Er ersetzt *behave*, damit keine
Fremdpakete nötig sind (NFR-05). Jedes Szenario läuft gegen eine eigene leere Datenbank mit festem
Datum (Standard: 2027-01-10).

## Zuordnung Akzeptanzkriterium → Szenario

| AT | AC | Feature-Datei | Eingabe (Kurzform) | Erwartetes Ergebnis |
|----|----|---------------|--------------------|---------------------|
| AT-01.1 | AC-01.1 | us01_module_verwalten | `modul-neu "Software Engineering" --ects 5` | `module` zeigt `1 \| Software Engineering \| 5` |
| AT-01.2 | AC-01.2 | us01_module_verwalten | `modul-neu "" --ects 5` | `Fehler: Name darf nicht leer sein.`, keine Module |
| AT-01.3 | AC-01.3 | us01_module_verwalten | „SE“ zweimal anlegen | Fehler „existiert bereits“ |
| AT-01.3b | AC-01.3 (Ergänzung) | us01_module_verwalten | „SE“, dann „se“ | Fehler „existiert bereits“ |
| AT-01.4 | AC-01.4 | us01_module_verwalten | Modul mit Prüfung und Lernzeit löschen | keine Prüfungen, keine Module |
| AT-02.1 | AC-02.1 | us02_pruefung_erfassen | `pruefung-neu 1 2027-02-10 --stunden 30` | `SE \| 2027-02-10 \| 31 \| 30.0 \| 1.0` |
| AT-02.2 | AC-02.2 | us02_pruefung_erfassen | Datum 2027-01-09 (gestern) | Fehler „Vergangenheit“ |
| AT-02.3 | AC-02.3 | us02_pruefung_erfassen | Modul 9 | `Fehler: Modul 9 nicht gefunden.` |
| AT-02.4 | AC-02.4 | us02_pruefung_erfassen | `--stunden 0` | Fehler „Lernziel“ |
| AT-02.5 | AC-02.5 | us02_pruefung_erfassen | zweite Prüfung | Fehler „bereits eine Prüfung“ |
| AT-03.1 | AC-03.1 | us03_us07_planen | `planen 1 2027-01-20 90` | `SE \| – \| 1.5 \| 0.0 \| –` |
| AT-03.2a/b | AC-03.2 | us03_us07_planen | 0 bzw. 721 Minuten | Fehler „Dauer“ |
| AT-04.1 | AC-04.1 | us04_lernzeit_erfassen | `lernen 1 60` | Ausgabe „am 2027-01-10, 60 min“ |
| AT-04.2 | AC-04.2 | us04_lernzeit_erfassen | `--datum 2027-01-11` | Fehler mit Hinweis „planen“ |
| AT-05.1 | AC-05.1 | us05_us06_auswerten | Ziel 20 h, 180 min geplant, 300 min gelernt | `SE \| 20.0 \| 3.0 \| 5.0 \| 25 %` |
| AT-05.2 | AC-05.2 | us05_us06_auswerten | Modul ohne Prüfung | `Mathe \| – \| 0.0 \| 0.0 \| –` |
| AT-06.1 | AC-06.1 | us05_us06_auswerten | Prüfungen 03-01 (A), 02-01 (B) | Reihenfolge B, A |
| AT-06.1b | AC-06.1 | us05_us06_auswerten | Datum 3 Tage später | Prüfung vom 12.01. fehlt |
| AT-06.2 | AC-06.2 | us05_us06_auswerten | Ziel 20 h, 5 h gelernt, 10 Tage | `10 \| 15.0 \| 1.5` |
| AT-06.3 | AC-06.3 | us05_us06_auswerten | Ziel 1 h, 1,5 h gelernt | `0.0 \| 0.0` |
| AT-07.1 | AC-07.1 | us03_us07_planen | 420 + 90 min am selben Tag | Warnung mit „8.5 h“ |
| AT-07.2 | AC-07.2 | us03_us07_planen | 420 + 60 min | keine Warnung |

## AT-08 (manuell) – Bedienbarkeit für Erstnutzer (NFR-02c)

| Schritt | Handlung | Erwartet |
|---------|----------|----------|
| 1 | Eine Person, die das Projekt nicht kennt, erhält nur das README. Stoppuhr starten. | – |
| 2 | Die Person installiert das Werkzeug laut README und legt ein Modul an. | Modul angelegt |
| 3 | Sie erfasst eine Prüfung und eine gelernte Lerneinheit. | Erfolgsmeldungen |
| 4 | Sie ruft `lzp auswertung` auf. Stoppuhr stoppen. | Tabelle, Gesamtzeit ≤ 5 min |

**Durchführung**

| Feld | Ergebnis |
|------|----------|
| Datum | 07.12.2026 |
| Testperson | G. S. (kannte das Projekt nicht) |
| Umgebung | Rechner des Entwicklers, Windows, Python 3.14.3. Die Installation war bereits erfolgt, gemessen wurde nur die Bedienung. |
| Gesamtzeit | **6 Minuten**, Ziel ≤ 5 Minuten → **nicht erfüllt** |
| Hilfe nötig | ja, nach 2 Minuten: Hinweis „statt `lzp` muss `python -m lernzeitplaner` geschrieben werden“ |
| Beobachtungen | Die Person ersetzte `lzp` durch `python` (`python modul-neu …`). Alle Befehle schlugen fehl, es wurde nichts gespeichert, und `auswertung` meldete „Noch keine Module angelegt“. Nach dem Hinweis mussten alle Schritte wiederholt werden. Der Windows-Hinweis stand im README erst unter der Anleitung und war zu missverständlich. |
| Maßnahme | README überarbeitet (v1.0): Die Anleitung verwendet jetzt durchgehend `python -m lernzeitplaner`, mit Beispielausgabe der Tabelle und ausdrücklichem Hinweis, dass `python modul-neu …` nicht funktioniert. |
| Nachtest | mit der überarbeiteten README noch nicht durchgeführt |

