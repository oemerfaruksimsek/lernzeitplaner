# language: de
# US-02 Prüfung erfassen (REQ-06, REQ-07)
Funktionalität: Prüfung erfassen

  Szenario: AT-02.1 Prüfung mit Lernziel erfassen
    Angenommen heute ist der "2027-01-10"
    Und das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp pruefung-neu 1 2027-02-10 --stunden 30` ausführe
    Dann ist der Vorgang erfolgreich
    Und zeigt `lzp pruefungen` die Zeile "SE | 2027-02-10 | 31 | 30.0 | 1.0"

  Szenario: AT-02.2 Prüfungsdatum in der Vergangenheit
    Angenommen heute ist der "2027-01-10"
    Und das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp pruefung-neu 1 2027-01-09 --stunden 30` ausführe
    Dann erscheint eine Fehlermeldung mit "Vergangenheit"

  Szenario: AT-02.3 Unbekanntes Modul
    Wenn ich `lzp pruefung-neu 9 2027-02-10 --stunden 30` ausführe
    Dann lautet die Fehlermeldung "Fehler: Modul 9 nicht gefunden."

  Szenario: AT-02.4 Lernziel von 0 Stunden
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Wenn ich `lzp pruefung-neu 1 2027-02-10 --stunden 0` ausführe
    Dann erscheint eine Fehlermeldung mit "Lernziel"

  Szenario: AT-02.5 Zweite Prüfung für dasselbe Modul
    Angenommen das Modul "SE" mit 5 ECTS existiert
    Und für Modul 1 ist eine Prüfung am "2027-02-10" mit 30 Stunden erfasst
    Wenn ich `lzp pruefung-neu 1 2027-02-20 --stunden 10` ausführe
    Dann erscheint eine Fehlermeldung mit "bereits eine Prüfung"
