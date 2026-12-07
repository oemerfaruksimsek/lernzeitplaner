# language: de
# US-05 Soll-Ist-Auswertung (REQ-12), US-06 Prüfungsübersicht (REQ-13)
Funktionalität: Fortschritt auswerten

  Szenario: AT-05.1 Soll-Ist-Vergleich
    Angenommen heute ist der "2027-01-10"
    Und das Modul "SE" mit 5 ECTS existiert
    Und für Modul 1 ist eine Prüfung am "2027-02-10" mit 20 Stunden erfasst
    Und für Modul 1 am "2027-01-20" 180 Minuten geplant sind
    Und für Modul 1 heute 300 Minuten gelernt wurden
    Dann zeigt `lzp auswertung` die Zeile "SE | 20.0 | 3.0 | 5.0 | 25 %"

  Szenario: AT-05.2 Modul ohne Prüfung
    Angenommen das Modul "Mathe" mit 6 ECTS existiert
    Dann zeigt `lzp auswertung` die Zeile "Mathe | – | 0.0 | 0.0 | –"

  Szenario: AT-06.1 Sortierung nach Datum
    Angenommen heute ist der "2027-01-10"
    Und das Modul "A" mit 5 ECTS existiert
    Und das Modul "B" mit 5 ECTS existiert
    Und für Modul 1 ist eine Prüfung am "2027-03-01" mit 10 Stunden erfasst
    Und für Modul 2 ist eine Prüfung am "2027-02-01" mit 10 Stunden erfasst
    Dann zeigt `lzp pruefungen` die Module in der Reihenfolge "B, A"

  Szenario: AT-06.1b Vergangene Prüfungen erscheinen nicht
    Angenommen heute ist der "2027-01-10"
    Und das Modul "A" mit 5 ECTS existiert
    Und das Modul "B" mit 5 ECTS existiert
    Und für Modul 1 ist eine Prüfung am "2027-01-12" mit 10 Stunden erfasst
    Und für Modul 2 ist eine Prüfung am "2027-02-01" mit 10 Stunden erfasst
    Und heute ist der "2027-01-13"
    Dann zeigt `lzp pruefungen` die Module in der Reihenfolge "B"

  Szenario: AT-06.2 Nötige Stunden pro Tag
    Angenommen heute ist der "2027-01-10"
    Und das Modul "SE" mit 5 ECTS existiert
    Und für Modul 1 ist eine Prüfung am "2027-01-20" mit 20 Stunden erfasst
    Und für Modul 1 heute 300 Minuten gelernt wurden
    Dann zeigt `lzp pruefungen` die Zeile "SE | 2027-01-20 | 10 | 15.0 | 1.5"

  Szenario: AT-06.3 Lernziel erreicht
    Angenommen heute ist der "2027-01-10"
    Und das Modul "SE" mit 5 ECTS existiert
    Und für Modul 1 ist eine Prüfung am "2027-01-20" mit 1 Stunden erfasst
    Und für Modul 1 heute 90 Minuten gelernt wurden
    Dann zeigt `lzp pruefungen` die Zeile "SE | 2027-01-20 | 10 | 0.0 | 0.0"
