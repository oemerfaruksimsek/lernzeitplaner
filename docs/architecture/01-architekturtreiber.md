# Architekturtreiber

Die geforderten Eigenschaften bestimmen maßgeblich, wie die Architektur aussehen muss. Treiber
sind die zentralen Use Cases (UC-01 bis UC-05), die Qualitätsanforderungen NFR-01 bis NFR-05 und
die Randbedingungen C-01 bis C-05.

## Utility Tree

Die Qualitätsanforderungen werden zu messbaren **Qualitätsszenarien (QS)** verfeinert. Die Bewertung
(Wichtigkeit, Schwierigkeit) mit H/M/N bestimmt die Reihenfolge im Attribute-Driven Design und in
der Bewertung ([03-bewertung.md](03-bewertung.md)).

```mermaid
flowchart LR
    U(("Utility"))
    U --> W["Wartbarkeit"]
    U --> S["Sicherheit"]
    U --> UX["Usability"]
    U --> E["Effizienz"]
    U --> P["Portabilität"]
    W --> W1["Testbarkeit"] --> QS1["QS-1 (H,M): Ein Entwickler testet die Berechnung<br/>der Prüfungsübersicht → läuft ohne Datenbank,<br/>datumsunabhängig, &lt; 1 s für alle Unit-Tests"]
    W --> W2["Modularität"] --> QS2["QS-2 (H,M): Eine Oberfläche wird ergänzt bzw.<br/>die Speicherung getauscht → Änderung nur in<br/>einer Schicht, Services unverändert"]
    S --> S1["Vertraulichkeit"] --> QS3["QS-3 (H,N): Normaler Betrieb, beliebiger Befehl<br/>→ 0 Netzwerkverbindungen, Daten nur in<br/>lokaler Datei"]
    UX --> UX1["Schutz vor Fehlbedienung"] --> QS4["QS-4 (H,N): Nutzerin gibt ungültiges Datum ein<br/>→ genau eine Zeile 'Fehler: …', Exit-Code 1,<br/>kein Stacktrace"]
    E --> E1["Zeitverhalten"] --> QS5["QS-5 (M,N): 1 000 Lerneinheiten, Auswertung<br/>aufrufen → Ergebnis in &lt; 1 s"]
    P --> P1["Installierbarkeit"] --> QS6["QS-6 (M,N): Neuer Rechner mit Python ≥ 3.10<br/>→ lauffähig ohne Fremdpakete, ≤ 2 Befehle"]
```

| QS | NFR | Stimulus → Antwort, Metrik | (Wichtigkeit, Schwierigkeit) |
|----|-----|----------------------------|------------------------------|
| QS-1 | NFR-04 | Unit-Test der Kernlogik → läuft ohne DB und unabhängig vom Tagesdatum; alle Unit-Tests < 1 s | (H, M) |
| QS-2 | NFR-04 | Neue Präsentation oder neue Speicherung → nur eine Schicht ändert sich | (H, M) |
| QS-3 | NFR-03 | Jeder Befehl → 0 Netzwerkverbindungen | (H, N) |
| QS-4 | NFR-02 | Fehleingabe → 1 Zeile `Fehler:`, Exit-Code 1 | (H, N) |
| QS-5 | NFR-01 | Auswertung bei 1 000 Einheiten → < 1 s | (M, N) |
| QS-6 | NFR-05 | Installation → nur Standardbibliothek, ≤ 2 Befehle | (M, N) |

## Randbedingungen mit Architekturwirkung
- **C-02 (Einzelarbeit, begrenzter Aufwand):** Die Architektur muss einfach bleiben. Verteilte
  Stile scheiden aus.
- **C-04 (Python):** Technologie-Stack (ADR-05)
- **C-05 (DSGVO) und A-03 (eine Person):** lokale Einzelplatzanwendung, kein Server
