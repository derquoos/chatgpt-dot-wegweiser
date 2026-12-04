# Python-Demo: neue Markdown-Dateien erkennen

[Wegweiser](../../README.md) · [English](README.en.md)

Ein kleines Beispiel für einen Hintergrundjob, den du zuerst **von Hand** ausprobieren kannst. Das Skript meldet neu hinzugekommene Markdown-Dateinamen in einem von dir angegebenen Demo-Ordner. Es liest keine Markdown-Inhalte, durchsucht keine Unterordner, folgt keinen symbolischen Links und nutzt kein Netzwerk. Standardmäßig schreibt es nichts. Nur mit `--save` speichert es im Demo-Ordner eine Liste der Dateinamen als Ausgangslage für den nächsten Lauf.

## So probierst du es aus

1. Verwende Python 3.9 oder neuer und lege einen **neuen, leeren Demo-Ordner** an. Erstelle darin z. B. eine fiktive Datei namens `eins.md`. Keine echten Arbeitspapiere verwenden.
2. Öffne ein Terminal im Repo und führe aus: `python3 beispiele/python-ordnercheck/ordnercheck.py /pfad/zum/demo-ordner`. Erwartung: `baseline: true`, `state_saved: false`, keine Änderungen.
3. Wiederhole mit `--save`. Das erzeugt `.dot-demo-state.json` im Demo-Ordner und markiert nichts Historisches als neu.
4. Lege `zwei.md` ab und wiederhole **ohne** `--save`. Erwartung: `new_files` enthält `zwei.md`. Wenn das Ergebnis passt, kannst du mit `--save` die neue Ausgangslage übernehmen. Danach ist die Liste leer, solange nichts Neues dazukommt.

Der Check betrachtet Dateinamen, nicht Inhalt. Umbenennen zählt als neuer Name. Wenn eine Datei nach einem gespeicherten Stand ohne sie wieder erscheint, zählt sie erneut als neu. Auf manchen Systemen heißt der Python-Befehl `python` statt `python3`.

## Von der Demo zum Hintergrundjob

Gib Codex auf deinem Rechner den Demo-Ordner und die Datei. Lass ihn zunächst erklären, was das Skript lesen und schreiben darf, und zeig dir einen Trockenlauf. Einen Zeitplan richtest du **erst nach deinem Test** ein: ein einzelner Lauf zur gewünschten Zeit, Protokoll und ein klares „Wie schalte ich das wieder ab?“. Kein Scheduler oder Versand ist Teil dieser Demo. Bei einer lokalen Aufgabe muss der Rechner zur Ausführung verfügbar sein; eine Cloud-Aufgabe braucht eine ausdrücklich verfügbare Cloud-Datenquelle statt eines nicht erreichbaren lokalen Ordners.

Für den Anfang lieber einen harmlosen Fund sehen als sofort produktive Ordner, E-Mails oder Aktionen daran hängen.
