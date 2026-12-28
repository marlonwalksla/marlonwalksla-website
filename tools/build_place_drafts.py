#!/usr/bin/env python3
"""First drafts of place guides, for Marlon to edit. English only, test site only, noindex and unlinked (Dec 27, 2026).

Words: tools/place_words_drafts.py (11 places) tools/place_words_attractions.py (12 attractions and museums) and tools/place_words_more.py (12 more places), plus tools/place_words_area_*.py (one list M per part of the city). Writes page-embeds/place-<slug>.html, loaded by a one-line embed (mw.js), so an edit shows on the test
site a minute after a push to test. Same shell and sections as Griffith and Angels Flight (page-embeds/place-guide.css), with a photo on top
until each place gets its own drawing. A missing photo shows as a red box. Photos: page-embeds/place-img/.
When a guide is approved it moves to build_place_guides.py (real HTML in Webflow, Spanish twin, schema).
Run from the repo root:  python3 tools/build_place_drafts.py [folder with the original photos]
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from place_words_attractions import A  # noqa: E402
from place_words_drafts import D  # noqa: E402
from place_words_more import M  # noqa: E402

# Words from other threads: tools/place_words_area_<area>.py, each with one list called M
AREAS = [m for f in sorted((ROOT / "tools").glob("place_words_area_*.py")) for m in __import__(f.stem).M]
assert len({d["slug"] for d in D + A + M + AREAS}) == len(D + A + M + AREAS), "two guides share an address"

ALL = D + A + M + AREAS

PICS = ROOT / "page-embeds" / "place-img"
GH = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@"
CORE = (ROOT / "tools" / "sunlit-core-sha.txt").read_text().strip()
LOOK = (ROOT / "tools" / "place-assets-sha-angels.txt").read_text().strip()
ERN = json.loads((ROOT / "tools" / "place-img.json").read_text())["ernesto-photographer"]
SIZES = PICS / "sizes.json"

if len(sys.argv) > 1:  # make the 800 px copies once
    from PIL import Image, ImageOps
    PICS.mkdir(exist_ok=True)
    src = {f.stem: f for f in Path(sys.argv[1]).iterdir()}
    used = {n for d in ALL for n in [d["hero"] and d["hero"][0], *(x[0] for x in d["shots"] + d["acts"])] if n}
    size = {}
    for n in sorted(used):
        im = ImageOps.exif_transpose(Image.open(src[n])).convert("RGB")
        im.thumbnail((800, 1000))
        im.save(PICS / f"{n}.webp", quality=80, method=6)
        size[n] = im.size
    SIZES.write_text(json.dumps(size, indent=1))
SIZE = json.loads(SIZES.read_text())

CSS = """<style>
.pg.is-draft .pg-scene{background:linear-gradient(#7A2E9E,#FF5E62 45%,#FFB23F)}
.pg.is-draft .pg-hero-img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pg.is-draft .pg-scene::after{content:"";position:absolute;inset:0;background:linear-gradient(rgba(29,20,45,.72),rgba(29,20,45,.1) 42%,rgba(29,20,45,.45))}
.pg.is-draft .pg-stage{z-index:2;aspect-ratio:390/560}
.pg.is-draft .pg-top{text-shadow:0 2px 10px rgba(0,0,0,.45)}
.pg.is-draft nav{position:absolute;left:16px;bottom:22px;display:grid;gap:12px;justify-items:start}
.pg.is-draft .pg-jump{position:static;transform:none}.pg.is-draft .pg-jump:hover{transform:scale(1.04)}
.pg.is-draft .pg-ern{left:auto;right:4%;top:auto;bottom:16px;width:27%;max-width:130px}
.pg-miss{display:grid;place-items:center;aspect-ratio:4/5;padding:14px;text-align:center;background:#FDECEC;color:#B42318;font:600 1.05rem/1.35 "Fredoka",sans-serif}
.pg-acts .pg-miss{aspect-ratio:4/3}
.pg-list{display:grid;gap:14px;margin:22px 0 0;padding:0;list-style:none}
.pg-list li{margin:0;padding:18px 20px;border-radius:18px;background:#FFFDF8;box-shadow:var(--soft)}
.pg-list a{color:#7A2E9E;font-weight:700}.pg-list .pg-small{margin:0 0 8px;color:#1D242B;font:500 1rem/1.35 "Fredoka",sans-serif}
.pg-list h3{margin:0 0 4px;color:#1D242B;font:600 1.2rem/1.2 "Fredoka",sans-serif}.pg-list p{margin:0;color:var(--text);line-height:1.45}
.pg.is-draft .pg-past{grid-template-columns:minmax(0,1fr)}.pg.is-draft .pg-past li{grid-template-columns:92px minmax(0,1fr)}
@media(min-width:861px){.pg-list{grid-template-columns:repeat(2,minmax(0,1fr))}.pg.is-draft .pg-stage{width:100%;margin:0;aspect-ratio:auto;height:560px}
.pg.is-draft nav{left:36px;bottom:36px;grid-template-columns:auto auto}.pg.is-draft .pg-ern{right:60px;width:190px;max-width:190px}}
</style>"""


def pic(n, alt, miss, eager=False):
    if not n:
        return f'<div class="pg-miss"><span>{miss}</span></div>'
    w, h = SIZE[n]
    return f'<img src="{GH}test/page-embeds/place-img/{n}.webp" alt="{escape(alt)}" width="{w}" height="{h}" loading="{"eager" if eager else "lazy"}" decoding="async">'


def shot(n, a, c, w):
    tip = n or not w.startswith("Photo needed")
    return f'<figure class="sl-frame">{pic(n, a, "Photo needed" if tip else w)}<figcaption>{c}</figcaption>' + (f"<p>{w}</p>" if tip else "") + "</figure>"


def rows(items):
    return '<ul class="pg-list" role="list">' + "".join(f"<li><h3>{c}</h3><p>{w}</p></li>" for c, w in items) + "</ul>"


def page(d):
    new = d not in D
    jumps = [("photos", "Photos to take"), ("pick", d["pick"][1]) if d.get("pick") else ("do", "Things to do"), ("see", "What to see"), ("go", "Before you go")]
    o = [f'<!-- First draft for Marlon to edit: {d["h1"]}. Built by tools/build_place_drafts.py; words in tools/place_words_{"drafts" if d in D else "attractions" if d in A else "more" if d in M else "area_*"}.py. -->',
         f'<link rel="stylesheet" href="{GH}{CORE}/sunlit-core.css"><link rel="stylesheet" href="{GH}{LOOK}/page-embeds/place-guide.css">', CSS,
         '<div class="sl pg is-draft" data-sig="pink" lang="en"><section class="sl-surf sl-bookend pg-hero"><div class="sl-banner" aria-hidden="true"></div><div class="pg-scene">']
    if d["hero"]:
        n, alt, pos = d["hero"]
        o.append(pic(n, alt, "", True).replace("<img ", f'<img class="pg-hero-img" style="object-position:{pos}" fetchpriority="high" '))
    o.append(f'<div class="pg-stage"><div class="pg-top"><h1 class="sl-h1">{d["h1"]}</h1><p>{d["sub"]}</p></div><nav aria-label="In this guide">'
             + "".join(f'<a class="pg-jump" href="#{k}">{v}</a>' for k, v in jumps)
             + f'</nav><img class="pg-ern" src="{ERN[0]}" alt="Ernesto the piñata donkey taking a photo" width="{ERN[1]}" height="{ERN[2]}" decoding="async"></div></div></section>')
    o.append(f'<section class="sl-surf pg-body is-first" id="go"><div><h2 class="sl-h2">{d["go"]}</h2><dl class="pg-facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in d["facts"])
             + f'</dl></div><div><h2 class="sl-h2">Is it worth it?</h2><p class="sl-lead">{d["one"]}</p><p class="tp-todo">Marlon: {"been there? Your honest answer goes here. If not, we leave this part out" if new and not d.get("knows") else "your honest answer goes here, in one or two lines"}.</p><p class="tp-todo">Marlon: {d["ask"]}</p></div></section>')
    if d.get("pick"):
        o.append(f'<section class="sl-open" id="pick"><h2 class="sl-h2 sl-center">{d["pick"][0]}</h2><ul class="pg-list" role="list">'
                 + "".join(f'<li><h3>{c}</h3><p class="pg-small">{s}</p><p>{w}</p></li>' for c, s, w in d["pick"][2]) + "</ul></section>")
    o.append('<section class="sl-open" id="photos"><h2 class="sl-h2 sl-center">Photos you can get here</h2><div class="pg-shots">'
             + "".join(shot(*x) for x in d["shots"]) + "</div></section>")
    o.append('<section class="sl-open" id="do"><h2 class="sl-h2 sl-center">Things to do</h2>' + rows([x[2:] for x in d["acts"]]) + "</section>" if new else
             '<section class="sl-open" id="do"><h2 class="sl-h2 sl-center">Things to do</h2><div class="pg-acts">'
             + "".join(f'<article>{pic(n, a, "Photo needed")}<div><h3 class="sl-h3">{c}</h3><p>{w}</p></div></article>' for n, a, c, w in d["acts"]) + "</div></section>")
    o.append('<section class="sl-open" id="see"><h2 class="sl-h2 sl-center">Cool things to see</h2>' + rows(d["see"]) + "</section>")
    o.append('<section class="sl-surf pg-story" id="story"><h2 class="sl-h2">The short story</h2><div class="pg-past"><ol role="list">' + "".join(f"<li><h3>{y}</h3><p>{w}</p></li>" for y, w in d["years"]) + "</ol></div></section>")
    o.append(f'<section class="sl-surf sl-bookend pg-end"><div class="sl-banner" aria-hidden="true"></div><h2 class="sl-h2">{d.get("end_h", "Explore it with Marlon")}</h2><p class="sl-lead">{d["end_p"]}</p><div class="sl-btns">'
             f'<a class="sl-btn is-go" href="{d["btn"][1]}">{d["btn"][0]}</a><a class="sl-btn is-soft is-go to-guides" href="/guides">More LA Guides</a></div></section></div>')
    o.append(f'<script src="{GH}{LOOK}/page-embeds/place-guide.js" defer></script>')
    return "\n".join(o) + "\n"


for d in ALL:
    h = page(d)
    assert "\u2014" not in h and "Polaroid" not in h
    (ROOT / "page-embeds" / f'place-{d["slug"]}.html').write_text(h)
    print(d["slug"], len(h), "| photos needed:", sum(not x[0] for x in d["shots"] + ([] if d not in D else d["acts"])), "| description", len(d["desc"]))
