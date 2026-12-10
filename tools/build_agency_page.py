#!/usr/bin/env python3
"""Agency group tours page, v2 redesign (Dec 10, 2026): words in Webflow, look and script on GitHub (pinned).

Pages: /travel-agency-group-tours (EN, 6b19ff4c42de3634112c6669) and /tours-para-agencias-de-viaje (ES, 6b19ff4d9968f83a0535ded0).
Each holds ONE embed (element 1a57a50a-3883-dd48-647e-cedea579fac9) with every word on the page.
Look: page-embeds/agency-page.css; header button swap ("Ask for a quote"): page-embeds/agency-page.js.
Both load from jsDelivr pinned to the commit in tools/agency-assets-sha.txt.

v2 follows Marlon's redesign brief (Dec 10): hero + trust strip, How we work together (3 steps), Group sizes, transport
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
}

T = {
 "en": dict(
  back="All tours", back_href="/los-angeles-tours",
  eye="For travel agencies and tour operators",
  h1="Your local guide in Los Angeles, for travel agencies and tour operators",
  lead="You plan the trip. I make the LA days work: I review your plan, guide the group in English or Spanish, and send you updates and photos from the ground.",
  cta="Ask for a quote", wa_link="Message on WhatsApp",
  wa_msg="Hi Marlon, I'm reaching out from [agency name]. We have a group of [size] coming to LA on [dates], staying near [hotel area].",
  alt_sunset="Marlon taking a selfie with a group of 21 travelers from Guatemala on Santa Monica beach at sunset",
  alt_holly="Marlon taking a selfie with the group from Guatemala by the Christmas tree at Ovation Hollywood",
  trust=[("English and Spanish", "Every tour fully in either one"),
         ("Guiding in LA since 2023", "Free, private and group tours"),
         ("4.9&#9733; from 525+ reviews", "Google and tour platforms"),
         ("Easy to pay", "Card, PayPal, Revolut or cash. TODO(Invoice and W-9?)")],
  how_eye="How it works", how_h="How we work together",
  steps=[("Itinerary check", [("map", "Send me your itinerary.", "I check it with real drive and transit times and opening hours."),
                              ("clock", "Real times.", "Cross town by bus with a group and it takes about 2 hours."),
                              ("sun", "Daylight.", "In December the sun sets around 4:45 pm, so the beach comes before Hollywood.")]),
         ("On the ground", [("chat", "Night before:", "the group gets the plan on WhatsApp."),
                            ("users", "Headcounts:", "I count everyone before the bus doors close."),
                            ("pin", "Meeting points:", "set before any free time, so nobody wanders off.")]),
         ("Live updates and wrap-up", [("camera", "Live updates:", "photos and videos for your social media during the day."),
                                       ("moon", "Every night:", "a short recap of what we covered."),
                                       ("receipt", "Expenses:", "settled before the group leaves LA.")])],
  size_eye="Group sizes", size_h="Group sizes, transport and rates",
  sizes=[("Small groups", "1 to 9 guests", "1 to 4: I drive. 5 to 9: TODO(private van or coordinated Ubers?)"),
         ("Medium groups", "10 to 15 guests", "Van and Ubers. Guests who prefer not to hike take an Uber to the next stop."),
         ("Large groups", "16+ guests", "Metro and buses, the most affordable way (I've taken 21 guests across LA on transit). Or a chartered bus or a couple of vans.")],
  rates_h="Rates and minimums",
  rates="Agency guiding starts at TODO($___ per half day) and TODO($___ per full day). Transport, parking and tickets are billed separately, at cost. Ask for agency rates for multi-day trips.",
  case_eye="Recent groups", case_h="Groups I've guided",
  cases=[dict(h="21 guests from Guatemala", pills=["21 guests", "Last-minute", "Public transit", "Nobody got lost"], img=True,
              p="Their guide had to cancel on arrival day, and the agency found me that morning. I met 21 guests at LAX, kids from 2 to adults, and got everyone to dinner and their hotel by Metro, even after a last-minute hotel change. The next day was 12 hours on buses, from Santa Monica to the Walk of Fame. Nobody got lost.",
              q="TODO(Quote from Oscar goes here once he sends it.)", who="Oscar, Family Tour (Guatemala)"),
         dict(h="15 guests from Puebla, Mexico", pills=["15 guests", "Van + Uber", "One day", "Griffith to Venice"], img=False,
              slot="TODO(Puebla group photo goes here)",
              p="One day by van, with Ubers for anyone who preferred not to hike. Hotel pickup in Downtown, the hike up to Griffith Observatory, the Walk of Fame and lunch, Beverly Hills and Rodeo Drive, then sunset at Santa Monica and a walk to Venice Beach.",
              q="TODO(Quote from Ale x el Mundo goes here once they send it.)", who="Ale x el Mundo (Puebla, Mexico)")],
  partners_b="Agencies I've worked with:", partners="Family Tour (Guatemala) &middot; Ale x el Mundo (Puebla, Mexico)",
  faq_eye="Agency FAQ", faq_h="Good to know",
  faq=[("How far ahead should we book?", "TODO(Ideal: __ weeks ahead.) Short notice works too: the Guatemala group found me the morning they landed."),
       ("How do payment and expenses work?", "TODO(Deposit and payment terms.) Transit fares, parking and tickets are billed at cost, and we settle them before the group leaves LA."),
       ("What if a flight is late or plans change?", "Plans change. If a flight is late or the hotel changes, I redo the route and tell you and the group on WhatsApp. When the Guatemala group's hotel changed the afternoon they landed, I sent a new route before they arrived."),
       ("Do you guide outside LA?", "Yes. Santa Monica and Venice are part of most trips. TODO(Malibu, Anaheim and Disneyland, Las Vegas?)")],
  q_eye="Quote", q_h="Ask for a quote", q_p="Tell me your dates, group size, hotel and budget. I reply within a day.",
  wa="WhatsApp Marlon", em="Email Marlon", em_subj="Group quote for Los Angeles", or_="Or send the details here:",
  f=dict(agency="Agency name", contact="Your email or WhatsApp", dates="Dates", size="Group size", notes="Notes or budget",
         ph_dates="March 12 to 15", ph_size="18 guests", ph_notes="Hotel area, must-sees, budget", send="Send request", wait="Sending...",
         done="Thanks! I'll reply within a day. Ernesto says hi.", fail="That didn't send. Please message me on WhatsApp instead.",
         aria="Quote request for travel agencies")),
 "es": dict(
  back="Todos los tours", back_href="/excursiones-los-angeles",
  eye="Para agencias de viaje y operadores",
  h1="Tu guía local en Los Ángeles, para agencias de viaje y operadores",
  lead="Tú planeas el viaje. Yo hago que los días en LA funcionen: reviso tu plan, guío al grupo en español o inglés y te mando avisos y fotos desde aquí.",
  cta="Pide una cotización", wa_link="Escríbeme por WhatsApp",
  wa_msg="Hola Marlon, te escribo de [nombre de la agencia]. Tenemos un grupo de [tamaño] que llega a LA el [fechas], con hotel cerca de [zona].",
  alt_sunset="Marlon tomándose una selfie con un grupo de 21 viajeros de Guatemala en la playa de Santa Mónica al atardecer",
  alt_holly="Marlon tomándose una selfie con el grupo de Guatemala junto al árbol de Navidad en Ovation Hollywood",
  trust=[("Español e inglés", "Cada tour completo en uno u otro"),
         ("Guía en LA desde 2023", "Tours gratis, privados y de grupo"),
         ("4.9&#9733; en 525+ reseñas", "Google y plataformas de tours"),
         ("Fácil de pagar", "Tarjeta, PayPal, Revolut o efectivo. TODO(¿Factura y W-9?)")],
  how_eye="Cómo funciona", how_h="Cómo trabajamos juntos",
  steps=[("Reviso el itinerario", [("map", "Mándame tu itinerario.", "Lo reviso con tiempos reales de manejo y transporte, y los horarios."),
                                   ("clock", "Tiempos reales.", "Cruzar la ciudad en autobús con un grupo toma unas 2 horas."),
                                   ("sun", "Luz del día.", "En diciembre el sol se pone como a las 4:45 pm, así que la playa va antes que Hollywood.")]),
         ("En el día", [("chat", "La noche anterior:", "el grupo recibe el plan por WhatsApp."),
                        ("users", "Conteo:", "cuento a todos antes de que se cierren las puertas del autobús."),
                        ("pin", "Puntos de encuentro:", "los pongo antes de cada tiempo libre, para que nadie se pierda.")]),
         ("Avisos y cierre", [("camera", "Avisos en vivo:", "fotos y videos para tus redes durante el día."),
                              ("moon", "Cada noche:", "un resumen corto de lo que hicimos."),
                              ("receipt", "Gastos:", "los cerramos antes de que el grupo salga de LA.")])],
  size_eye="Tamaño del grupo", size_h="Tamaño del grupo, transporte y tarifas",
  sizes=[("Grupos pequeños", "1 a 9 personas", "1 a 4: yo manejo. 5 a 9: TODO(¿van privada o Ubers coordinados?)"),
         ("Grupos medianos", "10 a 15 personas", "Van y Ubers. Quien prefiera no subir caminando, se va en Uber a la siguiente parada."),
         ("Grupos grandes", "16+ personas", "Metro y autobús, la opción más económica (he movido a 21 personas por LA en transporte público). O un autobús rentado o un par de vans.")],
  rates_h="Tarifas y mínimos",
  rates="El servicio para agencias empieza en TODO($___ por medio día) y TODO($___ por día completo). Transporte, estacionamiento y entradas se cobran aparte, al costo. Pide tarifas de agencia para viajes de varios días.",
  case_eye="Grupos recientes", case_h="Grupos que he guiado",
  cases=[dict(h="21 viajeros de Guatemala", pills=["21 personas", "Último minuto", "Transporte público", "Nadie se perdió"], img=True,
              p="Su guía tuvo que cancelar el día de la llegada y la agencia me encontró esa misma mañana. Recibí a 21 personas en LAX, de 2 años a adultos, y los llevé en Metro a cenar y a su hotel, aunque el hotel cambió a última hora. Al día siguiente fueron 12 horas en autobús, de Santa Mónica al Paseo de la Fama. Nadie se perdió.",
              q="TODO(Aquí va la frase de Oscar cuando la mande.)", who="Oscar, Family Tour (Guatemala)"),
         dict(h="15 viajeros de Puebla, México", pills=["15 personas", "Van + Uber", "Un día", "De Griffith a Venice"], img=False,
              slot="TODO(Aquí va la foto del grupo de Puebla)",
              p="Un día en van, con Ubers para quien prefería no subir caminando. Salida del hotel en Downtown, subida al Observatorio Griffith, Paseo de la Fama y comida, Beverly Hills y Rodeo Drive, y el atardecer en Santa Mónica con caminata a Venice.",
              q="TODO(Aquí va la frase de Ale x el Mundo cuando la mande.)", who="Ale x el Mundo (Puebla, México)")],
  partners_b="Agencias con las que he trabajado:", partners="Family Tour (Guatemala) &middot; Ale x el Mundo (Puebla, México)",
  faq_eye="Preguntas de agencias", faq_h="Bueno saber",
  faq=[("¿Con cuánto tiempo hay que reservar?", "TODO(Ideal: __ semanas antes.) También funciona con poco aviso: el grupo de Guatemala me encontró la mañana en que llegó."),
       ("¿Cómo funcionan el pago y los gastos?", "TODO(Anticipo y forma de pago.) Pasajes, estacionamiento y entradas se cobran al costo, y los cerramos antes de que el grupo salga de LA."),
       ("¿Qué pasa si el vuelo se retrasa o cambia el plan?", "Los planes cambian. Si el vuelo se retrasa o cambia el hotel, rehago la ruta y les aviso a ti y al grupo por WhatsApp. Cuando el hotel del grupo de Guatemala cambió la tarde en que llegaron, mandé la nueva ruta antes de que aterrizaran."),
       ("¿Guías fuera de LA?", "Sí. Santa Mónica y Venice son parte de casi todos los viajes. TODO(¿Malibu, Anaheim y Disneyland, Las Vegas?)")],
  q_eye="Cotización", q_h="Pide una cotización", q_p="Cuéntame fechas, tamaño del grupo, hotel y presupuesto. Te respondo en un día.",
  wa="WhatsApp", em="Correo", em_subj="Cotización de grupo en Los Ángeles", or_="O manda los datos aquí:",
  f=dict(agency="Nombre de la agencia", contact="Tu correo o WhatsApp", dates="Fechas", size="Tamaño del grupo", notes="Notas o presupuesto",
         ph_dates="12 al 15 de marzo", ph_size="18 personas", ph_notes="Zona del hotel, lugares clave, presupuesto", send="Enviar", wait="Enviando...",
         done="¡Gracias! Te respondo en un día. Ernesto te manda saludos.", fail="No se envió. Escríbeme por WhatsApp, por favor.",
         aria="Solicitud de cotización para agencias")),
}


def todo(s):
    return re.sub(r"TODO\(([^)]*)\)", r'<span class="ag-todo">\1</span>', s)


def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'


def build(lang):
    t = T[lang]
    wa = f"https://wa.me/{WA_NUM}?text=" + quote(t["wa_msg"])
    em = f"mailto:{EMAIL}?subject=" + quote(t["em_subj"])
    trust = "".join(f"<li><b>{a}</b>{todo(b)}</li>" for a, b in t["trust"])
    steps = "".join(
        f'<li class="ag-card"><h3>{h}</h3><ul class="ag-items">'
        + "".join(f"<li>{icon(i)}<span><b>{b}</b> {s}</span></li>" for i, b, s in items) + "</ul></li>"
        for h, items in t["steps"])
    sizes = "".join(f'<div class="ag-card ag-size"><span class="ag-pill">{p}</span><h3>{h}</h3><p>{todo(x)}</p></div>' for h, p, x in t["sizes"])
    cases = ""
    for c in t["cases"]:
        media = (f'<figure class="ag-ph"><img src="{IMG_HOLLY}" alt="{t["alt_holly"]}" loading="lazy" decoding="async"></figure>' if c["img"]
                 else f'<div class="ag-ph"><div class="ag-slot">{todo(c["slot"]).replace("ag-todo", "ag-todo-in")}</div></div>')
        pills = "".join(f'<span class="ag-pill">{p}</span>' for p in c["pills"])
        cases += (f'<article class="ag-card ag-case">{media}<div class="ag-pills">{pills}</div><h3>{c["h"]}</h3><p>{c["p"]}</p>'
                  f'<figure class="ag-quote"><blockquote>{todo(c["q"])}</blockquote><figcaption>{c["who"]}</figcaption></figure></article>')
    faq = "".join(f'<details class="ag-card"><summary>{q}</summary><p>{todo(a)}</p></details>' for q, a in t["faq"])
    f = t["f"]
    return f"""<!-- Agency group tours page v2 ({lang}). Words live here; look + header button: page-embeds/agency-page.css/.js @ {SHA[:7]}. Built by tools/build_agency_page.py (Dec 10, 2026). -->
<link rel="stylesheet" href="{GH}agency-page.css">
<section class="ag" id="agency" data-en="{EN}" data-es="{ES}" lang="{lang}">
 <div class="ag-env"><div class="ag-in">
  <p class="ag-back"><a href="{t['back_href']}">&larr; {t['back']}</a></p>
  <div class="ag-hero">
   <div>
    <span class="ag-eye">{t['eye']}</span>
    <h1 class="ag-h1">{t['h1']}</h1>
    <p class="ag-lead">{t['lead']}</p>
    <div class="ag-btns"><a class="ag-btn" href="#quote">{t['cta']}</a><a class="ag-link" href="{wa}" target="_blank" rel="noopener">{t['wa_link']} &rarr;</a></div>
   </div>
   <figure class="ag-ph"><img src="{IMG_SUNSET}" alt="{t['alt_sunset']}" decoding="async" fetchpriority="high"></figure>
  </div>
  <ul class="ag-card ag-trust">{trust}</ul>

  <div class="ag-sec"><span class="ag-eye">{t['how_eye']}</span><h2 class="ag-h2">{t['how_h']}</h2>
   <ol class="ag-steps">{steps}</ol></div>

  <div class="ag-sec"><span class="ag-eye">{t['size_eye']}</span><h2 class="ag-h2">{t['size_h']}</h2>
   <div class="ag-sizes">{sizes}</div>
   <div class="ag-card ag-rates"><h3>{t['rates_h']}</h3><p>{todo(t['rates'])}</p></div></div>

  <div class="ag-band"><span class="ag-eye">{t['case_eye']}</span><h2 class="ag-h2">{t['case_h']}</h2>
   <div class="ag-cases">{cases}</div>
   <p class="ag-partners"><b>{t['partners_b']}</b>{t['partners']}</p></div>

  <div class="ag-sec"><span class="ag-eye">{t['faq_eye']}</span><h2 class="ag-h2">{t['faq_h']}</h2>
   <div class="ag-faq">{faq}</div></div>

  <div class="ag-sec"><span class="ag-eye">{t['q_eye']}</span><h2 class="ag-h2">{t['q_h']}</h2>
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
       <label>{f['size']}<input type="text" name="Group size" data-name="Group size" maxlength="60" inputmode="text" placeholder="{f['ph_size']}"></label>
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
