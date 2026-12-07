# language: de
# US-03 Lerneinheit planen (REQ-08), US-07 Überplanungswarnung (REQ-09)
Funktionalität: Lerneinheiten planen

  Szenario: AT-03.1 Geplante Zeit erscheint in der Auswertung
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp planen 1 2027-01-20 90` ausführe
    Dann ist der Vorgang erfolgreich
    Und zeigt `lzp auswertung` die Zeile "SE | – | 1.5 | 0.0 | –"

  Szenario: AT-03.2a Dauer 0 Minuten wird abgelehnt
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp planen 1 2027-01-20 0` ausführe
    Dann erscheint eine Fehlermeldung mit "Dauer"

  Szenario: AT-03.2b Dauer 721 Minuten wird abgelehnt
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp planen 1 2027-01-20 721` ausführe
    Dann erscheint eine Fehlermeldung mit "Dauer"

  Szenario: AT-07.1 Mehr als 8 Stunden an einem Tag
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Und für Modul 1 am "2027-01-20" 420 Minuten geplant sind
    Wenn ich `lzp planen 1 2027-01-20 90` ausführe
    Dann ist der Vorgang erfolgreich
    Und enthält die Ausgabe "Warnung: Für 2027-01-20 sind 8.5 h geplant"

  Szenario: AT-07.2 Genau 8 Stunden ohne Warnung
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Und für Modul 1 am "2027-01-20" 420 Minuten geplant sind
    Wenn ich `lzp planen 1 2027-01-20 60` ausführe
    Dann ist der Vorgang erfolgreich
    Und enthält die Ausgabe nicht "Warnung"
