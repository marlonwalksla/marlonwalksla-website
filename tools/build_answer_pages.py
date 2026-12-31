#!/usr/bin/env python3
"""Eight traveler answer pages, English and Spanish (Dec 28, 2026): Downtown safety, no car, how many days, where to stay, overrated, with family, LAX layover, tipping. Test site only, noindex, unlinked.

Words and sources: tools/answer_words.py and tools/answer_words_more.py. Writes page-embeds/answer-<slug>.html (loaded by a one-line mw.js embed, so an edit shows on the test site
a minute after a push to test) and tools/answer-embeds/<slug>.head.html (page head code: noindex, hreflang pair, page language).
When Marlon approves: put the page HTML itself in the Webflow embed, add schema, and only then take out the noindex line.
Run from the repo root:  python3 tools/build_answer_pages.py
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from answer_words import PAGES  # noqa: E402
from answer_words_more import MORE  # noqa: E402
from answer_words_rain import RAINY  # noqa: E402

GH = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@"
SITE = "https://www.marlonwalksla.com"
CORE = (ROOT / "tools" / "sunlit-core-sha.txt").read_text().strip()
LOOK = (ROOT / "tools" / "place-assets-sha-angels.txt").read_text().strip()
SIZE = json.loads((ROOT / "page-embeds" / "place-img" / "sizes.json").read_text())
HEADS = ROOT / "tools" / "answer-embeds"
HEADS.mkdir(exist_ok=True)

# Signature: pink (Guides). Reuses .pg-body, .pg-facts and .pg-acts from place-guide.css.
CSS = """<style>
.an .an-hero{padding:84px 44px 44px;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:44px;align-items:center}
.an-hero .tp-todo{margin:0 0 20px}
.an-nav{display:flex;flex-wrap:wrap;gap:10px}
.an-nav a{display:inline-flex;align-items:center;min-height:46px;padding:8px 18px;border-radius:999px;background:var(--sig-fill);color:#1D242B;font:600 1.05rem/1.1 "Fredoka",sans-serif;text-decoration:none}
.an-nav a:hover{filter:brightness(.97)}
.an .sl-h1{text-wrap:balance}
.an.sl .pg-body.an-sec{max-width:820px;margin:0 auto 28px;grid-template-columns:minmax(0,1fr);gap:14px}
.an .pg-facts div{grid-template-columns:150px minmax(0,1fr)}
.an .pg-facts dd a{display:inline-block;padding:2px 0}
.an .an-sub{margin:0 auto;max-width:640px;text-align:center;color:var(--text)}
.an .pg-acts img{object-position:50% 40%}
.an .sl-faq p a{color:var(--sig-ink);font-weight:700;text-underline-offset:3px}
@media(min-width:861px){.an .pg-acts.is-4{grid-template-columns:repeat(2,minmax(0,1fr));max-width:820px;margin-left:auto;margin-right:auto}}
.an-text p{color:var(--text)}.an-text p:last-child{margin:0}.an-text a{color:var(--sig-ink);font-weight:700;text-underline-offset:3px}
.an-lines{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:24px 0 0;padding:0;list-style:none}
.an-lines li{display:grid;grid-template-columns:84px minmax(0,1fr);gap:14px;align-items:center;margin:0;padding:16px 18px;border-radius:18px;background:#fff;box-shadow:var(--soft)}
.an-lines h3,.an-days h3{margin:0 0 2px;color:#1D242B;font:600 1.2rem/1.2 "Fredoka",sans-serif}
.an-lines p,.an-days p{margin:0;color:var(--text);line-height:1.45}
.an-b{display:flex;flex-wrap:wrap;gap:4px;justify-content:center}
.an-b i{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;color:#fff;font:600 1.1rem/1 "Fredoka",sans-serif}
.an-b.is-3 i{width:26px;height:26px;font-size:.95rem}
.an-days{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:24px 0 0;padding:0;list-style:none}
.an-days li{margin:0;padding:22px;border:2px solid var(--c);border-radius:20px;background:#fff;box-shadow:var(--soft)}
.an-days span{display:inline-block;margin:0 0 10px;padding:6px 14px;border-radius:999px;background:var(--t);color:#1D242B;font:600 1rem/1 "Fredoka",sans-serif}
.an.sl .sl-faq details p.tp-todo{margin:0 18px 18px}
.an-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
@media(max-width:860px){.an .an-hero{padding:68px 20px 30px;grid-template-columns:minmax(0,1fr);gap:28px}.an-lines,.an-days{grid-template-columns:minmax(0,1fr)}.an-days{gap:14px}}
@media(max-width:640px){.an .pg-facts div{grid-template-columns:minmax(0,1fr);gap:0}.an-lines li{padding:14px;gap:10px}}
</style>"""
LINE = {"A": "#0072BC", "B": "#E3131B", "D": "#A05DA5", "E": "#F7B618"}  # official Metro colors, same as guides.html
DAYS = [("#E07A5F", "#FCE3DA"), ("#3A86A8", "#DDEFF7"), ("#5A9367", "#DFF0E3")]


def pic(n, alt, eager=False):
    w, h = SIZE[n]
    return (f'<img src="{GH}test/page-embeds/place-img/{n}.webp" alt="{escape(alt)}" width="{w}" height="{h}" '
            + ('loading="eager" fetchpriority="high"' if eager else 'loading="lazy"') + ' decoding="async">')


def todo(t):
    return f'<p class="tp-todo">{t}</p>' if t else ""


def badge(ls, lang):
    word = ("línea" if len(ls) == 1 else "líneas") if lang == "es" else ("Line" if len(ls) == 1 else "Lines")
    ink = lambda c: ";color:#1D242B" if c == "E" else ""  # noqa: E731
    return (f'<div class="an-b{" is-3" if len(ls) > 2 else ""}"><span class="an-sr">Metro {word} {", ".join(ls)}</span>'
            + "".join(f'<i aria-hidden="true" style="background:{LINE[c]}{ink(c)}">{c}</i>' for c in ls) + "</div>")


def section(s, lang):
    kind, key, h = s[:3]
    if kind == "facts":
        rows = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in s[4])
        return f'<section class="sl-surf pg-body an-sec" id="{key}"><h2 class="sl-h2">{h}</h2><dl class="pg-facts">{rows}</dl>{todo(s[5])}</section>'
    if kind == "text":
        return f'<section class="sl-surf pg-body an-sec an-text" id="{key}"><h2 class="sl-h2">{h}</h2><div>' + "".join(f"<p>{p}</p>" for p in s[3]) + "</div></section>"
    if kind == "faq":
        return (f'<section class="sl-open" id="{key}"><h2 class="sl-h2 sl-center" style="margin-bottom:20px">{h}</h2><div class="sl-faq">'
                + "".join(f'<details name="an-faq"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p>{todo(t)}</details>' for i, (q, a, t) in enumerate(s[3])) + "</div></section>")
    top = f'<section class="sl-open" id="{key}"><h2 class="sl-h2 sl-center">{h}</h2><p class="an-sub">{s[3]}</p>'
    if kind == "cards":
        return top + f'<div class="pg-acts{" is-4" if len(s[4]) == 4 else ""}">' + "".join(f'<article>{pic(n, a)}<div><h3 class="sl-h3">{c}</h3><p>{w}</p></div></article>' for n, a, c, w in s[4]) + "</div></section>"
    if kind == "lines":
        return top + '<ul class="an-lines" role="list">' + "".join(f"<li>{badge(b, lang)}<div><h3>{c}</h3><p>{w}</p></div></li>" for b, c, w in s[4]) + "</ul></section>"
    if kind == "days":
        return top + '<ol class="an-days" role="list">' + "".join(f'<li style="--c:{DAYS[i][0]};--t:{DAYS[i][1]}"><span>{d}</span><h3>{c}</h3><p>{w}</p></li>' for i, (d, c, w) in enumerate(s[4])) + "</ol></section>"
    raise ValueError(kind)


def page(d):
    es = d["lang"] == "es"
    n, alt, cap = d["hero"]
    o = [f'<!-- First draft for Marlon to edit. Built by tools/build_answer_pages.py; words and sources in tools/answer_words.py and answer_words_more.py. -->',
         f'<link rel="stylesheet" href="{GH}{CORE}/sunlit-core.css"><link rel="stylesheet" href="{GH}{LOOK}/page-embeds/place-guide.css">', CSS,
         f'<div class="sl pg an" data-sig="pink" lang="{d["lang"]}"><section class="sl-surf sl-bookend an-hero"><div class="sl-banner" aria-hidden="true"></div>'
         f'<div><h1 class="sl-h1">{d["h1"]}</h1><p class="sl-lead">{d["lead"]}</p>{todo(d["todo"])}<nav class="an-nav" aria-label="{"En esta página" if es else "On this page"}">'
         + "".join(f'<a href="#{k}">{v}</a>' for k, v in d["jumps"]) + f'</nav></div><figure class="sl-frame">{pic(n, alt, True)}<figcaption>{cap}</figcaption></figure></section>']
    o += [section(s, d["lang"]) for s in d["secs"]]
    o.append(f'<section class="sl-surf sl-bookend pg-end"><div class="sl-banner" aria-hidden="true"></div><h2 class="sl-h2">{d["end"]}</h2><p class="sl-lead">{d["end_p"]}</p><div class="sl-btns">'
             f'<a class="sl-btn is-go" href="{d["btn"][1]}">{d["btn"][0]}</a><a class="sl-btn is-soft is-go to-guides" href="{d["soft"][1]}">{d["soft"][0]}</a></div></section></div>')
    o.append(f'<script src="{GH}{LOOK}/page-embeds/place-guide.js" defer></script>')
    return "\n".join(o) + "\n"


def head(d):
    en, es = (d["slug"], d["twin"]) if d["lang"] == "en" else (d["twin"], d["slug"])
    return ("<!-- Answer page head (tools/build_answer_pages.py). TEST ONLY: remove the noindex line when Marlon says \"publish live\". -->\n"
            '<meta name="robots" content="noindex">\n'
            f'<link rel="alternate" hreflang="en" href="{SITE}/{en}" />\n<link rel="alternate" hreflang="es" href="{SITE}/{es}" />\n<link rel="alternate" hreflang="x-default" href="{SITE}/{en}" />\n'
            + ("<script>document.documentElement.lang='es';</script>\n" if d["lang"] == "es" else ""))


ALL = PAGES + MORE + RAINY
SLUGS = {d["slug"]: d["twin"] for d in ALL}
for d in ALL:
    assert SLUGS[d["twin"]] == d["slug"] and d["soft"][1][1:] in SLUGS
    h = page(d)
    assert "\u2014" not in h and "Polaroid" not in h
    (ROOT / "page-embeds" / f'answer-{d["slug"]}.html').write_text(h)
    (HEADS / f'{d["slug"]}.head.html').write_text(head(d))
    print(d["slug"], len(h), "| red boxes", h.count('class="tp-todo"'), "| title", len(d["seo"]), "| description", len(d["desc"]))
