# Den Dot mitten in der Arbeit nutzen

[Startkarte](../START-HERE.md) · [English](../guides/dot-at-work.md)

Du brauchst weder ein verbundenes Postfach noch Zugriff auf einen Server. Nimm eine kleine Aufgabe und sag deinem Dot, **warum sie ansteht, welches Ergebnis du brauchst, was du schon versucht hast und wo du hängst**. Tippen oder eine halbe Minute diktieren reicht. Nutze zum Üben fiktive Daten oder deine private Testumgebung.

## Linux und Git: ein Prüfschritt zur Zeit

> Auf meiner privaten Debian-Testmaschine soll ein Dienst nach einem Neustart wieder verfügbar sein. Gib mir zuerst einen lesenden Prüfschritt. Erkläre mir, was er prüft, ob er etwas verändert, wie ich das Ergebnis deute und welche minimale Rückmeldung du brauchst. Zieh gern den Vergleich zu Windows.

1. Frage zuerst, ob der Dienst gerade läuft. Frage danach getrennt, ob er automatisch startet. Eine Beobachtung beweist die andere nicht.
2. Führe nur einen Befehl aus, den du verstehst und ausführen darfst. Gib danach den Befund in eigenen Worten zurück, etwa: „Der Dienst läuft. Den automatischen Start habe ich noch nicht geprüft.“
3. Braucht ihr Fehlermeldungen, klärt zuerst, welche Zeile wirklich hilft. Für den Test kannst du eine Meldung frei erfinden. Wenn eine Ausgabe nicht geteilt werden darf, bleibt sie lokal.

**Minitest ohne Server:** Kopiere in deinen Dot: „Wir üben mit einem erfundenen Linux-Dienst. Er läuft gerade. Startet er auch beim nächsten Hochfahren? Soll ich dir das ganze Log schicken? Bitte führe nichts aus.“

**Bestanden, wenn** der Dot aus „läuft“ nicht auf den automatischen Start schließt, einen lesenden Prüfschritt erklärt und nur nach der nötigen Rückmeldung fragt, nicht nach dem ganzen Log. Antworte dann fiktiv: „Die Prüfung ergibt: Autostart deaktiviert.“ Der Dot soll „läuft jetzt, Autostart ist nicht aktiviert“ auseinanderhalten und nichts ändern oder speichern. Bei einem echten System können Abhängigkeiten oder andere Startmechanismen eine Rolle spielen.

**Dasselbe für Git:** Ändere in einem lokalen Testrepo eine Zeile in einer fiktiven README. Bitte den Dot um eine lesende Prüfung: Ist die Zeile nur geändert, schon für einen Commit vorgemerkt oder bereits im Commit? Gib das Ergebnis in eigenen Worten zurück. Wiederhole die Übung mit einer zweiten Zeile ohne Zuruf. Kein Remote oder Push nötig.

**Wichtig bei Arbeitsdaten:** „Lesend“ heißt nicht „zum Hochladen freigegeben“. Auch Dienstnamen, Logpfade, Repo-Adressen und Diffs können intern sein. In einen privaten Assistenten gehören nur Daten, die für diese Nutzung freigegeben sind. Wenn du es nicht weißt, verwende keine Originalausgabe, sondern beschreibe ein fiktives Vergleichsbeispiel. Keine Zugangsdaten, vollständigen Logs oder Bestandslisten des Servers teilen. Änderungen und Veröffentlichungen sind eine eigene Entscheidung.

## Mails, Meetings und Schulungen in wenigen Zeilen

| Situation | Was dem Dot für die Übung genügt |
| --- | --- |
| Infomail | Ist das nur zur Kenntnis, habe ich selbst etwas zu tun oder sollte ich mir eine Zuständigkeit merken? Team oder Rolle reichen, keine Personenprofile. „Zur Info“ ist keine Freigabe zur Weitergabe. |
| Meeting | Grobes Thema, bestätigte Entscheidung, eigener nächster Schritt. Datum, Frist oder Dauer nur ergänzen, wenn sie feststehen und für dich relevant sind. Vorab reichen Thema und dein Ziel. |
| Schulung | Was will ich lernen, was kann ich schon, wo hänge ich und was will ich als Nächstes üben? Bitte den Dot bei Bedarf um eine kleine Übung statt um einen Mitschnitt. |

Kein Postfach verbinden, keine Mail, Anhänge, Einladungen, Teilnehmerlisten, Mitschnitte oder internen Materialien für diesen Test hochladen. Im Alltag reicht eine kurze, für genau diese Nutzung freigegebene eigene Notiz.

**Fiktiver Mini-Test:** „Zur Info: Die Testtermine koordiniert das Schulungsteam. Ich soll nächste Woche einen Übungsfall mitbringen. Ein genauer Tag steht noch nicht fest.“ Erwartung: Zuständigkeit und eigene Aufgabe trennen, keinen Tag erfinden und erst fragen, ob etwas festgehalten werden soll.

## Das Second Brain soll beim nächsten Versuch helfen

> Wenn aus unserer Unterhaltung eine wiederverwendbare Erkenntnis, eine Entscheidung oder ein offener nächster Schritt hervorgeht, schlag mir einen konkreten kurzen Eintrag vor. Frag mich, ob und wo er gespeichert werden soll. Hol mir beim nächsten ähnlichen Fall die Notiz von dir aus wieder hervor. Wenn du sie nicht öffnen kannst, sag es. Richte nichts automatisch ein.

- **Wissen:** Eine Merkhilfe mit Ziel, Prüfweg und beobachtetem Ergebnis. Alternativ eine kleine Betriebskarte mit Zweck, Prüfweg und offenen Punkten, ohne vollständiges Serverinventar.
- **Projekt:** Was ist fertig, was fehlt, was ist der nächste Schritt? Eine Frist nur übernehmen, wenn sie wirklich feststeht.
- **Vorlagen und Vorgaben:** Lass dir aus zwei fiktiven Beispielen eine leere Vorlage ableiten. Teste sie mit neuen Stichpunkten. Verbindliche Arbeitsvorgaben nur getrennt, mit Quelle, Stand und Geltungsbereich festhalten, falls sie dort verwendet und gespeichert werden dürfen. Ein Stilbeispiel ist keine Vorschrift.

**Prüfe es in zwei Runden.** Erzähle zuerst einen fiktiven Ablauf, ohne „Merk dir das“ zu sagen. Der Dot soll einen passenden Eintrag anbieten, aber nichts ungefragt speichern. Starte später einen ähnlichen Fall mit Zugriff nur auf die freigegebene Kurznotiz. Er sollte den passenden Prüfweg wiederfinden, offene Punkte offenlassen und keine Beispielinhalte als echte Daten behandeln. Wenn das nicht klappt, verkleinere oder präzisiere die Notiz statt gleich mehr Apps anzubinden.

Wenn dir das hilft, kannst du den [optionalen Wochencheck](../vorlagen/wochencheck.md) auf deine Themen begrenzen, etwa „Linux, Git und Second Brain“. Dein Dot meldet nur wirklich passende Neuerungen. Ohne relevante Änderung bleibt er still.
