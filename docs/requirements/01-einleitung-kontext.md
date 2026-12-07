# 1 Einleitung, Produktvision und Systemkontext

## 1.1 Zweck dieses Dokuments
Dieses Dokument beschreibt die Anforderungen an den **Lernzeitplaner**. Es ist der Ausgangspunkt
für Architektur, Entwurf, Implementierung und Tests. Alle Anforderungen haben eindeutige IDs. So
lassen sie sich bis zum Testfall verfolgen ([../traceability.md](../traceability.md)).

## 1.2 Produktvision

**Problem.** Studierende schreiben pro Semester mehrere Prüfungen. Ihre Lernzeit planen sie meist
im Kopf oder in einer Notiz-App. Ob die bisher gelernte Zeit für eine Prüfung reicht, sehen sie
dabei nicht. Oft fällt erst wenige Tage vor der Prüfung auf, dass für ein Modul zu wenig gelernt
wurde.

**Zielgruppe.** Studierende, die ihre Prüfungsvorbereitung selbst organisieren und ein einfaches
Kommandozeilen-Werkzeug bedienen können.

**Nutzen.** Der Lernzeitplaner erfasst Module, Prüfungstermine und ein Lernziel in Stunden je
Prüfung. Geplante und tatsächlich gelernte Zeit werden gegenübergestellt. Studierende sehen auf einen
Blick, wie viel Prozent ihres Lernziels sie erreicht haben und wie viele Stunden pro Tag sie bis zur
Prüfung noch lernen müssten. Alle Daten bleiben auf dem eigenen Rechner.

## 1.3 Systemkontext (Kontextfacetten nach Pohl)

| Facette | Inhalt für den Lernzeitplaner | Anforderungsquellen |
|---------|------------------------------|---------------------|
| **Objektfacette** – was das System abbildet | Module (Name, ECTS), Prüfungen (Datum, Lernziel), Lerneinheiten (geplant oder erledigt, Datum, Dauer). Alles immaterielle Objekte. | Modulhandbuch und Prüfungsplan der Hochschule, eigene Erfahrung |
| **Nutzungsfacette** – wer das System wie nutzt | Studierende planen am Semesteranfang und vor der Prüfungsphase, erfassen nach jeder Lernsitzung die Zeit und schauen sich regelmäßig die Auswertung an. | Studierende (Entwickler als Nutzer der eigenen Software), Kommiliton:innen |
| **IT-System-Facette** – Systeme, mit denen interagiert wird | Laptop mit Windows, macOS oder Linux, Python ≥ 3.10, Terminal, lokale Datei für die Daten. Keine externen Systeme. | Rechner der Zielgruppe, Python-Dokumentation |
| **Entwicklungsfacette** – Entwicklungsprozess und Werkzeuge | Einzelprojekt im Rahmen der Lehrveranstaltung, Git/GitHub (Issues, Pull Requests, Releases), Linter ruff, Abgabe am 18.12.2026 | Aufgabenstellung „Software Engineering Projektaufgabe“, Kursbuch |

## 1.4 Abgrenzung
Nicht Teil des Systems: Synchronisation mit Kalendern, Mehrbenutzerbetrieb, grafische Oberfläche,
Erinnerungen und Benachrichtigungen (siehe [09-priorisierung.md](09-priorisierung.md),
„nicht umgesetzt“).
