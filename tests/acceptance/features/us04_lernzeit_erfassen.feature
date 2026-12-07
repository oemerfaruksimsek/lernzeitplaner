# language: de
# US-04 Gelernte Zeit erfassen (REQ-10, REQ-11)
Funktionalität: Gelernte Zeit erfassen

  Szenario: AT-04.1 Ohne Datum gilt heute
    Angenommen heute ist der "2027-01-10"
    Und das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp lernen 1 60` ausführe
    Dann ist der Vorgang erfolgreich
    Und enthält die Ausgabe "am 2027-01-10, 60 min"

  Szenario: AT-04.2 Datum in der Zukunft wird abgelehnt
    Angenommen heute ist der "2027-01-10"
    Und das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp lernen 1 60 --datum 2027-01-11` ausführe
    Dann erscheint eine Fehlermeldung mit "planen"
