# 4.3 Detaillierte funktionale Anforderungen

Die User Stories sind für eine eindeutige Umsetzung und Prüfung noch zu abstrakt. Sie werden deshalb
in detaillierte Anforderungen nach der **Satzschablone von Pohl und Rupp** verfeinert (Kursbuch
Abb. 2.7):

- *Das System muss* [Prozesswort] OBJEKT …
- *Falls* [Bedingung], *muss das System* …
- *Das System muss* [jemandem] *die Möglichkeit bieten*, OBJEKT [Prozesswort].

„Heute“ meint immer das Datum der Systemuhr des Rechners (Annahme A-02). Die Priorität steht in
[09-priorisierung.md](09-priorisierung.md).

| ID | Detaillierte Anforderung | verfeinert | Abhängig von |
|----|--------------------------|------------|--------------|
| REQ-01 | Das System muss Studierenden die Möglichkeit bieten, ein Modul mit Namen und ECTS-Punkten anzulegen. | US-01 | – |
| REQ-02 | Falls der Modulname nach Entfernen der Leerzeichen am Rand leer ist oder bereits ein Modul mit diesem Namen existiert (ohne Unterscheidung von Groß-/Kleinschreibung), muss das System das Anlegen ablehnen und eine Fehlermeldung ausgeben. | US-01 | REQ-01 |
| REQ-03 | Falls die ECTS-Punkte keine ganze Zahl zwischen 1 und 30 sind, muss das System das Anlegen ablehnen und eine Fehlermeldung ausgeben. | US-01 | REQ-01 |
| REQ-04 | Das System muss Studierenden die Möglichkeit bieten, alle Module mit ID, Name und ECTS aufzulisten. | US-01 | REQ-01 |
| REQ-05 | Das System muss Studierenden die Möglichkeit bieten, ein Modul anzugeben und zu löschen. Dabei muss das System die zugehörige Prüfung und alle Lerneinheiten des Moduls mitlöschen. | US-01 | REQ-01 |
| REQ-06 | Das System muss Studierenden die Möglichkeit bieten, zu einem Modul eine Prüfung mit Datum (JJJJ-MM-TT) und Lernziel in Stunden zu erfassen. | US-02 | REQ-01 |
| REQ-07 | Falls das Modul nicht existiert, das Prüfungsdatum vor heute liegt, das Lernziel ≤ 0 Stunden ist oder das Modul bereits eine Prüfung hat, muss das System das Erfassen ablehnen und eine Fehlermeldung ausgeben. | US-02 | REQ-06 |
| REQ-08 | Das System muss Studierenden die Möglichkeit bieten, eine Lerneinheit mit Modul, Datum und Dauer von 1 bis 720 Minuten als *geplant* zu speichern. | US-03 | REQ-01 |
| REQ-09 | Falls nach dem Speichern einer geplanten Lerneinheit die Summe der geplanten Minuten dieses Tages über alle Module mehr als 480 beträgt, muss das System die Einheit trotzdem speichern und zusätzlich eine Warnung mit der geplanten Tagessumme in Stunden ausgeben. | US-07 | REQ-08 |
| REQ-10 | Das System muss Studierenden die Möglichkeit bieten, eine Lerneinheit mit Modul, Dauer von 1 bis 720 Minuten und optional Datum und Notiz als *erledigt* zu speichern. Ohne Datum muss das System das heutige Datum verwenden. | US-04 | REQ-01 |
| REQ-11 | Falls das Datum einer erledigten Lerneinheit nach heute liegt, muss das System das Speichern ablehnen und auf den Befehl zum Planen hinweisen. | US-04 | REQ-10 |
| REQ-12 | Das System muss je Modul das Lernziel, die geplanten und die gelernten Stunden (eine Nachkommastelle) sowie den Erfüllungsgrad = gelernte Stunden ÷ Lernziel × 100, auf ganze Prozent gerundet, anzeigen. Hat das Modul keine Prüfung, muss das System Lernziel und Erfüllungsgrad als „–“ anzeigen. | US-05 | REQ-06, REQ-08, REQ-10 |
| REQ-13 | Das System muss alle Prüfungen mit Datum ≥ heute aufsteigend nach Datum mit Resttagen (Prüfungsdatum − heute), offenen Stunden = max(0, Lernziel − gelernte Stunden) und Stunden pro Tag = offene Stunden ÷ Resttage anzeigen. Bei 0 Resttagen entsprechen die Stunden pro Tag den offenen Stunden. | US-06 | REQ-06, REQ-10 |

**Fehlermeldungen** werden immer als eine Zeile `Fehler: <Text>` ausgegeben (NFR-02).

## Requirements-to-requirements-Traceability
Die Spalte „Abhängig von“ zeigt, dass alle Anforderungen auf REQ-01 (Modul anlegen) aufbauen.
REQ-12 und REQ-13 brauchen zusätzlich Daten aus der Erfassung. Diese Abhängigkeiten bestimmen die
Reihenfolge der Umsetzung.
