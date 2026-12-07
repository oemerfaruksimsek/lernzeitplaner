# 6 Randbedingungen und Annahmen

## Randbedingungen (Constraints)

| ID | Randbedingung | Quelle |
|----|---------------|--------|
| C-01 | Abgabe als Release v1.0 auf GitHub bis **Freitag, 18.12.2026, 23:59 Uhr**. Zwischenstände sind die Tags v0.1, v0.2, v0.3 und v0.9. | Aufgabenstellung |
| C-02 | Einzelarbeit; Aufwand im Rahmen eines Moduls mit 5 ECTS neben anderen Lehrveranstaltungen | Aufgabenstellung |
| C-03 | Alle Artefakte liegen im Repository, Dokumente als Markdown. Methoden und Notationen folgen dem Kursbuch. | Aufgabenstellung |
| C-04 | Die Programmiersprache ist **Python**. Das Kursbuch verwendet Python für alle Code-Beispiele (OOP, Docstrings, PEP 8, unittest). Begründung in ADR-05. | Entwicklungsfacette, ADR-05 |
| C-05 | Personenbezogene Daten müssen DSGVO-konform verarbeitet werden. Hier heißt das: nur lokal und nur die nötigsten Daten (→ NFR-03). | Gesetz |

## Annahmen

| ID | Annahme | Auswirkung, falls falsch |
|----|---------|--------------------------|
| A-01 | Pro Modul gibt es höchstens **eine** Prüfung im Semester. | Das Datenmodell (`exam.module_id` eindeutig) und REQ-07 müssten angepasst werden. |
| A-02 | „Heute“ ist das Datum der Systemuhr des Rechners in lokaler Zeit, und die Uhr ist korrekt eingestellt. | Resttage und die Prüfung „nicht in der Zukunft“ wären falsch. |
| A-03 | Die Anwendung wird von genau **einer** Person auf einem Rechner genutzt; es gibt keinen gleichzeitigen Zugriff. | Es wären Sperren bzw. ein Mehrbenutzerkonzept nötig (siehe „nicht umgesetzt“). |
| A-04 | Mehr als 8 Stunden geplante Lernzeit an einem Tag gelten als unrealistisch. | Der Grenzwert in REQ-09 wäre anzupassen. Er steht deshalb als Konstante im Code. |
