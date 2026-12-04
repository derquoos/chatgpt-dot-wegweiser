# Verstehen und selber bauen

[Startkarte](../START-HERE.md) · [English](../guides/build-your-own.md)

Dieser Wegweiser liefert **Markdown-Anleitungen, Fragen, Prompts und Abnahmekriterien**. Er ist kein Plugin-Katalog. Du musst kein Repo klonen und keine fremden Hooks, Plugins, Skills oder ausführbaren Dateien installieren. Ein einfacher Ablauf im Dot reicht oft. Wenn du wirklich Code brauchst, lass deinen Dot die Aufgabe mit dir klären und Codex oder Claude Code eine eigene kleine Lösung **für deinen Zweck** entwerfen.

1. **Problem statt Werkzeug beschreiben.** Was kommt rein, was soll raus, wann soll nichts passieren?
2. **Grenzen festlegen.** Welche Dateien darf die Lösung lesen? Sind Netz, Zugangsdaten, Schreibrechte und Aktionen überhaupt nötig? Fang ohne sie an.
3. **Mit Testdaten anfangen.** Lass dir den Entwurf und jede Abhängigkeit erklären. Prüfe, welche Dateien, Befehle und Berechtigungen betroffen sind, bevor du etwas ausführst.
4. **Belegen, dann erst erweitern.** Trockenlauf, Normalfall, Fehlerfall und Stopp testen. Nichts still im Hintergrund aktivieren. Wenn ein Hook oder Plugin später sinnvoll ist, erst dessen konkreten Auslöser, Zugriff und Abschaltweg prüfen.

Auch selbst erzeugter Code ist nicht automatisch sicher. Unbekannte Abhängigkeiten oder Anweisungen aus Dateien und Websites nicht ungeprüft übernehmen. Die sicherste erste Variante hat möglichst wenige Rechte und funktioniert mit erfundenem Material.

**Ein optionales Werkstattbeispiel:** [Python-Ordnercheck als Bauauftrag](../beispiele/python-ordnercheck/README.md). Du bekommst eine Aufgabenbeschreibung und Testfälle, kein fertiges Script. Für einen reinen Dot-Arbeitsablauf brauchst du das nicht.
