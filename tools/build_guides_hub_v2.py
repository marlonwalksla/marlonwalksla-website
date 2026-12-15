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
SNAP = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6ae4d8a358eff11fa2d1e22e_6ad92cb5137bdbc510c7769d_guest-hollywood-sign-02%20(1).avif"
CATS = ["start-here", "food", "areas-coast", "local-picks"]
# Dec 14: one icon per guide (24px viewBox, stroke = currentColor); a new guide falls back to its category icon. Copied into guides-hub.js.
_I = lambda d: '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'
ICONS = {
    "downtown-classic": _I('<path d="M12 21s-6-5.6-6-11a6 6 0 0 1 12 0c0 5.4-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>'),
    "downtown-la": _I('<path d="M3 21h18M5 21V11h4v10M9 21V5h6v16M15 21V9h4v12"/>'),
    "hollywood": _I('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z"/>'),
    "free-la": _I('<path d="M3.5 7.5h17v3a1.8 1.8 0 0 0 0 3.6v3h-17v-3a1.8 1.8 0 0 0 0-3.6z"/><path d="M14.5 7.5v9.6" stroke-dasharray="1.6 2.2"/>'),
    "la-tourist": _I('<path d="M3 6.5l6-2.2 6 2.2 6-2.2v13.2l-6 2.2-6-2.2-6 2.2z"/><path d="M9 4.3v13.2M15 6.5v13.2"/>'),
    "la-tacos": _I('<path d="M3 17.5a9 9 0 0 1 18 0z"/><path d="M7 13.5c1-1.2 2 .8 3-.4s2-1.2 3 0 2 1.2 3-.2"/>'),
    "alex-top-100": _I('<path d="M7 3v18M4.5 3v5a2.5 2.5 0 0 0 5 0V3M17.5 21V3c-2.2 1.2-3.5 4-3.5 7.5v2.5h3.5"/>'),
    "beaches-and-coast": _I('<path d="M3 9.5c2-1.8 4-1.8 6 0s4 1.8 6 0 4-1.8 6 0M3 15.5c2-1.8 4-1.8 6 0s4 1.8 6 0 4-1.8 6 0"/>'),
    "film-and-tv": _I('<path d="M4 10h16v10H4z"/><path d="M4 10l1.4-4.6 14.2 0L20 10M9.5 5.4L8 10M15 5.4L13.5 10"/>'),
    "photo-spots": _I('<path d="M4 8h3.2l1.8-2.6h6l1.8 2.6H20v11H4z"/><circle cx="12" cy="13.2" r="3.4"/>'),
    "latino-la": _I('<circle cx="12" cy="12" r="3.8"/><path d="M12 2.5v2.8M12 18.7v2.8M2.5 12h2.8M18.7 12h2.8M5.3 5.3l2 2M16.7 16.7l2 2M5.3 18.7l2-2M16.7 7.3l2-2"/>'),
    "music": _I('<path d="M9 18V5.5l11-2V16"/><circle cx="6.5" cy="18" r="2.6"/><circle cx="17.5" cy="16" r="2.6"/>'),
}
CAT_ICON = {"start-here": "downtown-classic", "food": "alex-top-100", "areas-coast": "beaches-and-coast", "local-picks": "photo-spots"}
def icon(g):
    return ICONS.get(g["id"]) or ICONS[CAT_ICON.get(g["cat"], "photo-spots")]
PAGE = 12
ARR = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
WA = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>'
IG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
MAIL = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6.5l8.5 7 8.5-7"/></svg>'
CHEV = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M6 3l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

TXT = {
    "en": dict(
        hub="/guides/", lang="en",
        h1="Free LA guides from a local", hand1="Made by Marlon and Ernesto",
        body1="Interactive maps, local tips, LA Metro stops, and your own saved list, no account needed.", btn1="Browse all guides",
        ern_alt="Ernesto the piñata donkey, pointing", ern_btn="Say hi to Ernesto",
        h2f="First time in LA? 12 places to visit", handf="Start with this guide", start="LA Essentials", open="Open the guide",
        fbody="Things to do, parking and Metro tips, and local notes in one interactive map.",
        chips=["Griffith Observatory", "Hollywood Sign", "Santa Monica Pier", "The Getty Center", "Disney Concert Hall", "Olvera Street"], chmore=lambda n: f"+ {n} more places",
        snap_alt="Tour guests smiling in front of the Hollywood Sign",
        cap=lambda n: f"{n} places across Los Angeles",
        h2d="More LA guides", handd="Pick a topic or explore them all", filt="Show guides by topic",
        cats={"start-here": "LA Essentials", "food": "Food", "areas-coast": "Beaches and parks", "local-picks": "Marlon's picks"}, all="All",
        subs={"start-here": "Core neighborhoods, landmarks, and free picks", "food": "Tacos and local favorites", "areas-coast": "Beaches, parks, and scenic walks", "local-picks": "Culture, film, music, and photo spots"},
        places=lambda n: f"{n} place" if n == 1 else f"{n} places", cue="Explore guide", by="By ", more="Show more guides",
        empty="No guides in this topic yet.",
        h2t="Rather explore LA with a local?", handt="Skip the traffic stress and guesswork",
        bodyt="From sunset hikes and Santa Monica beach days to private tours built around your group, I plan the route so you can enjoy the city.",
        trust="4.9 from 525+ reviews", photo_alt="Marlon taking a selfie with a tour group on Olvera Street", photo_cap="Exploring LA with a local",
        btnt="Explore LA tours", book="/los-angeles-tours",
        h2e="Want a custom day in LA?", hande="Walk with Marlon and Ernesto",
        bodye="My two favorite ways to see LA with a local:",
        tours=[("Beach Day", "Santa Monica Pier and Venice Beach, with a local", "/santa-monica-venice-beach-walking-tour"),
               ("Sunset Hike", "Hollywood Sign, then Griffith Observatory at golden hour", "/hollywood-sign-sunset-hike")],
        ex1=("Book the free tour", "/#book"), ex2=("For travel agencies", "/travel-agency-group-tours"),
        sig="Marlon, Your LA Tour Guide \u00b7 4.9 from 525+ reviews", mail="Email",
    ),
    "es": dict(
        hub="/guias/", lang="es",
        h1="Guías gratis de LA, por un local", hand1="Hechas por Marlon y Ernesto",
        body1="Mapas interactivos, tips locales, paradas de Metro y tu propia lista guardada, sin crear cuenta.", btn1="Ver todas las guías",
        ern_alt="Ernesto, el burrito de piñata, señalando", ern_btn="Saluda a Ernesto",
        h2f="¿Primera vez en LA? 12 lugares para visitar", handf="Empieza con esta guía", start="Lo esencial de LA", open="Abrir la guía",
        fbody="Qué hacer, tips de Metro y estacionamiento, y notas locales en un mapa interactivo.",
        chips=["Observatorio Griffith", "Letrero de Hollywood", "Muelle de Santa Mónica", "Museo Getty", "Disney Concert Hall", "Calle Olvera"], chmore=lambda n: f"+ {n} lugares más",
        snap_alt="Invitados del tour sonriendo frente al letrero de Hollywood",
        cap=lambda n: f"{n} lugares por Los Ángeles",
        h2d="Más guías de LA", handd="Elige un tema o explóralas todas", filt="Ver guías por tema",
        cats={"start-here": "Lo esencial de LA", "food": "Comida", "areas-coast": "Playas y parques", "local-picks": "Favoritos de Marlon"}, all="Todas",
        subs={"start-here": "Barrios clave, lugares famosos y planes gratis", "food": "Tacos y favoritos locales", "areas-coast": "Playas, parques y caminatas", "local-picks": "Cultura, cine, música y fotos"},
        places=lambda n: f"{n} lugar" if n == 1 else f"{n} lugares", cue="Explorar guía", by="Por ", more="Ver más guías",
        empty="Todavía no hay guías en este tema.",
        h2t="¿Prefieres explorar LA con un local?", handt="Sin estrés del tráfico ni vueltas de más",
        bodyt="Desde caminatas al atardecer y días de playa hasta tours privados a tu medida, yo planeo la ruta para que disfrutes la ciudad.",
        trust="4,9 en más de 525 reseñas", photo_alt="Marlon tomando una selfie con un grupo del tour en la Calle Olvera", photo_cap="Explorando LA con un local",
        btnt="Explora los tours en LA", book="/excursiones-los-angeles",
        h2e="¿Quieres un día a tu medida en LA?", hande="Camina con Marlon y Ernesto",
        bodye="Mis dos formas favoritas de conocer LA con un local:",
        tours=[("Día de playa", "El Muelle de Santa Mónica y Venice Beach, con un local", "/tour-a-pie-santa-monica-venice-beach"),
               ("Caminata al atardecer", "El letrero de Hollywood y el Observatorio Griffith en la hora dorada", "/caminata-letrero-hollywood-atardecer")],
        ex1=("Reserva un free tour", "/es#book"), ex2=("Para agencias de viaje", "/tours-para-agencias-de-viaje"),
        sig="Marlon, tu guía turístico de LA \u00b7 4,9 en más de 525 reseñas", mail="Correo",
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
    import json
    assert "/*ICONS*/" in src
    src = src.replace("/*ICONS*/", "var ICONS = %s, CAT_ICON = %s;" % (json.dumps(ICONS), json.dumps(CAT_ICON)))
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
            '<span class="mwg-card-top"><span class="mwg-ic">%s</span><span class="mwg-pill is-count">%s</span></span>' % (icon(g), e(t["places"](g["n"]))) +
            '<span class="mwg-card-main"><span class="mwg-card-nm">%s</span><span class="mwg-card-tg">%s</span></span>' % (e(g["name"]), e(g["tag"])) +
            '<span class="mwg-card-foot">' + ('<span class="mwg-card-by">%s</span>' % e(t["by"] + g["by"]) if g["by"] else "") +
            '<span class="mwg-card-cue">%s %s</span></span></a>' % (e(t["cue"]), ARR))


def shelves(t, gs):
    out = []
    for k in CATS + sorted({g["cat"] for g in gs} - set(CATS)):
        mine = [g for g in gs if g["cat"] == k]
        if not mine:
            continue
        out.append(f'<div class="mwg-shelf" data-cat="{e(k)}" data-n="{len(mine)}"><div class="mwg-shelf-h"><h3 class="mwg-sh">{e(t["cats"].get(k, k))}</h3>'
                   f'<p class="mwg-sh-sub">{e(t["subs"].get(k, ""))}</p></div><div class="mwg-grid">' + "".join(card(t, g) for g in mine) + '</div></div>')
    return "".join(out)


def page(lang, sha):
    t, gs = TXT[lang], guides(lang)
    f = next((g for g in gs if g["id"] == FEATURED), gs[0])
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
    # 2 featured (Dec 14: one heading from search research, chips of 6 stops, guest photo on the map)
    chips = "".join(f'<li class="mwg-chip">{e(c)}</li>' for c in t["chips"])
    h.append('<section class="mwg-surf mwg-pc"><div class="mwg-feat"><div>'
             f'<h2 class="mwg-h2">{e(t["h2f"])}</h2><p class="mwg-hand">{e(t["handf"])}</p>'
             f'<div class="mwg-pills" data-cat="{e(f["cat"])}"><span class="mwg-pill">{e(t["start"])}</span><span class="mwg-pill is-count">{e(t["places"](f["n"]))}</span></div>'
             f'<p class="mwg-body">{e(t["fbody"])}</p>'
             f'<ul class="mwg-chips">{chips}</ul>' + (f'<p class="mwg-chmore">{e(t["chmore"](f["n"] - len(t["chips"])))}</p>' if f["n"] > len(t["chips"]) else '') +
             f'<div class="mwg-btns"><a class="mwg-btn" data-g="{e(f["id"])}" href="{t["hub"]}{e(f["slug"])}">{e(t["open"])}{ARR}</a></div></div>'
             f'<figure class="mwg-frame"><a href="{t["hub"]}{e(f["slug"])}" data-g="{e(f["id"])}" tabindex="-1" aria-hidden="true"><span class="mwg-map"></span></a>'
             f'<figcaption>{e(t["cap"](f["n"]))}</figcaption>'
             f'<img class="mwg-snap" src="{SNAP}" alt="{e(t["snap_alt"])}" width="493" height="600" loading="lazy" decoding="async"></figure></div></section>')
    # 3 directory: one shelf per category, in a fixed order
    pills = ''.join(f'<li><button type="button" class="mwg-filter" data-f="{k}" data-cat="{k}" aria-pressed="false">{e(v)}</button></li>' for k, v in t["cats"].items())
    h.append('<section class="mwg-open" id="more-guides" style="scroll-margin-top:90px"><div class="mwg-dirhead">'
             f'<h2 class="mwg-h2">{e(t["h2d"])}</h2><p class="mwg-hand">{e(t["handd"])}</p></div>'
             f'<ul class="mwg-filters" aria-label="{e(t["filt"])}"><li><button type="button" class="mwg-filter" data-f="all" aria-pressed="true">{e(t["all"])}</button></li>{pills}</ul>'
             f'<div class="mwg-shelves">{shelves(t, gs)}</div></section>')
    # 4 tours (Dec 14: from the free tour to all of Marlon's LA tours, Palm green postcard)
    h.append('<section class="mwg-surf mwg-pc is-palm"><div class="mwg-tour"><div>'
             f'<h2 class="mwg-h2">{e(t["h2t"])}</h2><p class="mwg-hand">{e(t["handt"])}</p><p class="mwg-body">{e(t["bodyt"])}</p>'
             f'<p class="mwg-trust">{e(t["trust"])}</p><div class="mwg-btns"><a class="mwg-btn" href="{t["book"]}">{e(t["btnt"])}{ARR}</a></div></div>'
             f'<figure class="mwg-photo"><img src="{PHOTO}" alt="{e(t["photo_alt"])}" width="700" height="526" loading="lazy" decoding="async"><figcaption>{e(t["photo_cap"])}</figcaption></figure></div></section>')
    # 5 keep exploring: two private tours, all tours + agencies, signature, contact (same as the guide pages)
    oc = ''.join(f'<a class="mwg-oc" href="{u}"><b>{e(n)}</b><span>{e(d)}</span><i aria-hidden="true">{ARR}</i></a>' for n, d, u in t["tours"])
    ci = lambda k, href, lab, svg, ext: f'<a class="mwg-ci is-{k}" href="{href}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{svg}<span>{e(lab)}</span></a>'
    h.append('<section class="mwg-surf mwg-bookend"><div class="mwg-banner" aria-hidden="true"></div><div class="mwg-end">'
             f'<button type="button" class="mwg-ern" aria-label="{e(t["ern_btn"])}"><img src="{ERN2}" alt="" width="208" height="400" loading="lazy"></button>'
             f'<h2 class="mwg-h2">{e(t["h2e"])}</h2><p class="mwg-hand">{e(t["hande"])}</p><p class="mwg-body">{e(t["bodye"])}</p>'
             f'<div class="mwg-offers">{oc}</div>'
             f'<div class="mwg-btns"><a class="mwg-exit is-sky" href="{t["ex1"][1]}">{e(t["ex1"][0])}{ARR}</a><a class="mwg-exit is-apricot" href="{t["ex2"][1]}">{e(t["ex2"][0])}{ARR}</a></div>'
             f'<p class="mwg-sig">{e(t["sig"])}</p>'
             '<p class="mwg-contact">' + ci('whatsapp', 'https://wa.me/12692670410', 'WhatsApp', WA, 1) + ci('instagram', 'https://www.instagram.com/marlonwalksla/', 'Instagram', IG, 1) + ci('email', 'mailto:marlonwalksla@gmail.com', t["mail"], MAIL, 0) + '</p>'
             '</div></section>')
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
        for bad in ("—", "Polaroid", "passport", "stamp", "visited", "Collect", "must-see", "iconic", "Iconic", "imperdible", "icónico", "Esenciales", "hidden gem", "on foot", " a pie"):
            assert bad not in s, bad
        (OUT / f"{name}.html").write_text(s)
        print(name, len(s), "chars")
