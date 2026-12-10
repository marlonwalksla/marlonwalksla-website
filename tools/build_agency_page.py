#!/usr/bin/env python3
"""Agency group tours page, v2 redesign (Dec 10, 2026): words in Webflow, look and script on GitHub (pinned).

Pages: /travel-agency-group-tours (EN, 6b19ff4c42de3634112c6669) and /tours-para-agencias-de-viaje (ES, 6b19ff4d9968f83a0535ded0).
Each holds ONE embed (element 1a57a50a-3883-dd48-647e-cedea579fac9) with every word on the page.
Look: page-embeds/agency-page.css; header button swap ("Ask for a quote"): page-embeds/agency-page.js.
Both load from jsDelivr pinned to the commit in tools/agency-assets-sha.txt.

v4 (Dec 10, round 3): trust-first hero (title + "Marlon, Los Angeles Local", since 2023, 7,000+ tourists, 4.9), no pain section, one-line captions, consistent step items, aligned size cards with all transport chips (unavailable ones dimmed), Puebla pier photo.
v3 (Dec 10, round 2): no eyebrows, pain-point section from the Guatemala job, Polaroid captions, sizes 1-4 / 5-12 / 13+ with transport chips, rates $300 / $500.
v2 followed Marlon's redesign brief (Dec 10): hero + trust strip, How we work together (3 steps), Group sizes, transport
and rates, Recent groups (dark band, 2 proof cards with testimonial slots), Agency FAQ, quote card with WhatsApp, email
and a short Webflow form (form name "Agency Quote"; submissions land in Webflow Forms).

TODO(...) marks a fact Marlon still has to give; it renders as a red .ag-todo placeholder. Never invent these.

Writes tools/agency-embeds/<slug>.html and <slug>.head.html. Run from the repo root: python3 tools/build_agency_page.py
"""
from pathlib import Path
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "agency-embeds"
SHA = (ROOT / "tools" / "agency-assets-sha.txt").read_text().strip()
GH = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{SHA}/page-embeds/"
CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
SITE = "https://www.marlonwalksla.com"
EN, ES = "/travel-agency-group-tours", "/tours-para-agencias-de-viaje"
IMG_SUNSET = CDN + "6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp"
IMG_PIER = CDN + "6b1a47ce4416b968c7099cfd_agency-puebla-group-santa-monica-pier.webp"
IMG_HOLLY = CDN + "6b19ff51458bdbc78f277e1c_agency-guatemala-group-ovation-hollywood.webp"
WA_NUM = "12692670410"
EMAIL = "marlonwalksla@gmail.com"

ICON = {
 "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a5.5 5.5 0 0 1 3.5 6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "moon": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
 "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
 "card": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h4"/>',
 "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
}

T = {
 "en": dict(
  back="All tours", back_href="/los-angeles-tours",
  h1="Travel Agency and Tour Operators Partner Tour Guide", byline="Marlon, Los Angeles Local",
  lead="You plan the trip, I take care of the LA days. I guide your group in English or Spanish and handle what comes up on the ground, so you're not solving problems at midnight.",
  cta="Ask for a quote", wa_link="Message on WhatsApp",
  wa_msg="Hi Marlon, I'm reaching out from [agency name]. We have a group of [size] coming to LA on [dates], staying near [hotel area].",
  hero_cap="Sunset at Venice Beach",
  alt_sunset="Marlon taking a selfie with a group of 21 travelers from Guatemala on Venice Beach at sunset",
  alt_holly="Marlon taking a selfie with the group from Guatemala by the Christmas tree at Ovation Hollywood",
  holly_cap="Hollywood, CA", pier_cap="Santa Monica Pier",
  alt_pier="The group from Puebla on the Santa Monica Pier at night, with the Ferris wheel lit up behind them",
  trust=[("Since 2023", "guiding in LA"),
         ("7,000+", "tourists guided"),
         ("4.9&#9733;", "from 525+ reviews"),
         ("English + Spanish", "every tour in either one")],
  pain_h="Running an LA group from far away?",
  pains=[("Your guide cancels on arrival day.", "I can step in fast. One agency found me the morning their group landed, and I met all 21 guests at LAX that evening."),
         ("The plan looks fine on paper.", "LA is spread out. A cross-town bus with a group takes about 2 hours, and in December the sun sets around 4:45 pm. I fix the times before the trip, not on the sidewalk."),
         ("You're answering guests and booking Ubers at midnight.", "From another time zone, that wears you out. Guests message me, and rides, headcounts and meeting points happen here. You get to sleep."),
         ("You're not sure what the group did today.", "Every night you get a short recap with photos, so nobody mixes up what was covered and what's still on the plan.")],
  how_h="How we work together",
  steps=[("Before the trip", [("map", "Itinerary review", "I check your plan against real LA drive and transit times."),
                              ("card", "Leave a deposit", "It holds your dates."),
                              ("doc", "Written agreement", "What each day covers, in writing.")]),
         ("During the trip", [("chat", "WhatsApp group messaging", "The plan goes out the night before, with updates all day."),
                              ("users", "Headcounts", "Before every bus, van or Uber leaves."),
                              ("pin", "Live location", "You can see where the group is, any time.")]),
         ("After each day", [("moon", "Daily recap", "A short note each night with what we covered."),
                             ("camera", "Photos and videos", "Ready for your social media."),
                             ("receipt", "Expenses settled", "Added up and paid before the group leaves LA.")])],
  size_h="Group sizes, transport and rates",
  modes=dict(transit="Public transit", car="Car", ride="Rideshare"),
  off="not offered",
  sizes=[("Small", "1 to 4 guests", ["car"], "I drive, with hotel pickup."),
         ("Medium", "5 to 12 guests", ["transit", "car", "ride"], "Van, Ubers or Metro, depending on your plan and budget. Guests who prefer not to hike take an Uber to the next stop."),
         ("Large", "13+ guests", ["transit", "car", "ride"], "Metro and buses are the most affordable way (I've taken 21 guests across LA on transit). Or a chartered bus or a couple of vans.")],
  rates_h="Rates",
  rates="Agency guiding: <b>$300 per half day</b>, <b>$500 per full day</b>. Transport, parking and tickets are billed separately, at cost. Ask for agency rates for multi-day trips.",
  case_h="Groups I've guided",
  cases=[dict(h="21 guests from Guatemala, by public transit", img=True,
              p="Their guide had to cancel on arrival day, and the agency found me that morning. I met 21 guests at LAX, kids from 2 to adults, and got everyone to dinner and their hotel by Metro, even after a last-minute hotel change. The next day was 12 hours on buses, from Santa Monica to the Walk of Fame. Nobody got lost.",
              q="TODO(Quote from Oscar goes here once he sends it.)", who="Oscar, Family Tour (Guatemala)"),
         dict(h="15 guests from Puebla, Mexico, by van and Uber", img=False,
              slot="TODO(Puebla group photo goes here)",
              p="One day by van, with Ubers for anyone who preferred not to hike. Hotel pickup in Downtown, the hike up to Griffith Observatory, the Walk of Fame and lunch, Beverly Hills and Rodeo Drive, then sunset at Santa Monica and a walk to Venice Beach.",
              q="TODO(Quote from Ale x el Mundo goes here once they send it.)", who="Ale x el Mundo (Puebla, Mexico)")],
  partners_b="Agencies I've worked with:", partners="Family Tour (Guatemala) &middot; Ale x el Mundo (Puebla, Mexico)",
  faq_h="Good to know",
  faq=[("How far ahead should we book?", "TODO(Ideal: __ weeks ahead.) Short notice works too: the Guatemala group found me the morning they landed."),
       ("How do payment and expenses work?", "TODO(Deposit amount and payment terms. Invoice and W-9?) Transit fares, parking and tickets are billed at cost, and we settle them before the group leaves LA."),
       ("What if a flight is late or plans change?", "Plans change. If a flight is late or the hotel changes, I redo the route and tell you and the group on WhatsApp. When the Guatemala group's hotel changed the afternoon they landed, I sent a new route before they arrived."),
       ("Do you guide outside LA?", "Yes. Santa Monica and Venice are part of most trips. TODO(Malibu, Anaheim and Disneyland, Las Vegas?)")],
  q_h="Ask for a quote", q_p="Tell me your dates, group size, hotel and budget. I reply within a day.",
  wa="WhatsApp Marlon", em="Email Marlon", em_subj="Group quote for Los Angeles", or_="Or send the details here:",
  f=dict(agency="Agency name", contact="Your email or WhatsApp", dates="Dates", size="Group size", notes="Notes or budget",
         ph_dates="March 12 to 15", ph_size="18 guests", ph_notes="Hotel area, must-sees, budget", send="Send request", wait="Sending...",
         done="Thanks! I'll reply within a day. Ernesto says hi.", fail="That didn't send. Please message me on WhatsApp instead.",
         aria="Quote request for travel agencies")),
 "es": dict(
  back="Todos los tours", back_href="/excursiones-los-angeles",
  h1="Guía Aliado para Agencias de Viaje y Operadores Turísticos", byline="Marlon, local de Los Ángeles",
  lead="Tú planeas el viaje y yo me encargo de los días en LA. Guío a tu grupo en español o inglés y resuelvo lo que surja aquí, para que no estés resolviendo problemas a medianoche.",
  cta="Pide una cotización", wa_link="Escríbeme por WhatsApp",
  wa_msg="Hola Marlon, te escribo de [nombre de la agencia]. Tenemos un grupo de [tamaño] que llega a LA el [fechas], con hotel cerca de [zona].",
  hero_cap="Atardecer en Venice Beach",
  alt_sunset="Marlon tomándose una selfie con un grupo de 21 viajeros de Guatemala en Venice Beach al atardecer",
  alt_holly="Marlon tomándose una selfie con el grupo de Guatemala junto al árbol de Navidad en Ovation Hollywood",
  holly_cap="Hollywood, CA", pier_cap="Muelle de Santa Mónica",
  alt_pier="El grupo de Puebla en el muelle de Santa Mónica de noche, con la rueda de la fortuna iluminada detrás",
  trust=[("Desde 2023", "guiando en LA"),
         ("7,000+", "turistas guiados"),
         ("4.9&#9733;", "en 525+ reseñas"),
         ("Español + inglés", "cada tour en uno u otro")],
  pain_h="¿Llevas un grupo en LA desde lejos?",
  pains=[("Tu guía cancela el día de la llegada.", "Puedo entrar rápido. Una agencia me encontró la mañana en que su grupo aterrizó, y esa tarde recibí a las 21 personas en LAX."),
         ("El plan se ve bien en papel.", "LA es enorme. Cruzar la ciudad en autobús con un grupo toma unas 2 horas, y en diciembre el sol se pone como a las 4:45 pm. Ajusto los tiempos antes del viaje, no en la banqueta."),
         ("Contestas a los viajeros y pides Ubers a medianoche.", "Desde otra zona horaria, eso cansa. Los viajeros me escriben a mí, y los traslados, el conteo y los puntos de encuentro se resuelven aquí. Tú duermes."),
         ("No sabes bien qué hizo el grupo hoy.", "Cada noche recibes un resumen corto con fotos, para que nadie confunda lo que ya se hizo con lo que falta.")],
  how_h="Cómo trabajamos juntos",
  steps=[("Antes del viaje", [("map", "Revisión del itinerario", "Reviso tu plan con tiempos reales de manejo y transporte en LA."),
                              ("card", "Anticipo", "Aparta tus fechas."),
                              ("doc", "Acuerdo por escrito", "Qué cubre cada día, por escrito.")]),
         ("Durante el viaje", [("chat", "Grupo de WhatsApp", "El plan sale la noche anterior, con avisos todo el día."),
                               ("users", "Conteo", "Antes de que salga cada autobús, van o Uber."),
                               ("pin", "Ubicación en vivo", "Ves dónde está el grupo cuando quieras.")]),
         ("Después de cada día", [("moon", "Resumen diario", "Una nota corta cada noche con lo que hicimos."),
                                  ("camera", "Fotos y videos", "Listos para tus redes."),
                                  ("receipt", "Gastos cerrados", "Sumados y pagados antes de que el grupo salga de LA.")])],
  size_h="Tamaño del grupo, transporte y tarifas",
  modes=dict(transit="Transporte público", car="Carro", ride="Uber"),
  off="no disponible",
  sizes=[("Pequeño", "1 a 4 personas", ["car"], "Yo manejo y los recojo en su hotel."),
         ("Mediano", "5 a 12 personas", ["transit", "car", "ride"], "Van, Ubers o Metro, según tu plan y presupuesto. Quien prefiera no subir caminando, se va en Uber a la siguiente parada."),
         ("Grande", "13+ personas", ["transit", "car", "ride"], "Metro y autobús son la opción más económica (he movido a 21 personas por LA en transporte público). O un autobús rentado o un par de vans.")],
  rates_h="Tarifas",
  rates="Servicio para agencias: <b>$300 por medio día</b>, <b>$500 por día completo</b>. Transporte, estacionamiento y entradas se cobran aparte, al costo. Pide tarifas de agencia para viajes de varios días.",
  case_h="Grupos que he guiado",
  cases=[dict(h="21 viajeros de Guatemala, en transporte público", img=True,
              p="Su guía tuvo que cancelar el día de la llegada y la agencia me encontró esa misma mañana. Recibí a 21 personas en LAX, de 2 años a adultos, y los llevé en Metro a cenar y a su hotel, aunque el hotel cambió a última hora. Al día siguiente fueron 12 horas en autobús, de Santa Mónica al Paseo de la Fama. Nadie se perdió.",
              q="TODO(Aquí va la frase de Oscar cuando la mande.)", who="Oscar, Family Tour (Guatemala)"),
         dict(h="15 viajeros de Puebla, México, en van y Uber", img=False,
              slot="TODO(Aquí va la foto del grupo de Puebla)",
              p="Un día en van, con Ubers para quien prefería no subir caminando. Salida del hotel en Downtown, subida al Observatorio Griffith, Paseo de la Fama y comida, Beverly Hills y Rodeo Drive, y el atardecer en Santa Mónica con caminata a Venice.",
              q="TODO(Aquí va la frase de Ale x el Mundo cuando la mande.)", who="Ale x el Mundo (Puebla, México)")],
  partners_b="Agencias con las que he trabajado:", partners="Family Tour (Guatemala) &middot; Ale x el Mundo (Puebla, México)",
  faq_h="Bueno saber",
  faq=[("¿Con cuánto tiempo hay que reservar?", "TODO(Ideal: __ semanas antes.) También funciona con poco aviso: el grupo de Guatemala me encontró la mañana en que llegó."),
       ("¿Cómo funcionan el pago y los gastos?", "TODO(Monto del anticipo y forma de pago. ¿Factura y W-9?) Pasajes, estacionamiento y entradas se cobran al costo, y los cerramos antes de que el grupo salga de LA."),
       ("¿Qué pasa si el vuelo se retrasa o cambia el plan?", "Los planes cambian. Si el vuelo se retrasa o cambia el hotel, rehago la ruta y les aviso a ti y al grupo por WhatsApp. Cuando el hotel del grupo de Guatemala cambió la tarde en que llegaron, mandé la nueva ruta antes de que aterrizaran."),
       ("¿Guías fuera de LA?", "Sí. Santa Mónica y Venice son parte de casi todos los viajes. TODO(¿Malibu, Anaheim y Disneyland, Las Vegas?)")],
  q_h="Pide una cotización", q_p="Cuéntame fechas, tamaño del grupo, hotel y presupuesto. Te respondo en un día.",
  wa="WhatsApp", em="Correo", em_subj="Cotización de grupo en Los Ángeles", or_="O manda los datos aquí:",
  f=dict(agency="Nombre de la agencia", contact="Tu correo o WhatsApp", dates="Fechas", size="Tamaño del grupo", notes="Notas o presupuesto",
         ph_dates="12 al 15 de marzo", ph_size="18 personas", ph_notes="Zona del hotel, lugares clave, presupuesto", send="Enviar", wait="Enviando...",
         done="¡Gracias! Te respondo en un día. Ernesto te manda saludos.", fail="No se envió. Escríbeme por WhatsApp, por favor.",
         aria="Solicitud de cotización para agencias")),
}

MODE_ICON = {
 "transit": '<path d="M6 4h12a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zM4 11h16M8 17l-2 3M16 17l2 3"/><circle cx="8" cy="14" r=".6"/><circle cx="16" cy="14" r=".6"/>',
 "car": '<path d="M5 16V11l2-5h10l2 5v5M3 16h18v2H3zM5 11h14"/><circle cx="7.5" cy="18.5" r="1.5"/><circle cx="16.5" cy="18.5" r="1.5"/>',
 "ride": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
}

def todo(s):
    return re.sub(r"TODO\(([^)]*)\)", r'<span class="ag-todo">\1</span>', s)


def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'


def build(lang):
    t = T[lang]
    wa = f"https://wa.me/{WA_NUM}?text=" + quote(t["wa_msg"])
    em = f"mailto:{EMAIL}?subject=" + quote(t["em_subj"])
    trust = "".join(f"<li><b>{a}</b><span>{todo(b)}</span></li>" for a, b in t["trust"])
    steps = "".join(
        f'<li class="ag-card"><h3>{h}</h3><ul class="ag-items">'
        + "".join(f"<li>{icon(i)}<span><b>{b}</b>{x}</span></li>" for i, b, x in items) + "</ul></li>"
        for h, items in t["steps"])
    def modes(ms):
        out = ""
        for m in ("transit", "car", "ride"):
            on = m in ms
            out += (f'<li{"" if on else " class=\"off\""}><svg viewBox="0 0 24 24" aria-hidden="true">{MODE_ICON[m]}</svg>{t["modes"][m]}'
                    + ("" if on else f'<span class="ag-sr"> ({t["off"]})</span>') + "</li>")
        return f'<ul class="ag-modes">{out}</ul>'
    sizes = "".join(f'<div class="ag-card ag-size"><div class="ag-size-top"><h3>{h}</h3><span class="ag-pill">{p}</span></div>{modes(ms)}<p>{todo(x)}</p></div>'
                    for h, p, ms, x in t["sizes"])
    cases = ""
    for c in t["cases"]:
        src, alt, cap, rot = ((IMG_HOLLY, t["alt_holly"], t["holly_cap"], "-1.5deg") if c["img"]
                              else (IMG_PIER, t["alt_pier"], t["pier_cap"], "1.2deg"))
        media = (f'<figure class="ag-pol" style="--rot:{rot}"><img src="{src}" alt="{alt}" loading="lazy" decoding="async">'
                 f'<figcaption>{cap}</figcaption></figure>')
        cases += (f'<article class="ag-card ag-case">{media}<h3>{c["h"]}</h3><p>{c["p"]}</p>'
                  f'<figure class="ag-quote"><blockquote>{todo(c["q"])}</blockquote><figcaption>{c["who"]}</figcaption></figure></article>')
    faq = "".join(f'<details class="ag-card"><summary>{q}</summary><p>{todo(a)}</p></details>' for q, a in t["faq"])
    f = t["f"]
    return f"""<!-- Agency group tours page v4 ({lang}). Words live here; look + header button: page-embeds/agency-page.css/.js @ {SHA[:7]}. Built by tools/build_agency_page.py (Dec 10, 2026). -->
<link rel="stylesheet" href="{GH}agency-page.css">
<section class="ag" id="agency" data-en="{EN}" data-es="{ES}" lang="{lang}">
 <div class="ag-env"><div class="ag-in">
  <p class="ag-back"><a href="{t['back_href']}">&larr; {t['back']}</a></p>
  <div class="ag-hero">
   <div>
    <h1 class="ag-h1">{t['h1']}</h1>
    <p class="ag-byline">{t['byline']}</p>
    <p class="ag-lead">{t['lead']}</p>
    <div class="ag-btns"><a class="ag-btn" href="#quote">{t['cta']}</a><a class="ag-link" href="{wa}" target="_blank" rel="noopener">{t['wa_link']} &rarr;</a></div>
   </div>
   <figure class="ag-pol" style="--rot:1.5deg"><img src="{IMG_SUNSET}" alt="{t['alt_sunset']}" decoding="async" fetchpriority="high"><figcaption>{t['hero_cap']}</figcaption></figure>
  </div>
  <ul class="ag-card ag-trust">{trust}</ul>

  <div class="ag-sec"><h2 class="ag-h2">{t['how_h']}</h2>
   <ol class="ag-steps">{steps}</ol></div>

  <div class="ag-sec"><h2 class="ag-h2">{t['size_h']}</h2>
   <div class="ag-sizes">{sizes}</div>
   <div class="ag-card ag-rates"><h3>{t['rates_h']}</h3><p>{todo(t['rates'])}</p></div></div>

  <div class="ag-band"><h2 class="ag-h2">{t['case_h']}</h2>
   <div class="ag-cases">{cases}</div>
   <p class="ag-partners"><b>{t['partners_b']}</b>{t['partners']}</p></div>

  <div class="ag-sec"><h2 class="ag-h2">{t['faq_h']}</h2>
   <div class="ag-faq">{faq}</div></div>

  <div class="ag-sec"><h2 class="ag-h2">{t['q_h']}</h2>
   <div class="ag-card ag-cta" id="quote">
    <p class="ag-cta-sub">{t['q_p']}</p>
    <div class="ag-btns"><a class="ag-btn" href="{wa}" target="_blank" rel="noopener">{t['wa']}</a><a class="ag-btn alt" href="{em}">{t['em']}</a></div>
    <p class="ag-or">{t['or_']}</p>
    <div class="w-form">
     <form id="agency-quote" name="agency-quote" data-name="Agency Quote" method="get" class="ag-form" aria-label="{f['aria']}">
      <input type="hidden" name="Page" data-name="Page" value="{lang.upper()} agency page">
      <div class="ag-fields">
       <label>{f['agency']}<input type="text" name="Agency" data-name="Agency" maxlength="120" autocomplete="organization" required></label>
       <label>{f['contact']}<input type="text" name="Contact" data-name="Contact" maxlength="160" autocomplete="email" required></label>
       <label>{f['dates']}<input type="text" name="Dates" data-name="Dates" maxlength="120" placeholder="{f['ph_dates']}"></label>
       <label>{f['size']}<input type="text" name="Group size" data-name="Group size" maxlength="60" placeholder="{f['ph_size']}"></label>
       <label class="full">{f['notes']}<textarea name="Notes" data-name="Notes" maxlength="2000" placeholder="{f['ph_notes']}"></textarea></label>
      </div>
      <input type="submit" class="ag-btn" value="{f['send']}" data-wait="{f['wait']}">
     </form>
     <div class="w-form-done" tabindex="-1" role="region" aria-label="{f['aria']}"><div>{f['done']}</div></div>
     <div class="w-form-fail" tabindex="-1" role="region" aria-label="{f['aria']}"><div>{f['fail']}</div></div>
    </div>
    <p class="ag-contact">WhatsApp +1 269 267 0410 &middot; <a href="mailto:{EMAIL}">{EMAIL}</a></p>
   </div></div>
  <p class="ag-back" style="text-align:center;margin:28px 0 0"><a href="{t['back_href']}">&larr; {t['back']}</a></p>
 </div></div>
</section>
<script src="{GH}agency-page.js" defer></script>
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
        html = build(lang)
        assert "—" not in html, "no em dashes"
        (OUT / f"{slug}.html").write_text(html)
        (OUT / f"{slug}.head.html").write_text(head(lang))
        print(slug, len(html), html.count("ag-todo"), "placeholders")
