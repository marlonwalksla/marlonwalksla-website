#!/usr/bin/env python3
"""Every place in this guide (Dec 9, 2026, step 4 of claude/text-move-plan.md, Marlon picked option B).

A native Webflow Collection List on the guide templates (Guides Template 6b0a437856f3b955a936564d, Guides (ES) Template
6b0a437942c4dd895eb28a1a), placed under the guide. Source: the guide's "Places" multi-reference field -> Guide Places CMS,
sorted by Order. So the 12 LA Tourist places are real text in the page (bots and AI tools read them) and any edit Marlon
makes in the Guide Places CMS shows on the next publish, no Claude step. Guides without places (Alex Canter's Top 100)
hide the whole section.

Each list item is native Webflow elements bound to the CMS (the API cannot render {{wf}} tokens inside an embed):
  div.mwp-pl#<slug> > div.mwp-top(div.mwp-num=order, h3.mwp-name=name), div.mwp-meta(div.mwp-cat, div.mwp-dot "·", div.mwp-hood),
  p.mwp-one, div.mwp-facts > div.mwp-f.mwp-f-{cost,time,best,hours}(div.mwp-fl label, div.mwp-fv value), p.mwp-know, div.mwp-tipswrap(div.mwp-tl label, p.mwp-tips=ernesto tips),
  div.mwp-histwrap(div.mwp-hl label, p.mwp-hist), div.mwp-addr(div.mwp-al "Address:", div.mwp-av).
Empty fields get Webflow's w-dyn-bind-empty class; the CSS hides them. Labels are typed in Webflow (EN and ES templates).
Look: page-embeds/guide-places-list.css. Taps (name -> map card, history fold): page-embeds/guide-places-list.js.
Both pinned to the commit in tools/guide-places-assets-sha.txt; the CSS and JS files are the source (edit them, commit, re-pin).

Writes tools/guide-places-embeds/{en,es}-head.html (heading embed above the list, element fe42c2ff on the EN template).
Run from the repo root:  python3 tools/build_guide_places_list.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PE = ROOT / "page-embeds"
OUT = ROOT / "tools" / "guide-places-embeds"
SHA_FILE = ROOT / "tools" / "guide-places-assets-sha.txt"


T = {
 "en": dict(h="Every place in this guide", sub="Tap a place to open its card on the map.", cost="Cost", time="Time", best="Best", hours="Hours",
            addr="Address", hist="A little history",
            f=dict(name="name", cat="category-en", hood="neighborhood-en", one="one-liner-en", cost="cost-en", time="time-needed-en",
                   best="best-time-en", hours="hours-note-en", know="know-before-you-go-en", hist="history-en")),
 "es": dict(h="Todos los lugares de esta guía", sub="Toca un lugar para abrir su tarjeta en el mapa.", cost="Costo", time="Tiempo", best="Mejor", hours="Horario",
            addr="Dirección", hist="Un poco de historia",
            f=dict(name="name-es", cat="category-es", hood="neighborhood-es", one="one-liner-es", cost="cost-es", time="time-needed-es",
                   best="best-time-es", hours="hours-note-es", know="know-before-you-go-es", hist="history-es")),
}

def head(lang, gh):
    L = T[lang]
    return (f'<!-- Every place in this guide ({lang}): heading above the Collection List. Built by tools/build_guide_places_list.py (Dec 9, 2026). -->\n'
            f'<link rel="stylesheet" href="{gh}guide-places-list.css">\n'
            f'<script src="{gh}guide-places-list.js" defer></script>\n'
            f'<h2 class="mwp-h">{L["h"]}</h2>\n<p class="mwp-sub">{L["sub"]}</p>\n')


def main():
    sha = SHA_FILE.read_text().strip()
    gh = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{sha}/page-embeds/"
    OUT.mkdir(exist_ok=True)
    for lang in ("en", "es"):
        (OUT / f"{lang}-head.html").write_text(head(lang, gh))
        print(lang, len(head(lang, gh)))


if __name__ == "__main__":
    main()
