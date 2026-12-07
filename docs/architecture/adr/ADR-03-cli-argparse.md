# ADR-03: Kommandozeilenoberfläche mit argparse

## Kontext
- Die Nutzerinnen brauchen eine Oberfläche. Optionen: grafische Oberfläche (Tkinter),
  Weboberfläche oder Kommandozeile.
- Begrenzter Aufwand (C-02). Bewertet werden vor allem die Artefakte, nicht die Optik.
- Hilfe zu jedem Befehl und verständliche Fehler sind gefordert (QS-4, NFR-02). Die Lösung soll
  ohne Fremdpakete auskommen (NFR-05).

## Entscheidung
Wir bauen eine **Kommandozeilenoberfläche mit Unterbefehlen** (`modul-neu`, `module`,
`modul-loeschen`, `pruefung-neu`, `planen`, `lernen`, `auswertung`, `pruefungen`) mit `argparse`
aus der Standardbibliothek. Alle Texte sind auf Deutsch. Fachliche Fehler werden zentral in `main()`
abgefangen und als `Fehler: …` mit Exit-Code 1 ausgegeben.

**Begründung:** argparse erzeugt `--help` und Typprüfungen ohne Zusatzaufwand. Eine Weboberfläche
bräuchte einen Server (Konflikt mit QS-3). Eine GUI kostet für denselben Funktionsumfang deutlich
mehr Zeit.

## Status
Akzeptiert

## Konsequenzen
- \+ `--help` für jeden Befehl ist automatisch vorhanden (NFR-02a).
- \+ Die CLI lässt sich im Systemtest direkt über `main([...])` aufrufen und die Ausgabe prüfen.
- − Für Menschen ohne Terminal-Erfahrung ist eine CLI weniger zugänglich. Das README mit Beispielen
  soll das ausgleichen (NFR-02c, AT-08).
- − Eine spätere GUI braucht eine neue Präsentationsschicht. Dank ADR-01 bleiben die Services
  unverändert.
