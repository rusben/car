"""Genera index.html a partir de tools/content.py y data/credits.json.

Uso: python3 tools/build.py
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import CHAPTERS  # noqa: E402

CREDITS = json.load(open(os.path.join(ROOT, "data/credits.json"), encoding="utf-8"))
for _c in CREDITS.values():  # quita firmas con fecha de Wikipedia: "Usuario 00:20, 8 February 2007 (UTC)"
    _c["author"] = re.sub(r"\s*\d{1,2}:\d{2}, \d{1,2} \w+ \d{4} \(UTC\)", "", _c["author"]).strip()
esc = html.escape


def slug(s):
    s = s.lower()
    for a, b in zip("áéíóúüñ", "aeiouun"):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def short_author(a, n=60):
    return a if len(a) <= n else a[: n - 1].rstrip() + "…"


def figure(key, alt):
    c = CREDITS.get(key)
    if not c or not os.path.exists(os.path.join(ROOT, c["file"])):
        return ""
    lic = esc(c["license"])
    if c.get("license_url"):
        lic = f'<a href="{esc(c["license_url"])}" rel="license noopener" target="_blank">{lic}</a>'
    return (
        f'<figure class="fig">'
        f'<button class="zoom" type="button" aria-label="Ampliar imagen: {esc(alt)}">'
        f'<img src="{c["file"]}" alt="{esc(alt)}" loading="lazy" decoding="async"></button>'
        f'<figcaption>{esc(short_author(c["author"]))} · {lic} · '
        f'<a href="{esc(c["source"])}" target="_blank" rel="noopener">Wikimedia Commons</a></figcaption>'
        f"</figure>"
    )


def body(parts):
    out = []
    for p in parts:
        if isinstance(p, list):
            out.append("<ol>" + "".join(f"<li>{li}</li>" for li in p) + "</ol>")
        else:
            out.append(f"<p>{p}</p>")
    return "".join(out)


nav, sections = [], []
for n, ch in enumerate(CHAPTERS, 1):
    num = f"{n:02d}"
    nav.append(f'<li><a href="#{ch["id"]}"><span class="num">{num}</span>{esc(ch["title"])}</a></li>')
    toc = "".join(f'<li><a href="#{ch["id"]}-{slug(t["title"])}">{esc(t["title"])}</a></li>' for t in ch["topics"])
    topics = []
    for t in ch["topics"]:
        fig = figure(t.get("img"), t["title"]) if t.get("img") else ""
        cls = "topic" + ("" if fig else " topic--text")
        topics.append(
            f'<article class="{cls}" id="{ch["id"]}-{slug(t["title"])}">'
            f'{fig}<div class="topic__text"><h3>{esc(t["title"])}</h3>{body(t["body"])}</div></article>'
        )
    sections.append(
        f'<section class="chapter" id="{ch["id"]}" aria-labelledby="{ch["id"]}-h">'
        f'<header class="chapter__head"><span class="chapter__num">{num}</span>'
        f'<div><p class="kicker">{esc(ch["kicker"])}</p><h2 id="{ch["id"]}-h">{esc(ch["title"])}</h2>'
        f'<p class="lead">{ch["intro"]}</p><ul class="chapter__toc">{toc}</ul></div></header>'
        f'{"".join(topics)}</section>'
    )

rows = []
for key, c in sorted(CREDITS.items(), key=lambda kv: kv[1]["title"].lower()):
    lic = esc(c["license"])
    if c.get("license_url"):
        lic = f'<a href="{esc(c["license_url"])}" rel="license noopener" target="_blank">{lic}</a>'
    rows.append(
        f'<tr><td><img src="{c["file"]}" alt="" loading="lazy"></td>'
        f'<td><a href="{esc(c["source"])}" target="_blank" rel="noopener">{esc(c["title"])}</a></td>'
        f'<td>{esc(c["author"])}</td><td>{lic}</td></tr>'
    )

import hashlib
VER = hashlib.sha1(b"".join(open(os.path.join(ROOT, f), "rb").read() for f in ("css/style.css", "js/main.js"))).hexdigest()[:8]
hero = CREDITS.get("enginebay", {})
tpl = open(os.path.join(ROOT, "tools/template.html"), encoding="utf-8").read()
page = (
    tpl.replace("{{NAV}}", "".join(nav))
    .replace("{{SECTIONS}}", "".join(sections))
    .replace("{{CREDITS}}", "".join(rows))
    .replace("{{HERO_CREDIT}}", f'Portada: {esc(short_author(hero.get("author", "")))} · {esc(hero.get("license", ""))}')
    .replace("{{VER}}", VER)
    .replace("{{CHAPTER_COUNT}}", str(len(CHAPTERS)))
    .replace("{{TOPIC_COUNT}}", str(sum(len(c["topics"]) for c in CHAPTERS)))
    .replace("{{IMAGE_COUNT}}", str(len(CREDITS)))
)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)
print("index.html generado:", len(page), "bytes")
