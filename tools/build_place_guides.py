#!/usr/bin/env python3
"""Place guides: one page per place (Dec 23, 2026). First one: Griffith Observatory.

Words live in Webflow (one embed per page, every word in the page HTML on load); look and taps live here:
page-embeds/place-guide.css and place-guide.js, plus sunlit-core.css, pinned to the commits in tools/place-assets-sha.txt
and tools/sunlit-core-sha.txt. The drawing (no words in it) comes from tools/place_scenes/<place>.py and is written to
page-embeds/place-scenes/<place>.js, shared by both languages; its space and sky color are held by the CSS, so nothing jumps.

Writes tools/place-embeds/<slug>.html (page embed) and <slug>.head.html (page head code, with the place schema).
Run from the repo root:  python3 tools/build_place_guides.py

NOINDEX: while a guide is test only, its head code carries a robots noindex line. When Marlon types "publish live",
set LIVE = True, run this again and paste both head files first.

Facts checked Dec 23, 2026 on griffithobservatory.lacity.gov (hours, parking, DASH bus, telescope times).
No ratings in the schema. No em dashes, no emoji. The red .tp-todo line is Marlon's to write.
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from place_scenes import griffith  # noqa: E402

LIVE = False
OUT = ROOT / "tools" / "place-embeds"
SITE = "https://www.marlonwalksla.com"
GH = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@"
CORE = (ROOT / "tools" / "sunlit-core-sha.txt").read_text().strip()
SHA = (ROOT / "tools" / "place-assets-sha.txt").read_text().strip()
IMG = json.loads((ROOT / "tools" / "place-img.json").read_text())  # name -> [url, width, height]

EN, ES = "griffith-observatory-guide", "guia-observatorio-griffith"

T = {
 "en": dict(
  slug=EN, lang="en", h1="Griffith Observatory", scene="Drawing of Griffith Observatory on its hill, with Los Angeles behind it and Ernesto on the trail",
  when="When are you going?", times=[("day", "Day"), ("sunset", "Sunset"), ("night", "Night")], ern="Ernesto the piñata donkey with his hiking backpack",
  spots=[
   ("The whole city", "griffith-guide-city-dusk-640", "Downtown Los Angeles at dusk, seen from Griffith Park", [
     ("day", "On a clear day you can pick out Downtown and look for the ocean."),
     ("sunset", "Come early and stay. The city lights turn on while you watch."),
     ("night", "Downtown glows from the terrace, and it costs nothing.")]),
   ("The big telescope", "griffith-guide-dome-blue-hour-640", "The Griffith Observatory dome lit up at blue hour", [
     ("day", "It usually opens at 7 PM. By day, explore the exhibits inside for free."),
     ("sunset", "Stay for it. Free, usually 7 to 9:30 PM when the sky is clear."),
     ("night", "Free, usually 7 to 9:30 PM when the sky is clear.")]),
   ("The front lawn", None, None, [("day sunset night", "Look west from here and you get the Hollywood Sign too.")]),
   ("The trail up", "griffith-guide-trail-sunset-640", "A guest walking up the trail to Griffith Observatory at sunset", [
     ("day sunset night", "Like to move? Park at the bottom and hike up Boy Scout Trail. Earn the view.")]),
   ("Getting up here", None, None, [
     ("day", "Take the DASH bus from Vermont/Sunset station, or pay to park."),
     ("sunset", "The lot is full at sunset. Take the DASH bus from Vermont/Sunset station."),
     ("night", "The DASH bus runs until 10 PM. So does the paid parking.")])],
  worth="Is it worth it?", one="The best view of LA, with the Hollywood Sign on one side and the city on the other.",
  todo="Marlon: your honest answer goes here, in one or two lines.",
  go="Before you go", facts=[("Cost", "Free to enter"), ("Best time", "Sunset"), ("Open", "Tuesday to Friday, noon to 10 PM. Weekends, 10 AM to 10 PM. Closed Mondays."),
    ("Bus", "DASH Observatory, 50 cents, every 20 to 25 minutes from Vermont/Sunset station (Metro B Line)."), ("Parking", "Paid lot, cards only.")],
  photos="Up there with Marlon", strip=[
   ("griffith-guide-dome-day-720", "Griffith Observatory above the trail in early evening light", "On the way up"),
   ("griffith-guide-city-night-720", "The Downtown Los Angeles skyline at night from Griffith Park", "The city after dark"),
   ("griffith-guide-dome-night-720", "Griffith Observatory lit up at night, seen from Boy Scout Trail", "Marlon's favorite")],
  end="Explore it with Marlon", end_p="Hollywood Sign, a short hike and sunset at the Observatory. Marlon picks you up.",
  btn=("See the Sunset Hike", "/hollywood-sign-sunset-hike"), soft=("More LA Guides", "/guides"),
  seo_t="Griffith Observatory: hours, parking and tips from a local | MarlonWalksLA", crumb="LA Guides", crumb_u="/guides",
  desc="Griffith Observatory by day, at sunset and at night: hours, parking, the DASH bus, the free telescope and where to stand, from an LA tour guide."),
 "es": dict(
  slug=ES, lang="es", h1="Observatorio Griffith", scene="Dibujo del Observatorio Griffith en su colina, con Los Ángeles detrás y Ernesto en el sendero",
  when="¿Cuándo vas?", times=[("day", "Día"), ("sunset", "Atardecer"), ("night", "Noche")], ern="Ernesto, el burro piñata, con su mochila de caminata",
  spots=[
   ("Toda la ciudad", "griffith-guide-city-dusk-640", "El centro de Los Ángeles al anochecer, visto desde Griffith Park", [
     ("day", "En un día despejado puedes ver el centro y buscar el mar."),
     ("sunset", "Llega temprano y quédate. Las luces de la ciudad se encienden mientras miras."),
     ("night", "El centro brilla desde la terraza, y no cuesta nada.")]),
   ("El gran telescopio", "griffith-guide-dome-blue-hour-640", "La cúpula del Observatorio Griffith iluminada al anochecer", [
     ("day", "Normalmente abre a las 7 PM. De día, explora gratis las exhibiciones."),
     ("sunset", "Quédate para verlo. Es gratis, normalmente de 7 a 9:30 PM si el cielo está despejado."),
     ("night", "Es gratis, normalmente de 7 a 9:30 PM si el cielo está despejado.")]),
   ("El jardín de enfrente", None, None, [("day sunset night", "Mira hacia el oeste desde aquí y también ves el letrero de Hollywood.")]),
   ("El sendero", "griffith-guide-trail-sunset-640", "Un invitado sube por el sendero al Observatorio Griffith al atardecer", [
     ("day sunset night", "¿Te gusta caminar? Estaciónate abajo y sube por Boy Scout Trail. Gánate la vista.")]),
   ("Cómo subir", None, None, [
     ("day", "Toma el autobús DASH desde la estación Vermont/Sunset, o paga el estacionamiento."),
     ("sunset", "El estacionamiento se llena al atardecer. Toma el autobús DASH desde la estación Vermont/Sunset."),
     ("night", "El autobús DASH pasa hasta las 10 PM. El estacionamiento de paga también cierra a esa hora.")])],
  worth="¿Vale la pena?", one="La mejor vista de LA, con el letrero de Hollywood de un lado y la ciudad del otro.",
  todo="Marlon: aquí va tu respuesta honesta, en una o dos líneas.",
  go="Antes de ir", facts=[("Costo", "Entrada gratis"), ("Mejor hora", "Atardecer"), ("Horario", "Martes a viernes, de 12 a 10 PM. Fines de semana, de 10 AM a 10 PM. Cerrado los lunes."),
    ("Autobús", "DASH Observatory, 50 centavos, cada 20 a 25 minutos desde la estación Vermont/Sunset (línea B del Metro)."), ("Parking", "Lote de paga, solo con tarjeta.")],
  photos="Allá arriba con Marlon", strip=[
   ("griffith-guide-dome-day-720", "El Observatorio Griffith arriba del sendero al caer la tarde", "De subida"),
   ("griffith-guide-city-night-720", "El centro de Los Ángeles de noche, visto desde Griffith Park", "La ciudad de noche"),
   ("griffith-guide-dome-night-720", "El Observatorio Griffith iluminado de noche, visto desde Boy Scout Trail", "La favorita de Marlon")],
  end="Explóralo con Marlon", end_p="El letrero de Hollywood, una caminata corta y el atardecer en el Observatorio. Marlon pasa por ti.",
  btn=("Ver la caminata al atardecer", "/caminata-letrero-hollywood-atardecer"), soft=("Más Guías de LA", "/guias"),
  seo_t="Observatorio Griffith: horario, estacionamiento y tips de un local | MarlonWalksLA", crumb="Guías de LA", crumb_u="/guias",
  desc="Observatorio Griffith de día, al atardecer y de noche: horario, estacionamiento, autobús DASH, el telescopio gratis y dónde pararte, según un guía de LA."),
}
PINS = [(158, 214), (78, 290), (194, 408), (92, 560), (56, 436)]  # drawing coordinates, same order as spots


def img(name, alt):
    u, w, h = IMG[name]
    return f'<img src="{u}" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'


def embed(t):
    o = [f'<!-- Place guide: Griffith Observatory ({t["lang"]}). Words live here; look and taps: page-embeds/place-guide.css/.js @ {SHA[:7]}. Built by tools/build_place_guides.py. -->',
         f'<link rel="stylesheet" href="{GH}{CORE}/sunlit-core.css">',
         f'<link rel="stylesheet" href="{GH}{SHA}/page-embeds/place-guide.css">',
         f'<div class="sl pg is-on" data-sig="pink" data-time="sunset" lang="{t["lang"]}">',
         '<section class="sl-surf sl-bookend pg-hero"><div class="sl-banner" aria-hidden="true"></div>',
         '<div class="pg-view"><div class="pg-scene">',
         f'<div class="pg-top"><h1 class="sl-h1">{t["h1"]}</h1><div class="pg-times" role="group" aria-label="{t["when"]}">'
         + "".join(f'<button type="button" data-time="{k}" aria-pressed="{"true" if k == "sunset" else "false"}">{v}</button>' for k, v in t["times"]) + '</div></div>',
         f'<div class="pg-stage"><div class="pg-draw" data-scene="griffith" role="img" aria-label="{t["scene"]}"></div>']
    for i, ((x, y), sp) in enumerate(zip(PINS, t["spots"]), 1):
        o.append(f'<button type="button" class="pg-pin" data-spot="{i}" style="--x:{x};--y:{y}" aria-label="{i}. {sp[0]}" aria-pressed="{"true" if i == 1 else "false"}">{i}</button>')
    u, w, h = IMG["ernesto-hiking"]
    o.append(f'<img class="pg-ern" src="{u}" alt="{t["ern"]}" width="{w}" height="{h}" loading="eager" decoding="async" fetchpriority="high">')
    o.append('</div></div>')
    o.append('<div class="pg-says" aria-live="polite">')
    for i, (title, ph, alt, lines) in enumerate(t["spots"], 1):
        words = f'<div><h2 class="sl-h2">{title}</h2>' + "".join(f'<p data-when="{k}">{v}</p>' for k, v in lines) + '</div>'
        o.append(f'<article class="pg-spot{" is-cur" if i == 1 else ""}" data-spot="{i}">' + (f'<div class="pg-row">{img(ph, alt)}{words}</div>' if ph else words) + '</article>')
    o.append('</div></div>')
    o.append(f'<div class="pg-body"><div><h2 class="sl-h2">{t["worth"]}</h2><p class="sl-lead">{t["one"]}</p><p class="tp-todo">{t["todo"]}</p></div>'
             f'<div><h2 class="sl-h2">{t["go"]}</h2><dl class="pg-facts">' + "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in t["facts"]) + '</dl></div></div></section>')
    o.append(f'<section class="sl-open"><h2 class="sl-h2 sl-center">{t["photos"]}</h2><div class="pg-photos">'
             + "".join(f'<figure class="sl-frame">{img(n, a)}<figcaption>{c}</figcaption></figure>' for n, a, c in t["strip"]) + '</div></section>')
    o.append(f'<section class="sl-surf sl-bookend pg-end"><div class="sl-banner" aria-hidden="true"></div><h2 class="sl-h2">{t["end"]}</h2><p class="sl-lead">{t["end_p"]}</p>'
             f'<div class="sl-btns"><a class="sl-btn is-go" href="{t["btn"][1]}">{t["btn"][0]}</a><a class="sl-btn is-soft is-go to-guides" href="{t["soft"][1]}">{t["soft"][0]}</a></div></section>')
    o.append('</div>')
    o.append(f'<script src="{GH}{SHA}/page-embeds/place-scenes/griffith.js" defer></script>')
    o.append(f'<script src="{GH}{SHA}/page-embeds/place-guide.js" defer></script>')
    o.append('<noscript><style>.pg .pg-spot,.pg [data-when]{display:block!important}.pg .pg-spot+.pg-spot{margin-top:12px!important}.pg .pg-says{position:static;width:auto;margin:12px}</style></noscript>')
    # The red line is for Marlon on the test site only.
    o.append("<script>if(/(^|\\.)marlonwalksla\\.com$/.test(location.hostname))document.querySelectorAll('.pg .tp-todo').forEach(function(e){e.remove()});</script>")
    return "\n".join(o) + "\n"


def head(t):
    o = ["<!-- Place guide head (tools/build_place_guides.py): hreflang pair" + (" and Spanish page language" if t["lang"] == "es" else "") + ". -->"]
    if not LIVE:
        o.append('<!-- TEST ONLY: remove the next line when Marlon says "publish live". -->\n<meta name="robots" content="noindex">')
    for l, s in (("en", EN), ("es", ES), ("x-default", EN)):
        o.append(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{s}" />')
    if t["lang"] == "es":
        o.append("<script>document.documentElement.lang='es';</script>")
    o.append('<script type="application/ld+json">' + json.dumps(schema(t), ensure_ascii=False, separators=(",", ":")) + "</script>")
    return "\n".join(o) + "\n"


def schema(t):
    url = f'{SITE}/{t["slug"]}'
    h = lambda d, o: {"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": "22:00"}
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url, "url": url, "name": t["h1"], "description": t["desc"], "inLanguage": t["lang"], "about": {"@id": url + "#place"},
         "publisher": {"@type": "Organization", "name": "MarlonWalksLA", "url": SITE + "/"}},
        {"@type": "TouristAttraction", "@id": url + "#place", "name": t["h1"], "description": t["one"], "isAccessibleForFree": True, "sameAs": "https://griffithobservatory.lacity.gov/",
         "address": {"@type": "PostalAddress", "streetAddress": "2800 E Observatory Rd", "addressLocality": "Los Angeles", "addressRegion": "CA", "postalCode": "90027", "addressCountry": "US"},
         "geo": {"@type": "GeoCoordinates", "latitude": 34.1184, "longitude": -118.3004},
         "openingHoursSpecification": [h(["Tuesday", "Wednesday", "Thursday", "Friday"], "12:00"), h(["Saturday", "Sunday"], "10:00")]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["crumb"], "item": SITE + t["crumb_u"]}, {"@type": "ListItem", "position": 2, "name": t["h1"], "item": url}]}]}


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    scenes = ROOT / "page-embeds" / "place-scenes"
    scenes.mkdir(exist_ok=True)
    (scenes / "griffith.js").write_text("/* Built by tools/build_place_guides.py from tools/place_scenes/griffith.py. Drawing only, no words. */\n"
        "(function(){var s=" + json.dumps(griffith.build()) + ";document.querySelectorAll('[data-scene=\"griffith\"]').forEach(function(e){e.innerHTML=s})})();\n")
    for t in T.values():
        e = embed(t)
        assert "\u2014" not in e, "em dash"
        (OUT / f'{t["slug"]}.html').write_text(e)
        (OUT / f'{t["slug"]}.head.html').write_text(head(t))
        print(t["slug"], len(e), "characters (Webflow embed limit is 50,000)")
