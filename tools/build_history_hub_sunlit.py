#!/usr/bin/env python3
"""History hubs on the Sunlit shell (Dec 15, 2026). Static HTML in one Webflow embed per hub (no runtime fetch,
no story-cards.js). Words come from the Oct 26 hub sections (page-embeds/history-hub*.html, now retired).
Look: sunlit-core.css + page-embeds/history-hub.css, pinned to tools/sunlit-core-sha.txt (loaded in the page head).
Writes tools/history-embeds/{en,es}.html and {en,es}.head.html.  Run:  python3 tools/build_history_hub_sunlit.py
"""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "history-embeds"
SHA = (ROOT / "tools" / "sunlit-core-sha.txt").read_text().strip()
GH = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{SHA}/"
C = "https://cdn.prod.website-files.com/6a516a44ad462676ba76d689/"
IMG = {"wdch": (C + "6a5b341ce99bd9dbb02bd8bb_WDCH%20400x400.webp", 400), "broad": (C + "6a5b34091bc958a523049993_Broad%20400x400.webp", 400),
       "af": (C + "6a5c64e63a372fa8a1ca7e80_AF%20400x400.webp", 400), "ch": (C + "6a5b2d70186a3fba415733e1_CH%20200x200.webp", 200),
       "po": (C + "6a5c64fe527e70fa811be390_PO%20400x400.webp", 400)}
T = {
 "en": dict(base="/history/", eyebrow="LA history &middot; Downtown and beyond", h1="Explore LA's history, one stop at a time",
   hand="The stories behind the places we walk",
   lead="The stories behind the places Marlon walks you through. Read them before your tour, or after, to remember what you saw.",
   stops_h="Stops on the free tour", stops_hand="In route order, from Bunker Hill down to where the city began in 1781",
   stop="Stop", read="Read the story &rarr;",
   stops=[("walt-disney-concert-hall", "wdch", 1, "Walt Disney Concert Hall", "A $50 million gift, 16 years of work and LA's silver landmark.", "Walt Disney Concert Hall in Downtown Los Angeles"),
          ("the-broad", "broad", 2, "The Broad", "Free contemporary art inside a white honeycomb.", "The Broad museum in Downtown Los Angeles"),
          ("angels-flight", "af", 3, "Angels Flight", "The world's shortest railway: tickets, hours and its 1901 story.", "Angels Flight railway in Downtown Los Angeles"),
          ("city-hall", "ch", 7, "City Hall", "Sand from 58 counties, a free 27th-floor view and a Hollywood career.", "Los Angeles City Hall"),
          ("olvera-street", "po", 9, "Olvera Street", "Where Los Angeles began, and the woman who saved it.", "Olvera Street in El Pueblo de Los Angeles")],
   big_h="The big stories", big_hand="How Los Angeles got its water and learned to move",
   big=[("water", "Water", "Liquid Empire", "Over 200 years of LA water, from the Zanja Madre to the Owens Valley water wars and the concrete river."),
        ("transportation", "Transportation", "How LA Learned to Move", "Trade paths, rail wars, the Red Cars, the freeway boom and the Metro.")],
   end_h="See these places in person", end_hand="Walk them with Marlon and Ernesto",
   end_p="The free tour of Downtown LA, in English or Spanish. Then keep exploring with the LA Guides.",
   b1=("/#book", "Book the free tour"), b2=("/es#book", "Free tour en espa&ntilde;ol"), b3=("/guides", "Explore the LA Guides")),
 "es": dict(base="/historias/", eyebrow="Historia de LA &middot; El centro y m&aacute;s all&aacute;", h1="Explora la historia de LA, una parada a la vez",
   hand="Las historias detr&aacute;s de los lugares que caminamos",
   lead="Las historias detr&aacute;s de los lugares que Marlon te ense&ntilde;a. L&eacute;elas antes de tu tour, o despu&eacute;s, para recordar lo que viste.",
   stops_h="Paradas del free tour", stops_hand="En orden de ruta, desde Bunker Hill hasta donde naci&oacute; la ciudad en 1781",
   stop="Parada", read="Lee la historia &rarr;",
   stops=[("walt-disney-concert-hall", "wdch", 1, "Walt Disney Concert Hall", "Un regalo de 50 millones de d&oacute;lares, 16 a&ntilde;os de obra y el emblema plateado de LA.", "El Walt Disney Concert Hall en el centro de Los &Aacute;ngeles"),
          ("the-broad", "broad", 2, "The Broad", "Arte contempor&aacute;neo gratis dentro de un panal blanco.", "El museo The Broad en el centro de Los &Aacute;ngeles"),
          ("angels-flight", "af", 3, "Angels Flight", "El ferrocarril m&aacute;s corto del mundo: boletos, horarios y su historia de 1901.", "El ferrocarril Angels Flight en el centro de Los &Aacute;ngeles"),
          ("city-hall", "ch", 7, "El Ayuntamiento (City Hall)", "Arena de 58 condados, una vista gratis desde el piso 27 y una carrera en Hollywood.", "El Ayuntamiento de Los &Aacute;ngeles"),
          ("calle-olvera", "po", 9, "Calle Olvera", "Donde naci&oacute; Los &Aacute;ngeles, y la mujer que lo salv&oacute;.", "La Calle Olvera en El Pueblo de Los &Aacute;ngeles")],
   big_h="Las grandes historias", big_hand="C&oacute;mo Los &Aacute;ngeles consigui&oacute; su agua y aprendi&oacute; a moverse",
   big=[("agua", "Agua", "Imperio l&iacute;quido", "M&aacute;s de 200 a&ntilde;os de agua en LA, de la Zanja Madre a las guerras del agua del Valle de Owens y el r&iacute;o de concreto."),
        ("transporte", "Transporte", "C&oacute;mo LA aprendi&oacute; a moverse", "Caminos de comercio, guerras del ferrocarril, los Red Cars, el auge de las autopistas y el Metro.")],
   end_h="Conoce estos lugares en persona", end_hand="Rec&oacute;rrelos con Marlon y Ernesto",
   end_p="El free tour del centro de LA, en espa&ntilde;ol o en ingl&eacute;s. Despu&eacute;s sigue explorando con las Gu&iacute;as de LA.",
   b1=("/es#book", "Reserva el free tour"), b2=("/#book", "Free tour in English"), b3=("/guias", "Explora las Gu&iacute;as de LA")),
}
PAIR = ("https://www.marlonwalksla.com/history", "https://www.marlonwalksla.com/historia-de-los-angeles")


def build(k):
    t = T[k]
    rots = ["1.5deg", "-1.5deg", "1deg", "-1deg", "1.5deg"]
    stops = "".join(
        f'<a class="hh-card" href="{t["base"]}{s}"><figure class="sl-frame" style="--rot:{r}"><img width="{IMG[i][1]}" height="{IMG[i][1]}" src="{IMG[i][0]}" alt="{alt}" loading="lazy" decoding="async"></figure>'
        f'<div class="hh-body"><span class="hh-stop">{t["stop"]} {n}</span><h3 class="sl-h3">{name}</h3><p>{p}</p></div></a>'
        for (s, i, n, name, p, alt), r in zip(t["stops"], rots))
    big = "".join(
        f'<a class="sl-card is-bar" href="{t["base"]}{s}"><span class="hh-stop {c}">{lab}</span><h3 class="sl-h3">{name}</h3><p>{p}</p><span class="hh-more">{t["read"]}</span></a>'
        for (s, lab, name, p), c in zip(t["big"], ["is-blue", "is-green"]))
    return f"""<!-- History hub ({k}). Static Sunlit page, signature pink. Built by tools/build_history_hub_sunlit.py (Dec 15, 2026). Look: sunlit-core.css + history-hub.css @ {SHA[:7]} (page head). -->
<div class="sl sl-hist" data-sig="pink" lang="{k}">
 <section class="sl-surf sl-bookend sl-center" aria-labelledby="hh-h1">
  <div class="sl-banner" aria-hidden="true"></div>
  <span class="sl-eyebrow">{t['eyebrow']}</span>
  <h1 class="sl-h1" id="hh-h1">{t['h1']}</h1>
  <p class="sl-hand">{t['hand']}</p>
  <p class="sl-lead" style="max-width:680px;margin-left:auto;margin-right:auto">{t['lead']}</p>
 </section>
 <section class="sl-open" aria-labelledby="hh-stops-h">
  <div class="hh-head"><h2 class="sl-h2" id="hh-stops-h">{t['stops_h']}</h2><p class="sl-hand">{t['stops_hand']}</p></div>
  <div class="hh-stops">{stops}</div>
 </section>
 <section class="sl-surf sl-pc is-blush" aria-labelledby="hh-big-h">
  <div class="hh-head"><h2 class="sl-h2" id="hh-big-h">{t['big_h']}</h2><p class="sl-hand">{t['big_hand']}</p></div>
  <div class="hh-big">{big}</div>
 </section>
 <section class="sl-surf sl-bookend hh-end" aria-labelledby="hh-end-h">
  <div class="sl-banner" aria-hidden="true"></div>
  <h2 class="sl-h2" id="hh-end-h">{t['end_h']}</h2>
  <p class="sl-hand">{t['end_hand']}</p>
  <p class="sl-lead">{t['end_p']}</p>
  <div class="sl-btns"><a class="sl-btn is-go" href="{t['b1'][0]}">{t['b1'][1]}</a><a class="sl-btn is-soft to-free is-go" href="{t['b2'][0]}">{t['b2'][1]}</a><a class="sl-btn is-soft to-guides is-go" href="{t['b3'][0]}">{t['b3'][1]}</a></div>
 </section>
</div>
"""


def head(k):
    return (f"<!-- Dec 15, 2026: History hub on the Sunlit shell (static, no runtime fetch). Built by tools/build_history_hub_sunlit.py. -->\n"
            f'<link rel="stylesheet" href="{GH}sunlit-core.css">\n<link rel="stylesheet" href="{GH}page-embeds/history-hub.css">\n'
            f'<link rel="alternate" hreflang="en" href="{PAIR[0]}" />\n<link rel="alternate" hreflang="es" href="{PAIR[1]}" />\n'
            f'<link rel="alternate" hreflang="x-default" href="{PAIR[0]}" />\n'
            "<style>[data-story-feed]{display:none}</style>\n"
            + ("<script>document.documentElement.setAttribute('lang','es');</script>\n" if k == "es" else ""))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for k in T:
        (OUT / f"{k}.html").write_text(build(k)); (OUT / f"{k}.head.html").write_text(head(k)); print(k, len(build(k)))
