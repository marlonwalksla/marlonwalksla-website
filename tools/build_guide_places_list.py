#!/usr/bin/env python3
"""Every place in this guide (Dec 9, 2026, step 4 of claude/text-move-plan.md, Marlon picked option B).

A native Webflow Collection List on the guide templates (Guides Template 6b0a437856f3b955a936564d, Guides (ES) Template
6b0a437942c4dd895eb28a1a), placed under the guide. Source: the guide's "Places" multi-reference field -> Guide Places CMS,
sorted by Order. So the 12 LA Tourist places are real text in the page (bots and AI tools read them) and any edit Marlon
makes in the Guide Places CMS shows on the next publish, no Claude step. Guides without places (Alex Canter's Top 100)
hide the whole section.

Each list item holds one small embed with CMS fields (written below as {{wf ...}} tokens). Look: page-embeds/guide-places-list.css,
pinned to the commit in tools/guide-places-assets-sha.txt.

Writes tools/guide-places-embeds/{en,es}-head.html (heading embed above the list) and {en,es}-item.html (embed inside the
list item). Run from the repo root:  python3 tools/build_guide_places_list.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PE = ROOT / "page-embeds"
OUT = ROOT / "tools" / "guide-places-embeds"
SHA_FILE = ROOT / "tools" / "guide-places-assets-sha.txt"


def tok(path, typ="PlainText"):
    return '{{wf {&quot;path&quot;:&quot;%s&quot;,&quot;type&quot;:&quot;%s&quot;\\} }}' % (path, typ)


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

CSS = """/* Every place in this guide (Dec 9, 2026): Collection List under the guide, from the Guide Places CMS. Built by tools/build_guide_places_list.py. */
.mwp-all{max-width:1080px;margin:0 auto 34px;padding:0 16px;font-family:"Nunito",system-ui,sans-serif;color:#27302E}
.mwp-all:has(.w-dyn-empty),.mwp-all:not(:has(.w-dyn-item)){display:none}
.mwp-box{position:relative;background:#FFFDF8;border-radius:4px;padding:30px 26px 26px}
.mwp-box::after{content:"";position:absolute;inset:8px;border:9px solid transparent;border-image:repeating-linear-gradient(135deg,#2890B6 0 14px,transparent 14px 22px,#FFD43B 22px 36px,transparent 36px 44px) 9;pointer-events:none;border-radius:2px}
.mwp-box>*{position:relative;z-index:1}
.mwp-h{margin:6px 0 4px;font-family:"Lilita One",sans-serif;font-weight:400;font-size:26px;line-height:1.15;text-align:center}
.mwp-sub{margin:0 0 18px;text-align:center;font:700 22px/1.2 "Caveat",cursive;color:#2890B6}
.mwp-all .w-dyn-items{display:grid;grid-template-columns:1fr;gap:14px}
@media (min-width:760px){.mwp-all .w-dyn-items{grid-template-columns:1fr 1fr}}
.mwp-pl{height:100%;background:#fff;border:2px solid #27302E;border-radius:14px;padding:14px 16px 12px;box-shadow:3px 3px 0 #27302E}
.mwp-pl h3{margin:0 0 2px;font:700 19px/1.25 "Fredoka",sans-serif}
.mwp-pl h3 a{display:flex;align-items:center;gap:10px;color:#27302E!important;text-decoration:none!important}
.mwp-pl h3 a:hover span+span{text-decoration:underline;text-underline-offset:3px}
.mwp-num{flex:none;display:inline-grid;place-items:center;width:30px;height:30px;border:2px dashed #1D6F8F;border-radius:8px;color:#1D6F8F;font:400 16px/1 "Lilita One",sans-serif}
.mwp-meta{margin:0 0 6px 40px;font:600 14px/1.3 "Nunito",sans-serif;color:#5B6663}
.mwp-meta span:empty{display:none}.mwp-meta span:empty+i,.mwp-meta i:has(+span:empty){display:none}
.mwp-meta i{font-style:normal;margin:0 4px}
.mwp-one{margin:0 0 8px;font-size:15.5px;line-height:1.5}
.mwp-facts{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px;padding:0;list-style:none}
.mwp-facts li{padding:3px 9px;border-radius:999px;background:#E0F1F8;font:600 13.5px/1.35 "Fredoka",sans-serif}
.mwp-facts li b{font-weight:700;margin-right:3px}
.mwp-facts li:has(span:empty){display:none}
.mwp-know{margin:0 0 8px;font-weight:800;font-size:14.5px;line-height:1.45}
.mwp-know:empty{display:none}
.mwp-pl details{margin:0 0 6px}
.mwp-pl summary{cursor:pointer;min-height:32px;font:700 14.5px/2 "Fredoka",sans-serif;color:#1D6F8F}
.mwp-hist{margin:2px 0 6px;font-size:14.5px;line-height:1.55;white-space:pre-line}
.mwp-pl details:has(.mwp-hist:empty){display:none}
.mwp-addr{margin:0;font-size:13.5px;color:#5B6663}
.mwp-addr span:empty,.mwp-addr:has(span:empty){display:none}
.mwp-pl a:focus-visible{outline:3px solid #2890B6;outline-offset:2px;border-radius:6px}
@media (max-width:560px){.mwp-all{padding:0 8px}.mwp-box{padding:24px 14px 18px}.mwp-h{font-size:23px}}
"""


def head(lang, gh):
    L = T[lang]
    return (f'<!-- Every place in this guide ({lang}): heading above the Collection List. Built by tools/build_guide_places_list.py (Dec 9, 2026). -->\n'
            f'<link rel="stylesheet" href="{gh}guide-places-list.css">\n'
            f'<h2 class="mwp-h">{L["h"]}</h2>\n<p class="mwp-sub">{L["sub"]}</p>\n')


def item(lang):
    L, f = T[lang], T[lang]["f"]
    return (f'<article class="mwp-pl" id="place-{tok("slug")}">'
            f'<h3><a href="?stop={tok("order", "Number")}"><span class="mwp-num">{tok("order", "Number")}</span><span>{tok(f["name"])}</span></a></h3>'
            f'<p class="mwp-meta"><span>{tok(f["cat"])}</span><i>&middot;</i><span>{tok(f["hood"])}</span></p>'
            f'<p class="mwp-one">{tok(f["one"])}</p>'
            f'<ul class="mwp-facts"><li><b>{L["cost"]}</b> <span>{tok(f["cost"])}</span></li><li><b>{L["time"]}</b> <span>{tok(f["time"])}</span></li>'
            f'<li><b>{L["best"]}</b> <span>{tok(f["best"])}</span></li><li><b>{L["hours"]}</b> <span>{tok(f["hours"])}</span></li></ul>'
            f'<p class="mwp-know">{tok(f["know"])}</p>'
            f'<details><summary>{L["hist"]}</summary><p class="mwp-hist">{tok(f["hist"])}</p></details>'
            f'<p class="mwp-addr"><b>{L["addr"]}:</b> <span>{tok("address")}</span></p>'
            f'</article>')


def main():
    (PE / "guide-places-list.css").write_text(CSS)
    if not SHA_FILE.exists():
        print("css written; commit it, put the hash in tools/guide-places-assets-sha.txt, run again"); return
    sha = SHA_FILE.read_text().strip()
    gh = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{sha}/page-embeds/"
    OUT.mkdir(exist_ok=True)
    for lang in ("en", "es"):
        (OUT / f"{lang}-head.html").write_text(head(lang, gh))
        (OUT / f"{lang}-item.html").write_text(item(lang))
        print(lang, len(head(lang, gh)), len(item(lang)))


if __name__ == "__main__":
    main()
