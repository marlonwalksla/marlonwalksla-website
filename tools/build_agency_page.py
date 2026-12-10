#!/usr/bin/env python3
"""Agency group tours page, v5 (Dec 10, 2026, round 4): words in Webflow, look and script on GitHub (pinned).

Pages: /travel-agency-group-tours (EN, 6b19ff4c42de3634112c6669) and /tours-para-agencias-de-viaje (ES, 6b19ff4d9968f83a0535ded0).
Each holds ONE embed (element 1a57a50a-3883-dd48-647e-cedea579fac9) with every word on the page.
Look: page-embeds/agency-page.css. Script (header button + one-question-at-a-time form): page-embeds/agency-page.js.
Both load from jsDelivr pinned to the commit in tools/agency-assets-sha.txt.

Order (Marlon, round 5, Dec 10, from a design critique): separate postcards on a sand backdrop, airmail border only on
the hero and quote cards. Hero, Groups I've guided (proof first), How we work, Group sizes, FAQ, quote form last.
Round 4 notes, still in force: hero + colored trust stickers, How we work together, Group sizes (transport text under the
header, car only for small groups of up to 6), the quote form (higher up, one question at a time with progress),
Groups I've guided, then the FAQ last as taped stickers like the Home page. Ernesto art in three places.

History: v1 copy Dec 9 (claude/agency-page-draft.md); v2 redesign brief; v3 round 2; v4 round 3; v5 round 4 (all Dec 10).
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
IMG_SUNSET = CDN + "6b1a5990dc7f815d257d950c_agency-venice-sunset-group-bright.webp"  # brightened Dec 10 (images/agency/)
IMG_HOLLY = CDN + "6b19ff51458bdbc78f277e1c_agency-guatemala-group-ovation-hollywood.webp"
IMG_PIER = CDN + "6b1a47ce4416b968c7099cfd_agency-puebla-group-santa-monica-pier.webp"
ERN_GUIDE = CDN + "6ae436f5cb91c1dbb4ea1298_Tour%20Guide%20541%20x%20800.avif"
ERN_PHOTO = CDN + "6b1a5138b95e12f6bdb885f0_ernesto-photographer-cutout.webp"  # white box removed (images/ernesto/)
ERN_POINT = CDN + "6ae4300b53389bcda1926254_Pointing%20(Left).avif"
ERN_PARTY = CDN + "6ae4300bde3b2276599704af_Celebrate.avif"
WA_NUM = "12692670410"
EMAIL = "marlonwalksla@gmail.com"

ICON = {
 "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14"/>',
 "card": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h4"/>',
 "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a5.5 5.5 0 0 1 3.5 6"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "camera": '<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
 "moon": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
 "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
 "car": '<path d="M5 16V11l2-5h10l2 5v5M3 16h18v2H3zM5 11h14"/><circle cx="7.5" cy="18.5" r="1.5"/><circle cx="16.5" cy="18.5" r="1.5"/>',
 "ride": '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
 "metro": '<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M9 21l-2-4M15 21l2-4"/><circle cx="9" cy="14" r=".7"/><circle cx="15" cy="14" r=".7"/>',
 "bus": '<path d="M4 6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v11H4z"/><path d="M4 11h16M7 17v3M17 17v3"/>',
}

T = {
 "en": dict(
  back="All tours", back_href="/los-angeles-tours",
  h1="Your bilingual LA tour guide for agency groups", byline="Marlon, Los Angeles Local",
  lead="You plan the trip, I take care of the LA days. From the airport to the last hotel drop-off, I guide your group in English or Spanish and handle what comes up on the ground, so you're not solving problems at midnight.",
  cta="Ask for a quote", wa_link="Message on WhatsApp",
  wa_msg="Hi Marlon, I'm reaching out from [agency name]. We have a group of [size] coming to LA on [dates], staying near [hotel area].",
  hero_cap="Sunset at Venice Beach",
  alt_sunset="Marlon taking a selfie with a group of 21 travelers from Guatemala on Venice Beach at sunset",
  alt_holly="Marlon taking a selfie with the group from Guatemala by the Christmas tree at Ovation Hollywood",
  alt_pier="The group from Puebla on the Santa Monica Pier at night, with the Ferris wheel lit up behind them",
  holly_cap="Hollywood, CA", pier_cap="Santa Monica Pier",
  alt_ern_guide="Ernesto the piñata donkey dressed as a tour guide", alt_ern_photo="Ernesto the piñata donkey with an instant camera",
  trust=[("Since 2023", "guiding in LA"), ("7,000+", "tourists guided"), ("4.9&#9733;", "from 525+ reviews"), ("English + Spanish", "every tour in either one")],
  how_h="How we work together",
  steps=[("Before the trip", [("map", "Itinerary review", "I check your plan against real LA drive and transit times."),
                              ("card", "Leave a deposit", "It holds your dates."),
                              ("doc", "Written agreement", "What each day covers, in writing.")]),
         ("During the trip", [("chat", "WhatsApp group messaging", "The plan goes out the night before, with updates all day."),
                              ("users", "Headcounts", "Before every van, Uber or train leaves."),
                              ("pin", "Live location", "You can see where the group is, any time.")]),
         ("After each day", [("moon", "Daily recap", "A short note each night with what we covered."),
                             ("camera", "Photos and videos", "Ready for your social media."),
                             ("receipt", "Expenses settled", "Added up and paid before the group leaves LA.")])],
  size_h="Group sizes and transport",
  size_intro="How the group gets around depends on its size. I drive small groups myself. Bigger groups ride Metro and Uber together: Metro is the most affordable way (I've taken 21 guests across LA on transit), and guests who prefer not to hike take an Uber to the next stop. TODO(Already traveling with your own bus? I ride along and guide. Keep this line?)",
  modes=dict(car="Car or van, I drive", pin="Hotel pickup and drop-off", map="Change stops on the go", ride="Rideshare", metro="Metro", bus="Bus or vans for 20+"),
  sizes=[("Small", "1 to 6 guests", ["car", "pin", "map"], "Up to 6 in my van."),
         ("Medium", "7 to 12 guests", ["ride", "metro"], "Uber for anyone who'd rather not walk."),
         ("Large", "13+ guests", ["ride", "metro", "bus"], "21 guests by Metro, nobody lost.")],
  rates_h="Rates",
  rates="Agency guiding: <b>$300 per half day</b>, <b>$500 per full day</b>. Transport, parking and tickets are billed separately, at cost. Ask for agency rates for multi-day trips.",
  q_h="Ask for a quote", q_intro="Six quick taps. I reply within a day.",
  f=dict(step="Step", back="&larr; Back", next="Next", send="Send request", wait="Sending...",
         s1="Who's asking?", s1h="Pick one.", who=[("Travel agency", "Travel agency", ""), ("Tour operator", "Tour operator", "traveling with the group"), ("Other", "Other", "")],
         s2="When is the group in LA?", s2h="Rough dates are fine.", arr="Arrival", dep="Departure", flex="Dates aren't set yet",
         s3="How many guests?", s3h="Pick the closest.", sizes=["1 to 6", "7 to 12", "13 to 20", "21+"],
         s4="Where do you want to go?", s4h="Tap all that apply.",
         places=["Hollywood Walk of Fame", "Hollywood Sign and Griffith Observatory", "Beverly Hills and Rodeo Drive", "Santa Monica Pier", "Venice Beach", "Downtown LA", "Universal Studios", "Disneyland", "Not sure yet"],
         s5="Which language?", s5h="I guide in both.", langs=[("Spanish", "Spanish"), ("English", "English"), ("Both", "Both")],
         s6="Where should I send the quote?", s6h="Last step.", name="Your name", agency="Agency name", contact="Email or WhatsApp", notes="Notes or budget",
         ph_notes="Hotel area, must-sees, budget",
         done="Thanks! I'll reply within a day.", fail="That didn't send. Please message me on WhatsApp instead.", aria="Quote request for travel agencies"),
  alt_q="Rather message me? <a href=\"{wa}\" target=\"_blank\" rel=\"noopener\">WhatsApp Marlon</a> or email <a href=\"mailto:{em}\">{em}</a>",
  case_h="Groups I've guided",
  cases=[dict(h="21 guests from Guatemala, by public transit", img="holly",
              rows=[("Group", "21 guests, ages 2 to adult. Their guide had to cancel the day they landed."),
                    ("What I handled", "LAX pickup, Metro to dinner and the hotel after a last-minute hotel change, then 12 hours by bus from Santa Monica to the Walk of Fame."),
                    ("Result", "Nobody got lost.")],
              q="TODO(Quote from Oscar goes here once he sends it.)", who="Oscar, Family Tour (Guatemala)"),
         dict(h="15 guests from Puebla, Mexico, by van and Uber", img="pier",
              rows=[("Group", "15 guests, one full day."),
                    ("What I handled", "Hotel pickup in Downtown, then Griffith Observatory, the Walk of Fame, Beverly Hills and Santa Monica by van, with Ubers for anyone who preferred not to hike."),
                    ("Result", "Every stop in one day, ending with sunset in Santa Monica.")],
              q="TODO(Quote from Ale x el Mundo goes here once they send it.)", who="Ale x el Mundo (Puebla, Mexico)")],
  guests_h="What guests say",
  guests=[("Marlon offers the tour in English and Spanish which was key for my family as some of them aren't proficient in English.", "Francisco D., GuruWalk", ""),
          ("We went with our 8 and 10-year-old children, and it was a lot of fun.", "Valeria B., Google", "translated from Spanish"),
          ("He was engaging, friendly, and perfectly paced the tour, making sure everyone felt included and comfortable.", "Nikos, GuruWalk", "")],
  partners_b="Agencies I've worked with:", partners="Family Tour (Guatemala) &middot; Ale x el Mundo (Puebla, Mexico)",
  faq_h="Good to know",
  faq=[("How far ahead should we book?", "TODO(Ideal: __ weeks ahead.) Short notice works too: the Guatemala group found me the morning they landed."),
       ("How do payment and expenses work?", "TODO(Deposit amount and payment terms. Invoice and W-9?) Transit fares, parking and tickets are billed at cost, and we settle them before the group leaves LA."),
       ("What if a flight is late or plans change?", "Plans change. If a flight is late or the hotel changes, I redo the route and tell you and the group on WhatsApp. When the Guatemala group's hotel changed the afternoon they landed, I sent a new route before they arrived."),
       ("Do you guide outside LA?", "Yes. Santa Monica and Venice are part of most trips. TODO(Malibu, Anaheim and Disneyland, Las Vegas?)"),
       ("Do you work under our agency's name?", "TODO(Yes or no: you guide as part of their team and never sell to their guests directly?)"),
       ("What if you get sick on a tour day?", "TODO(Your backup plan: who covers the group?)")],
  ask="Still have a question? <a href=\"{wa}\" target=\"_blank\" rel=\"noopener\">Message Marlon</a>"),
 "es": dict(
  back="Todos los tours", back_href="/excursiones-los-angeles",
  h1="Tu guía bilingüe en Los Ángeles para grupos de agencia", byline="Marlon, local de Los Ángeles",
  lead="Tú planeas el viaje y yo me encargo de los días en LA. Del aeropuerto a la última parada en el hotel, guío a tu grupo en español o inglés y resuelvo lo que surja aquí, para que no estés resolviendo problemas a medianoche.",
  cta="Pide una cotización", wa_link="Escríbeme por WhatsApp",
  wa_msg="Hola Marlon, te escribo de [nombre de la agencia]. Tenemos un grupo de [tamaño] que llega a LA el [fechas], con hotel cerca de [zona].",
  hero_cap="Atardecer en Venice Beach",
  alt_sunset="Marlon tomándose una selfie con un grupo de 21 viajeros de Guatemala en Venice Beach al atardecer",
  alt_holly="Marlon tomándose una selfie con el grupo de Guatemala junto al árbol de Navidad en Ovation Hollywood",
  alt_pier="El grupo de Puebla en el muelle de Santa Mónica de noche, con la rueda de la fortuna iluminada detrás",
  holly_cap="Hollywood, CA", pier_cap="Muelle de Santa Mónica",
  alt_ern_guide="Ernesto, el burrito de piñata, vestido de guía de turistas", alt_ern_photo="Ernesto, el burrito de piñata, con una cámara instantánea",
  trust=[("Desde 2023", "guiando en LA"), ("7,000+", "turistas guiados"), ("4.9&#9733;", "en 525+ reseñas"), ("Español + inglés", "cada tour en uno u otro")],
  how_h="Cómo trabajamos juntos",
  steps=[("Antes del viaje", [("map", "Revisión del itinerario", "Reviso tu plan con tiempos reales de manejo y transporte en LA."),
                              ("card", "Anticipo", "Aparta tus fechas."),
                              ("doc", "Acuerdo por escrito", "Qué cubre cada día, por escrito.")]),
         ("Durante el viaje", [("chat", "Grupo de WhatsApp", "El plan sale la noche anterior, con avisos todo el día."),
                               ("users", "Conteo", "Antes de que salga cada van, Uber o tren."),
                               ("pin", "Ubicación en vivo", "Ves dónde está el grupo cuando quieras.")]),
         ("Después de cada día", [("moon", "Resumen diario", "Una nota corta cada noche con lo que hicimos."),
                                  ("camera", "Fotos y videos", "Listos para tus redes."),
                                  ("receipt", "Gastos cerrados", "Sumados y pagados antes de que el grupo salga de LA.")])],
  size_h="Tamaño del grupo y transporte",
  size_intro="Cómo se mueve el grupo depende de su tamaño. A los grupos pequeños los llevo yo. Los grupos más grandes van juntos en Metro y Uber: el Metro es la opción más económica (he movido a 21 personas por LA en transporte público), y quien prefiera no subir caminando se va en Uber a la siguiente parada. TODO(¿Ya viajan con su propio autobús? Me subo y los guío. ¿Dejamos esta línea?)",
  modes=dict(car="Carro o van, yo manejo", pin="Recogida y regreso al hotel", map="Cambiamos paradas sobre la marcha", ride="Uber", metro="Metro", bus="Autobús o vans para 20+"),
  sizes=[("Pequeño", "1 a 6 personas", ["car", "pin", "map"], "Hasta 6 en mi van."),
         ("Mediano", "7 a 12 personas", ["ride", "metro"], "Uber para quien prefiera no caminar."),
         ("Grande", "13+ personas", ["ride", "metro", "bus"], "21 personas en Metro, nadie se perdió.")],
  rates_h="Tarifas",
  rates="Servicio para agencias: <b>$300 por medio día</b>, <b>$500 por día completo</b>. Transporte, estacionamiento y entradas se cobran aparte, al costo. Pide tarifas de agencia para viajes de varios días.",
  q_h="Pide una cotización", q_intro="Seis toques rápidos. Te respondo en un día.",
  f=dict(step="Paso", back="&larr; Atrás", next="Siguiente", send="Enviar", wait="Enviando...",
         s1="¿Quién pregunta?", s1h="Elige una.", who=[("Agencia de viajes", "Travel agency", ""), ("Operador turístico", "Tour operator", "viaja con el grupo"), ("Otro", "Other", "")],
         s2="¿Cuándo está el grupo en LA?", s2h="Fechas aproximadas están bien.", arr="Llegada", dep="Salida", flex="Aún no hay fechas",
         s3="¿Cuántas personas?", s3h="Elige la más cercana.", sizes=["1 a 6", "7 a 12", "13 a 20", "21+"],
         s4="¿A dónde quieren ir?", s4h="Toca todas las que apliquen.",
         places=["Paseo de la Fama", "Letrero de Hollywood y Observatorio Griffith", "Beverly Hills y Rodeo Drive", "Muelle de Santa Mónica", "Venice Beach", "Centro de LA", "Universal Studios", "Disneyland", "Aún no sé"],
         s5="¿En qué idioma?", s5h="Guío en los dos.", langs=[("Español", "Spanish"), ("Inglés", "English"), ("Los dos", "Both")],
         s6="¿A dónde te mando la cotización?", s6h="Último paso.", name="Tu nombre", agency="Nombre de la agencia", contact="Correo o WhatsApp", notes="Notas o presupuesto",
         ph_notes="Zona del hotel, lugares clave, presupuesto",
         done="¡Gracias! Te respondo en un día.", fail="No se envió. Escríbeme por WhatsApp, por favor.", aria="Solicitud de cotización para agencias"),
  alt_q="¿Prefieres escribirme? <a href=\"{wa}\" target=\"_blank\" rel=\"noopener\">WhatsApp</a> o correo a <a href=\"mailto:{em}\">{em}</a>",
  case_h="Grupos que he guiado",
  cases=[dict(h="21 viajeros de Guatemala, en transporte público", img="holly",
              rows=[("Grupo", "21 personas, de 2 años a adultos. Su guía tuvo que cancelar el día que llegaron."),
                    ("Lo que resolví", "Recogida en LAX, Metro a cenar y al hotel tras un cambio de hotel de última hora, y luego 12 horas en autobús de Santa Mónica al Paseo de la Fama."),
                    ("Resultado", "Nadie se perdió.")],
              q="TODO(Aquí va la frase de Oscar cuando la mande.)", who="Oscar, Family Tour (Guatemala)"),
         dict(h="15 viajeros de Puebla, México, en van y Uber", img="pier",
              rows=[("Grupo", "15 personas, un día completo."),
                    ("Lo que resolví", "Recogida en el hotel en Downtown, y luego Observatorio Griffith, Paseo de la Fama, Beverly Hills y Santa Mónica en van, con Ubers para quien prefería no subir caminando."),
                    ("Resultado", "Todas las paradas en un día, cerrando con el atardecer en Santa Mónica.")],
              q="TODO(Aquí va la frase de Ale x el Mundo cuando la mande.)", who="Ale x el Mundo (Puebla, México)")],
  guests_h="Lo que dicen los viajeros",
  guests=[("Marlon ofrece el tour en inglés y español, y eso fue clave para mi familia, porque algunos no dominan el inglés.", "Francisco D., GuruWalk", "traducido del inglés"),
          ("Fuimos con nuestros hijos de 8 y 10 años y fue muy divertido.", "Valeria B., Google", ""),
          ("Fue ameno, amable y llevó el tour a buen ritmo, asegurándose de que todos se sintieran incluidos y cómodos.", "Nikos, GuruWalk", "traducido del inglés")],
  partners_b="Agencias con las que he trabajado:", partners="Family Tour (Guatemala) &middot; Ale x el Mundo (Puebla, México)",
  faq_h="Bueno saber",
  faq=[("¿Con cuánto tiempo hay que reservar?", "TODO(Ideal: __ semanas antes.) También funciona con poco aviso: el grupo de Guatemala me encontró la mañana en que llegó."),
       ("¿Cómo funcionan el pago y los gastos?", "TODO(Monto del anticipo y forma de pago. ¿Factura y W-9?) Pasajes, estacionamiento y entradas se cobran al costo, y los cerramos antes de que el grupo salga de LA."),
       ("¿Qué pasa si el vuelo se retrasa o cambia el plan?", "Los planes cambian. Si el vuelo se retrasa o cambia el hotel, rehago la ruta y les aviso a ti y al grupo por WhatsApp. Cuando el hotel del grupo de Guatemala cambió la tarde en que llegaron, mandé la nueva ruta antes de que llegaran."),
       ("¿Guías fuera de LA?", "Sí. Santa Mónica y Venice son parte de casi todos los viajes. TODO(¿Malibu, Anaheim y Disneyland, Las Vegas?)"),
       ("¿Trabajas bajo el nombre de nuestra agencia?", "TODO(Sí o no: guías como parte de su equipo y nunca les vendes directo a sus clientes?)"),
       ("¿Qué pasa si te enfermas un día de tour?", "TODO(Tu plan de respaldo: ¿quién cubre al grupo?)")],
  ask="¿Tienes otra pregunta? <a href=\"{wa}\" target=\"_blank\" rel=\"noopener\">Escríbele a Marlon</a>"),
}


def todo(s):
    return re.sub(r"TODO\(([^)]*)\)", r'<span class="ag-todo">\1</span>', s)


def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'


def choice(label, value, sub="", check=False):
    return (f'<button type="button" class="ag-choice" aria-pressed="false" data-v="{value}">'
            + ('<span class="ck" aria-hidden="true"></span>' if check else "")
            + f'<span>{label}' + (f'<small>{sub}</small>' if sub else "") + '</span></button>')


def form(t, lang):
    f = t["f"]
    s1 = "".join(choice(lbl, v, sub) for lbl, v, sub in f["who"])
    s3 = "".join(choice(x, x) for x in f["sizes"])
    s4 = "".join(choice(x, x, check=True) for x in f["places"])
    s5 = "".join(choice(lbl, v) for lbl, v in f["langs"])
    return f"""<div class="w-form">
     <form id="agency-quote" name="agency-quote" data-name="Agency Quote" method="get" class="ag-form" aria-label="{f['aria']}" novalidate>
      <input type="hidden" name="Page" data-name="Page" value="{lang.upper()} agency page">
      <input type="hidden" name="Type" data-name="Type" value="">
      <input type="hidden" name="Group size" data-name="Group size" value="">
      <input type="hidden" name="Places" data-name="Places" value="">
      <input type="hidden" name="Language" data-name="Language" value="">
      <div class="ag-prog" aria-hidden="true"><span>{f['step']} <span class="ag-prog-n">1</span></span><div class="ag-prog-bar"><i></i></div></div>
      <fieldset class="ag-step" data-need="pick" data-field="Type"><legend>{f['s1']}</legend><p class="ag-hint">{f['s1h']}</p>
       <div class="ag-choices big" data-field="Type" data-auto>{s1}</div></fieldset>
      <fieldset class="ag-step" hidden><legend>{f['s2']}</legend><p class="ag-hint">{f['s2h']}</p>
       <div class="ag-fields"><label>{f['arr']}<input type="date" name="Arrival" data-name="Arrival"></label><label>{f['dep']}<input type="date" name="Departure" data-name="Departure"></label>
       <label class="full ag-check"><input type="checkbox" name="Dates not set" data-name="Dates not set" data-flex> {f['flex']}</label></div></fieldset>
      <fieldset class="ag-step" hidden data-need="pick" data-field="Group size"><legend>{f['s3']}</legend><p class="ag-hint">{f['s3h']}</p>
       <div class="ag-choices" data-field="Group size" data-auto>{s3}</div></fieldset>
      <fieldset class="ag-step" hidden><legend>{f['s4']}</legend><p class="ag-hint">{f['s4h']}</p>
       <div class="ag-choices" data-field="Places" data-multi>{s4}</div></fieldset>
      <fieldset class="ag-step" hidden data-need="pick" data-field="Language"><legend>{f['s5']}</legend><p class="ag-hint">{f['s5h']}</p>
       <div class="ag-choices" data-field="Language" data-auto>{s5}</div></fieldset>
      <fieldset class="ag-step" hidden data-need="contact"><legend>{f['s6']}</legend><p class="ag-hint">{f['s6h']}</p>
       <div class="ag-fields">
        <label>{f['name']}<input type="text" name="Name" data-name="Name" maxlength="120" autocomplete="name"></label>
        <label>{f['agency']}<input type="text" name="Agency" data-name="Agency" maxlength="120" autocomplete="organization"></label>
        <label class="full">{f['contact']}<input type="text" name="Contact" data-name="Contact" maxlength="160" autocomplete="email"></label>
        <label class="full">{f['notes']}<textarea name="Notes" data-name="Notes" maxlength="2000" placeholder="{f['ph_notes']}"></textarea></label>
       </div></fieldset>
      <p class="ag-err" role="alert"></p>
      <div class="ag-nav"><button type="button" class="ag-link" data-back>{f['back']}</button><button type="button" class="ag-btn" data-next>{f['next']}</button><input type="submit" class="ag-btn" data-send value="{f['send']}" data-wait="{f['wait']}" hidden></div>
     </form>
     <div class="w-form-done" tabindex="-1" role="region" aria-label="{f['aria']}"><img src="{ERN_PARTY}" alt="" width="266" height="400" loading="lazy"><div>{f['done']}</div></div>
     <div class="w-form-fail" tabindex="-1" role="region" aria-label="{f['aria']}"><div>{f['fail']}</div></div>
    </div>"""


def build(lang):
    t = T[lang]
    wa = f"https://wa.me/{WA_NUM}?text=" + quote(t["wa_msg"])
    trust = "".join(f'<li class="ag-stk"><b>{a}</b><span>{todo(b)}</span></li>' for a, b in t["trust"])
    steps = "".join(
        f'<li class="ag-stk"><h3>{h}</h3><ul class="ag-items">'
        + "".join(f"<li>{icon(i)}<span><b>{b}</b>{x}</span></li>" for i, b, x in items) + "</ul></li>"
        for h, items in t["steps"])
    sizes = "".join(
        f'<div class="ag-stk ag-size"><div class="ag-size-top"><h3>{h}</h3><span class="ag-pill">{p}</span></div><ul class="ag-modes">'
        + "".join(f'<li>{icon(m)}{t["modes"][m]}</li>' for m in ms) + f'</ul><p class="ag-note">{note}</p></div>'
        for h, p, ms, note in t["sizes"])
    imgs = {"holly": (IMG_HOLLY, t["alt_holly"], t["holly_cap"], "-1.5deg"), "pier": (IMG_PIER, t["alt_pier"], t["pier_cap"], "1.2deg")}
    cases = ""
    for c in t["cases"]:
        src, alt, cap, rot = imgs[c["img"]]
        cases += (f'<article class="ag-stk ag-case"><figure class="ag-pol" style="--rot:{rot}"><img src="{src}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'
                  f'<h3>{c["h"]}</h3><dl class="ag-facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["rows"]) + "</dl>"
                  f'<figure class="ag-quote"><blockquote>{todo(c["q"])}</blockquote><figcaption>{c["who"]}</figcaption></figure></article>')
    guests = "".join(f'<figure class="ag-stk ag-gq"><blockquote>&ldquo;{q}&rdquo;</blockquote><figcaption>{w}' + (f' <small>({n})</small>' if n else "") + "</figcaption></figure>" for q, w, n in t["guests"])
    faq = "".join(f'<details class="ag-stk"><summary>{q}</summary><p>{todo(a)}</p></details>' for q, a in t["faq"])
    return f"""<!-- Agency group tours page v7 ({lang}). Words live here; look + script: page-embeds/agency-page.css/.js @ {SHA[:7]}. Built by tools/build_agency_page.py (Dec 10, 2026). -->
<link rel="stylesheet" href="{GH}agency-page.css">
<section class="ag" id="agency" data-en="{EN}" data-es="{ES}" lang="{lang}">
 <div class="ag-card air"><div class="ag-in">
  <div class="ag-hero">
   <div>
    <h1 class="ag-h1">{t['h1']}</h1>
    <p class="ag-byline">{t['byline']}</p>
    <p class="ag-lead">{t['lead']}</p>
    <div class="ag-btns"><a class="ag-btn" href="#quote">{t['cta']}</a><a class="ag-btn alt" href="{wa}" target="_blank" rel="noopener">{t['wa_link']}</a></div>
   </div>
   <figure class="ag-pol" style="--rot:1.5deg"><img src="{IMG_SUNSET}" alt="{t['alt_sunset']}" decoding="async" fetchpriority="high"><figcaption>{t['hero_cap']}</figcaption></figure>
  </div>
  <ul class="ag-trust">{trust}</ul>
 </div></div>

 <div class="ag-card kraft">
  <div class="ag-h2wrap"><h2 class="ag-h2">{t['case_h']}</h2><img class="ag-ern" src="{ERN_PHOTO}" alt="{t['alt_ern_photo']}" width="374" height="800" loading="lazy"></div>
  <div class="ag-cases">{cases}</div>
  <h3 class="ag-h3c">{t['guests_h']}</h3>
  <div class="ag-guests">{guests}</div>
  <p class="ag-partners"><b>{t['partners_b']}</b>{t['partners']}</p></div>

 <div class="ag-card sage">
  <div class="ag-h2wrap"><img class="ag-ern" src="{ERN_GUIDE}" alt="{t['alt_ern_guide']}" width="541" height="800" loading="lazy"><h2 class="ag-h2">{t['how_h']}</h2></div>
  <ol class="ag-steps">{steps}</ol></div>

 <div class="ag-card cream"><h2 class="ag-h2">{t['size_h']}</h2>
  <p class="ag-intro">{todo(t['size_intro'])}</p>
  <div class="ag-sizes">{sizes}</div>
  <div class="ag-stk ag-rates"><h3>{t['rates_h']}</h3><p>{t['rates']}</p></div></div>

 <div class="ag-card sage"><h2 class="ag-h2">{t['faq_h']}</h2>
  <div class="ag-faq">{faq}</div></div>

 <div class="ag-card air" id="quote"><div class="ag-in">
  <h2 class="ag-h2">{t['q_h']}</h2>
  <p class="ag-intro">{t['q_intro']}</p>
  <div class="ag-qwrap"><div class="ag-stk ag-form-card">
   {form(t, lang)}
  </div><img class="ag-ern" src="{ERN_POINT}" alt="" width="400" height="400" loading="lazy"></div>
  <p class="ag-alt">{t['alt_q'].format(wa=wa, em=EMAIL)}</p>
 </div></div>

 <p class="ag-foot"><a href="{t['back_href']}">&larr; {t['back']}</a></p>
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
