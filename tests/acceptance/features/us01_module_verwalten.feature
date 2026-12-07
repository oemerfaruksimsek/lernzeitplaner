# language: de
# US-01 Module verwalten (REQ-01 bis REQ-05)
Funktionalität: Module verwalten

  Szenario: AT-01.1 Modul anlegen und auflisten
    Angenommen heute ist der "2027-01-10"
    Wenn ich `lzp modul-neu "Software Engineering" --ects 5` ausführe
    Dann ist der Vorgang erfolgreich
    Und zeigt `lzp module` die Zeile "1 | Software Engineering | 5"

  Szenario: AT-01.2 Leerer Modulname wird abgelehnt
    Wenn ich `lzp modul-neu "" --ects 5` ausführe
    Dann lautet die Fehlermeldung "Fehler: Name darf nicht leer sein."
    Und zeigt `lzp module` die Zeile "Noch keine Module angelegt."

  Szenario: AT-01.3 Doppelter Modulname wird abgelehnt
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp modul-neu "SE" --ects 5` ausführe
    Dann erscheint eine Fehlermeldung mit "existiert bereits"

  Szenario: AT-01.3b Gleicher Name in anderer Schreibweise wird abgelehnt
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp modul-neu "se" --ects 5` ausführe
    Dann erscheint eine Fehlermeldung mit "existiert bereits"

  Szenario: AT-01.4 Löschen entfernt Prüfung und Lerneinheiten
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Und für Modul 1 ist eine Prüfung am "2027-02-10" mit 30 Stunden erfasst
    Und für Modul 1 heute 60 Minuten gelernt wurden
    Wenn ich `lzp modul-loeschen 1` ausführe
    Dann ist der Vorgang erfolgreich
    Und zeigt `lzp pruefungen` die Zeile "Keine anstehenden Prüfungen."
    Und zeigt `lzp auswertung` die Zeile "Noch keine Module angelegt."
