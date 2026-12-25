#!/usr/bin/env python3
"""Build a static Wegweiser; GitHub Markdown remains the source."""
from collections import Counter
import argparse
import html
from pathlib import Path
import re
import shutil
from urllib.parse import quote

REPO = "https://github.com/derquoos/chatgpt-dot-wegweiser/blob/main/"
MARKER = "<!-- WEGWEISER_CATALOG -->"
GROUPS = (
    "Erste Schritte ohne Verbindungen",
    "Second Brain und Wiedereinstieg",
    "Apps, Routinen und Gespräche",
    "Zusammenarbeit und eigene Werkzeuge",
    "Weitere Übungen und Vorlagen",
    "Dein Dot im Berufsalltag",
)
# These entries have intentional short names. Unlisted new files are indexed
# automatically; add them here only to change their name, order, or category.
FEATURED = (
    (5, "anleitungen/berufsalltag.md", "Dein Dot im Berufsalltag: Praxisübersicht", ""),
    (5, "anleitungen/beruf/alltag.md", "Arbeitsorganisation", ""),
    (5, "anleitungen/beruf/geschaeftsleitung.md", "Geschäftsleitung", ""),
    (5, "anleitungen/beruf/abteilungsleitung.md", "Abteilungsleitung", ""),
    (5, "anleitungen/beruf/vertrieb.md", "Vertrieb und Außendienst", ""),
    (5, "anleitungen/beruf/kundenservice.md", "Kundenservice und Reklamationskommunikation", ""),
    (5, "anleitungen/beruf/einkauf.md", "Einkauf und Disposition", ""),
    (5, "anleitungen/beruf/qm.md", "Qualitätsmanagement (QM)", ""),
    (5, "anleitungen/beruf/lager.md", "Lager", ""),
    (5, "anleitungen/beruf/fuhrpark.md", "Fuhrpark und Logistik", ""),
    (5, "anleitungen/beruf/finanzen.md", "Finanzen und Backoffice", ""),
    (5, "anleitungen/beruf/it.md", "IT", ""),
    (5, "anleitungen/beruf/marketing.md", "Marketing und Kommunikation", ""),
    (5, "anleitungen/beruf/personal.md", "Personal und Einarbeitung", ""),
    (0, "README.md", "Eine Idee in 30 Sekunden festhalten", "eine-idee-in-30-sekunden-festhalten"),
    (0, "START-HERE.md", "Startkarte für dich und deinen Dot", ""),
    (0, "vorlagen/startinterview.md", "Kennenlernen und Profil vertiefen", ""),
    (0, "anleitungen/praxisfaelle.md", "Praxisfälle aus Alltag und Beruf", ""),
    (0, "anleitungen/antworten-pruefen.md", "BoB liegt daneben: Antworten prüfen", ""),
    (0, "anleitungen/lernen.md", "Übungen für Schule und Studium", ""),
    (0, "anleitungen/dot-unterwegs-und-desktop.md", "Dein Dot ist überall dabei", ""),
    (1, "anleitungen/second-brain.md", "Die erste Wissensseite", ""),
    (1, "anleitungen/second-brain-praxis.md", "Schnuppertag: Vom Eingang bis zum Abschluss", ""),
    (1, "vorlagen/START.md", "Vorlage für eine Projektseite", ""),
    (2, "anleitungen/apps-im-alltag.md", "E-Mail, Kalender, Selbstchat und Teams", ""),
    (2, "anleitungen/aufgaben-und-routinen.md", "Aufgaben, Erinnerungen und Zugriffslücken", ""),
    (2, "anleitungen/gespraechsnotizen.md", "Gesprächsnotizen und Audio", ""),
    (2, "anleitungen/dot-bei-der-arbeit.md", "Linux, Git und kurze Arbeitsnotizen", ""),
    (2, "vorlagen/wochencheck.md", "Freiwilliger Wochencheck", ""),
    (3, "anleitungen/privater-briefkasten.md", "Privater Briefkasten", ""),
    (3, "anleitungen/second-brain-backup-leseprobe.md", "Second Brain sichern und wieder aufnehmen", ""),
    (3, "anleitungen/assistenten-uebergabe-pruefen.md", "Übergaben an Claude Code oder Codex", ""),
    (3, "anleitungen/selber-bauen.md", "Werkzeuge planen und prüfen", ""),
    (3, "beispiele/python-ordnercheck/README.md", "Python-Ordnercheck als Bauauftrag", ""),
    (3, "vorlagen/hilfe-fuer-marcel.md", "Feedback und GitHub-Issue vorbereiten", ""),
)

def headings(markdown):
    fence = None
    used = Counter()
    for line in markdown.splitlines():
        m = re.match(r"^ {0,3}(\x60{3,}|~{3,})(.*)$", line)
        if m:
            token, suffix = m.groups()
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence) and not suffix.strip():
                fence = None
            continue
        if fence:
            continue
        m = re.match(r"^ {0,3}(#{1,6})[ \t]+(.+?)\s*#*\s*$", line)
        if not m:
            continue
        depth = len(m[1])
        title = re.sub(r"!?\[([^\]]+)\]\([^)]+\)", r"\1", m[2])
        title = re.sub(r"<[^>]*>", "", title)
        title = html.unescape(title.replace("\x60", "").replace("*", ""))
        core = "".join(c for c in title.lower() if c.isalnum() or c in " _-").replace(" ", "-")
        number = used[core]
        used[core] += 1
        yield depth, title, core + (f"-{number}" if number else "")

# Eligibility for the audience filters. New docs remain visible under All.
AUDIENCES = {
    "anleitungen/berufsalltag.md": "beginner advanced specialist",
    "anleitungen/beruf/alltag.md": "beginner advanced specialist",
    "anleitungen/beruf/geschaeftsleitung.md": "beginner advanced specialist",
    "anleitungen/beruf/abteilungsleitung.md": "beginner advanced specialist",
    "anleitungen/beruf/vertrieb.md": "beginner advanced specialist",
    "anleitungen/beruf/kundenservice.md": "beginner advanced specialist",
    "anleitungen/beruf/einkauf.md": "beginner advanced specialist",
    "anleitungen/beruf/qm.md": "beginner advanced specialist",
    "anleitungen/beruf/lager.md": "beginner advanced specialist",
    "anleitungen/beruf/fuhrpark.md": "beginner advanced specialist",
    "anleitungen/beruf/finanzen.md": "beginner advanced specialist",
    "anleitungen/beruf/it.md": "beginner advanced specialist",
    "anleitungen/beruf/marketing.md": "beginner advanced specialist",
    "anleitungen/beruf/personal.md": "beginner advanced specialist",
    "README.md": "beginner",
    "START-HERE.md": "beginner advanced specialist",
    "vorlagen/startinterview.md": "beginner",
    "anleitungen/praxisfaelle.md": "beginner",
    "anleitungen/lernen.md": "beginner",
    "anleitungen/antworten-pruefen.md": "beginner advanced specialist",
    "anleitungen/second-brain.md": "beginner advanced",
    "anleitungen/second-brain-praxis.md": "beginner advanced",
    "vorlagen/START.md": "beginner advanced specialist",
    "anleitungen/apps-im-alltag.md": "beginner advanced",
    "anleitungen/aufgaben-und-routinen.md": "beginner advanced",
    "anleitungen/gespraechsnotizen.md": "beginner advanced",
    "anleitungen/dot-unterwegs-und-desktop.md": "beginner advanced",
    "anleitungen/dot-bei-der-arbeit.md": "advanced specialist",
    "vorlagen/wochencheck.md": "beginner advanced",
    "anleitungen/privater-briefkasten.md": "advanced specialist",
    "anleitungen/second-brain-backup-leseprobe.md": "specialist",
    "anleitungen/assistenten-uebergabe-pruefen.md": "specialist",
    "anleitungen/selber-bauen.md": "specialist",
    "vorlagen/hilfe-fuer-marcel.md": "beginner advanced specialist",
    "anleitungen/der-erste-einstieg.md": "beginner",
}

def audiences(path):
    if path in AUDIENCES:
        return AUDIENCES[path]
    if path.startswith("beispiele/"):
        return "specialist"
    return "beginner advanced specialist"

def card(path, name, fragment, markdown):
    base = REPO + quote(path, safe="/")
    href = base + ("#" + quote(fragment, safe="") if fragment else "")
    links = []
    if not fragment and path not in {"START-HERE.md", "README.md"}:
        for depth, title, anchor in headings(markdown):
            if depth in {2, 3} and anchor:
                links.append(f'<li><a href="{html.escape(base)}#{quote(anchor, safe="")}">{html.escape(title)}</a></li>')
    tail = ('<details class="catalog-sub"><summary>Abschnitte</summary><ul class="catalog-sections">'
            + "".join(links) + "</ul></details>") if links else ""
    return f'<li data-audiences="{audiences(path)}"><a class="catalog-guide" href="{html.escape(href)}">{html.escape(name)}</a>{tail}</li>'

def catalog(root):
    root = root.resolve()
    paths = {p for prefix in ("anleitungen", "vorlagen", "beispiele")
             for p in (root / prefix).rglob("*.md") if not p.name.endswith(".en.md")}
    paths.update(root / name for name in ("README.md", "START-HERE.md"))
    docs = {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8")
            for p in sorted(paths) if p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(root)}
    buckets = [[] for _ in GROUPS]
    for group, path, title, fragment in FEATURED:
        if path in docs:
            md = docs.pop(path)
            if fragment and fragment not in {anchor for _, _, anchor in headings(md)}:
                raise ValueError(f"Vorgemerkter Abschnitt nicht gefunden: {path}#{fragment}")
            buckets[group].append(card(path, title, fragment, md))
    for path, md in docs.items():
        name = next((title for level, title, _ in headings(md) if level == 1), Path(path).stem)
        group = 3 if path.startswith("beispiele/") else 4
        buckets[group].append(card(path, name, "", md))
    return "\n".join(f'<details class="catalog-group" open><summary>{html.escape(label)}</summary>'
                     f'<ul class="catalog-guides">{"".join(items)}</ul></details>'
                     for label, items in zip(GROUPS, buckets) if items)

def render(template, root):
    if template.count(MARKER) != 1:
        raise ValueError("Die HTML-Vorlage muss genau eine Bibliotheksmarke enthalten.")
    return template.replace(MARKER, catalog(root))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--output", type=Path, default=Path("_site/index.html"))
    args = parser.parse_args()
    template = (args.root / "website/index.template.html").read_text(encoding="utf-8")
    page = render(template, args.root)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(page, encoding="utf-8")
    # Same repository, separately addressable Muse entry pages.
    for source, relative in (("muse.de.html", "muse/index.html"), ("muse.en.html", "muse/en/index.html")):
        content = (args.root / "website" / source).read_text(encoding="utf-8")
        target = args.output.parent / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    shutil.copyfile(args.root / "website/fred-mascot.jpg", args.output.parent / "muse/fred-mascot.jpg")
    print(f"{page.count('class=' + chr(34) + 'catalog-guide' + chr(34))} Haupteinstiege gebaut.")

if __name__ == "__main__":
    main()
