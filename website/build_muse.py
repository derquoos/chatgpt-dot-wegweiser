#!/usr/bin/env python3
"""Build Muse articles from canonical Markdown, with no external dependencies."""
from collections import Counter
import html
import posixpath
from pathlib import Path
import re
from urllib.parse import quote, urlsplit, unquote

REPO = "https://github.com/derquoos/chatgpt-dot-wegweiser/blob/main/"
PAGES = {
    "de": {
        "muse/README.md": "guide",
        "muse/START-HERE.md": "start",
        "muse/spaces.md": "spaces",
        "muse/familien-dashboard.md": "familien-dashboard",
        "muse/connectors.md": "connectors",
        "muse/praxis.md": "social",
        "muse/zusammenarbeit.md": "zusammenarbeit",
        "muse/glossar.md": "glossar",
        "muse/CHANGELOG.md": "neu",
        "methoden/README.md": "methoden",
    },
    "en": {
        "muse/README.en.md": "guide",
        "muse/START-HERE.en.md": "start",
        "muse/spaces.en.md": "spaces",
        "muse/family-dashboard.en.md": "family-dashboard",
        "muse/connectors.en.md": "connectors",
        "muse/practice.en.md": "social",
        "muse/collaboration.en.md": "collaboration",
        "muse/glossary.en.md": "glossary",
        "muse/CHANGELOG.en.md": "updates",
        "methoden/README.en.md": "methods",
    },
}
WEB = {path: ("muse/" if lang == "de" else "muse/en/") + slug + "/" for lang, items in PAGES.items() for path, slug in items.items()}
TOKEN = re.compile(r"(\[([^\]]+)\]\(([^)]+)\)|\*\*(.+?)\*\*|(?<!\*)\*([^*]+)\*|\x60([^\x60]+)\x60)")
HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
BULLET = re.compile(r"^[-*]\s+(.+)$")
ORDER = re.compile(r"^\d+\.\s+(.+)$")
PROMPT_MARKER = "<!-- MUSE_START_PROMPT -->"

def esc(s):
    return html.escape(s, quote=True)

def target(source, href):
    split = urlsplit(href)
    if split.scheme in {"http", "https"} and split.netloc:
        return href
    if split.scheme or split.netloc:
        raise ValueError(f"Unsupported link in {source}: {href}")
    if not split.path:
        return "#" + quote(unquote(split.fragment), safe="-_")
    path = posixpath.normpath(posixpath.join(posixpath.dirname(source), unquote(split.path)))
    suffix = "#" + quote(unquote(split.fragment), safe="-_") if split.fragment else ""
    if path in WEB:
        prefix = posixpath.relpath(WEB[path].rstrip("/"), WEB[source].rstrip("/")) + "/"
        return prefix + suffix
    if path in {"README.md", "README.en.md"} and not suffix:
        # Keep the original root Dot URL and English source accessible.
        if path == "README.md":
            return posixpath.relpath(".", WEB[source].rstrip("/")) + "/"
    return REPO + quote(path, safe="/") + suffix

def inline(source, string, allow_link=True):
    out = []
    end = 0
    for m in TOKEN.finditer(string):
        out.append(esc(string[end:m.start()]))
        if m[2] is not None and allow_link:
            out.append(f'<a href="{esc(target(source, m[3]))}">{inline(source, m[2], False)}</a>')
        elif m[4] is not None:
            out.append(f"<strong>{inline(source, m[4], allow_link)}</strong>")
        elif m[5] is not None:
            out.append(f"<em>{inline(source, m[5], allow_link)}</em>")
        elif m[6] is not None:
            out.append(f"<code>{esc(m[6])}</code>")
        else:
            out.append(esc(m[0]))
        end = m.end()
    out.append(esc(string[end:]))
    return "".join(out)

def slug(title, count):
    core = "".join(c for c in title.lower().replace("**", "").replace("\x60", "") if c.isalnum() or c in " _-").replace(" ", "-")
    n = count[core]
    count[core] += 1
    return core + (f"-{n}" if n else "")

def render_markdown(source, content, lang):
    """Restricted Markdown profile: headings, paragraphs, lists, tables, quotes and safe inline formatting.
    Every input is curated repository text. Unknown markup stays escaped rather than becoming executable HTML.
    """
    lines = content.splitlines()
    result = []
    contents = []
    title = ""
    count = Counter()
    i = 0
    def output_table(rows):
        if len(rows) < 2:
            raise ValueError(f"Incomplete table: {source}")
        cells = lambda row: [x.strip() for x in row.strip().strip("|").split("|")]
        head = cells(rows[0])
        if not all(re.fullmatch(r":?-{3,}:?", a) for a in cells(rows[1])):
            raise ValueError(f"Missing table separator: {source}")
        data = [cells(row) for row in rows[2:]]
        if any(len(row) != len(head) for row in data):
            raise ValueError(f"Inconsistent table width: {source}")
        label = "Tabelle; bei Bedarf seitlich scrollen" if lang == "de" else "Table; scroll horizontally if needed"
        th = "".join(f'<th scope="col">{inline(source, cell)}</th>' for cell in head)
        body = "".join("<tr>" + "".join(f"<td>{inline(source, cell)}</td>" for cell in row) + "</tr>" for row in data)
        return f'<div class="article-table" role="region" aria-label="{label}" tabindex="0"><table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        heading = HEADING.match(line)
        if heading:
            level, text = len(heading[1]), heading[2]
            anchor = slug(text, count)
            if not title and level == 1:
                title = text
                result.append(f'<h1 id="{esc(anchor)}">{inline(source, text)}</h1>')
            else:
                level = max(2, level)
                result.append(f'<h{level} id="{esc(anchor)}">{inline(source, text)}</h{level}>')
                if level in (2, 3):
                    contents.append((level, anchor, text))
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            result.append(output_table(rows))
            continue
        if BULLET.match(line) or ORDER.match(line):
            matcher = BULLET if BULLET.match(line) else ORDER
            tag = "ul" if matcher == BULLET else "ol"
            items = []
            while i < len(lines) and (m := matcher.match(lines[i])):
                items.append(f"<li>{inline(source, m[1])}</li>")
                i += 1
            result.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue
        if line.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].startswith(">"):
                quote_lines.append(lines[i][1:].lstrip())
                i += 1
            text = "\n".join(quote_lines)
            result.append(f'<div class="quote-card"><blockquote>{inline(source, text)}</blockquote><button class="button quote-copy" type="button" hidden>{"Text kopieren" if lang == "de" else "Copy text"}</button><span class="quote-status" role="status" aria-live="polite"></span></div>')
            continue
        paragraph = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not (HEADING.match(lines[i]) or BULLET.match(lines[i]) or ORDER.match(lines[i]) or lines[i].startswith((">", "|"))):
            paragraph.append(lines[i])
            i += 1
        result.append("<p>" + inline(source, " ".join(paragraph)) + "</p>")
    if not title:
        raise ValueError(f"Missing heading: {source}")
    return title, "\n".join(result), contents

ARTICLE_CSS = """
.article-shell{display:grid;grid-template-columns: minmax(0,220px) minmax(0,760px);gap:30px;align-items:start;max-width:1080px;padding:32px 0 42px}.article-shell .toc{position:sticky;top:15px;max-height:calc(100vh - 30px);overflow:auto;border:1px solid var(--line);border-radius:var(--radius);background:var(--panel);padding:17px}.toc ul{list-style:none;padding-left:0;margin:10px 0}.toc li a{display:block;color:var(--muted);padding:8px 0;font-size:.95rem;overflow-wrap:anywhere;line-height:1.35}.toc .indent{padding-left:12px}.article{min-width:0;overflow-wrap:anywhere}.article h1{font-size:clamp(2.2rem,4.7vw,3.8rem);margin:14px 0 20px;line-height:1.06;color:var(--text)}.article h2{margin:34px 0 13px;font-size:clamp(1.45rem,3vw,2rem);padding-top:16px;border-top:1px solid var(--line);scroll-margin-top:14px}.article h3{margin:23px 0 12px;color:var(--mint);font-size:1.22rem}.article p{margin:12px 0;color:var(--text)}.article ul,.article ol{padding-left:23px}.article li{margin:8px 0}.article a,.toc a{color:var(--accent);font-weight:620}.article .button{color:var(--text)}.article code{background:var(--panel);padding:2px 5px;border-radius:4px}.article-table{max-width:100%;overflow-x:auto;border:1px solid var(--line);border-radius:10px;margin:17px 0;background:var(--panel)}.article table{border-collapse:collapse;min-width:360px;width:100%;font-size:.94rem}.article th,.article td{text-align:left;padding:10px;vertical-align:top;border-bottom:1px solid var(--line)}.article th{color:var(--mint)}.article tr:last-child td{border-bottom:0}.quote-card{background:var(--panel);border:1px solid var(--line);border-left:3px solid var(--accent);border-radius:12px;padding:15px 18px;margin:16px 0}.quote-card blockquote{margin:0 0 12px;white-space:pre-wrap;overflow-wrap:anywhere}.quote-status{color:var(--mint);display:block;margin-top:8px}.article-toplinks{display:flex;flex-wrap:wrap;gap:8px}.article-note{font-size:.92rem;color:var(--muted);margin:18px 0}.article .back-bottom{margin-top:24px}@media(max-width:820px){.article-shell{grid-template-columns:1fr;gap:16px}.article-shell .toc{position:static;max-height:none}.toc ul{display:flex;flex-wrap:wrap;gap:3px 14px}.toc li a{min-height:44px;display:inline-flex;align-items:center}.toc .indent{padding-left:0}.article h1{margin-top:8px}}@media(max-width:480px){.article-shell{padding-top:20px}.article .article-toplinks{display:grid;grid-template-columns:1fr 1fr}.article .article-toplinks .button{font-size:.9rem}.article-table{width:100%}}
"""
ARTICLE_JS = """
(()=>{const root=document.documentElement,btn=document.getElementById("theme");function setTheme(mode){root.dataset.theme=mode;btn.setAttribute("aria-pressed",String(mode==="light"));try{localStorage.setItem("muse-guide-theme",mode)}catch{}}try{if(localStorage.getItem("muse-guide-theme")==="light")setTheme("light")}catch{}btn.hidden=false;btn.addEventListener("click",()=>setTheme(root.dataset.theme==="light"?"dark":"light"));document.querySelectorAll(".quote-card").forEach(card=>{const b=card.querySelector("button"),q=card.querySelector("blockquote"),status=card.querySelector(".quote-status");b.hidden=false;b.addEventListener("click",async()=>{try{await navigator.clipboard.writeText(q.textContent);status.textContent=document.documentElement.lang==="de"?"Kopiert!":"Copied!"}catch{const sel=getSelection(),range=document.createRange();range.selectNodeContents(q);sel.removeAllRanges();sel.addRange(range);status.textContent=document.documentElement.lang==="de"?"Text markieren und kopieren.":"Select and copy the text."}})})})()
"""

def article_html(source, lang, content, template):
    title, body, headings = render_markdown(source, content, lang)
    css = re.search(r"<style>(.*?)</style>", template, flags=re.S).group(1)
    logos = "".join(re.findall(r'<img class="brand-logo brand-logo-(?:dark|light)" src="[^"]+"[^>]*>', template))
    if not logos:
        raise ValueError("Muse logo markup missing")
    trans = PAGES["en" if lang == "de" else "de"]
    source_idx = list(PAGES[lang]).index(source)
    trans_source = list(trans)[source_idx]
    switch = posixpath.relpath(WEB[trans_source].rstrip("/"), WEB[source].rstrip("/")) + "/"
    dot = posixpath.relpath(".", WEB[source].rstrip("/")) + "/"
    en = lang == "en"
    label = "Back to Muse guide" if en else "Zurück zum Muse-Wegweiser"
    toc = "".join(f'<li class="{"indent" if level == 3 else ""}"><a href="#{esc(anchor)}">{esc(text)}</a></li>' for level, anchor, text in headings)
    note = "This styled article is generated from the repository Markdown; the original is linked for checking." if en else "Dieser gestaltete Artikel wird aus dem Markdown im Repo erzeugt; das Original ist zur Prüfung verlinkt."
    original = REPO + quote(source, safe="/")
    return f"""<!doctype html>
<html lang="{lang}" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{esc(title)}"><title>{esc(title)} · Muse</title><style>{css}{ARTICLE_CSS}</style></head>
<body><a class="skip" href="#main">{"Skip to content" if en else "Zum Inhalt"}</a><header class="top"><div class="wrap bar"><a href="../" aria-label="{label}">{logos}</a><nav class="nav"><a href="../#bibliothek">{label}</a><a href="{dot}">ChatGPT Dot</a><a href="{switch}">{"Deutsch" if en else "English"}</a><button type="button" class="button" id="theme" hidden aria-pressed="false">{"Light / Dark" if en else "Hell / Dunkel"}</button></nav></div></header>
<main id="main" class="wrap article-shell"><aside class="toc" aria-label="{"On this page" if en else "Auf dieser Seite"}"><strong>{"Contents" if en else "Inhalt"}</strong><ul>{toc}</ul><a href="../#bibliothek">{label}</a></aside><article class="article"><div class="article-toplinks"><a class="button primary" href="../#bibliothek">← {"Library" if en else "Bibliothek"}</a><a class="button" href="{original}">{"Original on GitHub" if en else "Original auf GitHub"}</a></div><p class="article-note">{note}</p>{body}<a href="../#bibliothek" class="button back-bottom">← {label}</a></article></main>
<footer class="foot"><div class="wrap"><span>{"Independent practical guide, not affiliated with Meta." if en else "Unabhängiger Praxiswegweiser, kein offizielles Meta-Projekt."}</span><a href="../#quellen">{"Official sources" if en else "Offizielle Quellen"}</a><a href="{original}">GitHub · Markdown</a></div></footer><script>{ARTICLE_JS}</script></body></html>"""

def build_muse(root: Path, output: Path):
    root, output = root.resolve(), output.resolve()
    for lang, pages in PAGES.items():
        template = (root / f"website/muse.{lang}.html").read_text(encoding="utf-8")
        source = "muse/START-HERE.md" if lang == "de" else "muse/START-HERE.en.md"
        text = (root / source).read_text(encoding="utf-8")
        prompt = next((line[2:] for line in text.splitlines() if line.startswith("> Ich bin neu bei Muse.") or line.startswith("> I am new to Muse.")), None)
        if not prompt or template.count(PROMPT_MARKER) != 1:
            raise ValueError(f"Starter prompt marker or source missing: {lang}")
        home = output / ("muse" if lang == "de" else "muse/en") / "index.html"
        home.parent.mkdir(parents=True, exist_ok=True)
        home.write_text(template.replace(PROMPT_MARKER, esc(prompt)), encoding="utf-8")
        for source in pages:
            target_path = output / WEB[source] / "index.html"
            target_path.parent.mkdir(parents=True, exist_ok=True)
            content = (root / source).read_text(encoding="utf-8")
            target_path.write_text(article_html(source, lang, content, template), encoding="utf-8")
    print(f"{len(WEB)} Muse-Artikel aus Markdown gebaut.")
