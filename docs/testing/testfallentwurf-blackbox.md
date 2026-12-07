# Testfallentwurf Blackbox: Äquivalenzklassen und Grenzwerte

Vorgehen nach Vorlesung QS II: Eingaberaum je Merkmal definieren, in disjunkte und vollständige
Blöcke zerlegen, gültige und ungültige Klassen mit IDs versehen und an den Klassengrenzen
Grenzwerte ergänzen. **Jeder Testfall enthält höchstens eine ungültige Klasse.**

## 1 Äquivalenzklassen

| Merkmal (Anforderung) | Gültige Klassen | Ungültige Klassen |
|-----------------------|-----------------|-------------------|
| **1 Modulname** (REQ-02) | 1.1 nicht leer und noch nicht vergeben | 1.a leer oder nur Leerzeichen · 1.b gleicher Name vorhanden · 1.c gleicher Name in anderer Schreibweise vorhanden |
| **2 ECTS** (REQ-03) | 2.1: 1 ≤ x ≤ 30 | 2.a: x < 1 · 2.b: x > 30 · 2.c: keine ganze Zahl (z. B. „fünf“) |
| **3 Prüfungsdatum** (REQ-07) | 3.1: Datum ≥ heute | 3.a: Datum < heute · 3.b: kein gültiges Format (z. B. 10.02.2027) |
| **4 Lernziel in h** (REQ-07) | 4.1: h > 0 | 4.a: h ≤ 0 |
| **5 Dauer in min** (REQ-08, REQ-10) | 5.1: 1 ≤ m ≤ 720 | 5.a: m < 1 · 5.b: m > 720 |
| **6 Tagessumme geplant** (REQ-09) | 6.1: ≤ 480 → keine Warnung · 6.2: > 480 → Warnung (beide gültig, unterschiedliches Verhalten) | – |
| **7 Lerndatum** (REQ-10, REQ-11) | 7.1: keine Angabe (→ heute) · 7.2: Datum ≤ heute | 7.a: Datum > heute |
| **8 Modul-ID** (REQ-05 bis REQ-10) | 8.1: existiert | 8.a: existiert nicht |
| **9 Anzahl Prüfungen je Modul** (REQ-07) | 9.1: noch keine | 9.a: bereits eine |
| **10 Resttage** (REQ-13) | 10.1: 0 (Prüfung heute) · 10.2: > 0 | 10.a: < 0 (Prüfung vorbei → wird nicht angezeigt) |
| **11 Offene Stunden** (REQ-13) | 11.1: Ziel erreicht (= 0) · 11.2: Ziel nicht erreicht (> 0) | – |

## 2 Grenzwerte

| Merkmal | Grenze | Testwerte | erwartete Klasse | Testfall |
|---------|--------|-----------|------------------|----------|
| 2 ECTS | untere 1 | 0 · 1 · 2 | 2.a · 2.1 · 2.1 | TC-02 |
| 2 ECTS | obere 30 | 29 · 30 · 31 | 2.1 · 2.1 · 2.b | TC-02 |
| 5 Dauer | untere 1 | 0 · 1 · 2 | 5.a · 5.1 · 5.1 | TC-03, AT-03.2a |
| 5 Dauer | obere 720 | 719 · 720 · 721 | 5.1 · 5.1 · 5.b | TC-03, AT-03.2b |
| 4 Lernziel | 0 | −1 · 0 · 0,5 | 4.a · 4.a · 4.1 | TC-04 |
| 3 Prüfungsdatum | heute | gestern · heute | 3.a · 3.1 | TC-08, AT-02.2 |
| 7 Lerndatum | heute | heute · morgen | 7.2 · 7.a | TC-13, AT-04.2 |
| 6 Tagessumme | 480 | 480 · 481 | 6.1 · 6.2 | TC-11, AT-07.1/07.2 |
| 10 Resttage | 0 | gestern · heute · morgen | 10.a · 10.1 · 10.2 | TC-15, TC-16 |

Der Grenzwert 480/481 ist besonders wichtig: Wer „mehr als 8 Stunden“ als `>=` statt `>` umsetzt,
fällt nur mit dem Testwert 480 auf.

## 3 Kombinationsstrategie für die Prüfungsübersicht

Die Merkmale 10 (Resttage) und 11 (offene Stunden) beeinflussen gemeinsam das Ergebnis „h/Tag“.
Bei 2 × 2 gültigen Blöcken ist **All Combinations (ACoC)** mit 4 Tests günstig. Damit werden auch
Wechselwirkungen geprüft, z. B. „Prüfung heute *und* Ziel noch nicht erreicht“, wo ohne Sonderregel
durch 0 geteilt würde.

| Test | Resttage | Offene Stunden | erwartet h/Tag |
|------|----------|----------------|----------------|
| TC-15 a | 10.2 (10) | 11.2 (15,0) | 1,5 |
| TC-15 b | 10.2 (5) | 11.1 (0,0) | 0,0 |
| TC-15 c | 10.1 (0) | 11.2 (3,0) | 3,0 |
| TC-15 d | 10.1 (0) | 11.1 (0,0) | 0,0 |

## 4 Abdeckung der Klassen (Each Choice)

| Klasse | Testfälle |
|--------|-----------|
| 1.1, 1.a, 1.b | TC-01, TC-06, AT-01.1–01.3 |
| 1.c | TC-06b, TC-23, AT-01.3b |
| 2.1, 2.a, 2.b | TC-02 |
| 2.c, 3.b | argparse (Typfehler) bzw. TC-32b |
| 3.1, 3.a | TC-08, AT-02.1, AT-02.2 |
| 4.1, 4.a | TC-04, AT-02.4 |
| 5.1, 5.a, 5.b | TC-03, AT-03.2a/b |
| 6.1, 6.2 | TC-11, AT-07.1, AT-07.2 |
| 7.1, 7.2, 7.a | TC-12, TC-13, AT-04.1, AT-04.2 |
| 8.1, 8.a | TC-07, TC-09, TC-11b, TC-13b, AT-02.3 |
| 9.1, 9.a | TC-10, AT-02.5 |
| 10.1, 10.2, 10.a | TC-15, TC-16, AT-06.1b |
| 11.1, 11.2 | TC-15, AT-06.2, AT-06.3 |
