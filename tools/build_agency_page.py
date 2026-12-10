#!/usr/bin/env python3
"""Agency group tours page (Dec 10, 2026): words in Webflow, look from page-embeds/tour-page.css (pinned).

Pages: /travel-agency-group-tours (EN, 6b19ff4c42de3634112c6669) and /tours-para-agencias-de-viaje (ES, 6b19ff4d9968f83a0535ded0).
Both were duplicated from the walking tour pages, so each holds ONE embed (element 1a57a50a-3883-dd48-647e-cedea579fac9).
Copy approved by Marlon Dec 9 (see project doc claude/agency-page-draft.md). No prices on this page.
The Puebla case study has no photo yet: Marlon uploads the Puebla photos to Drive later.

Writes:
  tools/agency-embeds/<slug>.html       paste into the page's embed
  tools/agency-embeds/<slug>.head.html  paste into the page's head code

Run from the repo root:  python3 tools/build_agency_page.py
"""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "agency-embeds"
SHA = (ROOT / "tools" / "tour-assets-sha.txt").read_text().strip()
CSS = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{SHA}/page-embeds/tour-page.css"
CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
SITE = "https://www.marlonwalksla.com"
EN, ES = "/travel-agency-group-tours", "/tours-para-agencias-de-viaje"
IMG_SUNSET = CDN + "6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp"
IMG_HOLLY = CDN + "6b19ff51458bdbc78f277e1c_agency-guatemala-group-ovation-hollywood.webp"

T = {
 "en": dict(
  back="All tours", back_href="/los-angeles-tours",
  h1="Your local guide in Los Angeles, for travel agencies and tour operators",
  lead="You plan the trip. I make the LA days work: I review your plan, guide the group in English or Spanish, and send you updates and photos from the ground.",
  cta="Ask for a quote",
  alt_sunset="Marlon taking a selfie with a group of 21 travelers from Guatemala on Santa Monica beach at sunset",
  alt_holly="Marlon taking a selfie with the group from Guatemala by the Christmas tree at Ovation Hollywood",
  s1="1. Before the trip: I review your plan",
  s1p="Send me your itinerary. I check it with real drive and transit times, opening hours and sunset, so the times hold. In December the sun sets around 4:45 pm. Cross town by bus with a group and it takes about 2 hours.",
  s2="2. During the trip: I guide the group",
  s2l=["The night before, the group gets the plan on WhatsApp.", "I count heads, set meeting points and keep everyone together.",
       "You get live updates, photos and videos for your social media.", "At night, a short recap of what we covered.",
       "We settle expenses before the group leaves LA."],
  s3="3. Any size, any budget",
  s3l=[("Small groups", "up to 4", "I drive."),
       ("Medium groups", "10 to 15", "Van and Ubers. Guests who don't want to hike take an Uber to the next stop."),
       ("Large groups", "20+", "Public transit, the most affordable way. For more than 20, we add a bus or a couple of vans.")],
  c1="Case study: 21 guests from Guatemala, by public transit",
  c1p="Their guide had to cancel on arrival day, and the agency found me that morning. That evening I met 21 guests at LAX, kids from 2 to adults, and got everyone to dinner and their hotel by Metro, even after a last-minute hotel change. The next day was 12 hours on buses: Santa Monica, the Pier, lunch in Venice, the beach at sunset and the Walk of Fame at night. Nobody got lost.",
  c2="Case study: 15 guests from Puebla, Mexico, by van and Uber",
  c2p="Hotel pickup in Downtown, the hike up to Griffith Observatory (Uber for anyone who prefers not to walk), the Walk of Fame and lunch, Beverly Hills and Rodeo Drive, then sunset at Santa Monica and a walk to Venice Beach.",
  partners_h="Agencies I've worked with", partners="Family Tour (Guatemala) &middot; Ale x el Mundo (Puebla, Mexico)",
  q_h="Ask for a quote", q_p="Tell me your dates, group size, hotel and budget. I reply within a day.",
  wa="WhatsApp Marlon", em="Email Marlon",
  wa_msg="Hi Marlon, I'm with a travel agency and would like a quote for a group in LA. Dates: , group size: , hotel: , budget: ",
  em_subj="Group quote for Los Angeles"),
 "es": dict(
  back="Todos los tours", back_href="/excursiones-los-angeles",
  h1="Tu guía local en Los Ángeles, para agencias de viaje y operadores",
  lead="Tú planeas el viaje. Yo hago que los días en LA funcionen: reviso tu plan, guío al grupo en español o inglés y te mando avisos y fotos desde aquí.",
  cta="Pide una cotización",
  alt_sunset="Marlon tomándose una selfie con un grupo de 21 viajeros de Guatemala en la playa de Santa Mónica al atardecer",
  alt_holly="Marlon tomándose una selfie con el grupo de Guatemala junto al árbol de Navidad en Ovation Hollywood",
  s1="1. Antes del viaje: reviso tu plan",
  s1p="Mándame tu itinerario. Lo reviso con tiempos reales de manejo y transporte, horarios y la hora del atardecer, para que los tiempos se cumplan. En diciembre el sol se pone como a las 4:45 pm. Cruzar la ciudad en autobús con un grupo toma unas 2 horas.",
  s2="2. Durante el viaje: guío al grupo",
  s2l=["La noche anterior, el grupo recibe el plan por WhatsApp.", "Cuento a todos, pongo puntos de encuentro y mantengo al grupo junto.",
       "Recibes avisos en vivo, fotos y videos para tus redes.", "En la noche, un resumen corto de lo que hicimos.",
       "Cerramos los gastos antes de que el grupo salga de LA."],
  s3="3. Cualquier tamaño, cualquier presupuesto",
  s3l=[("Grupos pequeños", "hasta 4", "Yo manejo."),
       ("Grupos medianos", "10 a 15", "Van y Ubers. Quien no quiera subir caminando, se va en Uber a la siguiente parada."),
       ("Grupos grandes", "20+", "Transporte público, la opción más económica. Para más de 20, sumamos un autobús o un par de vans.")],
  c1="Caso: 21 viajeros de Guatemala, en transporte público",
  c1p="Su guía tuvo que cancelar el día de la llegada y la agencia me encontró esa misma mañana. Esa tarde recibí a 21 personas en LAX, de 2 años a adultos, y los llevé en Metro a cenar y a su hotel, aunque el hotel cambió a última hora. Al día siguiente fueron 12 horas en autobús: Santa Mónica, el muelle, comida en Venice, la playa al atardecer y el Paseo de la Fama de noche. Nadie se perdió.",
  c2="Caso: 15 viajeros de Puebla, México, en van y Uber",
  c2p="Salida del hotel en Downtown, subida al Observatorio Griffith (Uber para quien prefiera no caminar), Paseo de la Fama y comida, Beverly Hills y Rodeo Drive, y el atardecer en Santa Mónica con caminata a Venice.",
  partners_h="Agencias con las que he trabajado", partners="Family Tour (Guatemala) &middot; Ale x el Mundo (Puebla, México)",
  q_h="Pide una cotización", q_p="Cuéntame fechas, tamaño del grupo, hotel y presupuesto. Te respondo en un día.",
  wa="Escríbele a Marlon por WhatsApp", em="Mándale un correo",
  wa_msg="Hola Marlon, soy de una agencia de viajes y quiero una cotización para un grupo en LA. Fechas: , tamaño del grupo: , hotel: , presupuesto: ",
  em_subj="Cotización de grupo en Los Ángeles"),
}

EXTRA_CSS = """<style>
.tq-ag .tq-cam .tq-ph img{max-height:340px}
.tq-ag .tq-txt-only{grid-template-columns:1fr}
.tq-ag .tq-sizes li::before{content:none}
.tq-ag .tq-sizes li{padding-left:16px}
.tq-ag .tq-checks li::before{content:"\\2713"}
.tq-ag .tq-qbtns{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;margin:6px 0 4px}
.tq-ag .tq-qbtns .tq-btn.alt{background:#fff}
.tq-ag .tq-partners{text-align:center;margin:30px auto 0}
.tq-ag .tq-partners h2{font-family:"Lilita One",sans-serif;font-weight:400;font-size:1.4rem;margin:0 0 4px}
.tq-ag .tq-partners p{margin:0;font-weight:700}
</style>"""


def build(lang):
    t = T[lang]
    wa = "https://wa.me/12692670410?text=" + quote(t["wa_msg"])
    em = "mailto:marlonwalksla@gmail.com?subject=" + quote(t["em_subj"])
    li2 = "".join(f"<li><span>{x}</span></li>" for x in t["s2l"])
    li3 = "".join(f"<li><b>{a}</b><em>{b}</em><span>{c}</span></li>" for a, b, c in t["s3l"])
    return f"""<!-- Agency group tours page ({lang}). Words live here; look: page-embeds/tour-page.css @ {SHA[:7]}. Built by tools/build_agency_page.py (Dec 10, 2026). -->
<link rel="stylesheet" href="{CSS}">
{EXTRA_CSS}
<section class="tq tq-ag" id="tour" data-tone="green" data-en="{EN}" data-es="{ES}" lang="{lang}">
 <div class="tq-env"><div class="tq-in">
  <p class="tq-back"><a href="{t['back_href']}">&larr; {t['back']}</a></p>
  <div class="tq-hero">
   <div class="tq-txt">
    <h1 class="tq-h1">{t['h1']}</h1>
    <p class="tq-lead">{t['lead']}</p>
    <a class="tq-btn" href="#quote">{t['cta']}</a>
   </div>
   <figure class="tq-ph"><img src="{IMG_SUNSET}" alt="{t['alt_sunset']}" decoding="async" fetchpriority="high"></figure>
  </div>
  <h2 class="tq-h2">{t['s1']}</h2>
  <p class="tq-sub">{t['s1p']}</p>
  <h2 class="tq-h2">{t['s2']}</h2>
  <ol class="tq-stops tq-checks">{li2}</ol>
  <div class="tq-cam"><figure class="tq-ph"><img src="{IMG_HOLLY}" alt="{t['alt_holly']}" loading="lazy" decoding="async"></figure><div><h2>{t['s3']}</h2><ul class="tq-stops tq-sizes">{li3}</ul></div></div>
  <div class="tq-cam tq-txt-only"><div><h2>{t['c1']}</h2><p>{t['c1p']}</p></div></div>
  <div class="tq-cam tq-txt-only"><div><h2>{t['c2']}</h2><p>{t['c2p']}</p></div></div>
  <div class="tq-partners"><h2>{t['partners_h']}</h2><p>{t['partners']}</p></div>
  <div class="tq-book" id="quote">
   <h2 class="tq-h2">{t['q_h']}</h2>
   <p class="tq-pay">{t['q_p']}</p>
   <div class="tq-qbtns"><a class="tq-btn" href="{wa}" target="_blank" rel="noopener">{t['wa']}</a><a class="tq-btn alt" href="{em}">{t['em']}</a></div>
   <p class="tq-wa">WhatsApp +1 269 267 0410 &middot; <a href="mailto:marlonwalksla@gmail.com">marlonwalksla@gmail.com</a></p>
  </div>
  <p class="tq-back tq-back-end"><a href="{t['back_href']}">&larr; {t['back']}</a></p>
 </div></div>
</section>
"""


def head(lang):
    s = f"""<!-- Agency page head (Dec 10, 2026, tools/build_agency_page.py): hreflang pair{' and Spanish page language' if lang == 'es' else ''}. -->
<link rel="alternate" hreflang="en" href="{SITE}{EN}" />
<link rel="alternate" hreflang="es" href="{SITE}{ES}" />
<link rel="alternate" hreflang="x-default" href="{SITE}{EN}" />
"""
    if lang == "es":
        s += "<script>document.documentElement.lang='es';</script>\n"
    return s


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for lang, slug in (("en", EN[1:]), ("es", ES[1:])):
        (OUT / f"{slug}.html").write_text(build(lang))
        (OUT / f"{slug}.head.html").write_text(head(lang))
        print(slug, len(build(lang)))
