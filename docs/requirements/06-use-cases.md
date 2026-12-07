# 4.3 Use Cases

## Use-Case-Diagramm

![Use-Case-Diagramm Lernzeitplaner](img/use-case-diagramm.svg)

*Quelle: [img/use-case-diagramm.dot](img/use-case-diagramm.dot) (Graphviz).*

- **Assoziation:** Studierende:r ↔ UC-01 bis UC-05; Systemuhr ↔ UC-02, UC-04, UC-05 (liefert das
  heutige Datum)
- **«include»:** UC-03 *Lerneinheit planen* bindet immer *Tagesplanung prüfen* ein (REQ-09).
- **«extend»:** *Überplanung melden* erweitert *Tagesplanung prüfen* nur unter der Bedingung
  „Tagessumme > 480 min“.

## Use-Case-Templates

Felder nach Kursbuch Tabelle 2.2. Felder ohne Inhalt sind weggelassen.

### UC-01 Modul verwalten

| Attribut | Wert |
|----------|------|
| **Name / ID** | Modul verwalten / UC-01 |
| **Priorität** | hoch (Critical) |
| **Akteure** | Studierende:r |
| **Beschreibung** | Studierende legen ein Modul an, listen Module auf oder löschen ein Modul. |
| **Trigger** | Ein neues Semester beginnt oder ein Modul wird abgewählt. |
| **Vorbedingungen** | Die Anwendung ist installiert. |
| **Nachbedingungen** | Das Modul ist gespeichert bzw. samt Prüfung und Lerneinheiten gelöscht. |
| **Szenario (Anlegen)** | 1. Studierende gibt `modul-neu "<Name>" --ects <n>` ein. 2. Das System prüft Name und ECTS (REQ-02, REQ-03). 3. Das System speichert das Modul. 4. Das System gibt die neue ID aus. |
| **Alternativszenarien** | 2a. Name leer oder bereits vorhanden: Das System gibt eine Fehlermeldung aus. Ende ohne Speichern. 2b. ECTS außerhalb von 1–30: Fehlermeldung, Ende. *Auflisten:* `module` zeigt alle Module (REQ-04). *Löschen:* `modul-loeschen <id>` löscht das Modul (REQ-05). Bei einer unbekannten ID gibt das System eine Fehlermeldung aus. |
| **Häufigkeit** | selten (wenige Male pro Semester) |
| **Anforderungen** | REQ-01 bis REQ-05 |

### UC-02 Prüfung erfassen

| Attribut | Wert |
|----------|------|
| **Name / ID** | Prüfung erfassen / UC-02 |
| **Priorität** | hoch (Critical) |
| **Akteure** | Studierende:r, Systemuhr |
| **Beschreibung** | Studierende hinterlegen Prüfungsdatum und Lernziel in Stunden für ein Modul. |
| **Trigger** | Der Prüfungsplan wird veröffentlicht. |
| **Vorbedingungen** | Das Modul existiert (UC-01). |
| **Nachbedingungen** | Die Prüfung ist gespeichert und erscheint in der Prüfungsübersicht. |
| **Szenario** | 1. Studierende gibt `pruefung-neu <modul-id> <JJJJ-MM-TT> --stunden <h>` ein. 2. Das System prüft, ob das Modul existiert. 3. Das System fragt das heutige Datum von der Systemuhr ab und prüft, ob das Prüfungsdatum ≥ heute ist. 4. Das System prüft, ob das Lernziel > 0 ist und das Modul noch keine Prüfung hat. 5. Das System speichert die Prüfung und bestätigt sie. |
| **Alternativszenarien** | 2a. Modul unbekannt: Fehlermeldung. 3a. Datum in der Vergangenheit oder ungültiges Format: Fehlermeldung. 4a. Lernziel ≤ 0 oder schon eine Prüfung vorhanden: Fehlermeldung. |
| **Häufigkeit** | selten (einmal je Modul und Semester) |
| **Abhängigkeiten** | UC-01 |
| **Anforderungen** | REQ-06, REQ-07 |

### UC-03 Lerneinheit planen

| Attribut | Wert |
|----------|------|
| **Name / ID** | Lerneinheit planen / UC-03 |
| **Priorität** | mittel (Standard) |
| **Akteure** | Studierende:r |
| **Beschreibung** | Studierende reservieren Lernzeit für einen bestimmten Tag. |
| **Trigger** | Wochenplanung, z. B. sonntags |
| **Vorbedingungen** | Das Modul existiert. |
| **Nachbedingungen** | Die geplante Lerneinheit ist gespeichert. |
| **Szenario** | 1. Studierende gibt `planen <modul-id> <JJJJ-MM-TT> <minuten>` ein. 2. Das System prüft das Modul und die Dauer (1–720 Minuten). 3. Das System speichert die Lerneinheit als „geplant“. 4. Das System prüft die Tagesplanung (include): Es summiert alle geplanten Minuten des Tages. 5. Das System bestätigt die Planung. |
| **Alternativszenarien** | 2a. Modul unbekannt oder Dauer ungültig: Fehlermeldung, nichts wird gespeichert. 4a. Summe > 480 Minuten (extend „Überplanung melden“): Das System gibt zusätzlich eine Warnung mit der Tagessumme aus. Weiter mit 5. |
| **Includes** | Tagesplanung prüfen |
| **Extensions** | Überplanung melden (bei Summe > 480 min) |
| **Häufigkeit** | mittel (mehrmals pro Woche) |
| **Anforderungen** | REQ-08, REQ-09 |

### UC-04 Gelernte Zeit erfassen

| Attribut | Wert |
|----------|------|
| **Name / ID** | Gelernte Zeit erfassen / UC-04 |
| **Priorität** | hoch (Critical) |
| **Akteure** | Studierende:r, Systemuhr |
| **Beschreibung** | Nach einer Lernsitzung wird die tatsächlich gelernte Zeit festgehalten. |
| **Trigger** | Eine Lernsitzung ist beendet. |
| **Vorbedingungen** | Das Modul existiert. |
| **Nachbedingungen** | Die Lerneinheit ist als „erledigt“ gespeichert und fließt in die Auswertung ein. |
| **Szenario** | 1. Studierende gibt `lernen <modul-id> <minuten>` ein, optional mit `--datum` und `--notiz`. 2. Ohne `--datum` verwendet das System das heutige Datum der Systemuhr. 3. Das System prüft, ob das Datum nicht nach heute liegt. 4. Das System prüft das Modul und die Dauer. 5. Das System speichert die Lerneinheit als „erledigt“ und bestätigt sie. |
| **Alternativszenarien** | 3a. Datum in der Zukunft: Fehlermeldung mit dem Hinweis auf `planen`. 4a. Modul unbekannt oder Dauer ungültig: Fehlermeldung. |
| **Häufigkeit** | hoch (nach jeder Lernsitzung) |
| **Annahmen** | Die Systemuhr ist korrekt eingestellt (A-02). |
| **Anforderungen** | REQ-10, REQ-11 |

### UC-05 Fortschritt auswerten

| Attribut | Wert |
|----------|------|
| **Name / ID** | Fortschritt auswerten / UC-05 |
| **Priorität** | hoch (Critical) |
| **Akteure** | Studierende:r, Systemuhr |
| **Beschreibung** | Die Studierende sieht den Soll-Ist-Stand je Modul (`auswertung`) bzw. den nötigen Lernaufwand bis zu den Prüfungen (`pruefungen`). |
| **Trigger** | Die Studierende möchte ihren Stand prüfen. |
| **Vorbedingungen** | – (ohne Daten gibt das System einen Hinweis aus) |
| **Nachbedingungen** | Die Daten bleiben unverändert. |
| **Szenario** | 1. Studierende gibt `auswertung` ein. 2. Das System berechnet je Modul Ziel, geplante und gelernte Stunden sowie den Erfüllungsgrad (REQ-12). 3. Das System gibt eine Tabelle aus. |
| **Alternativszenarien** | 1a. Studierende gibt `pruefungen` ein: Das System fragt das heutige Datum ab und berechnet je anstehender Prüfung Resttage, offene Stunden und Stunden pro Tag (REQ-13). Weiter mit 3. 2a. Modul ohne Prüfung: Ziel und Erfüllungsgrad werden als „–“ angezeigt. 2b. Keine Daten vorhanden: Das System gibt einen Hinweis aus. |
| **Häufigkeit** | hoch |
| **Anforderungen** | REQ-12, REQ-13 |

## Aktivitätsdiagramm UC-04 Gelernte Zeit erfassen

```mermaid
flowchart TD
    S((" ")) --> A1("Befehl lernen eingeben")
    A1 --> D1{"Datum angegeben?"}
    D1 -- nein --> A2("Heutiges Datum übernehmen")
    D1 -- ja --> D2{"Datum nach heute?"}
    D2 -- ja --> E1("Fehlermeldung: 'planen' verwenden")
    D2 -- nein --> D3
    A2 --> D3{"Modul vorhanden und<br/>1 ≤ Minuten ≤ 720?"}
    D3 -- nein --> E2("Fehlermeldung ausgeben")
    D3 -- ja --> A3("Lerneinheit als 'erledigt' speichern")
    A3 --> O1[/"Lerneinheit"/]
    O1 --> A4("Bestätigung ausgeben")
    E1 --> F(((" ")))
    E2 --> F
    A4 --> F
    style S fill:#000,stroke:#000
    style F fill:#000,stroke:#000
```

*Aktionen sind abgerundete Rechtecke, Entscheidungen Rauten. Start- und Endknoten sind schwarze Kreise.
Der Objektknoten „Lerneinheit“ ist als Parallelogramm dargestellt.*

## Sequenzdiagramm UC-03 Lerneinheit planen (Anforderungsebene)

Das System wird als Black Box (`:Lernzeitplaner`) betrachtet. Die Interaktionen im Inneren zeigt
der Detailentwurf ([../design/verhaltensmodelle.md](../design/verhaltensmodelle.md)).

```mermaid
sequenceDiagram
    title sd Lerneinheit planen
    actor S as :Studierende
    participant L as :Lernzeitplaner
    S->>L: planen(modul_id, datum, minuten)
    alt Modul unbekannt oder Dauer ungültig
        L-->>S: Fehlermeldung
    else gültig
        L->>L: Lerneinheit speichern
        L->>L: Tagessumme berechnen
        opt Tagessumme > 480 min
            L-->>S: Warnung (geplante Stunden)
        end
        L-->>S: Bestätigung
    end
```
