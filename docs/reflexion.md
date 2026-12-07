# Reflexion

> ✏️ **Entwurf – in eigenen Worten überarbeiten.** Die Reflexion soll meine Erfahrung wiedergeben.
> Die Stichpunkte sind Material aus dem Projekt. Bitte zu 1–2 Seiten eigenem Text ausformulieren,
> ergänzen und streichen.

## Was lief gut?
- **Durchgängige IDs** (Z, EP, US/AC, REQ, UC, NFR, QS, ADR, TC/AT) machten die Traceability-Matrix
  fast zu einer Formsache. Zu jedem Test war klar, welche Anforderung er absichert.
- **Akzeptanzkriterien mit konkreten Zahlen** (z. B. „Ziel 20 h, gelernt 5 h, 10 Tage → 1,5 h/Tag“)
  ließen sich direkt in Gherkin-Szenarien übersetzen.
- Mit **ADD** stand die Schichtenarchitektur nicht von vornherein fest. Sie ergab sich aus den
  Qualitätsszenarien. Dadurch ließ sie sich in den ADRs begründen.
- Die **Strategy-Abstraktion der Uhr** machte alle datumsabhängigen Tests reproduzierbar.

## Was würde ich anders machen?
- Commits und Releases **gleichmäßig über das Semester verteilen** statt gebündelt kurz vor der
  Abgabe. _(ehrlich ergänzen, wie es bei mir war)_
- Beim **Review der Anforderungen** gezielt nach Gleichheitsregeln fragen: Die Mehrdeutigkeit in
  REQ-02 (F-6) wurde erst als BUG-01 im Test sichtbar. Error → Defect → Failure in klein.
- **Fakes nicht blind vertrauen:** Die Test-Doubles bildeten dieselbe falsche Annahme ab wie der
  Code. Erst Integrationstests gegen SQLite machen solche Abweichungen sichtbar.
- _eigene Punkte_

## Welche Artefakte haben am meisten geholfen und warum?
1. **User Stories mit Akzeptanzkriterien:** Sie waren gleichzeitig Spezifikation, Testorakel und
   Akzeptanztest.
2. **Äquivalenzklassen- und Grenzwerttabellen:** Sie haben aus „ein paar Tests schreiben“ eine
   nachvollziehbare Auswahl gemacht. Es ist zu sehen, welche Klasse noch fehlt.
3. **ADRs mit negativen Konsequenzen:** Sie zwingen dazu, den Preis einer Entscheidung zu benennen,
   z. B. mehr Indirektion durch Dependency Injection.
4. _Was hat eher wenig gebracht? Z. B. Diagramme, die nur den Code wiederholen._

## Umgang mit KI
_Siehe [ki-nutzung.md](ki-nutzung.md). Hier in eigenen Worten: Was hat es für meinen Lernerfolg
bedeutet, dass ein großer Teil von einer KI vorbereitet wurde? Wie habe ich sichergestellt, dass
ich alles erklären kann?_
