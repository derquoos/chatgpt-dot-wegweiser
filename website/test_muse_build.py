#!/usr/bin/env python3
"""Regression checks for the generated Muse web guide and unchanged Dot entry."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote
from build_muse import PAGES, WEB

ROOT = Path.cwd()
SITE = ROOT / "_site"

class Parsed(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids, self.hrefs, self.images, self.progress = [], [], [], []
        self.scripts = []
        self.script = False
        self.textarea = False
        self.prompt = ""
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag == "img" and "src" in a:
            self.images.append(a["src"])
        if tag == "input" and "data-progress" in a:
            self.progress.append(a["data-progress"])
        if tag == "script":
            assert "src" not in a, "No external guide scripts"
            self.script = True
        if tag == "textarea" and a.get("id") == "prompt":
            self.textarea = True

    def handle_endtag(self, tag):
        if tag == "script":
            self.script = False
        if tag == "textarea":
            self.textarea = False

    def handle_data(self, data):
        if self.script:
            self.scripts.append(data)
        if self.textarea:
            self.prompt += data

def local_destination(page, url):
    s = urlsplit(url)
    if s.scheme or s.netloc:
        return None, None
    target = (page.parent / unquote(s.path)).resolve() if s.path else page
    assert target.is_relative_to(SITE.resolve()), f"Path escapes site: {page} {url}"
    if target.is_dir():
        target = target / "index.html"
    return target, unquote(s.fragment)

def check():
    pages = [SITE / "muse/index.html", SITE / "muse/en/index.html"] + [SITE / path / "index.html" for path in WEB.values()]
    assert len(pages) == len(set(pages)) == 22
    parsed = {p.resolve(): Parsed(p.resolve()) for p in pages}
    dot = (SITE / "index.html").resolve()
    parsed[dot] = Parsed(dot)
    for page, data in parsed.items():
        assert len(data.ids) == len(set(data.ids)), f"Duplicate IDs {page}"
        if page == dot:
            assert "muse/" in data.hrefs, "Root Dot entry must link Muse"
            continue
        for href in data.hrefs:
            dest, anchor = local_destination(page, href)
            if dest is not None:
                assert dest.exists(), f"Broken navigation: {page} {href}"
                if anchor:
                    dest_ids = parsed.get(dest, Parsed(dest)).ids
                    assert anchor in dest_ids, f"Missing anchor {page} {href}"
        for src in data.images:
            if src.startswith("data:"):
                continue
            dest, _ = local_destination(page, src)
            assert dest and dest.exists(), f"Image unavailable: {page} {src}"
    for lang in ("de", "en"):
        home = (SITE / ("muse/" if lang == "de" else "muse/en/") / "index.html").resolve()
        data = parsed[home]
        assert data.progress == ["1", "2", "3"]
        source = (ROOT / ("muse/START-HERE.md" if lang == "de" else "muse/START-HERE.en.md")).read_text()
        expected = next(x[2:] for x in source.splitlines() if x.startswith("> Ich bin neu bei Muse.") or x.startswith("> I am new to Muse."))
        assert data.prompt == expected, "No duplicate prompt source or missing fallback"
        assert any("fred-mascot.jpg" in s for s in data.images)
        for slug in PAGES[lang].values():
            assert slug + "/" in data.hrefs, f"Article not visible from entrance: {slug}"
    # The shared skill chapter is reachable from each interactive entrance.
    for page, href in (
        (dot, "muse/methoden/#eigene-skills-entwickeln"),
        ((SITE / "muse/index.html").resolve(), "methoden/#eigene-skills-entwickeln"),
        ((SITE / "muse/en/index.html").resolve(), "methods/#develop-your-own-skills"),
    ):
        assert href in parsed[page].hrefs, f"Shared skills chapter not visible: {page}"
        dest, anchor = local_destination(page, href)
        assert dest in parsed and anchor in parsed[dest].ids, f"Missing shared skills chapter: {page}"
    # Verify the graphic was copied without transformation.
    assert (SITE / "muse/fred-mascot.jpg").read_bytes() == (ROOT / "website/fred-mascot.jpg").read_bytes()
    print("Muse: 2 entrances, 20 articles, links, source prompts, progress and original graphic verified.")

if __name__ == "__main__":
    check()
