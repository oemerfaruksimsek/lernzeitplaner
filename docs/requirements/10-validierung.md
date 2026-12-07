# Validierung der Anforderungen

Anforderungen sind nicht ausführbar. Sie werden deshalb durch ein **Review** geprüft (Kursbuch 2.8).
Für Anforderungsdokumente ist **checklistenbasiertes Lesen** besser geeignet als
perspektivenbasiertes (Vorlesung QS I). Diese Technik wurde hier verwendet.

## Review-Daten

| Feld | Wert |
|------|------|
| Prüfgegenstand | `docs/requirements/` Stand v0.1 (Ziele, Epics, US, REQ-01 bis REQ-13, UC-01 bis UC-05, NFR-01 bis NFR-05) |
| Art | Informelles Review (Selbstreview) mit Checkliste |
| Dauer | 45 Minuten (Timebox) |

## Checkliste

| # | Prüffrage | Ergebnis |
|---|-----------|----------|
| 1 | Sind alle Nutzer und Stakeholder identifiziert? | ✅ |
| 2 | Hat jede Anforderung eine Begründung (Ziel, Epic oder Rationale)? | ✅ über Z → EP → US → REQ |
| 3 | Sind die Anforderungen eindeutig formuliert (lexikalisch, syntaktisch, semantisch, referenziell, Extensionsmenge)? | ⚠️ Befunde F-1 bis F-5 |
| 4 | Sind sie konsistent und widerspruchsfrei? | ⚠️ Konflikt Z-2.1/Z-5.1 erkannt und aufgelöst (siehe 03-ziele) |
| 5 | Lässt sich aus jeder Anforderung ein Test ableiten? | ⚠️ zunächst nicht für NFR-02 → F-5 |
| 6 | Sind die Qualitätsanforderungen messbar (nicht unterspezifiziert)? | ✅ nach Korrektur von F-5 |

## Befunde und Korrekturen

| ID | Fundstelle (ursprüngliche Formulierung) | Art der Mehrdeutigkeit | Korrektur |
|----|------------------------------------------|------------------------|-----------|
| F-1 | „Das Datum darf nicht in der Vergangenheit liegen.“ | **Lexikalisch:** Welches „heute“ ist gemeint (Uhrzeit, Zeitzone, Serverzeit)? | Annahme A-02 ergänzt: Systemdatum, lokale Zeit. Hinweis am Anfang von 05-detaillierte-anforderungen. |
| F-2 | „Das System zeigt den Fortschritt je Modul.“ | **Referenziell/semantisch:** Fortschritt aus geplanter oder aus gelernter Zeit? | REQ-12: Der Erfüllungsgrad beruht nur auf gelernter Zeit. Geplante Zeit wird getrennt angezeigt. |
| F-3 | „Stunden pro Tag bis zur Prüfung“ | **Semantisch:** undefiniert bei einer Prüfung heute (Division durch 0) und bei übererfülltem Ziel (negativ) | REQ-13: max(0, …) und eine Sonderregel für 0 Resttage |
| F-4 | „Lerneinheit mit Dauer“ und „Lernziel“ | **Lexikalisch:** Einheit unklar (Minuten oder Stunden?) | REQ-08/REQ-10: Minuten (1–720); REQ-06: Lernziel in Stunden |
| F-5 | „Das System soll leicht bedienbar sein.“ | **Unterspezifiziert** (nicht prüfbar) | Verfeinert zu NFR-02 (a)–(c) mit messbaren Kriterien |

Alle Befunde sind in der Version v0.1 der Anforderungen eingearbeitet.
