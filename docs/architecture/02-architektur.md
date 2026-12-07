# Softwarearchitektur

## 1 Entwurf mit Attribute-Driven Design (ADD)

Die Architektur wurde mit ADD aus den Qualitätsszenarien abgeleitet. Das Muster wurde also nicht
zuerst gewählt und danach begründet. Es gibt nur eine Iteration (Greenfield, breadth-first), weil
das System klein ist.

| ADD-Schritt | Ergebnis |
|-------------|----------|
| 1 · Modul wählen | Gesamtsystem Lernzeitplaner |
| 2 · Qualitätsszenarien | QS-1/QS-2 (Testbarkeit, Modularität), QS-3 (Vertraulichkeit), QS-4 (Fehlbedienung), QS-5 (Zeitverhalten), QS-6 (Installierbarkeit) |
| 3 · Taktiken | QS-1/QS-2: **Kohäsion erhöhen** (ein Modul, ein Zweck), **Kopplung senken** (Kapselung über Schnittstellen, Abhängigkeiten von außen übergeben). QS-3: **lokale, eingebettete Datenhaltung**, keine Netzwerkbibliotheken. QS-4: **Eingabevalidierung** und zentrale Fehlerbehandlung. QS-5: **Overhead reduzieren** (Aggregation in der Datenbank, Index). QS-6: **nur Standardbibliothek** |
| 4 · Muster | **Strikte Schichtenarchitektur** (ADR-01), kombiniert mit Repository-Schnittstellen und Dependency Injection (ADR-04) |
| 5 · Module und Verantwortlichkeiten | `cli` (Präsentation), `services` (Geschäftslogik), `repository` (Datenzugriff), `domain` (Fachobjekte, querschnittlich), `bootstrap` (Zusammenbau) |
| 6 · Schnittstellen | `ModuleRepository`, `ExamRepository`, `SessionRepository`, `Clock` (abstrakte Basisklassen) sowie die öffentlichen Methoden der Services, siehe Komponentendiagramm |
| 7 · Prüfung gegen Use Cases | UC-03 und UC-05 durchgespielt (Sequenzdiagramme im Detailentwurf): Alle Schritte sind einer Schicht zugeordnet. Die Logik ist mit Test-Doubles prüfbar (QS-1). Kein Schritt braucht Netzwerk (QS-3). |
| 8 · Nächstes Modul | entfällt (eine Iteration genügt) |

## 2 Architekturstil: Vergleich und Wahl

| Stil | Stärken | Schwächen | Passt zum Lernzeitplaner? |
|------|---------|-----------|---------------------------|
| **Monolith** (ohne innere Struktur) | Einfachster Betrieb, kein Netzwerk-Overhead | Enge Kopplung; Änderungen wirken überall; schlecht testbar (QS-1) | Teilweise: Ein Deployment ist richtig, aber ohne innere Gliederung werden QS-1/QS-2 verfehlt. Ein „Monolith in einer Datei“ ist laut Aufgabe ausgeschlossen. |
| **Schichten** | Wartbarkeit, Separation of Concerns, Datenbank austauschbar | Overhead durch Schichtwechsel | **Ja:** klare Trennung von UI, Logik und Daten, wie die Tabelle der Vorlesung für diesen Fall empfiehlt. Der Overhead ist bei einem lokalen Prozess vernachlässigbar (QS-5). |
| **SOA** | Interoperabilität, Wiederverwendung | Schwergewichtige Protokolle, Latenz | Nein: keine heterogenen Systeme zu integrieren |
| **Microservices** | Gezielte Skalierung, Teamautonomie | Komplexität, verteilte Datenkonsistenz, Netzwerk | Nein: eine Person, kein Lastproblem; widerspricht QS-3, QS-6 und C-02 |
| **Event-driven / Serverless** | Lose Kopplung, Elastizität | Schwer nachvollziehbar, Broker als Single Point of Failure, Cloud | Nein: synchrone Einzelbefehle; Cloud widerspricht QS-3 |

**Entscheidung:** Ein **Monolith im Deployment** (ein Prozess, eine Datei) mit innerer **strikter
Schichtenarchitektur**. Jede Schicht spricht nur mit der direkt darunterliegenden; die Domäne
nutzen alle Schichten querschnittlich. Details und Konsequenzen: [ADR-01](adr/ADR-01-schichtenarchitektur.md).

## 3 Sichten nach dem 4+1-Modell (Kruchten)

| Sicht | Fokus | Stakeholder | Dokumentation |
|-------|-------|-------------|---------------|
| Logische Sicht | Fachklassen und ihre Beziehungen | Nutzer, Fachexperten | Klassendiagramm in [../design/klassendiagramm.md](../design/klassendiagramm.md) |
| Entwicklungssicht | Pakete, Schichten, Komponenten | Entwickler, Lehrender | Paket- und Komponentendiagramm (3.1, 3.2) |
| Prozesssicht | Laufzeitverhalten, Nebenläufigkeit | Entwickler | 3.3 und die Sequenzdiagramme im Detailentwurf |
| Physische Sicht | Verteilung auf Hardware | Nutzer (Installation) | Verteilungsdiagramm (3.4) |
| Szenarien (+1) | Use Cases verbinden alle Sichten | alle | [../requirements/06-use-cases.md](../requirements/06-use-cases.md) |

### 3.1 Entwicklungssicht – Paketdiagramm (Schichtenstruktur)

![Paketdiagramm](img/paketdiagramm.svg)

Die gestrichelten Pfeile sind «use»-Abhängigkeiten. Es gibt keine Abhängigkeit nach oben und keine,
die eine Schicht überspringt (strikte Schichtung). `bootstrap` ist die einzige Stelle, die
Services mit konkreten Repositories verbindet (ADR-04).

### 3.2 Entwicklungssicht – Komponentendiagramm

![Komponentendiagramm](img/komponentendiagramm.svg)

Notation: Bereitgestellte Schnittstellen sind als Kreis („Lollipop“) an der realisierenden
Komponente gezeichnet. Benötigte Schnittstellen sind als gestrichelter Abhängigkeitspfeil zur
Schnittstelle dargestellt.

| Schnittstelle | Operationen | Bereitgestellt von | Benötigt von |
|---------------|-------------|--------------------|--------------|
| `ModuleRepository` | `add`, `get`, `get_by_name`, `list_all`, `delete` | Repository (SQLite) | Services |
| `ExamRepository` | `add`, `get_by_module`, `list_all` | Repository (SQLite) | Services |
| `SessionRepository` | `add`, `sum_minutes`, `planned_minutes_on` | Repository (SQLite) | Services |
| `Clock` | `today` | intern in Services (`SystemClock`), nicht im Diagramm | Services |
| Service-API | `create_module`, `list_modules`, `delete_module`, `add_exam`, `plan_session`, `log_session`, `module_progress`, `exam_overview` | Services | CLI |

### 3.3 Prozesssicht
- **Ein Prozess, ein Thread:** Jeder CLI-Aufruf startet einen Prozess, führt genau einen Befehl
  synchron aus und endet. Es gibt keine Nebenläufigkeit und damit weder Race Conditions noch
  Deadlocks innerhalb der Anwendung.
- **Zustandslos zwischen Aufrufen:** Der gesamte Zustand liegt in der Datenbankdatei.
- **Konsistenz:** Jede schreibende Operation läuft in einer eigenen SQLite-Transaktion
  (`with connection:`). Fremdschlüssel mit `ON DELETE CASCADE` sichern REQ-05 ab.
- Zwei gleichzeitig gestartete Befehle derselben Person sind durch A-03 ausgeschlossen. SQLite
  würde solche Schreibzugriffe zudem über eine Dateisperre serialisieren.

### 3.4 Physische Sicht – Verteilungsdiagramm

![Verteilungsdiagramm](img/verteilungsdiagramm.svg)

Es gibt einen einzigen Knoten. Die Kommunikation zwischen Anwendung und Datenbank ist ein lokaler
Dateizugriff, es gibt keinen Netzwerkpfad (QS-3).

## 4 Architekturentscheidungen

| ADR | Titel | Status | unterstützt |
|-----|-------|--------|-------------|
| [ADR-01](adr/ADR-01-schichtenarchitektur.md) | Strikte Schichtenarchitektur | akzeptiert | NFR-04, NFR-02 |
| [ADR-02](adr/ADR-02-sqlite.md) | Persistenz mit SQLite aus der Standardbibliothek | akzeptiert | NFR-01, NFR-03, NFR-05 |
| [ADR-03](adr/ADR-03-cli-argparse.md) | Kommandozeilenoberfläche mit argparse | akzeptiert | NFR-02, NFR-05 |
| [ADR-04](adr/ADR-04-schnittstellen-di.md) | Abstrakte Basisklassen als Schnittstellen und Dependency Injection | akzeptiert | NFR-04 |
| [ADR-05](adr/ADR-05-python.md) | Python als Programmiersprache | akzeptiert | NFR-05, C-04 |

## 5 Welche Entscheidung unterstützt welche Qualitätsanforderung?

| NFR | Szenario | Entscheidung | Wirkung |
|-----|----------|--------------|---------|
| NFR-01 Zeitverhalten | QS-5 | ADR-02 | Summen werden per SQL (`SUM`) mit Index berechnet statt in Python über alle Einheiten. |
| NFR-02 Usability | QS-4 | ADR-03, ADR-01 | argparse erzeugt `--help` automatisch. Die Präsentationsschicht übersetzt Fachfehler zentral in eine Meldungszeile. |
| NFR-03 Vertraulichkeit | QS-3 | ADR-02 | Eingebettete Datenbank als lokale Datei, kein Server, keine Netzwerkmodule |
| NFR-04 Wartbarkeit | QS-1, QS-2 | ADR-01, ADR-04 | Die Schichten trennen die Belange. Die Services hängen nur von Abstraktionen ab und lassen sich mit Test-Doubles prüfen. |
| NFR-05 Portabilität | QS-6 | ADR-02, ADR-03, ADR-05 | `sqlite3`, `argparse` und `abc` gehören zur Standardbibliothek. |
