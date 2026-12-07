# ADR-05: Python als Programmiersprache

## Kontext
- Die Wahl des Technologie-Stacks ist eine typische Architekturentscheidung (z. B. Python vs.
  Java/C#).
- Der Entwickler beherrscht C#, SQL und Flutter/Dart sowie Python-Grundlagen.
- Das Kursbuch erklärt OOP, Schnittstellen (ABC), Docstrings (PEP 257), Coding-Konventionen
  (PEP 8) und Tests (`unittest`) an Python-Beispielen.
- Gefordert sind Lauffähigkeit ohne zusätzliche Software (NFR-05) und eine lokale Datenhaltung
  (NFR-03).

## Entscheidung
Wir implementieren in **Python ≥ 3.10** und verwenden ausschließlich die **Standardbibliothek**
(`sqlite3`, `argparse`, `abc`, `dataclasses`, `unittest`). Als Linter und Formatierer dient `ruff`,
aber nur als Entwicklungswerkzeug.

**Begründung:** Python ist auf allen drei Zielplattformen verbreitet. Die Standardbibliothek deckt
Datenbank, CLI und Tests ab. Die Notationen und Konventionen des Kursbuchs lassen sich direkt
übernehmen. C#/.NET wäre ebenfalls möglich, bräuchte aber eine .NET-Laufzeit und wiche von den
Beispielen des Kurses ab.

## Status
Akzeptiert

## Konsequenzen
- \+ Keine Laufzeitabhängigkeiten, Installation mit einem `pip`-Befehl (NFR-05)
- \+ Konventionen aus dem Kurs (PEP 8, PEP 257, ABC, unittest) sind direkt anwendbar.
- − Keine statische Typprüfung zur Laufzeit. Teilweise ausgeglichen durch Type Hints, ABCs und
  ruff.
- − Der Entwickler hat mehr Erfahrung mit C#. Das erhöht anfangs den Einarbeitungsaufwand.
