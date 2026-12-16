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
IMG_SUNSET = CDN + "6b1cb6c7b21f54c89ce11f35_agency-venice-sunset-800x480.webp"  # Dec 12 round 3: tighter crop, 800x480 (5:3), 36 KB (images/agency/)
ERN_EXPLORER = CDN + "6b1cbb3302632ba37dcc29b2_ernesto-santa-monica-204.avif"  # Santa Monica Ernesto, resized from the Library asset 6ae4300b9212a0209aa9528b (319x400) to 204x256
ERN_POINT_R = CDN + "6ae4300b0f4f05b22191d294_Pointing%20(Right).avif"  # Pointing (Right), 283x400, for Good to know
IMG_HOLLY = CDN + "6b1cacd6839fbf4bb4b647e8_agency-guatemala-hollywood-640.webp"  # Dec 12: 640x480
IMG_PIER = CDN + "6b1cacd65d7c865cae325304_agency-puebla-pier-640.webp"  # Dec 12: 640x480
ERN_GUIDE = CDN + "6ae436f5cb91c1dbb4ea1298_Tour%20Guide%20541%20x%20800.avif"
ERN_PHOTO = CDN + "6b1ca03c87c2404e1b9a2f15_ernesto-camera-184.webp"  # Dec 12: same file as Home Camera Ernesto, 184x394
ERN_POINT = CDN + "6ae4300b53389bcda1926254_Pointing%20(Left).avif"
BANNER = CDN + "6b1ca03bfaaf7380cc267c43_papel-picado-110.webp"  # Dec 12: same file as Home banner, 498x110
ERN_PARTY = CDN + "6ae4300bde3b2276599704af_Celebrate.avif"
ERN_GUIDE = CDN + "6ae436f5cb91c1dbb4ea1298_Tour%20Guide%20541%20x%20800.avif"
WA_NUM = "12692670410"
EMAIL = "marlonwalksla@gmail.com"

ICON = {
 "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14"/>',
 "card": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h4"/>',
 "doc": '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a5.5 5.5 0 0 1 3.5 6"/>',
 "couple": '<circle cx="8" cy="7" r="3"/><circle cx="16" cy="7" r="3"/><path d="M2.5 20a5.5 5.5 0 0 1 11 0M10.5 20a5.5 5.5 0 0 1 11 0"/>',
 "family": '<circle cx="7" cy="6" r="2.6"/><circle cx="17" cy="6" r="2.6"/><circle cx="12" cy="12" r="2"/><path d="M2.5 20v-3a4.5 4.5 0 0 1 9 0M12.5 20v-3a4.5 4.5 0 0 1 9 0M9.5 20a2.5 2.5 0 0 1 5 0"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "wa": '<path d="M3.6 20.4l1.2-4.1A8.4 8.4 0 1 1 8 19.3z"/><path stroke="none" fill="currentColor" d="M9.3 7.4c.3-.3.8-.2 1 .2l.8 1.7c.1.3.1.6-.1.8l-.6.7c.5 1.1 1.4 2 2.5 2.5l.7-.6c.2-.2.5-.2.8-.1l1.7.8c.4.2.5.7.2 1l-.7.8c-.5.5-1.3.7-2 .4-2.2-.9-3.9-2.6-4.8-4.8-.3-.7-.1-1.5.4-2z"/>',
  "food": '<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 21V3c-2 1-3 3.5-3 7h3"/>',
 "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.5"/>',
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
  h1="You sold them Los Angeles. I help you deliver it.", byline="Marlon, Los Angeles Local",
  lead="Your guests paid for a trip and trust your name on it. I'm Marlon, your local guide on the ground in English or Spanish, from airport pickup to hotel drop-off, so every promise in your itinerary holds, and then some.",
  side_h="Planning LA from far away is hard", side_p="You sell the trip. Your guests judge it by how each day feels.",
  side=[("Every price comes with a promise.", "Guests expect a certain level of care for what they paid, whatever the budget."),
        ("LA is bigger than the map.", "Traffic, distances and early sunsets break plans made from home. Crossing town by bus with a group can take 2 hours."),
        ("You can't be there.", "You are in another country, and your name rides on every hour of the trip."),
        ("Plans change.", "Late flights, hotel changes, a guide who cancels. Someone has to fix it right then."),
        ("Kids and grandparents in one group.", "Different ages, different paces, and everyone needs to enjoy the day.")],
  help_h="I help you keep every promise", help_hand="Every problem, handled",
  help=[("When they spend big.", "Van with hotel pickup, the best views at the right hour, and meals worth the stop. They feel the care they paid for."),
        ("When every dollar counts.", "Metro and rideshare instead of a charter bus, and food spots that feed a group well for less. Transport, parking and tickets billed at cost."),
        ("Real LA times.", "Before the trip, I check your itinerary against drive times, opening hours and sunset."),
        ("Problems handled on the spot.", "Late flight or a closed stop? I change the route, pickup or stops on WhatsApp, and the group barely notices."),
        ("One pace for every age.", "I plan breaks, restrooms and shade, and pick stops that work for kids and grandparents alike.")],
  help_more="Where we can go", trust_h="Why agencies trust me",
  cta="Ask for a quote", wa_link="Message on WhatsApp",
  wa_msg="Hi Marlon, I'm reaching out from [agency name]. We have a group of [size] coming to LA on [dates], staying near [hotel area].",
  hero_cap="Sunset at Venice Beach",
  alt_sunset="Marlon taking a selfie with a group of 21 travelers from Guatemala on Venice Beach at sunset",
  alt_holly="Marlon taking a selfie with the group from Guatemala by the Christmas tree at Ovation Hollywood",
  alt_pier="The group from Puebla on the Santa Monica Pier at night, with the Ferris wheel lit up behind them",
  holly_cap="Hollywood, CA", pier_cap="Santa Monica Pier",
  alt_ern_guide="Ernesto the piñata donkey dressed as a tour guide", cam_label="Ernesto the piñata donkey with a camera. Tap for a flash.", exp_label="Ernesto the piñata donkey, dressed for Santa Monica. Tap for a hop.", sun_label="Trigger golden hour sunset animation", pop_label="Best for agency groups", how_hand="Clear communication, start to finish", size_hand="Every group moves at its own pace", q_hand="Takes 60 seconds", pt_label="Ernesto the piñata donkey pointing to the answers. Tap for a wave.", alt_ern_photo="Ernesto the piñata donkey with an instant camera",
  trust=[("Since 2023", "guiding in LA"), ("7,000+", "tourists guided"), ("4.9&#9733;", "from 525+ reviews"), ("English + Spanish", "full tours in either language")],
  how_h="How we work together",
  steps=[("Before the trip", [("map", "Itinerary review", "I check your plan against real LA travel times."),
                              ("card", "Deposit", "Holds your dates."),
                              ("doc", "Final itinerary", "Each day, in writing.")]),
         ("During the trip", [("chat", "WhatsApp group", "Send plan the night before, updates all day."),
                              ("users", "Headcounts", "Before every van, Uber or train."),
                              ("pin", "Live location", "See where the group is, any time.")]),
         ("After each day", [("moon", "Daily recap", "A short note on what we covered."),
                             ("camera", "Photos and videos", "Ready for your social media."),
                             ("receipt", "Expenses settled", "Paid before the group leaves LA.")])],
  size_h="Group sizes and transport",
  size_intro="Walking, Metro, rideshare, a private van or a charter bus: I plan the transport around your itinerary.",
  modes=dict(car="Car or van", pin="Hotel pickup and drop-off", couple="Couples", family="Families", ride="Rideshare", metro="Metro", bus="Bus or vans"),
  sizes=[("Small", "1 to 6", ["car", "pin"], ("Private tour rate", "<b>$89</b> per person", ""), '<a href="/los-angeles-tours">See private tours</a>'),
         ("Medium", "7 to 12", ["ride", "metro"], ("From", "<b>$299</b> half day", "<b>$499</b> full day"), '<a href="#quote" data-pick="7 to 12">Quote a medium group</a>'),
         ("Large", "13+", ["ride", "metro", "bus"], ("From", "<b>$399</b> half day", "<b>$699</b> full day"), '<a href="#quote" data-pick="13+">Quote a large group</a>')],
  rates="Transport, parking and tickets are billed at cost. Ask for agency rates on multi-day trips.",
  q_h="Tell me about your group", q_intro="I'll confirm the details within 24 hours and send a proposal and itinerary your guests will love.",
  f=dict(step="Step", back="Back", next="Next", send="Send request", wait="Sending...",
         s1="Who's asking?", s1h="Pick one.", who=[("Travel agency", "Travel agency", ""), ("Tour operator", "Tour operator", "traveling with the group"), ("Other", "Other", "")],
         s2="Which dates?", s2h="Rough dates are fine.", arr="Arrival", dep="Departure", flex="Dates aren't set yet",
         s3="How many travelers?", s3h="Pick the closest.", sizes=["1 to 6", "7 to 12", "13+"],
         s4="Where to?", s4h="Tap all that apply.",
         places=["Hollywood Walk of Fame", "Hollywood Sign", "Griffith Observatory", "Beverly Hills and Rodeo Drive", "Santa Monica Pier", "Venice Beach", "Downtown LA", "Universal Studios", "Disneyland", "Local's choice (surprise us!)", "Other / custom stops", "Not sure yet"],
         s5="Which language?", s5h="I guide in both.", langs=[("Spanish", "Spanish"), ("English", "English"), ("Both", "Both")],
         s6="Your information", s6h="Last step.", name="Your name", agency="Agency name", email="Email", whatsapp="<span>WhatsApp <small>(optional)</small></span>", notes="Notes",
         ph_notes="Hotel area, must-sees, budget",
         done="Thanks! I'll reach out within 24 hours.", tap="Tap Ernesto for confetti and candy!", fail="That didn't send. Please message me on WhatsApp instead.", aria="Quote request for travel agencies"),
  alt_q="Contact me directly", alt_wa="WhatsApp Marlon",
  case_h="Agencies I've worked with",
  cases=[dict(h="Family Tour (Guatemala)", img="holly",
              places="Hollywood Walk of Fame|Santa Monica Pier|Venice Beach",
              rows=[("Booked", "The morning the group landed"), ("Group", "21 guests (5 families)"), ("Transport", "@metro Public transit|@ride Rideshare"), ("Day 1", "LAX pickup, dinner, hotel drop-off"), ("Day 2", "Santa Monica, Venice Beach, Walk of Fame, hotel drop-off")],
              q="TODO(Quote from Oscar goes here once he sends it.)", who="Oscar, Family Tour (Guatemala)"),
         dict(h="Ale x el Mundo Viajes (Puebla, Mexico)", img="pier",
              places="Downtown LA|Griffith Observatory|Hollywood Walk of Fame|Beverly Hills and Rodeo Drive|Santa Monica Pier",
              rows=[("Group", "15 guests (4 families)"), ("Transport", "@car Van|@ride Rideshare"), ("Day 1", "Downtown LA tour and a Lakers game"), ("Day 2", "Griffith Observatory, Walk of Fame, Beverly Hills, Santa Monica")],
              q="TODO(Quote from Ale x el Mundo goes here once they send it.)", who="Ale x el Mundo (Puebla, Mexico)")],
  guests_h="What guests say",
  guests=[("Marlon offers the tour in English and Spanish which was key for my family as some of them aren't proficient in English.", "Francisco D., GuruWalk", ""),
          ("We went with our 8 and 10-year-old children, and it was a lot of fun.", "Valeria B., Google", "translated from Spanish"),
          ("He was engaging, friendly, and perfectly paced the tour, making sure everyone felt included and comfortable.", "Nikos, GuruWalk", "")],
  partners_b="Agencies I've worked with:", partners="Family Tour (Guatemala) &middot; Ale x el Mundo Viajes (Puebla, Mexico)",
  faq_h="Good to know", stars_aria="5 out of 5 stars",
  faq_p="Quick answers to the logistics agencies ask most. Have a specific question about your itinerary? Reach out directly.",
  faq_wa="Message on WhatsApp",
  faq=[("Do you work under our agency's name?", "Yes. From pickup to drop-off, I represent your agency seamlessly so your guests feel cared for by the team they booked with."),
       ("How far ahead should we book?", "Two to four weeks is ideal, especially for multi-day groups or peak seasons. For last-minute dates, you can always message me on WhatsApp."),
       ("How do payment and expenses work?", "A deposit holds your dates, and the balance is invoiced cleanly. Third-party costs like tickets or transit can be paid directly by your agency or reimbursed at cost with receipts."),
       ("Do you guide outside LA?", "Yes, but it needs to be arranged well in advance. My home base is greater Los Angeles: DTLA, Hollywood, Griffith, Santa Monica, Venice, and Beverly Hills. Tell me early where you want to go and I will plan it properly.")],
  groups_sub="Agency groups I've guided across Los Angeles, from Hollywood to Santa Monica.",
  plan="Plan this trip",
  perks=[("camera", "Photo spots"), ("food", "Local food"), ("route", "Getting around")],
  how_sub="From your first message to the final drop-off.",
  pass_meta="Los Angeles transit and guide pass",
  cov_h="Explore LA like a local",
  cov_p="Pick the places, and I'll add the local know-how: the best photo spots, good food nearby, and the easiest way to get between neighborhoods.",
  cov=["Historic DTLA", "Hollywood", "Santa Monica", "Griffith Observatory", "Venice Beach", "Beverly Hills", "Arts District and Little Tokyo", "Custom multi-day routes"],
  ask="Still have a question? <a href=\"{wa}\" target=\"_blank\" rel=\"noopener\">Message Marlon</a>"),
 "es": dict(
  back="Todos los tours", back_href="/excursiones-los-angeles",
  h1="Usted les vendió Los Ángeles. Yo le ayudo a cumplirlo.", byline="Marlon, local de Los Ángeles",
  lead="Sus viajeros pagaron un viaje y confían en el nombre de su agencia. Soy Marlon, su guía local en destino, en español o inglés, de la recogida en el aeropuerto a la llegada al hotel, para que cada promesa de su itinerario se cumpla, y algo más.",
  side_h="Planear LA desde lejos no es fácil", side_p="Usted vende el viaje. Sus viajeros lo juzgan por cómo se siente cada día.",
  side=[("Cada precio trae una promesa.", "Sus viajeros esperan cierto nivel de atención por lo que pagaron, sea cual sea el presupuesto."),
        ("LA es más grande que el mapa.", "El tráfico, las distancias y el atardecer temprano rompen los planes hechos desde casa. Cruzar la ciudad en autobús con un grupo puede tomar 2 horas."),
        ("Usted no puede estar ahí.", "Está en otro país, y el nombre de su agencia va en cada hora del viaje."),
        ("Los planes cambian.", "Vuelos retrasados, cambios de hotel, un guía que cancela. Alguien tiene que resolverlo en el momento."),
        ("Niños y abuelos en el mismo grupo.", "Distintas edades, distintos ritmos, y todos tienen que disfrutar el día.")],
  help_h="Le ayudo a cumplir cada promesa", help_hand="Cada problema, resuelto",
  help=[("Cuando pagan mucho.", "Van con recogida en el hotel, las mejores vistas a la hora correcta y comidas que valen la pena. Sienten el cuidado por el que pagaron."),
        ("Cuando cada dólar cuenta.", "Metro y Uber en vez de autobús chárter, y lugares donde un grupo come bien por menos. Transporte, estacionamiento y entradas al costo."),
        ("Tiempos reales de LA.", "Antes del viaje, reviso su itinerario con tiempos de traslado, horarios y la hora del atardecer."),
        ("Problemas resueltos en el momento.", "¿Vuelo retrasado o una parada cerrada? Cambio la ruta, la recogida o las paradas por WhatsApp, y el grupo casi ni lo nota."),
        ("Un ritmo para todas las edades.", "Planeo descansos, baños y sombra, y elijo paradas que funcionan para niños y abuelos por igual.")],
  help_more="Adónde podemos ir", trust_h="Por qué las agencias confían en mí",
  cta="Pida una cotización", wa_link="Escríbame por WhatsApp",
  wa_msg="Hola Marlon, le escribo de [nombre de la agencia]. Tenemos un grupo de [tamaño] que llega a LA el [fechas], con hotel cerca de [zona].",
  hero_cap="Atardecer en Venice Beach",
  alt_sunset="Marlon tomándose una selfie con un grupo de 21 viajeros de Guatemala en Venice Beach al atardecer",
  alt_holly="Marlon tomándose una selfie con el grupo de Guatemala junto al árbol de Navidad en Ovation Hollywood",
  alt_pier="El grupo de Puebla en el muelle de Santa Mónica de noche, con la rueda de la fortuna iluminada detrás",
  holly_cap="Hollywood, CA", pier_cap="Muelle de Santa Mónica",
  alt_ern_guide="Ernesto, el burrito de piñata, vestido de guía de turistas", cam_label="Ernesto, el burrito de piñata, con una cámara. Toque para un flash.", exp_label="Ernesto, el burrito de piñata, listo para Santa Mónica. Toque para un saltito.", sun_label="Active la animación de la hora dorada", pop_label="Ideal para grupos de agencia", how_hand="Comunicación clara de principio a fin", size_hand="Cada grupo se mueve a su propio ritmo", q_hand="Toma solo 60 segundos", pt_label="Ernesto, el burrito de piñata, señalando las respuestas. Toque para un saludo.", alt_ern_photo="Ernesto, el burrito de piñata, con una cámara instantánea",
  trust=[("Desde 2023", "guiando en LA"), ("7,000+", "turistas guiados"), ("4,9&#9733;", "en 525+ reseñas"), ("Español + inglés", "tours completos en cualquiera de los dos")],
  how_h="Cómo trabajamos juntos",
  steps=[("Antes del viaje", [("map", "Revisión del itinerario", "Reviso su plan con tiempos reales de traslado en LA."),
                              ("card", "Depósito", "Aparta sus fechas."),
                              ("doc", "Itinerario final", "Cada día, por escrito.")]),
         ("Durante el viaje", [("chat", "Grupo de WhatsApp", "Le envío el plan la noche anterior, avisos todo el día."),
                               ("users", "Conteo", "Antes de cada van, Uber o tren."),
                               ("pin", "Ubicación en vivo", "Vea dónde está el grupo cuando quiera.")]),
         ("Después de cada día", [("moon", "Resumen diario", "Una nota corta con lo que hicimos."),
                                  ("camera", "Fotos y videos", "Listos para sus redes."),
                                  ("receipt", "Gastos cerrados", "Pagados antes de que el grupo salga de LA.")])],
  size_h="Tamaño del grupo y transporte",
  size_intro="A pie, en Metro, en Uber, en van privada o en autobús chárter: planeo el transporte según su itinerario.",
  modes=dict(car="Carro o van", pin="Recogida y regreso al hotel", couple="Parejas", family="Familias", ride="Uber", metro="Metro", bus="Autobús o vans"),
  sizes=[("Pequeño", "1 a 6", ["car", "pin"], ("Tarifa de tour privado", "<b>$89</b> por persona", ""), '<a href="/excursiones-los-angeles">Ver tours privados</a>'),
         ("Mediano", "7 a 12", ["ride", "metro"], ("Desde", "<b>$299</b> medio día", "<b>$499</b> día completo"), '<a href="#quote" data-pick="7 a 12">Cotice un grupo mediano</a>'),
         ("Grande", "13+", ["ride", "metro", "bus"], ("Desde", "<b>$399</b> medio día", "<b>$699</b> día completo"), '<a href="#quote" data-pick="13+">Cotice un grupo grande</a>')],
  rates="Transporte, estacionamiento y entradas se cobran al costo. Pida tarifas de agencia para viajes de varios días.",
  q_h="Cuénteme de su grupo", q_intro="Confirmo los detalles en 24 horas y le mando una propuesta y un itinerario que a sus viajeros les van a encantar.",
  f=dict(step="Paso", back="Atrás", next="Siguiente", send="Enviar", wait="Enviando...",
         s1="¿Quién pregunta?", s1h="Elija una.", who=[("Agencia de viajes", "Travel agency", ""), ("Operador turístico", "Tour operator", "viaja con el grupo"), ("Otro", "Other", "")],
         s2="¿Qué fechas?", s2h="Fechas aproximadas están bien.", arr="Llegada", dep="Salida", flex="Aún no hay fechas",
         s3="¿Cuántos viajeros?", s3h="Elija la más cercana.", sizes=["1 a 6", "7 a 12", "13+"],
         s4="¿A dónde?", s4h="Toque todas las que apliquen.",
         places=["Paseo de la Fama", "Letrero de Hollywood", "Observatorio Griffith", "Beverly Hills y Rodeo Drive", "Muelle de Santa Mónica", "Venice Beach", "Centro de LA", "Universal Studios", "Disneyland", "A elección del guía (¡sorpréndanos!)", "Otras paradas", "Aún no sé"],
         s5="¿Qué idioma?", s5h="Guío en los dos.", langs=[("Español", "Spanish"), ("Inglés", "English"), ("Los dos", "Both")],
         s6="Sus datos", s6h="Último paso.", name="Su nombre", agency="Nombre de la agencia", email="Correo", whatsapp="<span>WhatsApp <small>(opcional)</small></span>", notes="Notas",
         ph_notes="Zona del hotel, lugares clave, presupuesto",
         done="¡Gracias! Le escribo en menos de 24 horas.", tap="¡Toque a Ernesto para confeti y dulces!", fail="No se envió. Escríbame por WhatsApp, por favor.", aria="Solicitud de cotización para agencias"),
  alt_q="Contácteme directamente", alt_wa="WhatsApp a Marlon",
  case_h="Agencias con las que he trabajado",
  cases=[dict(h="Family Tour (Guatemala)", img="holly",
              places="Paseo de la Fama|Muelle de Santa Mónica|Venice Beach",
              rows=[("Reservó", "La mañana en que llegó el grupo"), ("Grupo", "21 personas (5 familias)"), ("Transporte", "@metro Transporte público|@ride Uber"), ("Día 1", "Recogida en LAX, cena y llegada al hotel"), ("Día 2", "Santa Mónica, Venice Beach, Paseo de la Fama, regreso al hotel")],
              q="TODO(Aquí va la frase de Oscar cuando la mande.)", who="Oscar, Family Tour (Guatemala)"),
         dict(h="Ale x el Mundo Viajes (Puebla, México)", img="pier",
              places="Centro de LA|Observatorio Griffith|Paseo de la Fama|Beverly Hills y Rodeo Drive|Muelle de Santa Mónica",
              rows=[("Grupo", "15 personas (4 familias)"), ("Transporte", "@car Van|@ride Uber"), ("Día 1", "Tour por el centro de LA y partido de los Lakers"), ("Día 2", "Observatorio Griffith, Paseo de la Fama, Beverly Hills, Santa Mónica")],
              q="TODO(Aquí va la frase de Ale x el Mundo cuando la mande.)", who="Ale x el Mundo (Puebla, México)")],
  guests_h="Lo que dicen los viajeros",
  guests=[("Marlon ofrece el tour en inglés y español, y eso fue clave para mi familia, porque algunos no dominan el inglés.", "Francisco D., GuruWalk", "traducido del inglés"),
          ("Fuimos con nuestros hijos de 8 y 10 años y fue muy divertido.", "Valeria B., Google", ""),
          ("Fue ameno, amable y llevó el tour a buen ritmo, asegurándose de que todos se sintieran incluidos y cómodos.", "Nikos, GuruWalk", "traducido del inglés")],
  partners_b="Agencias con las que he trabajado:", partners="Family Tour (Guatemala) &middot; Ale x el Mundo Viajes (Puebla, México)",
  faq_h="Bueno saberlo", stars_aria="5 de 5 estrellas",
  faq_p="Respuestas rápidas a la logística que más preguntan las agencias. ¿Tiene una pregunta sobre su itinerario? Escríbame directo.",
  faq_wa="Escríbame por WhatsApp",
  faq=[("¿Trabaja bajo el nombre de nuestra agencia?", "Sí. De la recogida a la entrega en el hotel, represento a su agencia sin costuras para que sus viajeros se sientan cuidados por el equipo con el que reservaron."),
       ("¿Con cuánto tiempo hay que reservar?", "Lo ideal es de dos a cuatro semanas antes, sobre todo para grupos de varios días o temporada alta. Para fechas de último minuto, escríbame por WhatsApp."),
       ("¿Cómo funcionan el pago y los gastos?", "Un depósito aparta sus fechas y el saldo se factura de forma clara. Los costos adicionales, como entradas o transporte, se reembolsan al costo con recibos."),
       ("¿Guía fuera de LA?", "Sí, pero hay que organizarlo con mucha anticipación. Mi base es el área de Los Ángeles: el centro, Hollywood, Griffith, Santa Mónica, Venice y Beverly Hills. Avíseme con tiempo adónde quiere ir y lo planeo bien.")],
  groups_sub="Grupos de agencias que he guiado por Los Ángeles, de Hollywood a Santa Mónica.",
  plan="Planee este viaje",
  perks=[("camera", "Lugares para fotos"), ("food", "Comida local"), ("route", "Cómo moverse")],
  how_sub="Desde su primer mensaje hasta la última parada.",
  pass_meta="Pase de transporte y guía de Los Ángeles",
  cov_h="Explora LA como local",
  cov_p="Elija los lugares y yo pongo lo que sabe un local: los mejores lugares para fotos, buena comida cerca y la forma más fácil de moverse entre barrios.",
  cov=["Centro histórico", "Hollywood", "Santa Mónica", "Observatorio Griffith", "Venice Beach", "Beverly Hills", "Arts District y Little Tokyo", "Rutas a la medida de varios días"],
  ask="¿Tiene otra pregunta? <a href=\"{wa}\" target=\"_blank\" rel=\"noopener\">Escríbale a Marlon</a>"),
}




def todo(s):
    return re.sub(r"TODO\(([^)]*)\)", r'<span class="ag-todo">\1</span>', s)


def icon(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'


def tx(v):
    """"@metro Public transit|@ride Rideshare" -> icon + label lines, same look as the tier cards."""
    if not v.startswith("@"):
        return v
    return "".join(f'<span class="ag-tx">{icon(p.split(" ", 1)[0][1:])}{p.split(" ", 1)[1]}</span>' for p in v.split("|"))


def choice(label, value, sub="", check=False):
    return (f'<button type="button" class="ag-choice" aria-pressed="false" data-v="{value}">'
            + ('<span class="ck" aria-hidden="true"></span>' if check else "")
            + f'<span>{label}' + (f'<small>{sub}</small>' if sub else "") + '</span></button>')


def form(t, lang):
    f = t["f"]
    s3 = "".join(choice(x, x) for x in f["sizes"])
    s4 = "".join(choice(x, x, check=True) for x in f["places"])
    s5 = "".join(choice(lbl, v) for lbl, v in f["langs"])
    return f"""<div class="ag-formbox">
     <form id="agency-quote" name="agency-quote" data-name="Agency Quote" method="get" class="ag-form" aria-label="{f['aria']}" novalidate>
      <input type="hidden" name="Page" data-name="Page" value="{lang.upper()} agency page">
      <input type="hidden" name="Group size" data-name="Group size" value="">
      <input type="hidden" name="Places" data-name="Places" value="">
      <input type="hidden" name="Language" data-name="Language" value="">
      <p class="ag-sr" aria-live="polite">{f['step']} <span class="ag-prog-n">1</span></p>
      <fieldset class="ag-step" data-need="pick" data-field="Group size"><legend>{f['s3']}</legend>
       <div class="ag-choices" data-field="Group size" data-auto>{s3}</div></fieldset>
      <fieldset class="ag-step" hidden><legend>{f['s2']}</legend>
       <div class="ag-fields"><label>{f['arr']}<input type="date" name="Arrival" data-name="Arrival"></label><label>{f['dep']}<input type="date" name="Departure" data-name="Departure"></label>
       <label class="full ag-check"><input type="checkbox" name="Dates not set" data-name="Dates not set" data-flex> {f['flex']}</label></div></fieldset>
      <fieldset class="ag-step" hidden><legend>{f['s4']}</legend>
       <div class="ag-choices" data-field="Places" data-multi>{s4}</div></fieldset>
      <fieldset class="ag-step" hidden data-need="pick" data-field="Language"><legend>{f['s5']}</legend>
       <div class="ag-choices" data-field="Language" data-auto>{s5}</div></fieldset>
      <fieldset class="ag-step" hidden data-need="contact"><legend>{f['s6']}</legend>
       <div class="ag-fields">
        <label>{f['name']}<input type="text" name="Name" data-name="Name" maxlength="120" autocomplete="name"></label>
        <label>{f['agency']}<input type="text" name="Agency" data-name="Agency" maxlength="120" autocomplete="organization"></label>
        <label>{f['email']}<input type="email" name="Email" data-name="Email" maxlength="160" autocomplete="email" required></label>
        <label>{f['whatsapp']}<input type="tel" name="WhatsApp" data-name="WhatsApp" maxlength="40" autocomplete="tel"></label>
        <label class="full">{f['notes']}<textarea name="Notes" data-name="Notes" maxlength="2000" placeholder="{f['ph_notes']}"></textarea></label>
       </div></fieldset>
      <p class="ag-err" role="alert"></p>
      <div class="ag-nav"><button type="button" class="ag-arrow back" data-back aria-label="{f['back']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></button><div class="ag-dots" aria-hidden="true"><div class="ag-dots-in"><img class="ag-rider" src="{ERN_GUIDE}" alt="" width="541" height="800" loading="lazy"><span class="on"></span><span></span><span></span><span></span><span></span></div></div><button type="button" class="ag-arrow" data-next aria-label="{f['next']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button><input type="submit" class="ag-btn ag-send" data-send value="{f['send']}" data-wait="{f['wait']}" hidden></div>
     </form>
     <div class="ag-done" tabindex="-1" role="region" aria-label="{f['aria']}"><div class="ernesto-celebrate-stage"><canvas class="ernesto-fx-canvas" width="360" height="240" aria-hidden="true"></canvas><button type="button" class="ernesto-tap-btn" aria-label="{f['tap']}"><img src="{ERN_PARTY}" alt="" width="266" height="400" loading="lazy"></button></div><p class="ernesto-tap-hint">{f['tap']}</p><div class="ag-msg">{f['done']}</div></div>
     <div class="ag-fail" tabindex="-1" role="region" aria-label="{f['aria']}"><div>{f['fail']}</div></div>
    </div>"""


def build(lang):
    t = T[lang]
    wa = f"https://wa.me/{WA_NUM}?text=" + quote(t["wa_msg"])
    trust = "".join(f'<li><b>{a}</b><span>{todo(b)}</span></li>' for a, b in t["trust"])
    steps = "".join(
        f'<li><h3>{h}</h3><ul class="ag-items">'
        + "".join(f"<li>{icon(i)}<span><b>{b}</b>{x}</span></li>" for i, b, x in items) + "</ul></li>"
        for k, (h, items) in enumerate(t["steps"]))
    sizes = "".join(
        f'<div class="ag-size {"sml"[k]}">' + (f'<span class="ag-badge">{t["pop_label"]}</span>' if k == 2 else '') + f'<div class="ag-size-top"><h3>{h}</h3><span class="ag-count">{icon("users")}{p}</span></div><ul class="ag-modes">'
        + "".join(f'<li>{icon(m)}{t["modes"][m]}</li>' for m in ms) + f'</ul><p class="ag-price"><small>{note[0]}</small><span>{note[1]}</span><span>{note[2]}</span></p><p class="ag-go">{go}</p></div>'
        for k, (h, p, ms, note, go) in enumerate(t["sizes"]))
    imgs = {"holly": (IMG_HOLLY, t["alt_holly"], t["holly_cap"], "-1.5deg;--frame:#F8CE9A;--cap:#1D242B;--tape:rgba(244,206,100,.78)"), "pier": (IMG_PIER, t["alt_pier"], t["pier_cap"], "1.2deg;--frame:#F8CE9A;--cap:#1D242B;--tape:rgba(244,206,100,.78);--lift:brightness(1.22) contrast(.94)")}
    cases = ""
    for k, c in enumerate(t["cases"]):
        src, alt, cap, rot = imgs[c["img"]]
        stick = f'<button type="button" class="ag-sticker-btn" aria-label="{t["cam_label"]}"><img class="ag-sticker" src="{ERN_PHOTO}" alt="" width="184" height="394" loading="lazy" decoding="async"><span class="ag-cam-flash" aria-hidden="true"></span></button>' if k == 0 else ""
        cases += (f'<article class="ag-case"><figure class="ag-pol" style="--rot:{rot}"><img src="{src}" alt="{alt}" width="640" height="480" loading="lazy" decoding="async"><figcaption>{cap}</figcaption>{stick}</figure>'
                  f'<h3>{c["h"]}</h3><dl class="ag-facts">' + "".join(f"<div><dt>{k}</dt><dd>{tx(v)}</dd></div>" for k, v in c["rows"]) + "</dl>"
                  f'<p class="ag-plan"><a class="ag-btn sm" href="#quote" data-pick="13+" data-places="{c["places"]}">{t["plan"]}</a></p>'
                  '</article>')
    guests = "".join(f'<figure class="ag-gq"><p class="ag-stars" role="img" aria-label="{t["stars_aria"]}">&#9733;&#9733;&#9733;&#9733;&#9733;</p><blockquote>&ldquo;{q}&rdquo;</blockquote><figcaption>{w}' + (f' <small>({n})</small>' if n else "") + "</figcaption></figure>" for q, w, n in t["guests"])
    # Round 11: agency name first and open; no backup-guide question.
    faq = "".join(f'<details{" open" if k == 0 else ""}><summary>{q}</summary><p>{todo(a)}</p></details>' for k, (q, a) in enumerate(t["faq"]))
    perks = "".join(f"<li>{icon(i)}{x}</li>" for i, x in t["perks"])
    side = "".join(f'<li><b>{h}</b><span>{x}</span></li>' for h, x in t["side"])
    helps = "".join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><span><b>{h}</b> {x}</span></li>' for h, x in t["help"])
    cov = "".join(f"<li>{c}</li>" + ('<li class="ag-br" role="presentation" aria-hidden="true"></li>' if i == 3 else "") for i, c in enumerate(t["cov"]))
    return f"""<!-- Agency group tours page v29 ({lang}). Words live here; look + script: page-embeds/agency-page.css/.js @ {SHA[:7]}. Built by tools/build_agency_page.py (Dec 10, 2026). -->
<link rel="stylesheet" href="{GH}agency-page.css">
<section class="ag" id="agency" data-en="{EN}" data-es="{ES}" lang="{lang}">
 <div class="ag-card bookend">
  <div class="ag-banner" aria-hidden="true"></div>
  <div class="ag-hero">
   <div>
    <h1 class="ag-h1">{t['h1']}</h1>
    <p class="ag-byline">{t['byline']}</p>
    <p class="ag-lead">{t['lead']}</p>
    <div class="ag-btns"><a class="ag-btn" href="#quote">{t['cta']}</a><a class="ag-btn wa" href="{wa}" target="_blank" rel="noopener">{icon("wa")}{t['wa_link']}</a></div>
   </div>
   <figure class="ag-pol ag-heropol ag-hero-photo" style="--rot:1.5deg;--frame:#F8CE9A;--tape:rgba(244,206,100,.78)"><img class="ag-hero-photo-img" src="{IMG_SUNSET}" alt="{t['alt_sunset']}" width="800" height="480" loading="eager" decoding="async" fetchpriority="high"><figcaption>{t['hero_cap']}</figcaption><span class="ag-sunset-wrap"><button type="button" class="ag-sunset-btn" aria-label="{t['sun_label']}"><span class="ag-sunset-fx" aria-hidden="true"><span class="ag-sunset-spark s1"></span><span class="ag-sunset-spark s2"></span><span class="ag-sunset-spark s3"></span><span class="ag-sunset-spark s4"></span></span><img class="ag-sunset-img" src="{ERN_EXPLORER}" alt="" width="204" height="256" loading="eager" decoding="async"></button></span></figure>
  </div>
 </div>

 <div class="ag-card ag-side">
  <h2 class="ag-h2">{t['side_h']}</h2>
  <p class="ag-intro">{t['side_p']}</p>
  <ul class="ag-pain">{side}</ul></div>

 <div class="ag-card postcard palm"><div class="ag-in">
  <h2 class="ag-h2">{t['help_h']}</h2>
  <p class="ag-hand">{t['help_hand']}</p>
  <ul class="ag-help">{helps}</ul>
  <div class="ag-cov">
   <h3 class="ag-h3c">{t['help_more']}</h3>
   <p class="ag-intro">{t['cov_p']}</p>
   <ul class="ag-pills">{cov}</ul>
   <ul class="ag-perks">{perks}</ul></div>
 </div></div>

 <div class="ag-card postcard"><div class="ag-in">
  <h2 class="ag-h2">{t['trust_h']}</h2>
  <ul class="ag-trust">{trust}</ul>
  <h3 class="ag-h3c">{t['case_h']}</h3>
  <p class="ag-intro">{t['groups_sub']}</p>
  <div class="ag-cases">{cases}</div>
  <h3 class="ag-h3c">{t['guests_h']}</h3>
  <div class="ag-guests">{guests}</div>
</div></div>

 <div class="ag-card postcard sage"><div class="ag-in">
  <h2 class="ag-h2">{t['how_h']}</h2>
  <p class="ag-hand">{t['how_hand']}</p>
  <p class="ag-intro">{t['how_sub']}</p>
  <ol class="ag-steps">{steps}</ol></div></div>

 <div class="ag-card postcard palm">
  <h2 class="ag-h2">{t['size_h']}</h2>
  <p class="ag-hand">{t['size_hand']}</p>
  <p class="ag-intro">{todo(t['size_intro'])}</p>
  <div class="ag-sizes">{sizes}</div>
  <p class="ag-rates-note">{t['rates']}</p></div>

 <div class="ag-card pcback" id="quote">
  <h2 class="ag-h2">{t['q_h']}</h2>
  <p class="ag-hand">{t['q_hand']}</p>
  <p class="ag-intro">{t['q_intro']}</p>
  <div class="ag-qwrap"><div class="ag-form-card">
   {form(t, lang)}
  </div></div>
  <div class="ag-alt"><p>{t['alt_q']}</p><div class="ag-btns"><a class="ag-btn wa" href="{wa}" target="_blank" rel="noopener">{icon("wa")}{t['alt_wa']}</a><a class="ag-btn mail" href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a></div></div>
 </div>

 <div class="ag-card bookend ag-faqend">
  <div class="ag-banner" aria-hidden="true"></div>
  <div class="ag-in">
  <div class="ag-pc">
   <div class="ag-pc-l">
    <h2 class="ag-h2">{t['faq_h']}</h2>
    <p class="ag-intro">{t['faq_p']}</p>
    <button type="button" class="ag-ern-point" aria-label="{t['pt_label']}"><img src="{ERN_POINT_R}" alt="" width="283" height="400" loading="lazy" decoding="async"></button>
    <a class="ag-btn wa sm" href="{wa}" target="_blank" rel="noopener">{icon("wa")}{t['faq_wa']}</a>
   </div>
   <div class="ag-faq">{faq}</div>
  </div></div></div>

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
