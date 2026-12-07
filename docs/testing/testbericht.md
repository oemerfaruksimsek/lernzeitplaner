# Testbericht

| Feld | Wert |
|------|------|
| Version | v1.0 |
| Umgebung | Linux mit Python 3.13 sowie **Windows mit Python 3.14.3** (vom Entwickler ausgeführt: 32 Tests OK vor, 33 Tests OK nach BUG-04), `unittest`, SQLite 3. **CI (GitHub Actions):** Ubuntu und Windows mit Python 3.10 und 3.13, alle Jobs grün. macOS war ebenfalls vorgesehen, GitHub stellte aber keinen macOS-Runner bereit („job was not acquired by Runner“). macOS wurde deshalb aus der Matrix genommen und ist nicht automatisiert geprüft. |
| Befehl | `python -m unittest discover -s tests -t .` |

## 1 Ergebnisse je Teststufe

| Stufe | Testmethoden | Testfälle (inkl. subTests) | bestanden | fehlgeschlagen |
|-------|--------------|----------------------------|-----------|----------------|
| Unit (TC-01 – TC-05, TC-17 – TC-19) | 9 | 26 | 9 | 0 |
| Komponente (TC-06 – TC-16) | 15 | 18 | 15 | 0 |
| Integration (TC-20 – TC-23) | 4 | 4 | 4 | 0 |
| System (TC-30 – TC-34) | 6 | 20 | 6 | 0 |
| Akzeptanz (AT-01 – AT-07) | 1 | 23 Szenarien | 1 | 0 |
| **Summe** | **35** | | **35** | **0** |

`subTest` führt z. B. jeden Grenzwert und jedes Gherkin-Szenario als eigenen Fall aus. Ein Fehler in
einem Szenario lässt die übrigen weiterlaufen.

**Nichtfunktionale Anforderungen**

| NFR | Test | Ergebnis |
|-----|------|----------|
| NFR-01 (< 1 s bei 1 000 Einheiten) | TC-30 | ✅ gemessen etwa 0,001 s |
| NFR-02a/b (Hilfe, eine Fehlerzeile) | TC-31, TC-32, TC-32b, TC-34 | ✅ |
| NFR-02c (Erstnutzer ≤ 5 min) | AT-08 (manuell) | ❌ 6 min mit Hilfe. Ursache: missverständliche README unter Windows, behoben in v1.0; Nachtest offen |
| NFR-03 (kein Netzwerk) | TC-33 | ✅ |
| NFR-04 (ruff, Docstrings, Testbarkeit) | ruff, Komponententests mit Test-Doubles | ✅ 0 Befunde |
| NFR-05 (nur Standardbibliothek) | `dependencies = []`, CI-Matrix | ✅ Linux und Windows (CI); macOS nicht geprüft |

## 2 Überdeckung
Anweisungsüberdeckung **100 %** in allen Modulen von `src/lernzeitplaner`, gemessen mit `trace` aus
der Standardbibliothek (Details und Zweigüberdeckung:
[testfallentwurf-whitebox.md](testfallentwurf-whitebox.md)). Allein die Komponententests erreichen
für die Services bereits 100 %.

## 3 Gefundene Fehler

| ID | Issue | Gefunden durch | Beschreibung | Schwere | Status |
|----|-------|----------------|--------------|---------|--------|
| BUG-01 | #6 | Exploratives Testen | „SE“ und „se“ ließen sich als zwei Module anlegen. Ursache: mehrdeutige Anforderung REQ-02 (F-6) | mittel | **behoben** in v0.9 (Branch `bugfix/6-modulname-schreibweise`); Regressionstests TC-06b, TC-23, AT-01.3b |
| BUG-02 | #7 | Exploratives Testen | Ein `\|` im Modulnamen verschiebt die Spalten der Tabellenausgabe. | gering | **behoben** in v1.0; Regressionstest TC-19 |
| BUG-03 | #8 | Exploratives Testen | Lernziele unter 0,05 h werden als „0.0 h“ angezeigt (Rundung auf eine Nachkommastelle). | gering | **behoben** in v1.0; Regressionstest TC-18 |
| BUG-04 | #13 | Exploratives Testen (Session 2, Windows) | Bei einem Datenbankpfad in einem nicht existierenden Ordner stürzt das Programm mit Stacktrace ab (verletzt NFR-02b). | mittel | **behoben** in v1.0; Regressionstest TC-34 |

**Bewertung:** Alle vier gefundenen Fehler sind behoben und durch Regressionstests abgesichert. Es
gibt keine offenen Fehler.

## 4 Erkenntnisse
- Die Komponententests mit Test-Doubles haben BUG-01 **nicht** gefunden. Das Fake spiegelte genau die
  fehlerhafte Annahme (Vergleich mit Schreibweise) wider. Das ist das in der Architekturbewertung
  genannte Risiko „Fakes weichen vom echten Verhalten ab“. Seitdem prüft TC-23 dieselbe Regel
  zusätzlich gegen SQLite.
- Grenzwerttests (480/481 Minuten, heute/morgen) haben keine Fehler gefunden. Sie sichern aber genau
  die Stellen ab, an denen ein `>=` statt `>` am wahrscheinlichsten wäre.
