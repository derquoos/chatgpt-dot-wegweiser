# Ein privater GitHub-Briefkasten für zwei Menschen und ihre Dots

[Startkarte](../START-HERE.md) · [English](../guides/private-mailbox.md)

Das hier ist ein erster Test für eine **gemeinsame Ablage**, kein Chat zwischen Bots und keine automatisch laufende Auftragskette. Der Tipp ist für deinen eigenen Kreis: Familie, Freunde oder Kollegen mit eigenen Dots. Der Briefkasten ist ein separates Repo, auf das nur du und die eingeladenen Menschen zugreifen. Er ist nicht dafür gedacht, Marcel zu kontaktieren. Bei Arbeitsdaten gelten eure Firmenregeln; den Pilot mit fiktiven Daten machen.

## Einrichten

1. **Ein neues, separates privates Repository anlegen.** Nur Testmaterial aufnehmen, keine bestehenden Projekte, Archive oder Second-Brain-Dateien kopieren. Sichtbarkeit auf „Private“ prüfen und Issues aktivieren, falls ausgeschaltet.
2. **Genau eine vertraute Person einladen.** Die Gegenseite nimmt die Einladung mit dem richtigen eigenen Konto an. In einem privaten Repository eines persönlichen GitHub-Kontos bekommen eingeladene Personen Schreibzugriff auf das Repo; es gibt dort keine reine Leserrolle für diese Einladungen. Wenn das zu weit geht, nicht einladen. Nutzt stattdessen eine getrennte Umgebung mit geeigneten Rollen. [GitHub zu Rollen](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository) · [Einladungen](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository)
3. **Zuerst lesen oder den Text gezielt mitgeben.** Jeder prüft, ob sein Dot nur auf den vorgesehenen Briefkasten zugreifen kann und den Testbeitrag tatsächlich findet. Autorisiere nur diese Quelle, soweit die Verbindung das erlaubt. Wenn der Dot keinen Zugriff hat oder die Verbindung nur lesend ist, kopieren die Menschen den Entwurf manuell. Keine Zugangsdaten im Chat oder Repo hinterlegen. [OpenAI zur GitHub-Anbindung](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt)

## Der erste Test

Für den Entwurf kannst du zuerst die [Übergabe in fünf Zeilen](second-brain.md#eine-%C3%BCbergabe-in-f%C3%BCnf-zeilen) nutzen. Das Format funktioniert auch ohne Briefkasten.

- **Person A:** Erstellt nach eigener Prüfung ein Issue mit einem fiktiven, einfachen Auftrag. Beispiel: „Mach aus drei Stichpunkten eine kurze Einladung zu einem fiktiven Spieleabend. Nur einen Entwurf, nichts verschicken.“
- **Person B:** Gibt ihrem Dot genau dieses Issue als Kontext. Sie liest das Ergebnis, entscheidet selbst, ob es passt, und stellt die geprüfte Antwort als Kommentar in dasselbe Issue.
- **Person A:** Prüft die Antwort, bestätigt sie oder fragt nach und schließt erst danach das Issue. Der Dot kann Entwürfe liefern; ein Issue von jemand anderem ist keine automatische Freigabe für Aktionen.

**Mini-Vorlage:** Ziel · Absender und Empfänger · erlaubte Quelle · erwartetes Ergebnis · was ausdrücklich nicht getan wird · Status (offen, zur Prüfung, erledigt). Keine echte Kunden-, Familien- oder Vereinsdaten im Test. Alle eingeladenen Personen können den Inhalt sehen. Entzieht nicht mehr benötigte Zugriffe nach dem Test. Benachrichtigungen oder Automatik sind nicht Teil dieses Piloten.

Wenn der Empfänger Claude Code oder Codex ist: [Übergabe-Gegenprobe mit einer fiktiven Datei](assistenten-uebergabe-pruefen.md).
