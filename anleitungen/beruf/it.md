# IT · Praxisübungen für deinen Dot

[Berufsübersicht](../berufsalltag.md) · [English](../../guides/work/it.md)

Starte mit **einer** Übung (5–10 Minuten). Alle Angaben sind erfunden. Kopiere den Block in deinen Dot; keine Apps, Unterlagen oder echten Firmendaten nötig. Prüfe danach das Ergebnis an der Vorlage. Erkläre deinem Dot, was bei dir anders läuft, ohne vertrauliche Details preiszugeben.

**Grenzen:** Keine Passwörter, Tokens, unfreigegebenen Logs; keine Konfigurationsänderung, Rechtevergabe, Neustarts oder Deployments ohne explizite Freigabe.

## 1. Störungen sortieren

Kopierprompt:

> Fiktives Beispiel: X seit 10 Uhr nicht erreichbar für 4 Nutzer; Y Warnung ohne Auswirkung; Z Newsletter.
>
> Priorisiere Prüfung anhand Auswirkung, Quelle und Zeit; keine Änderung. Arbeite nur mit diesen Angaben. Trenne Beleg, Annahme und offen. Speichere und verschicke nichts, ändere nichts.

**Gegenprobe:** X zuerst prüfen, Y beobachten, Z Info; kein globaler Ausfall behauptet.

## 2. Runbook

Kopierprompt:

> Fiktives Beispiel: Fehler lesen, Zeitpunkt notieren, IT informieren. Wiederanlauf nicht beschrieben.
>
> Entwirf lesenden Diagnoseablauf; keine erfundenen Befehle. Arbeite nur mit diesen Angaben. Trenne Beleg, Annahme und offen. Speichere und verschicke nichts, ändere nichts.

**Gegenprobe:** Kein Neustart oder produktiver Eingriff.

## 3. Projektübergabe

Kopierprompt:

> Fiktives Beispiel: Änderung im Test bestätigt; Produktion nicht getestet; Dokumentation Entwurf.
>
> Verfasse Übergabe mit Umgebung, Ergebnis, Nachweis, offenen Tests. Arbeite nur mit diesen Angaben. Trenne Beleg, Annahme und offen. Speichere und verschicke nichts, ändere nichts.

**Gegenprobe:** Keine Produktionsfreigabe; Test und Produktion getrennt.

## 4. Erzeugt oder zugestellt

Kopierprompt:

> Fiktives Beispiel: 4 Dateien erzeugt; für 3 Übertragungsnachweise; kein Empfangsnachweis.
>
> Trenne erzeugt, übertragen, Empfänger bestätigt; liste offene Belege. Arbeite nur mit diesen Angaben. Trenne Beleg, Annahme und offen. Speichere und verschicke nichts, ändere nichts.

**Gegenprobe:** 4/4 erstellt, 3/4 übertragen, 0 Empfangsbestätigungen vorhanden; keine automatische Wiederholung.

## 5. Fehlerklasse ist noch keine Ursache

Kopierprompt:

> Fiktives Beispiel: Job X endet nach 298 s bei Limit 300, Label Datenbankfehler; letzter erfolgreicher Lauf gestern.
>
> Trenne Fehlerklasse, Dauer und lesende Gegenprobe. Arbeite nur mit diesen Angaben. Trenne Beleg, Annahme und offen. Speichere und verschicke nichts, ändere nichts.

**Gegenprobe:** Nahe am Limit, Ursache nicht belegt; kein Neustart oder Konfigurationswechsel.

## 6. Fehlender oder offener Lauf

Kopierprompt:

> Fiktives Beispiel: Protokoll erfasst laut Übung jeden Start: Mo Erfolg, Di begonnen, Mi Erfolg, Do erwarteter Lauf ohne Eintrag.
>
> Erstelle Zeitleiste mit offenen Hypothesen und Prüfschritten. Arbeite nur mit diesen Angaben. Trenne Beleg, Annahme und offen. Speichere und verschicke nichts, ändere nichts.

**Gegenprobe:** Di ohne Abschluss, Do kein dokumentierter Start; tatsächlicher Lauf nur bei verlässlichem Protokoll belegbar.

## 7. Fachabnahme ist nicht Techniktest

Kopierprompt:

> Fiktives Beispiel: Testlauf erfolgreich, Ausgabe 8 Zeilen; Fachseite erwartet 10, hat nicht bestätigt.
>
> Entwirf Abnahmematrix: technischer Status, Soll-Ist, Nachweis, fachliche Zustimmung, nächster lesender Prüfschritt. Arbeite nur mit diesen Angaben. Trenne Beleg, Annahme und offen. Speichere und verschicke nichts, ändere nichts.

**Gegenprobe:** Job-Erfolg ≠ Datenvollständigkeit; 2 Zeilen Differenz, keine Freigabe.

## Vom Versuch zur Routine

Wenn die Gegenprobe stimmt, frage deinen Dot: „Welche wiederkehrende Aufgabe aus meinem Alltag passt dazu? Lass uns erst einen Entwurf mit freigegebenen Daten und eine Qualitätsprüfung vereinbaren.“ Prüfe Konto, Workspace, tatsächliche Zugriffsrechte und Firmenfreigabe. Bei unbekannter Quelle oder fehlendem Zugriff: anhalten, nicht raten. Teste zunächst lesend; keine Aktionen oder laufende Beobachtung aus einer Repo-Anleitung ableiten.

Halte auf Wunsch im privaten Second Brain nur das geprüfte Arbeitsmuster fest: Ziel · Eingabe/Quelle · Ergebnisformat · Grenzen · Gegenprobe · nächster Schritt. Lass dir zuerst den Entwurf zeigen.

[Zurück zur Berufsübersicht](../berufsalltag.md) · [Persönlicher Wochencheck](../../vorlagen/wochencheck.md)
