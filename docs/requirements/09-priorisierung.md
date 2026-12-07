# Priorisierung

## Kriterien
Nach Kursbuch 2.7.2 werden vor der Priorisierung die Kriterien festgelegt:

1. **Wert aus Nutzersicht:** Wie stark trägt die Story zum Oberziel Z-0 bei?
2. **Abhängigkeiten:** Bauen andere Stories darauf auf (Requirements-to-requirements-Traceability)?
3. **Aufwand und Risiko:** Wie teuer und unsicher ist die Umsetzung bis zur Abgabe (C-01, C-02)?

## Verfahren: Cumulative Voting (100-Dollar-Methode)
Ein Ranking zeigt nur die Reihenfolge, nicht den Abstand zwischen den Prioritäten. Bei einer
Gruppierung kann man alle Stories als „kritisch“ einstufen. **Cumulative Voting** erzwingt dagegen
echte Trade-offs: Mehr Gewicht für eine Story geht nur auf Kosten einer anderen. Deshalb wurde
dieses Verfahren gewählt. Bei 7 Stories liegt der Durchschnitt bei 100 ÷ 7 ≈ 14 $.

Abgestimmt hat der Entwickler (SH-02), der zugleich Nutzer ist (SH-01). Die Sicht des Lehrenden
(SH-03) ist über die Randbedingungen berücksichtigt. Weitere Stakeholder lassen sich jederzeit mit
eigenen 100 $ ergänzen.

| Story | Kurzbeschreibung | $ | Gruppe | Begründung (Rationale) |
|-------|------------------|---|--------|------------------------|
| US-05 | Soll-Ist-Auswertung | 20 | **Critical** | Kernnutzen der Vision. Ohne diese Story liefert das Produkt keinen Wert. |
| US-04 | Gelernte Zeit erfassen | 18 | **Critical** | Liefert die Ist-Daten für den Vergleich. Wird am häufigsten genutzt. |
| US-02 | Prüfung erfassen | 18 | **Critical** | Liefert die Sollgröße (Lernziel) und den Termin. |
| US-01 | Module verwalten | 15 | **Critical** | Alle anderen Stories hängen davon ab. Geringer Aufwand. |
| US-06 | Prüfungsübersicht (h/Tag) | 12 | Standard | Hoher Zusatznutzen (Z-3.2). Z-3 ist aber schon über US-05 erreichbar (ODER-Zerlegung). |
| US-03 | Lerneinheit planen | 12 | Standard | Wichtig für Z-2, das Produkt ist aber auch ohne Vorausplanung nützlich. |
| US-07 | Überplanungswarnung | 5 | Optional | Reiner Komfort für das optionale Ziel Z-2.1, aber sehr geringer Aufwand |
| | **Summe** | **100** | | |

**Gruppierung** (abgeleitet): Critical ≥ 15 $, Standard 10–14 $, Optional < 10 $. Die Aufgabenstellung
nennt MoSCoW als Beispiel. Die Gruppen entsprechen Must (Critical), Should (Standard) und Could
(Optional).

## Detaillierte Anforderungen
Die detaillierten Anforderungen übernehmen die Gruppe ihrer User Story:

| Gruppe | Anforderungen |
|--------|---------------|
| Critical | REQ-01 bis REQ-07, REQ-10 bis REQ-12 |
| Standard | REQ-08, REQ-13 |
| Optional | REQ-09 |

## Nicht umgesetzt (Won't in diesem Release)

| Idee | Begründung |
|------|------------|
| Synchronisation mit Kalendern (z. B. Google Kalender) | Braucht Netzwerkzugriff und Anmeldung. Widerspricht NFR-03 und C-02. |
| Mehrbenutzerbetrieb | Widerspricht A-03 und Z-4; kein Bedarf bei Einzelnutzung |
| Grafische Oberfläche | Aufwand (C-02). Durch die Schichtenarchitektur später ergänzbar (ADR-01). |
| Erinnerungen und Benachrichtigungen | Bräuchte einen Hintergrunddienst und wäre plattformabhängig (NFR-05). |
