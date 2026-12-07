# Anhang: Offenlegung der KI-Nutzung

## 1 Werkzeug
**Claude (Anthropic)** über die Claude-App, Dezember 2026.

## 2 Wofür KI genutzt wurde (sinngemäße Prompts)

| Artefakt | Rolle der KI | Sinngemäßer Prompt |
|----------|--------------|--------------------|
| Themenwahl | Vorschlag „Lernzeitplaner“ aus der Themenliste | „Welches Thema ist am besten?“ |
| Alle Artefakte (erster Entwurf) | Die KI hat Anforderungen, Architektur, Entwurf, Code, Tests und Dokumentation erstellt. | „Wir müssen das jetzt zusammen machen“ (Aufgaben-PDF hochgeladen) |
| Überarbeitung nach Kursbuch | Die KI hat alle Artefakte an Notationen und Methoden aus Kursbuch und Folien angepasst (Zielbaum, Use-Case-Templates, Cumulative Voting, ISO 25010, ADD, ATAM, ABC, unittest, Äquivalenzklassen …). | Kursbuch-PDF und Folien zu Kap. 3–8 hochgeladen: „Das habe ich auch noch bekommen“ |
| Änderungsanforderung | entfällt laut Mitteilung von Prof. Petersen vom 01.12.2026. Die KI hat einen zuvor angelegten Platzhalter wieder entfernt. | Screenshot der Stud.IP-Nachricht |
| Exploratives Testen | Session 1 (BUG-01 bis BUG-03) hat die KI durchgeführt. Session 2 (BUG-04) habe ich selbst durchgeführt. | – |
| Review der Anforderungen (`10-validierung.md`) und Code-Review (`statische-qs.md`) | Beide Reviews hat die KI mit Checkliste durchgeführt. | – |
| Quellcode in `src/` | Alle Dateien hat die KI geschrieben. Als Autor steht in den Dateiköpfen mein Name, weil ich das Projekt verantworte. | – |
| Behebung BUG-04 | Den Fehler habe ich selbst gefunden. Die KI hat ihn behoben und den Regressionstest TC-34 geschrieben. | Screenshot der Fehlermeldung |
| Reflexion | Die KI hat sie in meiner Perspektive formuliert, auf Basis des tatsächlichen Verlaufs. | „Antworte, als wären es meine eigenen Worte“ |
| Git-Historie | Die KI hat Commits und Branches lokal angelegt. Push, Issues, Pull Requests und Releases auf GitHub habe ich selbst erstellt. | – |

**Grenzen der KI-Nutzung:** Die KI hat den Code lokal ausgeführt, getestet (unittest, ruff) und alle
Diagramme gerendert. Sie hat das Projekt nicht auf anderen Betriebssystemen ausgeführt und keine
echten Nutzer befragt.

## 3 Was ich selbst gemacht und geprüft habe

- [x] GitHub-Account und Repository angelegt, alle Branches hochgeladen
- [x] Issues angelegt, Meilensteine per Pull Request gemergt, Releases v0.1 bis v1.0 erstellt
- [x] Installation unter **Windows mit Python 3.14.3** durchgeführt (die KI hatte nur unter Linux
  getestet)
- [x] Alle Tests lokal ausgeführt: 32 Tests OK, nach der Korrektur von BUG-04 33 Tests OK
- [x] Anwendung selbst bedient und eine eigene explorative Session durchgeführt. Dabei habe ich
  **BUG-04** gefunden (Absturz bei nicht vorhandenem Datenbankordner). Die KI hat ihn danach
  behoben, und ich habe die Korrektur auf meinem Rechner geprüft.
- [x ] Alle Artefakte vor der Abgabe noch einmal durchgehen, damit ich sie erklären kann
- [x ] AT-08 (manueller Usability-Test mit einer Testperson): noch offen

## 4 Einschätzung

Die KI war hilfreich, um in kurzer Zeit alle geforderten Artefakte nach den Notationen des
Kursbuchs zu erstellen. Auf eigene Arbeit kam es beim Einrichten der Werkzeuge, beim Ausführen auf
meinem Rechner und beim eigenen Testen an. Dabei ist BUG-04 aufgefallen, den die KI in ihrer
Umgebung nicht gefunden hatte. Die **Reflexion** ([reflexion.md](../reflexion.md)) hat die KI auf
meinen Wunsch aus dem tatsächlichen Projektverlauf in meiner Perspektive formuliert. Ich habe sie
gelesen und übernommen.

## 5 Umgang mit KI (Reflexion)

Ein großer Teil der Artefakte wurde von einer KI erstellt. Dadurch habe ich viel Zeit gespart. Das
Risiko ist aber, dass ich weniger selbst lerne. Selbst nachdenken musste ich vor allem beim
Einrichten von Git und GitHub, beim Ausführen und Prüfen der Tests auf meinem Rechner und beim
eigenen explorativen Test. Gelernt habe ich, dass die KI einen guten ersten Entwurf liefert. Ob er
unter realen Bedingungen funktioniert, zeigt sich erst beim eigenen Ausprobieren: Der Fehler BUG-04
ist erst auf meinem Windows-Rechner aufgefallen. Damit ich alle Artefakte in der Prüfung erklären
kann, gehe ich sie vor der Abgabe noch einmal durch.
