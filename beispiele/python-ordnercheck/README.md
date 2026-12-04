# Werkstatt: Deinen Python-Ordnercheck selber bauen

[Wegweiser](../../README.md) · [English](README.en.md)

Kein Download und keine Installation: Nimm die folgende Beschreibung als Ausgangspunkt für deinen eigenen Entwurf in Codex oder Claude Code. Nutze einen eigens angelegten Testordner mit erfundenen Dateien.

> Entwirf einen kleinen lokalen Ordnercheck mit der Python-Standardbibliothek. Er soll neue Markdown-Dateinamen gegenüber einer benannten Testliste anzeigen. Nur direkt im von mir ausgewählten Demo-Ordner lesen, keine Datei-Inhalte, keine Unterordner, keine Symlinks und kein Netzwerk. Standardmäßig nichts schreiben. Zeig erst den Entwurf und die Tests, bevor du Dateien anlegst oder etwas ausführst. Kein Zeitplan, keine Installation, kein Versand.

| Test | Erwartung |
| --- | --- |
| Testliste enthält `alt.md`, im Testordner liegen `alt.md` und `neu.MD` | Nur `neu.MD` wird als neu gezeigt. |
| Unterordner, Symlink oder Nicht-Markdown-Datei kommt dazu | Kein zusätzlicher Treffer; nichts wird verfolgt. |
| Der Testordner fehlt oder ist nicht lesbar | Verständlicher Fehler, keine Änderung an Dateien. |
| Vorschau ohne Schreibfreigabe | Dateistand unverändert, auch bei erneutem Lauf. |

Erst wenn der manuelle Test überzeugt, entscheide, ob ein ausdrücklich erlaubter gespeicherter Vergleichsstand oder ein Zeitplan überhaupt nützt. Siehe [Selber bauen](../../anleitungen/selber-bauen.md).
