# 5 Nichtfunktionale Anforderungen (Qualitätsanforderungen)

Jede Qualitätsanforderung ist einem Merkmal nach **ISO/IEC 25010** zugeordnet und so konkret
formuliert, dass sich entscheiden lässt, ob sie erfüllt ist. Allgemeine Formulierungen wie „das
System soll benutzerfreundlich sein“ sind verfeinert. In der Architektur werden die Anforderungen
als Qualitätsszenarien im Utility Tree weitergeführt
([../architecture/01-architekturtreiber.md](../architecture/01-architekturtreiber.md)).

| ID | ISO/IEC 25010 (Merkmal → Teilmerkmal) | Anforderung | Begründung | Nachweis |
|----|---------------------------------------|-------------|------------|----------|
| NFR-01 | Effizienz → Zeitverhalten | Bei 5 Modulen und 1 000 Lerneinheiten muss das System Auswertung (REQ-12) und Prüfungsübersicht (REQ-13) zusammen in **weniger als 1 Sekunde** berechnen. | Ein Kommandozeilenwerkzeug muss sofort reagieren. 1 000 Einheiten entsprechen etwa einem Semester mit 7 Lernsitzungen pro Tag. | TC-30 |
| NFR-02 | Usability → Schutz vor Fehlbedienung, Erlernbarkeit | (a) Jeder Befehl muss mit `--help` eine deutsche Beschreibung aller Parameter ausgeben. (b) Bei fachlich ungültigen Eingaben muss das System genau eine Zeile `Fehler: …` ausgeben, mit Exit-Code 1 enden und **keinen Stacktrace** zeigen. (c) Eine Person, die das System nicht kennt, muss mit dem README in **≤ 5 Minuten** ein Modul, eine Prüfung und eine Lerneinheit anlegen können. | Die Zielgruppe nutzt das Werkzeug nebenbei. Verständliche Rückmeldungen verhindern Fehlbedienung und Abbruch. | TC-31, TC-32, AT-08 (manuell) |
| NFR-03 | Sicherheit → Vertraulichkeit | Das System muss alle Daten ausschließlich in einer lokalen Datei speichern, deren Pfad wählbar ist (`--db` bzw. Umgebungsvariable `LZP_DB`). Das System darf **keine Netzwerkverbindung** aufbauen. | Lernverhalten ist personenbezogen (Z-4, Datensparsamkeit nach DSGVO). | TC-33 |
| NFR-04 | Wartbarkeit → Modularität, Testbarkeit | (a) `ruff check` muss 0 Befunde melden. (b) Jede öffentliche Klasse und Methode muss einen Docstring haben. (c) Die Geschäftslogik muss ohne Datenbank testbar sein. | Anforderung der Aufgabenstellung (Coding-Standard) und Grundlage für spätere Änderungen. | Linter-Lauf in CI, Unit-Tests mit Test-Doubles |
| NFR-05 | Portabilität → Installierbarkeit | Das System muss mit Python ≥ 3.10 **nur mit der Standardbibliothek** unter Windows, macOS und Linux laufen. Die Installation darf höchstens 2 Befehle laut README erfordern. | Keine Abhängigkeiten heißt keine Installationsprobleme. Die Bewertung muss auf jedem Rechner möglich sein. | CI-Lauf, README |
