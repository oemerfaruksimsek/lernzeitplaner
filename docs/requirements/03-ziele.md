# 3 Ziele

Ziele beschreiben den Zustand, den das System herbeiführen soll. Sie liefern die Begründung
(Rationale) für die Epics und User Stories. Notation nach Kursbuch Abb. 2.4:
**durchgezogene Kanten = UND-Zerlegung**, **gestrichelte Kanten = ODER-Zerlegung**,
**rot gepunktet = Exclude (Konflikt)**.

## 3.1 Zielbaum

```mermaid
flowchart TD
    Z0["Z-0 Studierende gehen gut vorbereitet<br/>in ihre Prüfungen"]
    Z1["Z-1 Lernbedarf je Prüfung<br/>ist bekannt"]
    Z2["Z-2 Lernzeit ist im Voraus<br/>eingeplant"]
    Z3["Z-3 Lernfortschritt ist<br/>transparent"]
    Z4["Z-4 Lerndaten bleiben privat"]
    Z5["Z-5 Werkzeug ist mit geringem<br/>Aufwand nutzbar"]
    Z31["Z-3.1 Soll-Ist-Vergleich<br/>je Modul sehen"]
    Z32["Z-3.2 Nötigen Lernaufwand pro Tag<br/>bis zur Prüfung sehen"]
    Z21["Z-2.1 Unrealistische Tagespläne<br/>vermeiden (optional)"]
    Z51["Z-5.1 Eingaben werden ohne<br/>Rückfrage angenommen"]

    Z0 --- Z1
    Z0 --- Z2
    Z0 --- Z3
    Z0 --- Z4
    Z0 --- Z5
    Z3 -.- Z31
    Z3 -.- Z32
    Z2 --- Z21
    Z5 --- Z51
    Z21 <-. "exclude" .-> Z51

    linkStyle 9 stroke:#c00,stroke-width:2px,stroke-dasharray:2 4
```

## 3.2 Erläuterung

| ID | Ziel | Zerlegung | Erläuterung |
|----|------|-----------|-------------|
| Z-0 | Studierende gehen gut vorbereitet in ihre Prüfungen. | UND (Z-1 bis Z-5) | Oberziel aus der Produktvision |
| Z-1 | Lernbedarf je Prüfung ist bekannt. | – | Prüfungstermin und Lernziel in Stunden sind erfasst. |
| Z-2 | Lernzeit ist im Voraus eingeplant. | UND (Z-2.1) | Feste Lernblöcke statt spontanem Lernen |
| Z-2.1 | Unrealistische Tagespläne vermeiden | – (optional) | Trägt positiv zu Z-2 bei, ist aber nicht zwingend. |
| Z-3 | Lernfortschritt ist transparent. | **ODER** (Z-3.1, Z-3.2) | Jede der beiden Sichten macht den Fortschritt bereits sichtbar. Beide zusammen sind besser. |
| Z-4 | Lerndaten bleiben privat. | – | Lernverhalten ist personenbezogen. |
| Z-5 | Werkzeug ist mit geringem Aufwand nutzbar. | UND (Z-5.1) | Sonst wird nach der Lernsitzung nichts erfasst. |
| Z-5.1 | Eingaben werden ohne Rückfrage angenommen. | – | Ein Befehl genügt, keine Bestätigungsdialoge. |

**Konflikt (Exclude) Z-2.1 ↔ Z-5.1:** Eine harte Sperre bei Überplanung würde Rückfragen oder
Korrekturen erzwingen. Das widerspricht Z-5.1. **Auflösung (kreative Lösung):** Das System
speichert die Planung trotzdem und gibt nur eine Warnung aus (REQ-09).
