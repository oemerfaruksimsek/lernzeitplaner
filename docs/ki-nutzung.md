# Offenlegung der KI-Nutzung

> ✏️ **Vor der Abgabe vervollständigen.** Abschnitte 1 und 2 beschreiben, wie das Projekt
> entstanden ist. Abschnitt 3 fülle ich selbst aus, nachdem ich jedes Artefakt geprüft und
> verstanden habe. Laut Aufgabenstellung muss ich jedes Artefakt erklären können.

## 1 Werkzeug
**Claude (Anthropic)** über die Claude-App, Dezember 2026.

## 2 Wofür KI genutzt wurde (sinngemäße Prompts)

| Artefakt | Rolle der KI | Sinngemäßer Prompt |
|----------|--------------|--------------------|
| Themenwahl | Vorschlag „Lernzeitplaner“ aus der Themenliste | „Welches Thema ist am besten?“ |
| Alle Artefakte (erster Entwurf) | Die KI hat Anforderungen, Architektur, Entwurf, Code, Tests und Dokumentation erstellt. | „Wir müssen das jetzt zusammen machen“ (Aufgaben-PDF hochgeladen) |
| Überarbeitung nach Kursbuch | Die KI hat alle Artefakte an Notationen und Methoden aus Kursbuch und Folien angepasst (Zielbaum, Use-Case-Templates, Cumulative Voting, ISO 25010, ADD, ATAM, ABC, unittest, Äquivalenzklassen …). | Kursbuch-PDF und Folien zu Kap. 3–8 hochgeladen: „Das habe ich auch noch bekommen“ |
| Änderungsanforderung | entfällt laut Mitteilung von Prof. Petersen vom 01.12.2026. Die KI hat einen zuvor angelegten Platzhalter wieder entfernt. | Screenshot der Stud.IP-Nachricht |
| Exploratives Testen (Session 1) | Die KI hat die Session durchgeführt und BUG-01 bis BUG-03 gefunden. | – |
| Git-Historie | Die KI hat Commits und Branches lokal angelegt. Push, Issues, Pull Requests und Releases auf GitHub habe ich selbst erstellt. | – |

**Grenzen der KI-Nutzung:** Die KI hat den Code lokal ausgeführt, getestet (unittest, ruff) und alle
Diagramme gerendert. Sie hat das Projekt nicht auf anderen Betriebssystemen ausgeführt und keine
echten Nutzer befragt.

## 3 Was ich selbst geprüft oder verändert habe

- [ ] Alle Tests lokal ausgeführt (`python -m unittest discover -s tests -t .`), Ergebnis: …
- [ ] Anwendung laut README installiert und selbst bedient
- [ ] Anforderungen gelesen und auf Sinn geprüft; geändert: …
- [ ] Priorisierung (100-Dollar-Verteilung) mit meiner eigenen Einschätzung abgeglichen; geändert: …
- [ ] Diagramme auf GitHub angesehen und gegen den Code geprüft
- [ ] Code gelesen. Diese Stellen kann ich erklären bzw. habe ich angepasst: …
- [ ] Eigene explorative Session (Session 2) durchgeführt
- [ ] AT-08 mit einer Testperson durchgeführt

## 4 Einschätzung
_Eigene kurze Einschätzung: Wo war die KI hilfreich, wo musste ich korrigieren, was habe ich dabei
gelernt?_
