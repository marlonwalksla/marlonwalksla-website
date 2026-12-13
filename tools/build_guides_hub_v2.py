#!/usr/bin/env python3
"""LA Guides overview (/guides, /guias), Sunlit redesign (Dec 13, 2026, Gemini spec).

Replaces tools/build_guides_hub.py for the overview page. The hub embeds no longer load guides-page.js/.css (those stay for the
guide pages). They load page-embeds/guides-hub.css and guides-hub.js, pinned to a commit in tools/guides-hub-sha.txt.

Steps:
  1. python3 tools/build_guides_hub_v2.py js   -> page-embeds/guides-hub.js from guides-hub.src.js (+ map outline data from guides-page.js).
     Commit and push branch test, then: git rev-parse HEAD > tools/guides-hub-sha.txt
  2. python3 tools/build_guides_hub_v2.py      -> tools/guides-embeds/guides.html and guias.html (reads every guide from the hidden
     CMS list on the published TEST site, so publish CMS changes to test first). Paste into the embeds:
     /guides page 6b0a439df10249f44f3ca0d3 embed 3609ed40-9b22-9534-15be-ca3a65ba6eff,
     /guias  page 6b0a439ef10249f44f3ca112 embed 0ba09360-b970-dbb5-50c5-9ea2bd2299fb.
A new guide added in the CMS shows up on its own (the script redraws the grid from the CMS list); re-run step 2 only to refresh
the server HTML that crawlers read.
"""
import html
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PE = ROOT / "page-embeds"
OUT = ROOT / "tools" / "guides-embeds"
SHA = (ROOT / "tools" / "guides-hub-sha.txt")
BASE = "https://marlonwalksla.webflow.io"
CDN = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{sha}/page-embeds/"
ERN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6ae4300b53389bcda1926254_Pointing%20(Left).avif"
ERN2 = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6ae4300bb3475c17e0bb3730_Hiking.avif"
PHOTO = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6b1ca03c03175ff0e374bd80_hub-olvera-700.avif"
FEATURED = "la-tourist"
PAGE = 12
CHEV = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M6 3l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

TXT = {
    "en": dict(
        hub="/guides/", lang="en",
        h1="Free LA guides from a local", hand1="Made by Marlon and Ernesto",
        body1="Pick a guide, explore at your own pace, and look for Ernesto along the way.", btn1="Browse all guides",
        ern_alt="Ernesto the piñata donkey, pointing", ern_btn="Say hi to Ernesto",
        h2f="Start with this guide", handf="Best pick for your first trip", start="Start here", open="Open the guide",
        cap=lambda n: f"{n} places across Los Angeles",
        h2d="More LA guides", handd="Pick a topic or explore them all", filt="Show guides by topic",
        cats={"start-here": "Start here", "food": "Food", "areas-coast": "Areas and coast", "local-picks": "Local picks"}, all="All",
        places=lambda n: f"{n} place" if n == 1 else f"{n} places", cue="Explore guide", by="By ", more="Show more guides",
        empty="No guides in this topic yet.",
        h2t="Rather walk it with a local?", handt="Join my Downtown LA walking tour",
        bodyt="Explore Historic Downtown LA in 2.5 hours, in English or Spanish. Reserve for free and tip what feels right at the end.",
        trust="4.9 from 525+ reviews", photo_alt="Marlon taking a selfie with a free tour group on Olvera Street", photo_cap="Free tour on Olvera Street",
        btnt="Book the free tour", book="/#book",
        h2e="Want a custom day in LA?", hande="Walk with Marlon and Ernesto",
        bodye="Plan a private day for your group, or bring me in as the local guide for your agency's trips.",
        ex1=("Explore private tours", "/los-angeles-tours"), ex2=("For travel agencies", "/travel-agency-group-tours"),
    ),
    "es": dict(
        hub="/guias/", lang="es",
        h1="Guías gratis de LA, por un local", hand1="Hechas por Marlon y Ernesto",
        body1="Elige una guía, explora a tu ritmo y busca a Ernesto en el camino.", btn1="Ver todas las guías",
        ern_alt="Ernesto, el burrito de piñata, señalando", ern_btn="Saluda a Ernesto",
        h2f="Empieza con esta guía", handf="La mejor opción para tu primer viaje", start="Empieza aquí", open="Abrir la guía",
        cap=lambda n: f"{n} lugares por Los Ángeles",
        h2d="Más guías de LA", handd="Elige un tema o explóralas todas", filt="Ver guías por tema",
        cats={"start-here": "Empieza aquí", "food": "Comida", "areas-coast": "Barrios y costa", "local-picks": "Favoritos"}, all="Todas",
        places=lambda n: f"{n} lugar" if n == 1 else f"{n} lugares", cue="Explorar guía", by="Por ", more="Ver más guías",
        empty="Todavía no hay guías en este tema.",
        h2t="¿Prefieres caminarlo con un local?", handt="Únete a mi free tour por el centro de LA",
        bodyt="Explora el centro histórico de LA en 2.5 horas, en español o inglés. Reserva gratis y deja la propina que quieras al final.",
        trust="4.9 en más de 525 reseñas", photo_alt="Marlon tomando una selfie con un grupo del free tour en la Calle Olvera", photo_cap="Free tour en la Calle Olvera",
        btnt="Reserva el free tour", book="/es#book",
        h2e="¿Quieres un día a tu medida en LA?", hande="Camina con Marlon y Ernesto",
        bodye="Arma un día privado para tu grupo, o súmame como guía local para los viajes de tu agencia.",
        ex1=("Explora los tours privados", "/excursiones-los-angeles"), ex2=("Para agencias de viaje", "/tours-para-agencias-de-viaje"),
    ),
}

e = lambda s: html.escape(str(s), quote=True)


def build_js():
    src = (PE / "guides-hub.src.js").read_text()
    lines = (PE / "guides-page.js").read_text().split("\n")
    start = next(i for i, l in enumerate(lines) if l.strip().startswith("var COAST ="))
    end = next(i for i, l in enumerate(lines) if i > start and l.strip().startswith("function mapSvg"))
    data = "\n".join(lines[start:end]).rstrip()
    assert "var LABELS" in data and "var ROADS" in data and "var HILLS" in data
    (PE / "guides-hub.js").write_text(src.replace("/*MAPDATA*/", data))
    print("guides-hub.js", len(src) + len(data))


def guides(lang):
    path = "/guides" if lang == "en" else "/guias"
    page = urllib.request.urlopen(urllib.request.Request(BASE + path, headers={"User-Agent": "mw-build"}), timeout=30).read().decode()
    out = []
    for m in re.finditer(r'<div[^>]*class="mwg-cg"[^>]*>', page):
        tag = m.group(0)
        at = lambda k: html.unescape((re.search(r'data-%s="([^"]*)"' % re.escape(k), tag) or [0, ""])[1]).strip()
        if not at("gid") or not at("slug"):
            continue
        locs = [r for r in at("locs").split("\n") if r.strip()]
        by = re.sub(r"^(List by|Lista de|Lista por)\s+", "", at("credit"), flags=re.I)
        try:
            order = float(at("order"))
        except ValueError:
            order = 99
        out.append(dict(id=at("gid"), slug=at("slug"), name=at("gname"), tag=at("tagline"), order=order or 99,
                        cat=at("cat") or "local-picks", by=by, n=len(locs)))
    out.sort(key=lambda g: g["order"])
    assert out, "no guides found on " + path
    return out


def card(t, g):
    return ('<a class="mwg-card" data-cat="%s" data-g="%s" href="%s%s">' % (e(g["cat"]), e(g["id"]), t["hub"], e(g["slug"])) +
            '<span class="mwg-pills"><span class="mwg-pill">%s</span><span class="mwg-pill is-count">%s</span></span>' % (e(t["cats"].get(g["cat"], t["cats"]["local-picks"])), e(t["places"](g["n"]))) +
            '<span class="mwg-card-nm">%s</span><span class="mwg-card-tg">%s</span>' % (e(g["name"]), e(g["tag"])) +
            '<span class="mwg-card-foot%s">' % (" has-by" if g["by"] else "") +
            ('<span class="mwg-card-by">%s</span>' % e(t["by"] + g["by"]) if g["by"] else "") +
            '<span class="mwg-card-cue">%s %s</span></span></a>' % (e(t["cue"]), CHEV))


def page(lang, sha):
    t, gs = TXT[lang], guides(lang)
    f = next((g for g in gs if g["id"] == FEATURED), gs[0])
    rest = [g for g in gs if g["id"] != f["id"]]
    cdn = CDN.format(sha=sha)
    h = []
    h.append(f'<!-- LA Guides overview ({lang}), Sunlit redesign Dec 13, 2026. Server HTML for every guide; guides-hub.js redraws the list from the CMS. Built by tools/build_guides_hub_v2.py @ {sha[:7]}. -->')
    h.append(f'<link rel="stylesheet" href="{cdn}guides-hub.css">')
    h.append(f'<div id="mwg" class="mwg" data-lang="{lang}">')
    # 1 hero
    h.append('<section class="mwg-surf mwg-bookend"><div class="mwg-banner" aria-hidden="true"></div><div class="mwg-hero"><div>'
             f'<h1 class="mwg-h1">{e(t["h1"])}</h1><p class="mwg-hand">{e(t["hand1"])}</p><p class="mwg-body">{e(t["body1"])}</p>'
             f'<div class="mwg-btns"><a class="mwg-btn" href="#more-guides">{e(t["btn1"])}</a></div></div>'
             f'<button type="button" class="mwg-ern" aria-label="{e(t["ern_btn"])}"><img src="{ERN}" alt="" width="541" height="800" fetchpriority="high"></button></div></section>')
    # 2 featured
    h.append('<section class="mwg-surf mwg-pc"><div class="mwg-feat"><div>'
             f'<h2 class="mwg-h2">{e(t["h2f"])}</h2><p class="mwg-hand">{e(t["handf"])}</p>'
             f'<div class="mwg-pills" data-cat="{e(f["cat"])}"><span class="mwg-pill">{e(t["start"])}</span><span class="mwg-pill is-count">{e(t["places"](f["n"]))}</span></div>'
             f'<h3 class="mwg-h3">{e(f["name"])}</h3><p class="mwg-body">{e(f["tag"])}</p>'
             f'<div class="mwg-btns"><a class="mwg-btn" data-g="{e(f["id"])}" href="{t["hub"]}{e(f["slug"])}">{e(t["open"])}</a></div></div>'
             f'<figure class="mwg-frame"><a href="{t["hub"]}{e(f["slug"])}" data-g="{e(f["id"])}" tabindex="-1" aria-hidden="true"><span class="mwg-map"></span></a>'
             f'<figcaption>{e(t["cap"](f["n"]))}</figcaption></figure></div></section>')
    # 3 directory
    pills = ''.join(f'<li><button type="button" class="mwg-filter" data-f="{k}" data-cat="{k}" aria-pressed="false">{e(v)}</button></li>' for k, v in t["cats"].items())
    h.append('<section class="mwg-open" id="more-guides" style="scroll-margin-top:90px"><div class="mwg-dirhead">'
             f'<h2 class="mwg-h2">{e(t["h2d"])}</h2><p class="mwg-hand">{e(t["handd"])}</p></div>'
             f'<ul class="mwg-filters" aria-label="{e(t["filt"])}"><li><button type="button" class="mwg-filter" data-f="all" aria-pressed="true">{e(t["all"])}</button></li>{pills}</ul>'
             '<div class="mwg-grid">' + ''.join(card(t, g) for g in rest) + '</div>'
             f'<div class="mwg-more"{"" if len(rest) > PAGE else " hidden"}><button type="button" class="mwg-btn is-soft">{e(t["more"])}</button></div>'
             f'<p class="mwg-empty" hidden>{e(t["empty"])}</p></section>')
    # 4 free tour
    h.append('<section class="mwg-surf mwg-pc is-sky"><div class="mwg-tour"><div>'
             f'<h2 class="mwg-h2">{e(t["h2t"])}</h2><p class="mwg-hand">{e(t["handt"])}</p><p class="mwg-body">{e(t["bodyt"])}</p>'
             f'<p class="mwg-trust">{e(t["trust"])}</p><div class="mwg-btns"><a class="mwg-btn" href="{t["book"]}">{e(t["btnt"])}</a></div></div>'
             f'<figure class="mwg-photo"><img src="{PHOTO}" alt="{e(t["photo_alt"])}" width="700" height="526" loading="lazy" decoding="async"><figcaption>{e(t["photo_cap"])}</figcaption></figure></div></section>')
    # 5 keep exploring
    h.append('<section class="mwg-surf mwg-bookend"><div class="mwg-banner" aria-hidden="true"></div><div class="mwg-end">'
             f'<button type="button" class="mwg-ern" aria-label="{e(t["ern_btn"])}"><img src="{ERN2}" alt="" width="208" height="400" loading="lazy"></button>'
             f'<h2 class="mwg-h2">{e(t["h2e"])}</h2><p class="mwg-hand">{e(t["hande"])}</p><p class="mwg-body">{e(t["bodye"])}</p>'
             f'<div class="mwg-btns"><a class="mwg-exit is-palm" href="{t["ex1"][1]}">{e(t["ex1"][0])}</a><a class="mwg-exit is-apricot" href="{t["ex2"][1]}">{e(t["ex2"][0])}</a></div></div></section>')
    h.append('</div>')
    h.append(f'<script src="{cdn}guides-hub.js" defer></script>')
    return "\n".join(h) + "\n"


if __name__ == "__main__":
    if sys.argv[1:] == ["js"]:
        build_js()
        sys.exit()
    sha = SHA.read_text().strip()
    OUT.mkdir(exist_ok=True)
    for lang, name in (("en", "guides"), ("es", "guias")):
        s = page(lang, sha)
        for bad in ("—", "Polaroid", "passport", "stamp", "visited", "Collect"):
            assert bad not in s, bad
        (OUT / f"{name}.html").write_text(s)
        print(name, len(s), "chars")
