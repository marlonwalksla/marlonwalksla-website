#!/usr/bin/env python3
"""Place guides: one page per place. Griffith Observatory (Dec 23, 2026), Angels Flight (Dec 26, 2026, words in place_words_angels.py).

Words live in Webflow (one embed per page, every word in the page HTML on load); look and taps live here:
page-embeds/place-guide.css and place-guide.js, plus sunlit-core.css, pinned to the commits in tools/place-assets-sha-<place>.txt
and tools/sunlit-core-sha.txt. The drawing (no words in it) comes from tools/place_scenes/<place>.py and is written to
page-embeds/place-scenes/<place>.js, shared by both languages; its space and sky color are held by the CSS, so nothing jumps.

Writes tools/place-embeds/<slug>.html (page embed) and <slug>.head.html (page head code, with the place schema).
Run from the repo root:  python3 tools/build_place_guides.py

NOINDEX: while a guide is test only, its head code carries a robots noindex line. When Marlon types "publish live",
set LIVE = True, run this again and paste both head files first.

Facts checked Dec 23, 2026 on griffithobservatory.lacity.gov: hours, parking, DASH bus, telescope times, photo rules, trails close at dusk,
Moon rock (a piece of Apollo 14's Big Bertha, on loan from NASA), seismograph, elements. The official pages tell Galileo's story in the
Hall of the Eye but do not mention an original or copy of his telescope, so the page does not claim one. Hike distances: hikespeak.com.
Three questions every place guide answers (Marlon, Dec 23): what photos can you get, what should you do, what is cool to see.
No ratings in the schema. No em dashes, no emoji. The red .tp-todo line is Marlon's to write.
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import place_words_angels as angels_words  # noqa: E402
from place_scenes import angels, griffith  # noqa: E402

LIVE = False
OUT = ROOT / "tools" / "place-embeds"
SITE = "https://www.marlonwalksla.com"
GH = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@"
CORE = (ROOT / "tools" / "sunlit-core-sha.txt").read_text().strip()
IMG = json.loads((ROOT / "tools" / "place-img.json").read_text())  # name -> [url, width, height]

EN, ES = "griffith-observatory-guide", "guia-observatorio-griffith"

T = {
 "en": dict(
  slug=EN, lang="en", h1="Griffith Observatory", sub="Photos to take, things to do and what to see inside.",
  scene="Drawing of Griffith Observatory on its hill at sunset, with Los Angeles behind it and Ernesto on the trail",
  ern="Ernesto the piñata donkey with his hiking backpack", nav="In this guide",
  jumps=[("photos", "Photos to take"), ("see", "What to see"), ("go", "Getting there"), ("do", "Things to do")],
  photos="Photos you can get here", light={"day": "Day", "sunset": "Sunset", "night": "Night"}, shots=[
   ("griffith-guide-downtown-day-640", "The Downtown Los Angeles skyline by day, seen from Griffith Observatory", "day", "Downtown LA", "Zoom in from the Observatory."),
   ("griffith-guide-dome-day-720", "Griffith Observatory above the trail in early evening light", "day", "The dome from below", "On the trail, right before the last stretch up."),
   ("griffith-guide-lone-tree-640", "Two guests and a bare tree in silhouette at sunset in Griffith Park", "sunset", "The lone tree", "On the trail, looking west."),
   ("griffith-guide-sign-far-640", "The Hollywood Sign, small and far away, seen from Griffith Observatory at sunset", "sunset", "The Hollywood Sign", "This is how far it is. You need a zoom."),
   ("griffith-guide-terrace-night-640", "A guest looking at the city lights over the Griffith Observatory wall", "night", "City lights", "From the Observatory wall, after sunset."),
   ("griffith-guide-dome-night-720", "Griffith Observatory lit up at night, seen from Boy Scout Trail", "night", "The dome lit up", "From Boy Scout Trail. Marlon's favorite.")],
  do="Things to do", acts=[
   ("griffith-guide-trail-up-640", "A late afternoon view of LA from Boy Scout Trail", "Hike up to it", "Want a little challenge? Marlon highly recommends it. Take Boy Scout Trail, or start at Fern Dell, about 2 miles round trip."),
   ("griffith-guide-watching-sunset-640", "Three guests watching the sunset over Los Angeles from the trail", "Stay for sunset", "Come before the sun goes down. Stay until the city turns on its lights."),
   ("griffith-guide-hollywood-sign-640", "The Hollywood Sign on Mount Lee", "Hike to the Hollywood Sign", "Make a day of it. It's almost 9 miles round trip from the Observatory, and you end up above the letters. Start early.")],
  see="Cool things to see", see_p="It's free inside. Start at the top and work your way down.", floors=[
   ("roof", "On the roof", [("scope", "The big telescope", "Look through it for free. Usually 7 to 9:30 PM, when the sky is clear.")]),
   ("main", "First floor", [
     ("pendulum", "The pendulum", "Watch it swing and you can tell the Earth is turning. Then look up at the ceiling."),
     ("galileo", "Galileo and the telescope", "Play with the lenses and see how he pointed one at the sky."),
     ("elements", "The elements", "What you, the air and the planets are made of. It all started in the stars.")]),
   ("low1", "Basement", [("moon", "A piece of the Moon", "A real rock. Apollo 14 brought it home.")]),
   ("low2", "Basement, one more floor down", [
     ("planets", "The planets", "Go from planet to planet and see how different they are."),
     ("quake", "The seismograph", "Give a little jump. It draws your own earthquake.")])],
  rotunda=("griffith-guide-rotunda-720", "The painted ceiling and murals above the pendulum at Griffith Observatory", "Look up"),
  need="Marlon: photos needed of the telescope, Galileo display, elements, Moon rock, planets and seismograph.",
  worth="Is it worth it?", one="The best view of LA, and it's free.",
  todo="Marlon: your honest answer goes here, in one or two lines.",
  go="Before you go", facts=[("Cost", "Free to enter. The planetarium show needs a ticket."), ("Open", "Tuesday to Friday, noon to 10 PM. Weekends, 10 AM to 10 PM. Closed Mondays."),
    ("Bus", "DASH Observatory, 50 cents, every 20 to 25 minutes from Vermont/Sunset station (Metro B Line)."), ("Parking", "Paid lot, cards only. It fills up at sunset."),
    ("Trails", "The park's trails close at dusk."), ("Photos", "Fine inside, but not in the theaters or the telescope dome. Tripods stay outside.")],
  end="Explore it with Marlon", end_p="Hollywood Sign, a short hike and sunset at the Observatory. Marlon picks you up.",
  btn=("See the Sunset Hike", "/hollywood-sign-sunset-hike"), soft=("More LA Guides", "/guides"),
  seo_t="Griffith Observatory: photos, hikes and what to see | MarlonWalksLA", crumb="LA Guides", crumb_u="/guides",
  desc="Griffith Observatory from an LA tour guide: the photos you can get, the hikes up, what to see on each floor, hours, parking and the DASH bus."),
 "es": dict(
  slug=ES, lang="es", h1="Observatorio Griffith", sub="Qué fotos tomar, qué hacer y qué ver adentro.",
  scene="Dibujo del Observatorio Griffith en su colina al atardecer, con Los Ángeles detrás y Ernesto en el sendero",
  ern="Ernesto, el burro piñata, con su mochila de caminata", nav="En esta guía",
  jumps=[("photos", "Qué fotos tomar"), ("see", "Qué ver"), ("go", "Cómo llegar"), ("do", "Qué hacer")],
  photos="Las fotos que puedes tomar aquí", light={"day": "Día", "sunset": "Atardecer", "night": "Noche"}, shots=[
   ("griffith-guide-downtown-day-640", "Los edificios del centro de Los Ángeles de día, vistos desde el Observatorio Griffith", "day", "El centro de LA", "Usa el zoom desde el Observatorio."),
   ("griffith-guide-dome-day-720", "El Observatorio Griffith arriba del sendero al caer la tarde", "day", "La cúpula desde abajo", "En el sendero, justo antes del último tramo."),
   ("griffith-guide-lone-tree-640", "Dos invitados y un árbol seco en silueta al atardecer en Griffith Park", "sunset", "El árbol solitario", "En el sendero, mirando al oeste."),
   ("griffith-guide-sign-far-640", "El letrero de Hollywood, pequeño y lejano, visto desde el Observatorio Griffith al atardecer", "sunset", "El letrero de Hollywood", "Así de lejos está. Necesitas zoom."),
   ("griffith-guide-terrace-night-640", "Una invitada mira las luces de la ciudad desde el muro del Observatorio Griffith", "night", "Las luces de la ciudad", "Desde el muro del Observatorio, después del atardecer."),
   ("griffith-guide-dome-night-720", "El Observatorio Griffith iluminado de noche, visto desde Boy Scout Trail", "night", "La cúpula iluminada", "Desde Boy Scout Trail. La favorita de Marlon.")],
  do="Qué hacer", acts=[
   ("griffith-guide-trail-up-640", "Vista de LA desde Boy Scout Trail al caer la tarde", "Sube caminando", "¿Quieres un pequeño reto? Marlon lo recomienda mucho. Toma Boy Scout Trail, o empieza en Fern Dell, unas 2 millas (3 km) ida y vuelta."),
   ("griffith-guide-watching-sunset-640", "Tres invitados miran el atardecer sobre Los Ángeles desde el sendero", "Quédate al atardecer", "Llega antes de que baje el sol. Quédate hasta que la ciudad encienda sus luces."),
   ("griffith-guide-hollywood-sign-640", "El letrero de Hollywood en Mount Lee", "Camina al letrero de Hollywood", "Dedícale el día. Son casi 9 millas (14 km) ida y vuelta desde el Observatorio, y terminas arriba de las letras. Sal temprano.")],
  see="Lo que tienes que ver", see_p="Entrar es gratis. Empieza arriba y ve bajando.", floors=[
   ("roof", "En la azotea", [("scope", "El gran telescopio", "Mira por él gratis. Normalmente de 7 a 9:30 PM, si el cielo está despejado.")]),
   ("main", "Primer piso", [
     ("pendulum", "El péndulo", "Míralo moverse y verás que la Tierra gira. Después mira el techo."),
     ("galileo", "Galileo y el telescopio", "Juega con los lentes y descubre cómo apuntó uno al cielo."),
     ("elements", "Los elementos", "De qué estás hecho tú, el aire y los planetas. Todo empezó en las estrellas.")]),
   ("low1", "Sótano", [("moon", "Un pedazo de la Luna", "Una roca de verdad. La trajo el Apolo 14.")]),
   ("low2", "Sótano, un piso más abajo", [
     ("planets", "Los planetas", "Ve de planeta en planeta y mira qué distintos son."),
     ("quake", "El sismógrafo", "Da un saltito. Dibuja tu propio temblor.")])],
  rotunda=("griffith-guide-rotunda-720", "El techo pintado y los murales sobre el péndulo del Observatorio Griffith", "Mira hacia arriba"),
  need="Marlon: faltan fotos del telescopio, Galileo, los elementos, la roca lunar, los planetas y el sismógrafo.",
  worth="¿Vale la pena?", one="La mejor vista de LA, y es gratis.",
  todo="Marlon: aquí va tu respuesta honesta, en una o dos líneas.",
  go="Antes de ir", facts=[("Costo", "Entrada gratis. El show del planetario necesita boleto."), ("Horario", "Martes a viernes, de 12 a 10 PM. Fines de semana, de 10 AM a 10 PM. Cerrado los lunes."),
    ("Autobús", "DASH Observatory, 50 centavos, cada 20 a 25 minutos desde la estación Vermont/Sunset (línea B del Metro)."), ("Parking", "Lote de paga, solo con tarjeta. Se llena al atardecer."),
    ("Senderos", "Los senderos del parque cierran al anochecer."), ("Fotos", "Puedes tomar fotos adentro, pero no en los teatros ni en la cúpula del telescopio. El trípode, solo afuera.")],
  end="Explóralo con Marlon", end_p="El letrero de Hollywood, una caminata corta y el atardecer en el Observatorio. Marlon pasa por ti.",
  btn=("Ver la caminata al atardecer", "/caminata-letrero-hollywood-atardecer"), soft=("Más Guías de LA", "/guias"),
  seo_t="Observatorio Griffith: fotos, caminatas y qué ver | MarlonWalksLA", crumb="Guías de LA", crumb_u="/guias",
  desc="Observatorio Griffith según un guía de LA: las fotos que puedes tomar, las caminatas, qué ver en cada piso, horario, estacionamiento y autobús DASH."),
}
PINS = [(110, 158), (262, 404), (108, 522), (106, 606)]  # centers of the jump buttons in drawing coordinates, same order as jumps

# Small ink-line drawings for the floor tiles (72 x 72), same sticker style as the scene. Decorative, so hidden from screen readers.
# Ink color, line width and round joins come from .pg-cut svg in the CSS.
ICON = {
 "scope": f'<path d="M36 40L24 64M36 40l12 24M36 40v22" fill="none"/><path d="M14 36L48 14l9 13L23 50z" fill="#2A6F7E"/><path d="M48 14l6-4 11 16-8 2z" fill="#F4C430"/><path d="M14 36l-6 6 6 9 9-1z" fill="#FF5E62"/><circle cx="36" cy="42" r="4" fill="#FFFDF8"/>',
 "pendulum": f'<ellipse cx="36" cy="57" rx="28" ry="9" fill="#FFD28A"/><path d="M36 5L46 42" fill="none"/><path d="M28 5h16" fill="none"/><circle cx="47" cy="47" r="9" fill="#F4C430"/><path d="M43 44q2-3 5-3" fill="none" stroke="#FFFDF8" stroke-width="2.4" stroke-linecap="round"/><path d="M14 54v-5M23 51v-5" fill="none"/>',
 "galileo": f'<path d="M7 47L50 19l6 9L13 56z" fill="#D9692F"/><path d="M50 19l9-5 7 11-10 3z" fill="#FFC873"/><path d="M24 36l6 9M37 28l6 9" fill="none"/><path d="M34 45v17M24 64h20" fill="none"/><path d="M14 10l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" fill="#FFE14A"/>',
 "elements": f'<path d="M6 14h18v18H6z" fill="#FF7FA8"/><path d="M27 23h18v18H27z" fill="#7FD6F7"/><path d="M48 14h18v18H48z" fill="#F4C430"/><path d="M6 41h18v18H6z" fill="#7FD13F"/><path d="M48 41h18v18H48z" fill="#B98AE0"/><path d="M12 23h6M33 32h6M54 23h6M12 50h6M54 50h6" fill="none"/>',
 "moon": f'<path d="M14 40l6-18 16-9 17 6 7 18-9 15-20 5-13-6z" fill="#C9CCD6"/><circle cx="31" cy="28" r="5" fill="#A9AEBD"/><circle cx="45" cy="40" r="6" fill="#A9AEBD"/><circle cx="28" cy="45" r="3" fill="#A9AEBD"/><path d="M10 64h52" fill="none"/>',
 "planets": f'<circle cx="36" cy="35" r="17" fill="#FFB45C"/><path d="M21 28q15 7 30 0M20 39q16 7 32 0" fill="none"/><path d="M20 29C2 38 0 47 10 49q18 2 40-10t18-22q-5-5-17 0" fill="none"/><circle cx="14" cy="14" r="6" fill="#FF5E62"/><circle cx="60" cy="58" r="7" fill="#3FA7DC"/>',
 "quake": f'<path d="M8 12h56v40H8z" fill="#FFFDF8"/><path d="M12 33h9l4-8 5 17 6-26 6 30 5-18 4 5h9" fill="none" stroke="#E23A5E" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M14 52v10M58 52v10M8 62h56" fill="none"/>',
}
DOME = ('<svg class="pg-dome" viewBox="0 0 400 92" width="400" height="92" aria-hidden="true" focusable="false">'
        f'<path d="M110 90a90 80 0 0 1 180 0z" fill="#2A6F7E"/><path d="M200 10v80M156 22q-22 30-22 68M244 22q22 30 22 68" fill="none"/>'
        f'<path d="M22 90a34 32 0 0 1 68 0zM310 90a34 32 0 0 1 68 0z" fill="#2F8F83"/><path d="M64 60L38 40" fill="none" stroke="#1D242B" stroke-width="8" stroke-linecap="round"/></svg>')


def img(name, alt):
    u, w, h = IMG[name]
    return f'<img src="{u}" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'


def embed(t, c):
    key, sha = c["key"], c["sha"]
    o = [f'<!-- Place guide: {c["name"]} ({t["lang"]}). Words live here; look: page-embeds/place-guide.css/.js @ {sha[:7]}. Built by tools/build_place_guides.py. -->',
         f'<link rel="stylesheet" href="{GH}{CORE}/sunlit-core.css">',
         f'<link rel="stylesheet" href="{GH}{sha}/page-embeds/place-guide.css">',
         f'<div class="sl pg" data-sig="pink" lang="{t["lang"]}">',
         '<section class="sl-surf sl-bookend pg-hero"><div class="sl-banner" aria-hidden="true"></div>',
         f'<div class="pg-scene"><div class="pg-top"><h1 class="sl-h1">{t["h1"]}</h1><p>{t["sub"]}</p></div>',
         f'<div class="pg-stage"><div class="pg-draw" data-scene="{key}" role="img" aria-label="{t["scene"]}"></div>',
         f'<nav aria-label="{t["nav"]}">' + "".join(f'<a class="pg-jump" href="#{k}" style="--x:{x};--y:{y}">{v}</a>' for (x, y), (k, v) in zip(c["pins"], t["jumps"])) + '</nav>']
    u, w, h = IMG[c["ern"]]
    o.append(f'<img class="pg-ern" src="{u}" alt="{t["ern"]}" width="{w}" height="{h}" loading="eager" decoding="async" fetchpriority="high">')
    o.append('</div></div></section>')
    need = f'<p class="tp-todo">{t["need"]}</p>'
    part = {}
    part["photos"] = (f'<section class="sl-open" id="photos"><h2 class="sl-h2 sl-center">{t["photos"]}</h2><div class="pg-shots">'
             + "".join(f'<figure class="sl-frame">{img(n, a)}<span class="pg-light is-{k}">{t["light"][k]}</span><figcaption>{cap}</figcaption><p>{w}</p></figure>' for n, a, k, cap, w in t["shots"])
             + '</div>' + (need if c["need_in"] == "photos" else "") + '</section>')
    part["do"] = (f'<section class="sl-open" id="do"><h2 class="sl-h2 sl-center">{t["do"]}</h2><div class="pg-acts">'
             + "".join(f'<article>{img(n, a)}<div><h3 class="sl-h3">{cap}</h3><p>{w}</p></div></article>' for n, a, cap, w in t["acts"]) + '</div></section>')
    see = [f'<section class="sl-open" id="see"><h2 class="sl-h2 sl-center">{t["see"]}</h2><p class="sl-lead sl-center">{t["see_p"]}</p><div class="pg-cut">{c["cap"]}']
    for fkey, name, things in t["floors"]:
        tiles = "".join(f'<li><svg viewBox="0 0 72 72" width="72" height="72" aria-hidden="true" focusable="false">{c["icon"][i]}</svg><div><h4>{cap}</h4><p>{w}</p></div></li>' for i, cap, w in things)
        pic = ""
        if fkey == "main":
            n, a, cap = t["rotunda"]
            pic = f'<figure>{img(n, a)}<figcaption>{cap}</figcaption></figure>'
        see.append(f'<div class="pg-floor is-{fkey}"><h3>{name}</h3><div class="pg-in">{pic}<ul role="list">{tiles}</ul></div></div>')
    see.append('</div>' + (need if c["need_in"] == "see" else "") + '</section>')
    part["see"] = "\n".join(see)
    worth = f'<div><h2 class="sl-h2">{t["worth"]}</h2><p class="sl-lead">{t["one"]}</p><p class="tp-todo">{t["todo"]}</p></div>'
    facts = f'<div><h2 class="sl-h2">{t["go"]}</h2><dl class="pg-facts">' + "".join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in t["facts"]) + '</dl></div>'
    first = c["order"][0] == "go"  # places people search by price and hours open with the facts
    part["go"] = f'<section class="sl-surf pg-body{" is-first" if first else ""}" id="go">' + (facts + worth if first else worth + facts) + '</section>'
    if "story" in t:
        n, a, cap = t["old"]
        part["story"] = (f'<section class="sl-surf pg-story" id="story"><h2 class="sl-h2">{t["story"]}</h2><div class="pg-past"><figure>{img(n, a)}<figcaption>{cap}</figcaption></figure><ol role="list">'
                         + "".join(f'<li><h3>{y}</h3><p>{w}</p></li>' for y, w in t["years"]) + '</ol></div></section>')
    o += [part[k] for k in c["order"]]
    o.append(f'<section class="sl-surf sl-bookend pg-end"><div class="sl-banner" aria-hidden="true"></div><h2 class="sl-h2">{t["end"]}</h2><p class="sl-lead">{t["end_p"]}</p>'
             f'<div class="sl-btns"><a class="sl-btn is-go" href="{t["btn"][1]}">{t["btn"][0]}</a><a class="sl-btn is-soft is-go to-guides" href="{t["soft"][1]}">{t["soft"][0]}</a></div></section>')
    o.append('</div>')
    o.append(f'<script src="{GH}{sha}/page-embeds/place-scenes/{key}.js" defer></script>')
    o.append(f'<script src="{GH}{sha}/page-embeds/place-guide.js" defer></script>')
    # The red lines are for Marlon on the test site only.
    o.append("<script>if(/(^|\\.)marlonwalksla\\.com$/.test(location.hostname))document.querySelectorAll('.pg .tp-todo').forEach(function(e){e.remove()});</script>")
    return "\n".join(o) + "\n"


def head(t, c):
    EN, ES = c["words"]["en"]["slug"], c["words"]["es"]["slug"]
    o = ["<!-- Place guide head (tools/build_place_guides.py): hreflang pair" + (" and Spanish page language" if t["lang"] == "es" else "") + ". -->"]
    if not LIVE:
        o.append('<!-- TEST ONLY: remove the next line when Marlon says "publish live". -->\n<meta name="robots" content="noindex">')
    for l, s in (("en", EN), ("es", ES), ("x-default", EN)):
        o.append(f'<link rel="alternate" hreflang="{l}" href="{SITE}/{s}" />')
    if t["lang"] == "es":
        o.append("<script>document.documentElement.lang='es';</script>")
    o.append('<script type="application/ld+json">' + json.dumps(schema(t, c), ensure_ascii=False, separators=(",", ":")) + "</script>")
    return "\n".join(o) + "\n"


def griffith_place(url, t):
    h = lambda d, o: {"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": "22:00"}
    return {"@type": "TouristAttraction", "@id": url + "#place", "name": t["h1"], "description": t["one"], "isAccessibleForFree": True, "sameAs": "https://griffithobservatory.lacity.gov/",
         "address": {"@type": "PostalAddress", "streetAddress": "2800 E Observatory Rd", "addressLocality": "Los Angeles", "addressRegion": "CA", "postalCode": "90027", "addressCountry": "US"},
         "geo": {"@type": "GeoCoordinates", "latitude": 34.1184, "longitude": -118.3004},
         "openingHoursSpecification": [h(["Tuesday", "Wednesday", "Thursday", "Friday"], "12:00"), h(["Saturday", "Sunday"], "10:00")]}


def schema(t, c):
    url = f'{SITE}/{t["slug"]}'
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url, "url": url, "name": t["h1"], "description": t["desc"], "inLanguage": t["lang"], "about": {"@id": url + "#place"},
         "publisher": {"@type": "Organization", "name": "MarlonWalksLA", "url": SITE + "/"}},
        c["place"](url, t),
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["crumb"], "item": SITE + t["crumb_u"]}, {"@type": "ListItem", "position": 2, "name": t["h1"], "item": url}]}]}


sha_of = lambda key: (ROOT / "tools" / f"place-assets-sha-{key}.txt").read_text().strip()
PLACES = [
    dict(key="griffith", name="Griffith Observatory", words=T, pins=PINS, icon=ICON, cap=DOME, ern="ernesto-hiking", need_in="see", order=["photos", "do", "see", "go"], place=griffith_place, draw=griffith.build),
    dict(key="angels", name="Angels Flight", words=angels_words.T, pins=angels_words.PINS, icon=angels_words.ICON, cap=angels_words.CAP, ern="ernesto-photographer", need_in="photos",
         order=["go", "photos", "do", "see", "story"], place=angels_words.place, draw=angels.build),
]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    scenes = ROOT / "page-embeds" / "place-scenes"
    scenes.mkdir(exist_ok=True)
    for c in PLACES:
        c["sha"] = sha_of(c["key"])
        (scenes / f'{c["key"]}.js').write_text(f'/* Built by tools/build_place_guides.py from tools/place_scenes/{c["key"]}.py. Drawing only, no words. */\n'
            "(function(){var s=" + json.dumps(c["draw"]()) + f";document.querySelectorAll('[data-scene=\"{c['key']}\"]').forEach(function(e){{e.innerHTML=s}})}})();\n")
        for t in c["words"].values():
            e = embed(t, c)
            assert "\u2014" not in e, "em dash"
            (OUT / f'{t["slug"]}.html').write_text(e)
            (OUT / f'{t["slug"]}.head.html').write_text(head(t, c))
            print(t["slug"], len(e), "characters (Webflow embed limit is 50,000)")
