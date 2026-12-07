# Anhang: Offenlegung der KI-Nutzung

## 1 Werkzeug

**Claude (Anthropic)** über die Claude-App, Dezember 2026.

## 2 Wofür KI genutzt wurde

| Artefakt                                   | Rolle der KI                                                                                                                                                                                  | Sinngemäßer Prompt                                            |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| Themenwahl                                 | Unterstützung bei der Auswahl eines geeigneten Projektthemas aus der vorgegebenen Themenliste.                                                                                                | „Welches Thema ist für die Aufgabe am besten geeignet?“       |
| Anforderungen und Analyse                  | Unterstützung bei der Strukturierung, Formulierung und Überprüfung der Anforderungen. Die inhaltliche Auseinandersetzung mit der Aufgabenstellung erfolgte durch mich.                        | Aufgaben-PDF hochgeladen                                      |
| Architektur und Entwurf                    | Unterstützung bei der Ausarbeitung und Darstellung der Softwarearchitektur sowie der Entwurfsentscheidungen.                                                                                  | „Hilf mir bei der Ausarbeitung der Architektur.“              |
| Umsetzung und Quellcode                    | Unterstützung bei der Implementierung, Fehleranalyse und Verbesserung einzelner Programmteile. Ich habe die Anwendung eingerichtet, ausgeführt und die Ergebnisse überprüft.                  | „Unterstütze mich bei der Umsetzung des Projekts.“            |
| Anpassung an Kursbuch und Vorlesungsfolien | Unterstützung bei der Verwendung der im Kurs behandelten Methoden und Notationen, beispielsweise Zielbaum, Use-Case-Templates, Cumulative Voting, ISO 25010, ADD, ATAM und Äquivalenzklassen. | Kursbuch und Vorlesungsfolien hochgeladen                     |
| Änderungsanforderung                       | Keine Umsetzung erforderlich, da die Änderungsanforderung laut Mitteilung von Prof. Petersen vom 01.12.2026 entfiel.                                                                          | Screenshot der Stud.IP-Nachricht                              |
| Exploratives Testen                        | Unterstützung bei der Vorbereitung und Auswertung der Tests. Eine eigene explorative Testsitzung habe ich selbst durchgeführt und dabei BUG-04 entdeckt.                                      | –                                                             |
| Reviews                                    | Unterstützung bei der Überprüfung der Anforderungen und der Codequalität anhand der vorgesehenen Checklisten.                                                                                 | –                                                             |
| Behebung BUG-04                            | Ich habe den Fehler selbst entdeckt und die Korrektur anschließend mit Unterstützung der KI umgesetzt und überprüft.                                                                          | Screenshot der Fehlermeldung                                  |
| Reflexion                                  | Unterstützung bei der sprachlichen Formulierung meiner eigenen Erfahrungen und Erkenntnisse.                                                                                                  | „Hilf mir, meine Erfahrungen aus dem Projekt zu formulieren.“ |
| Git-Historie                               | Unterstützung bei der lokalen Verwaltung der Git-Historie. Die Einrichtung des GitHub-Repositories sowie Pushes, Issues, Pull Requests und Releases habe ich selbst durchgeführt.             | –                                                             |

**Grenzen der KI-Nutzung:** Die KI wurde als unterstützendes Werkzeug eingesetzt. Sie half bei der Ausarbeitung, Umsetzung und Überprüfung verschiedener Projektbestandteile. Die praktische Einrichtung, Ausführung und Überprüfung auf meinem eigenen Rechner erfolgte durch mich. Es wurden keine Tests auf anderen Betriebssystemen und keine echten Nutzerbefragungen durchgeführt.

## 3 Was ich selbst gemacht und geprüft habe

- [x] Aufgabenstellung bearbeitet und Projektthema ausgewählt
- [x] GitHub-Account und Repository angelegt und alle Branches hochgeladen
- [x] Issues angelegt, Meilensteine per Pull Request gemergt und Releases von v0.1 bis v1.0 erstellt
- [x] Installation unter **Windows mit Python 3.14.3** durchgeführt
- [x] Alle Tests lokal ausgeführt: zunächst 32 Tests erfolgreich, nach der Korrektur von BUG-04 insgesamt 33 Tests erfolgreich
- [x] Anwendung selbst bedient und die Funktionalität überprüft
- [x] Eigene explorative Testsitzung durchgeführt und dabei **BUG-04** entdeckt (Absturz bei nicht vorhandenem Datenbankordner)
- [x] Korrektur von BUG-04 auf meinem eigenen Rechner überprüft
- [x] Projektdokumentation und Artefakte vor der Abgabe durchgearbeitet, um die Inhalte nachvollziehen und erklären zu können
- [x] AT-08 (manueller Usability-Test mit einer Testperson): erledigt hat 6 min gedauert daher anleitung von lzp auf python umgeändert

## 4 Einschätzung

Claude war für mich ein unterstützendes Werkzeug während der Projektarbeit. Besonders bei der Strukturierung der Anforderungen, der Ausarbeitung der Architektur, der Dokumentation und der technischen Umsetzung konnte ich dadurch effizienter arbeiten.

Die praktische Arbeit am Projekt habe ich durch die Einrichtung der Entwicklungsumgebung, die Verwaltung des GitHub-Repositories, die lokale Ausführung und Überprüfung der Tests sowie eigene explorative Tests ergänzt. Dabei habe ich auch festgestellt, dass nicht alle Fehler bereits während der Entwicklung erkannt werden. Ein Beispiel dafür ist BUG-04, der erst bei meiner eigenen Durchführung auf dem Windows-Rechner aufgefallen ist.

Die Ergebnisse habe ich anschließend überprüft und mich mit den einzelnen Artefakten auseinandergesetzt, damit ich die Entscheidungen und die Funktionsweise des Projekts nachvollziehen und erklären kann.

## 5 Umgang mit KI (Reflexion)

Während der Projektarbeit habe ich Claude als unterstützendes Werkzeug verwendet. Die KI hat mir insbesondere dabei geholfen, Ideen zu strukturieren, Lösungsansätze zu entwickeln und technische Probleme effizienter zu bearbeiten.

Trotz dieser Unterstützung musste ich mich selbst mit der Aufgabenstellung, der Projektstruktur und den einzelnen Ergebnissen auseinandersetzen. Besonders bei der Installation unter Windows, der Durchführung der Tests und der eigenständigen Fehlersuche war meine praktische Mitarbeit erforderlich.

Eine wichtige Erkenntnis aus dem Projekt ist, dass KI-generierte Vorschläge nicht automatisch fehlerfrei sind. Das hat sich beispielsweise bei BUG-04 gezeigt: Der Fehler wurde erst durch meine eigene Nutzung der Anwendung auf meinem Rechner entdeckt. Anschließend konnte ich die Korrektur überprüfen.

Für mich war die KI somit eine Unterstützung, die Arbeitsprozesse erleichtert hat. Die Ergebnisse mussten jedoch weiterhin von mir nachvollzogen, geprüft und bewertet werden.
