# Reflexion

*Hinweis: Dieser Text wurde von einer KI aus meinen Stichpunkten und dem tatsächlichen
Projektverlauf formuliert. Ich habe ihn gelesen und als zutreffend übernommen (siehe
[ki-nutzung.md](ki-nutzung.md)).*

## Was lief gut?

Am meisten geholfen hat mir, dass alle Artefakte durchgehend eindeutige IDs haben (Ziele, User
Stories, REQ, Use Cases, ADRs, Testfälle). Dadurch war die Traceability-Matrix am Ende kein
Extra-Aufwand. Ich konnte zu jedem Test sagen, welche Anforderung er absichert, und umgekehrt.
Gut fand ich auch die Akzeptanzkriterien mit konkreten Zahlen, z. B. „Ziel 20 h, gelernt 5 h,
Prüfung in 10 Tagen → 1,5 h pro Tag“. Daraus ließen sich die Gherkin-Szenarien direkt ableiten.

Ein Erfolgserlebnis war mein eigener explorativer Test unter Windows. Ich habe ausprobiert, was
passiert, wenn der Ordner für die Datenbank nicht existiert, und das Programm stürzte mit einem
Stacktrace ab (BUG-04). Damit war die Qualitätsanforderung NFR-02 verletzt. In der
Architekturbewertung stand genau dieser Fall schon als „akzeptiertes Restrisiko“. Spannend fand
ich, dass das Risiko dann tatsächlich eingetreten ist. Systematische Tests mit 100 % Überdeckung
hatten den Fehler nicht gefunden, weil niemand an diesen Fall gedacht hatte. Exploratives Testen
ergänzt die systematischen Techniken also wirklich und ersetzt sie nicht.

Positiv war auch die Arbeit mit GitHub: Issues, Pull Requests mit „Closes #…“ und Releases je
Meilenstein. So ist der Projektverlauf nachvollziehbar, und Issues werden automatisch geschlossen.

## Was würde ich anders machen?

- **Früher anfangen und gleichmäßig arbeiten.** Den Großteil des Projekts habe ich kurz vor der
  Abgabe erstellt. Die Aufgabe verlangt ausdrücklich eine kontinuierliche Commit-Historie über das
  Semester. Das ist mir dadurch nicht gelungen. Beim nächsten Projekt würde ich jeden Meilenstein in
  der Woche abschließen, in der das Thema in der Vorlesung behandelt wird.
- **Werkzeuge vorher einrichten.** Mit Git über die Kommandozeile, dem GitHub-CLI und PowerShell
  hatte ich am Anfang Probleme und war von den vielen Befehlen überfordert. Schritt für Schritt
  ging es dann gut. Das hätte ich in einer der „Freie Arbeit“-Wochen in Ruhe üben sollen.
- **Auf die richtige Version achten.** Ich hatte zuerst eine veraltete Zip-Datei entpackt, deren
  Branches anders hießen. Der Push schlug fehl, und ich musste neu anfangen. Das passt gut zum
  Thema Konfigurationsmanagement: Ohne klar benannte Baselines arbeitet man schnell mit dem
  falschen Stand.
- **Randfälle früher testen.** Fehler wie BUG-01 (Groß-/Kleinschreibung) und BUG-04 (fehlender
  Ordner) wären früher aufgefallen, wenn ich die Anwendung schon zu v0.3 selbst ausprobiert hätte.

## Welche Artefakte haben am meisten geholfen und warum?

1. **User Stories mit Akzeptanzkriterien:** Sie beschreiben verständlich, was das System tun soll,
   und sind gleichzeitig die Vorlage für die Akzeptanztests.
2. **Testfallentwurf mit Äquivalenzklassen und Grenzwerten:** Man sieht genau, welche Eingaben
   getestet werden und warum, z. B. 480 und 481 Minuten bei der Überplanungswarnung.
3. **Architekturbewertung (ATAM) mit Risiken:** Durch BUG-04 habe ich gemerkt, dass ein
   „akzeptiertes Risiko“ trotzdem eintreten kann und man es im Blick behalten muss.

Am wenigsten gebracht haben mir Diagramme, die nur das wiederholen, was im Code ohnehin klar zu
sehen ist, z. B. sehr detaillierte Klassendiagramme mit allen Attributen.

## Umgang mit KI

Ein großer Teil der Artefakte wurde von einer KI erstellt (Details in
[ki-nutzung.md](ki-nutzung.md)). Dadurch habe ich viel Zeit gespart. Das Risiko ist aber, dass
ich weniger selbst lerne. Selbst nachdenken musste ich vor allem beim Einrichten von Git und
GitHub, beim Ausführen und Prüfen der Tests auf meinem Rechner und beim eigenen explorativen Test.
Gelernt habe ich, dass die KI einen guten ersten Entwurf liefert. Ob er unter realen Bedingungen
funktioniert, zeigt sich erst beim eigenen Ausprobieren: Der Fehler BUG-04 ist erst auf meinem
Windows-Rechner aufgefallen. Damit ich alle Artefakte in der Prüfung erklären kann, gehe ich sie
vor der Abgabe noch einmal durch.
