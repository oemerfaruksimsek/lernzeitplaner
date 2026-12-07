# ADR-01: Strikte Schichtenarchitektur

## Kontext
- Die Geschäftslogik (Auswertung, Prüfungsübersicht, Validierung) soll ohne Datenbank und Terminal
  testbar sein (QS-1, NFR-04).
- Eine spätere grafische Oberfläche oder eine andere Speicherung soll nur eine Stelle betreffen
  (QS-2).
- Einzelarbeit mit begrenztem Aufwand (C-02). Ein „Monolith in einer Datei“ ist laut Aufgabe
  ausgeschlossen.
- Betrachtete Alternativen: unstrukturierter Monolith, MVC, Microservices, Event-driven
  (Vergleich in [02-architektur.md](../02-architektur.md#2-architekturstil-vergleich-und-wahl)).

## Entscheidung
Wir verwenden eine **strikte Schichtenarchitektur** mit Präsentation (`cli`), Geschäftslogik
(`services`) und Datenzugriff (`repository`). Dazu kommt die querschnittliche Domänenschicht
(`domain`). Aufrufe gehen nur in die direkt darunterliegende Schicht. Die Domäne hängt von keiner
anderen Schicht ab.

**Begründung:** Die Schichten trennen die drei Belange Bedienung, Regeln und Speicherung
(Separation of Concerns). Laut Stilvergleich der Vorlesung passt der Stil genau dann, wenn
UI, Logik und Daten klar fachlich getrennt werden sollen. Den typischen Nachteil des Stils, den
Overhead durch Schichtwechsel, spürt man bei einem lokalen Prozess nicht. MVC wurde verworfen:
Eine CLI hat keine dauerhafte View, die auf Änderungen des Models reagieren müsste. Der
Controller würde nur Code verschieben.

## Status
Akzeptiert

## Konsequenzen
- \+ Regeln liegen gebündelt in den Services und sind isoliert testbar.
- \+ Eine neue Oberfläche betrifft nur `cli`, eine neue Speicherung nur `repository` (QS-2).
- \+ Die zentrale Fehlerbehandlung an der Schichtgrenze der Präsentation unterstützt NFR-02.
- − Einfache Operationen (z. B. „Module auflisten“) werden durch die Schichten durchgereicht.
- − Die strikte Schichtung muss diszipliniert eingehalten werden (kein SQL in der CLI). Das prüft
  das Code-Review (Checkliste in [../../testing/statische-qs.md](../../testing/statische-qs.md)).
