# 4.1 Epics und 4.2 User Stories

Die Ziele werden in Epics zerlegt, die Epics in User Stories, die User Stories in detaillierte
Anforderungen (Kursbuch Abb. 2.6). Vorlage der User Stories: **Als ROLLE möchte ich FUNKTION, um
BEGRÜNDUNG**. Die Akzeptanzkriterien (AC) sind im Schema *Gegeben / Wenn / Dann* formuliert. Aus
ihnen werden die Akzeptanztests abgeleitet
([../testing/akzeptanztests.md](../testing/akzeptanztests.md)).

## 4.1 Epics

| ID | Epic | Beschreibung | Ziele |
|----|------|--------------|-------|
| EP-01 | Module und Prüfungen verwalten | Als Studierende möchte ich meine Module und Prüfungstermine samt Lernziel hinterlegen. | Z-1 |
| EP-02 | Lernzeit planen und erfassen | Als Studierende möchte ich Lernzeit vorausplanen und die tatsächlich gelernte Zeit festhalten. | Z-2, Z-2.1, Z-5 |
| EP-03 | Fortschritt auswerten | Als Studierende möchte ich sehen, ob ich mit meiner Vorbereitung im Plan liege. | Z-3, Z-3.1, Z-3.2 |

Z-4 (Datenschutz) wird nicht über ein Epic, sondern über die Qualitätsanforderung NFR-03 umgesetzt.

## 4.2 User Stories

### EP-01 Module und Prüfungen verwalten

**US-01 Module verwalten**
Als Studierende möchte ich meine Module anlegen, auflisten und löschen, **um** meine Lernzeit pro
Modul organisieren zu können.
- **AC-01.1** Gegeben keine Module, wenn ich „Software Engineering“ mit 5 ECTS anlege, dann erscheint es in der Modulliste mit der ID 1.
- **AC-01.2** Wenn ich ein Modul mit leerem Namen anlege, dann erscheint `Fehler: Name darf nicht leer sein.` und es wird nichts gespeichert.
- **AC-01.3** Gegeben das Modul „SE“ existiert, wenn ich erneut „SE“ anlege, dann erscheint eine Fehlermeldung, die „existiert bereits“ enthält. Das gilt auch für „se“ (AC ergänzt nach BUG-01, siehe [10-validierung.md](10-validierung.md)).
- **AC-01.4** Gegeben ein Modul mit Prüfung und Lerneinheiten, wenn ich es lösche, dann sind auch seine Prüfung und Lerneinheiten entfernt.

**US-02 Prüfung erfassen**
Als Studierende möchte ich zu einem Modul Prüfungsdatum und Lernziel in Stunden eintragen, **um** zu
wissen, bis wann ich wie viel lernen muss.
- **AC-02.1** Gegeben Modul 1, wenn ich eine Prüfung am 2027-02-10 mit 30 Stunden erfasse, dann ist sie gespeichert und erscheint in der Prüfungsübersicht.
- **AC-02.2** Wenn das Datum vor heute liegt, dann erscheint eine Fehlermeldung, die „Vergangenheit“ enthält.
- **AC-02.3** Wenn die Modul-ID nicht existiert, dann erscheint eine Fehlermeldung, die „nicht gefunden“ enthält.
- **AC-02.4** Wenn das Lernziel 0 oder negativ ist, dann erscheint eine Fehlermeldung.
- **AC-02.5** Gegeben Modul 1 hat schon eine Prüfung, wenn ich eine zweite erfasse, dann erscheint eine Fehlermeldung.

### EP-02 Lernzeit planen und erfassen

**US-03 Lerneinheit planen**
Als Studierende möchte ich Lernzeit für bestimmte Tage einplanen, **um** mir feste Lernblöcke zu
reservieren.
- **AC-03.1** Gegeben Modul 1, wenn ich für 2027-01-20 90 Minuten plane, dann zeigt die Auswertung 1.5 geplante Stunden.
- **AC-03.2** Wenn die Dauer 0 oder größer als 720 Minuten ist, dann erscheint eine Fehlermeldung.

**US-04 Gelernte Zeit erfassen**
Als Studierende möchte ich nach dem Lernen die tatsächliche Zeit eintragen, **um** meinen Fortschritt
realistisch zu sehen.
- **AC-04.1** Wenn ich 60 Minuten ohne Datum erfasse, dann wird die Einheit mit dem heutigen Datum gespeichert.
- **AC-04.2** Wenn das Datum in der Zukunft liegt, dann erscheint eine Fehlermeldung mit dem Hinweis auf `planen`.

**US-07 Überplanungswarnung**
Als Studierende möchte ich gewarnt werden, wenn ich mir für einen Tag zu viel vornehme, **um**
realistisch zu planen.
- **AC-07.1** Gegeben für 2027-01-20 sind schon 420 Minuten geplant, wenn ich 90 weitere Minuten plane, dann wird gespeichert und eine Zeile `Warnung: …` ausgegeben.
- **AC-07.2** Wenn die Tagessumme genau 480 Minuten beträgt, dann erscheint keine Warnung.

### EP-03 Fortschritt auswerten

**US-05 Soll-Ist-Auswertung**
Als Studierende möchte ich pro Modul Lernziel, geplante und gelernte Stunden vergleichen, **um** zu
erkennen, wo ich zurückliege.
- **AC-05.1** Gegeben Ziel 20 h, geplant 3 h, gelernt 5 h, dann zeigt die Auswertung `20.0 | 3.0 | 5.0 | 25 %`.
- **AC-05.2** Gegeben ein Modul ohne Prüfung, dann zeigt die Auswertung für Ziel und Erfüllungsgrad „–“.

**US-06 Prüfungsübersicht**
Als Studierende möchte ich sehen, wie viele Stunden pro Tag ich bis zur Prüfung lernen muss, **um**
meine Woche realistisch zu planen.
- **AC-06.1** Gegeben zwei Prüfungen, dann sind sie nach Datum aufsteigend sortiert. Prüfungen vor heute erscheinen nicht.
- **AC-06.2** Gegeben Ziel 20 h, gelernt 5 h und die Prüfung in 10 Tagen, dann zeigt die Übersicht 10 Resttage, 15.0 offene Stunden und 1.5 h/Tag.
- **AC-06.3** Gegeben gelernt ≥ Ziel, dann sind die offenen Stunden und die Stunden pro Tag 0.0.

US-07 steht unter EP-02, weil es die Planung betrifft. Die Nummer ergibt sich aus der Reihenfolge,
in der die Stories entstanden sind.
