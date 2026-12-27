#!/usr/bin/env python3
"""Home (/) and /es, "sunlit" redo (Dec 11, 2026). Design: Gemini; approved by Marlon. Developer: Claude.

Words in Webflow, code in GitHub (same pattern as tools/build_agency_page.py):
  - look:      page-embeds/home-sunlit.css   (one file, both languages, everything scoped under .hm)
  - behaviour: page-embeds/home-sunlit.js    (calendar, scroll guard, "Ver en espanol" bar, count-up, Ernesto easter eggs, FAQ)
  - words:     tools/home-sunlit-embeds/<lang>-<n>-<section>.html, one file per Webflow embed (ids below), pasted by API.
The .css/.js load from jsDelivr pinned to the commit in tools/home-sunlit-sha.txt.

Section order on the page (Dec 11): 1 hero, 2 three-door hub (#packages; cards Free, Private, Agency since Dec 21; hero has one centered 'Explore all tours' button with a down arrow), 3 reviews, 4 free tour (#book), 5 Ernesto's guides,
6 meet your local guide, 7 Instagram, 8 good to know (FAQ). In Webflow the packages and reviews sections are moved above
the booking section, so each embed keeps holding the same section.

Marlon's calls on Gemini's copy (Dec 11): free tour stays 2.5 hours; Cal.com's own form is restyled around, not rebuilt;
review cards use true 5-star quotes from the sheet (Kara F., Maria L., Francisco D.); "Bilingual guiding under your name"
becomes "Bilingual guide, English and Spanish" and "Reserve free in 30 seconds" becomes "Book in under a minute".

Run from the repo root:  python3 tools/build_home_sunlit.py
Then: commit the css/js, put the commit in tools/home-sunlit-sha.txt, run again, paste the embeds, publish the test site.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "home-sunlit-embeds"
SHA = (ROOT / "tools" / "home-sunlit-sha.txt").read_text().strip() if (ROOT / "tools" / "home-sunlit-sha.txt").exists() else "main"
CDN = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@%s/page-embeds/" % SHA
# The script has its own pin (tools/home-sunlit-js-sha.txt) so a css-only change repastes only the hero embed.
JSF = ROOT / "tools" / "home-sunlit-js-sha.txt"
CDN_JS = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@%s/page-embeds/" % (JSF.read_text().strip() if JSF.exists() else SHA)
IMG = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
SLIDER_CSS = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@main/mw-slider.css?v=2"
SLIDER_JS = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@f644401027d6f89309b640d73897c0f0244ef74f/mw-slider.js"

# Webflow embed element ids (Home 6a050f2bc558b4d909196ace, /es 6ad1d1117c476de431f6a301)
EMBEDS = {
    "en": [("e2a6c92c-f998-5c7c-e007-3a5db12425a2", "hero"), ("58217d5a-ced5-fee1-734c-21530d5ff09e", "hub"),
           ("4cfee3e5-143c-5185-3851-226ca405b253", "reviews"), ("6cd423ec-8fea-fac1-c803-c74e55d93d64", "book"),
           ("48906d05-b82d-8615-1893-70ff9206bf30", "guides"), ("949fabfc-ee51-3076-1c49-ca4d16682326", "meet"),
           ("754980d4-c34f-c5a0-ac89-1d8149e55fe5", "igfaq")],
    "es": [("e2a6c92c-f998-5c7c-e007-3a5db12425a2", "hero"), ("3ec4414c-9f11-83b5-d9e2-c73899f9fbef", "hub"),
           ("4cfee3e5-143c-5185-3851-226ca405b253", "reviews"), ("6cd423ec-8fea-fac1-c803-c74e55d93d64", "book"),
           ("ba55dbdd-8d2f-f001-ac51-49b23d15e359", "guides"), ("dea24ab3-68f9-9433-33b3-0c5518d29e1a", "meet"),
           ("fba131a9-a4df-7d6d-ac4d-0ecefdcdca09", "igfaq")],
}

P = {  # photos (all real, permission per CANON Dec 9)
    "hero": IMG + "6ae4d7ffa01ffea16b716426_6ad93001bc01c3dd86fb3bd8_guest-olvera-street-and-avila-adobe-22.avif",
    "agency": IMG + "6b19ff51458bdbc78f277e1c_agency-guatemala-group-ovation-hollywood.webp",
    "venice": IMG + "6b1ca03b5627b92dc742b201_hub-venice-700.webp",
    "private": IMG + "6b1ca03cfaaf7380cc267c74_hub-griffith-700.webp",
    "faqern": IMG + "6ae436f5cb91c1dbb4ea1298_Tour%20Guide%20541%20x%20800.avif",
    "free": IMG + "6b1ca03c03175ff0e374bd80_hub-olvera-700.avif",
    "book": IMG + "6ae44416b7a5edc5b105a689_Team%20800x600.avif",
    "tourist": IMG + "6b1c590c28308179791bc38f_marlon-santa-monica-pier-square.webp",
    "food": IMG + "6ae44416fcf6b9e32bb6aa97_tacos.avif",
    "meet": IMG + "6ad92ff02cbe8250c0b64f0d_bts-hollywood-sign-02.avif",
    "cam": IMG + "6b1ca03c87c2404e1b9a2f15_ernesto-camera-184.webp",
    "frame": IMG + "6a87cea4bd9bcf36408b4eff_Polaroid%20Frame.avif",
    "hike": IMG + "6ae4300bb3475c17e0bb3730_Hiking.avif",
}
IG = [  # (src, alt en, alt es, unused, rotation). Dec 11 round 3: Marlon's own instant prints, shown as they are (no CSS frame, no tape).
    ("6ae444160f4f05b221979a15_walt%20disney%20polaroid.avif", "Instant photo of guests at Walt Disney Concert Hall", "Foto instantánea de invitados en el Walt Disney Concert Hall", "", "-1.5deg"),
    ("6ac75117a6fa1b95aee600c4_polaroid-team-ernesto-la-placita.webp", "Instant photo of a group with Ernesto at La Placita", "Foto instantánea de un grupo con Ernesto en La Placita", "", "1.2deg"),
    ("6ad92cb3add8991e783fc5d8_guest-angels-flight-02.avif", "Instant photo of guests riding Angels Flight", "Foto instantánea de invitados en Angels Flight", "", "-1deg"),
    ("6b1c590c298ff21439f661f9_polaroid-griffith-sunset-bright.webp", "Instant photo of a guest at sunset at Griffith", "Foto instantánea de una invitada al atardecer en Griffith", "", "1.5deg"),
    ("6ae45115ea1a111698dba65e_private%20urban%20lights.avif", "Instant photo of guests at Urban Light", "Foto instantánea de invitados en Urban Light", "", "-1.2deg"),
    ("6ad92ca96dc4f19517f7edb2_guest-la-10.webp", "Instant photo of guests on a Downtown LA tour with an Ernesto sticker", "Foto instantánea de invitados en un tour por el centro de LA con un sticker de Ernesto", "", "1deg"),
]
IGURL = "https://www.instagram.com/marlonwalksla/"
GC = {"tourist": "--gc:#3A86A8;--gci:#2A6C8A", "food": "--gc:#E07A5F;--gci:#9E442C"}  # guide card accent bars (Dec 11)
WA = "https://wa.me/12692670410"

T = {
 "en": {
  "hero_h1": "Explore Los Angeles", "hero_h1s": "on a free walking tour", "hero_hand": "with Marlon and Ernesto",
  "trust": ["4.9 stars", "525+ reviews", "7,000+ travelers"],
  "hero_body": "Explore Downtown LA on my [b|free walking tour] in English or Spanish, plan a [g|private day in LA], or partner with me for your [a|travel agency group].",
  "hero_b1": "Explore all tours", "hero_b2": "Book free tour",
  "hero_alt": "Free tour guests together in the Avila Adobe garden on Olvera Street", "hero_cap": "Welcome to my city!",
  "cam_label": "Ernesto with his camera. Tap for a photo flash.",
  "hub_h2": "Visiting LA made easy", "hub_hand": "Skip the traffic, stress, and guesswork", "hub_intro": "LA is huge. With a good plan, you see what you came for and don't miss out.",
  "doors": [
    {"cls": "is-pacific", "title": "Free Tour Downtown LA", "pills": ["Solo", "Couples", "Families"],
     "body": "A lively 2.5-hour tip-based walk through Historic Downtown LA in English or Spanish. Pay what feels right at the end.",
     "checks": ["English and Spanish departures", "2.5 hours, easy walking pace", "Book in under a minute"],
     "btn": "Reserve a spot", "href": "#book",
     "img": "free", "frame": "is-blue", "rot": "-1deg", "alt": "Marlon taking a selfie with a free tour group on Olvera Street", "cap": "Visit Olvera Street"},
    {"cls": "is-gold", "title": "Private LA Tours", "pills": ["Couples", "Families", "Friends"],
     "body": "Date nights, family outings, or special celebrations. Tell me what you want to see and I'll handle the rest.",
     "checks": ["Date Night in Beverly Hills", "Santa Monica and Venice Walk", "Hollywood Sign and Sunset Hike"],
     "btn": "Explore private tours", "href": "/los-angeles-tours",
     "img": "private", "frame": "is-green", "rot": "1.2deg", "alt": "Marlon and two guests smiling on the trail below Griffith Observatory", "cap": "Hike to Griffith Observatory"},
    {"cls": "", "title": "Travel Agency Partner", "pills": ["Travel Agencies", "Tour Operators"],
     "body": "Your local ground partner in LA. We plan the itinerary together, then I guide your guests from airport pickup to hotel drop-off.",
     "checks": ["Itinerary planning together", "English and Spanish Tours", "Live WhatsApp updates"],
     "btn": "Agency partner page", "href": "/travel-agency-group-tours",
     "img": "venice", "frame": "is-orange", "rot": "-1.2deg", "alt": "Marlon and a group at sunset on Venice Beach", "cap": "Group sunset at Venice Beach"},
  ],
  "rv_label": "Guest reviews", "rv_word": "reviews", "rv_avg": "4.9 average", "rv_five": "five-star reviews",
  "rv_sub": "534 reviews on 5 platforms · 301 in Spanish", "rv_g": "Google reviews", "rv_g2": "4.96 out of 5 · Read them",
  "quotes": [
    ("Marlon was so awesome! I booked him to lead a birthday tour for me and my friends and he went above and beyond.", "Kara F.", "Google", ""),
    ("Marlon es un guía excepcional que te cuenta la historia de la ciudad con entusiasmo y cercanía. 100% recomendable!", "María L.", "Google", "in Spanish"),
    ("Marlon offers the tour in English and Spanish which was key for my family as some of them aren't proficient in English.", "Francisco D.", "GuruWalk", ""),
  ],
  "stars_label": "5 out of 5 stars",
  "book_h2": "Free Tour Downtown LA", "book_tag": "Walk back 245 years",
  "book_line": "A free 2.5-hour walk through Downtown LA's history, to places guests say they'd never have found on their own. We go from Bunker Hill to Olvera Street, where the Spanish and Mexican pueblo began. Tip-based, in English or Spanish.",
  "book_alt": "Marlon taking a selfie with a large group in the Avila Adobe courtyard", "book_cap": "Walk Historic Downtown LA",
  "stops": [("pin", "<b>Meet:</b> <span>Walt Disney Concert Hall, 111&nbsp;S&nbsp;Grand&nbsp;Ave</span>"), ("clock", "<b>2.5 hours</b> <span>on foot, easy pace</span>"),
            ("route", "<b>Stops:</b> <span>The Broad, Angels Flight, Grand Central Market, Bradbury Building, City Hall, Olvera Street</span>"),
            ("heart", "<b>Tip-based:</b> <span>pay what feels right at the end</span>")],
  "cardh": "Pick your date", "lang_label": "Tour language / Idioma del tour",
  "book_meet": "Book in 60 seconds. Free cancellation.", "cal_alt": "Calendar not loading? Book here",
  "g_h2": "Ernesto's Guides", "g_hand": "Explore with confidence",
  "g_body": "Practical LA tips on transit, neighborhoods, and where to eat before you land.",
  "g_btn": "Explore all guides", "g_href": "/guides", "g_ern_label": "Ernesto with his backpack. Tap for a local LA tip.", "g_cue": "Read guide", "g_tap": "Tap Ernesto for a local tip",
  "gcards": [
    ("Start Here", "#DDF0F9", "#2A6C8A", "First Time in LA (12 Places to See)", "The iconic LA landmarks and must-see attractions worth visiting on your first trip.", "/guides/la-tourist", "tourist", "Marlon smiling on the Santa Monica Pier"),
    ("Food", "#FCEADE", "#9E442C", "Alex Canter's Top 100 LA Restaurants", "Classic delis, neighborhood tacos, and local favorites across Los Angeles.", "/guides/alex-canters-top-100-la-restaurants", "food", "Marlon and guests with plates of tacos"),
  ],
  "m_h2": "Meet your local guide", "m_hand": "Hi, I'm Marlon",
  "m_body": ["I was born 5 minutes from Downtown LA, and I grew up speaking Spanish at home. In college I studied abroad in China for a year (<span lang=\"zh\">大家好，我叫马龙！</span> D\u00e0ji\u0101 h\u01ceo, w\u01d2 ji\u00e0o M\u01ce L\u00f3ng!), and just like you, I love to travel, get to know new places and explore the world.",
             "Welcome to my city! Welcome to LA! I want you and your group to see the best of what LA has to offer. Today I guide solo travelers, families and travel agency groups from Latin America, the US, Canada and Europe, in English and Spanish, with my mascot Ernesto leading the way."],
  "m_link": "Read my story", "m_href": "/about", "m_alt": "Marlon with open arms above the Hollywood Sign, with Los Angeles spread out behind him", "m_cap": "Above the Hollywood Sign",
  "ig_h2": "Capturing moments in LA", "ig_intro": "Photos from our tours and from my own adventures around the city.", "ig_btn": "Follow on Instagram",
  "f_fact": ("Tap for an LA fun fact", "Ernesto with a photo frame. Tap for an LA fun fact."), "f_h2": "Good to know", "f_intro": "Quick answers before you book.",
  "f_b1": ("Explore my tours", "/los-angeles-tours"), "f_b2": ("Explore Ernesto's guides", "/guides"),
  "f_link": ("For travel agencies", "/travel-agency-group-tours"),
  "faq": [
    ("What is the best walking tour of Los Angeles for first-time visitors?", "Start with the free walking tour of Historic Downtown LA. In about 2.5 hours you see where the city began and how it grew, with a local guide who was born a few minutes away. Guests rate it 4.9 stars across 525+ reviews."),
    ("Which Los Angeles tour should I choose?", "Traveling solo or on a budget: the free walking tour of Historic Downtown LA, tip-based. Couples, families and friends who want hotel pickup and no driving: a private tour, $189 for your group of up to 4. Want a beach day: the Santa Monica and Venice Beach Walking Tour, $69 per person. Travel agencies and tour operators: see the agency page."),
    ("How does a tip-based free walking tour work? How much should I tip?", "Booking is free. At the end you tip what the tour was worth to you, in cash or by card, Venmo, PayPal or Revolut. There is no minimum: pay what you feel."),
    ("How do private Los Angeles tours work, and do you offer hotel pickup?", "Private tours are for up to 4 guests. I pick you up at your hotel and drive. Choose the Sunset Hike (Hollywood Sign and Griffith Observatory) or Date Night in Beverly Hills, $189 for your group, or tell me where you want to go and I send you a price."),
    ("Do you work with travel agencies and tour operators?", "Yes. I am a local ground partner and guide for agencies and tour operators from Latin America, the US, Canada and Europe. We plan the itinerary together, then I guide your group in English or Spanish, from airport pickup to hotel drop-off. Send me your plan on the agency page and I reply with a quote."),
    ("Where do we meet, and what about parking or Metro?", "The free tour meets at Walt Disney Concert Hall, 111 S Grand Ave. By Metro, take the A or E line to Grand Av Arts/Bunker Hill, a short walk away; driving, park once in a Downtown garage since we stay on foot. Wear comfortable shoes and bring water."),
  ],
 },
 "es": {
  "hero_h1": "Explora Los Ángeles", "hero_h1s": "en un free tour a pie", "hero_hand": "con Marlon y Ernesto",
  "trust": ["4.9 estrellas", "525+ reseñas", "7,000+ viajeros"],
  "hero_body": "Descubre Downtown LA en mi [b|Free Tour] en español o inglés, arma un [g|día privado en LA] o trabaja conmigo para tu [a|grupo de agencia].",
  "hero_b1": "Explorar todos los tours", "hero_b2": "Reservar Free Tour",
  "hero_alt": "Invitados del free tour juntos en el jardín del Avila Adobe en la Placita Olvera", "hero_cap": "¡Bienvenidos a mi ciudad!",
  "cam_label": "Ernesto con su cámara. Tócalo para un flash.",
  "hub_h2": "Visitar LA sin complicaciones", "hub_hand": "Sin estrés ni vueltas de más", "hub_intro": "LA es enorme. Con un buen plan, ves lo que viniste a ver y no te pierdes nada.",
  "doors": [
    {"cls": "is-pacific", "title": "Free Tour Downtown LA", "pills": ["Solos", "Parejas", "Familias"],
     "body": "Un recorrido de 2,5 horas por el Centro Histórico de LA en español o inglés. Al final decides tu aporte.",
     "checks": ["Salidas en español e inglés", "2,5 horas, paso tranquilo", "Reserva en un minuto"],
     "btn": "Reservar lugar", "href": "#book",
     "img": "free", "frame": "is-blue", "rot": "-1deg", "alt": "Marlon tomándose una selfie con un grupo del free tour en la Placita Olvera", "cap": "Visita la Placita Olvera"},
    {"cls": "is-gold", "title": "Tours Privados en LA", "pills": ["Parejas", "Familias", "Amigos"],
     "body": "Excursiones privadas para citas en pareja, salidas en familia o celebraciones especiales. Dime qué quieres conocer y yo me encargo del resto.",
     "checks": ["Noche en Beverly Hills", "Santa Mónica y Venice Beach", "Caminata al Hollywood Sign"],
     "btn": "Explorar tours privados", "href": "/excursiones-los-angeles",
     "img": "private", "frame": "is-green", "rot": "1.2deg", "alt": "Marlon y dos invitados sonriendo en el sendero bajo el Observatorio Griffith", "cap": "Caminata al Griffith"},
    {"cls": "", "title": "Socio para Agencias de Viaje", "pills": ["Agencias", "Operadores"],
     "body": "Tu socio local en LA. Armamos el itinerario juntos y guío a tus viajeros desde la recogida en el aeropuerto hasta el hotel.",
     "checks": ["Planeación de itinerario juntos", "Tours en español e inglés", "Avisos en vivo por WhatsApp"],
     "btn": "Ver página de agencias", "href": "/tours-para-agencias-de-viaje",
     "img": "venice", "frame": "is-orange", "rot": "-1.2deg", "alt": "Marlon y un grupo al atardecer en Venice Beach", "cap": "Atardecer en grupo en Venice"},
  ],
  "rv_label": "Reseñas de invitados", "rv_word": "reseñas", "rv_avg": "4,9 de promedio", "rv_five": "reseñas de cinco estrellas",
  "rv_sub": "534 reseñas en 5 plataformas · 301 en español", "rv_g": "reseñas en Google", "rv_g2": "4,96 de 5 · Léelas",
  "quotes": [
    ("Marlon es un guía excepcional que te cuenta la historia de la ciudad con entusiasmo y cercanía. 100% recomendable!", "María L.", "Google", ""),
    ("Marlon was so awesome! I booked him to lead a birthday tour for me and my friends and he went above and beyond.", "Kara F.", "Google", "en inglés"),
    ("Marlon offers the tour in English and Spanish which was key for my family as some of them aren't proficient in English.", "Francisco D.", "GuruWalk", "en inglés"),
  ],
  "stars_label": "5 de 5 estrellas",
  "book_h2": "Free Tour Downtown LA", "book_tag": "Camina 245 años al pasado",
  "book_line": "Una caminata gratis de 2,5 horas por la historia del centro de LA, a lugares que los invitados dicen que nunca habrían encontrado solos. Vamos de Bunker Hill a la Placita Olvera, donde nació el pueblo. Con propina, en español o inglés.",
  "book_alt": "Marlon tomándose una selfie con un grupo grande en el patio del Avila Adobe", "book_cap": "Camina el centro histórico de LA",
  "stops": [("pin", "<b>Punto de encuentro:</b> <span>Walt Disney Concert Hall, 111&nbsp;S&nbsp;Grand&nbsp;Ave</span>"), ("clock", "<b>2,5 horas</b> <span>a pie, paso tranquilo</span>"),
            ("route", "<b>Paradas:</b> <span>The Broad, Angels Flight, Grand Central Market, Bradbury Building, City Hall, Placita Olvera</span>"),
            ("heart", "<b>Con propina:</b> <span>al final decides tu aporte</span>")],
  "cardh": "Elige tu fecha", "lang_label": "Tour language / Idioma del tour",
  "book_meet": "Reserva en 60 segundos. Cancelación gratis.", "cal_alt": "¿No carga el calendario? Reserva aquí",
  "g_h2": "Las Guías de Ernesto", "g_hand": "Explora con confianza",
  "g_body": "Consejos prácticos sobre transporte, barrios y lugares para comer antes de tu viaje.",
  "g_btn": "Explorar todas las guías", "g_href": "/guias", "g_ern_label": "Ernesto con su mochila. Tócalo para un consejo local.", "g_tap": "Toca a Ernesto para un consejo local", "g_cue": "Leer guía",
  "gcards": [
    ("Empieza aquí", "#DDF0F9", "#2A6C8A", "Tu primera vez en LA (12 lugares para ver)", "Los lugares icónicos y atracciones imperdibles de LA que vale la pena visitar en tu primer viaje.", "/guias/turista-en-la", "tourist", "Marlon sonriendo en el muelle de Santa Mónica"),
    ("Comida", "#FCEADE", "#9E442C", "Los 100 mejores restaurantes de LA de Alex Canter (en inglés)", "Clásicos locales, tacos de barrio y favoritos en todo Los Ángeles.", "/guides/alex-canters-top-100-la-restaurants", "food", "Marlon e invitados con platos de tacos"),
  ],
  "m_h2": "Conoce a tu guía local", "m_hand": "Hola, soy Marlon",
  "m_body": ["Nací a 5 minutos del centro de LA y crecí hablando español en casa. En la universidad estudié un año en China (<span lang=\"zh\">大家好，我叫马龙！</span> D\u00e0ji\u0101 h\u01ceo, w\u01d2 ji\u00e0o M\u01ce L\u00f3ng!) y, como tú, me encanta viajar, conocer lugares nuevos y explorar el mundo.",
             "¡Bienvenidos a mi ciudad! ¡Bienvenidos a LA! Quiero que tú y tu grupo vean lo mejor que LA tiene para ofrecer. Hoy guío a viajeros solos, familias y grupos de agencias de Latinoamérica, Estados Unidos, Canadá y Europa, en español y en inglés, con mi mascota Ernesto al frente."],
  "m_link": "Conoce mi historia", "m_href": "/sobre-mi", "m_alt": "Marlon con los brazos abiertos sobre el letrero de Hollywood, con Los Ángeles detrás", "m_cap": "Sobre el letrero de Hollywood",
  "ig_h2": "Capturando momentos en LA", "ig_intro": "Fotos de nuestros tours y de mis aventuras por la ciudad.", "ig_btn": "Seguir en Instagram",
  "f_fact": ("Toca para un dato de LA", "Ernesto con un marco de foto. Toca para un dato de LA."), "f_h2": "Bueno saberlo", "f_intro": "Respuestas rápidas antes de reservar.",
  "f_b1": ("Explorar mis tours", "/excursiones-los-angeles"), "f_b2": ("Explorar las guías de Ernesto", "/guias"),
  "f_link": ("Para agencias de viaje", "/tours-para-agencias-de-viaje"),
  "faq": [
    ("¿Cuál es el mejor tour a pie por Los Ángeles para quien viene por primera vez?", "Empieza con el free tour a pie por el centro histórico de LA. En unas 2,5 horas ves dónde nació la ciudad y cómo creció, con un guía local que nació a pocos minutos de ahí. Los invitados le dan 4,9 estrellas en 525+ reseñas."),
    ("¿Qué tour por Los Ángeles me conviene?", "Si viajas solo o con presupuesto ajustado: el free tour a pie por el centro histórico de LA, con propina. Parejas, familias y amigos que quieren recogida en el hotel y cero manejo: un tour privado, $189 por grupo de hasta 4. Si quieres un día de playa: el tour a pie por Santa Mónica y Venice Beach, $69 por persona. Agencias de viaje y operadores: mira la página de agencias."),
    ("¿Cómo funciona un free tour con propina? ¿Cuánto debo dejar?", "Reservar es gratis. Al final dejas la propina que el tour valió para ti, en efectivo o con tarjeta, Venmo, PayPal o Revolut. No hay mínimo: paga lo que sientas."),
    ("¿Cómo funcionan los tours privados y las excursiones por Los Ángeles? ¿Me recogen en el hotel?", "Los tours privados son para hasta 4 personas. Te recojo en tu hotel y manejo yo. Elige la caminata al atardecer (letrero de Hollywood y Observatorio Griffith) o la Noche en Beverly Hills, $189 por grupo, o dime a dónde quieres ir y te mando un precio."),
    ("¿Trabajas con agencias de viaje y operadores turísticos?", "Sí. Soy socio local y guía para agencias y operadores de Latinoamérica, Estados Unidos, Canadá y Europa. Armamos el itinerario juntos y guío a tu grupo en español o inglés, desde la recogida en el aeropuerto hasta el hotel. Mándame tu plan en la página de agencias y te respondo con una cotización."),
    ("¿Dónde nos vemos? ¿Y el estacionamiento o el Metro?", "El free tour sale del Walt Disney Concert Hall, 111 S Grand Ave. En Metro, toma la línea A o E hasta Grand Av Arts/Bunker Hill, a pocos pasos; si vienes en auto, estaciona una vez en un garaje del centro porque vamos a pie. Usa zapatos cómodos y trae agua."),
  ],
 },
}

ICONS = {
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "route": '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h7a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h7"/>',
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
}
STARS = "&#9733;&#9733;&#9733;&#9733;&#9733;"
GOOGLE_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z" fill="#4285F4"/>'
              '<path d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z" fill="#34A853"/>'
              '<path d="M5.84 14.1c-.22-.66-.35-1.36-.35-2.1s.13-1.44.35-2.1V7.06H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.94l2.85-2.22.81-.62z" fill="#FBBC05"/>'
              '<path d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.06l3.66 2.84c.87-2.6 3.3-4.52 6.16-4.52z" fill="#EA4335"/></svg>')


def e(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def frame(src, alt, cap, cls, rot, extra="", eager=False, pos=None):
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    rot = rot + (";--pos:%s" % pos if pos else "")
    return ('<figure class="hm-frame %s%s" style="--rot:%s"><img src="%s" alt="%s" %s decoding="async">'
            '<figcaption>%s</figcaption></figure>' % (cls, extra, rot, src, e(alt), load, e(cap)))


def hero(t, lang):
    trust = '<span class="hm-sep" aria-hidden="true">|</span>'.join('<span>%s</span>' % x for x in t["trust"])
    trust = trust.replace("<span>4.9", '<span><span class="hm-star" aria-hidden="true">&#9733;</span> 4.9', 1)
    return f'''<link rel="stylesheet" href="{CDN}home-sunlit.css">
<section class="hm hm-hero" lang="{lang}" aria-labelledby="hm-h1">
 <div class="hm-surf hm-bookend"><span class="hm-banner" aria-hidden="true"></span>
  <div class="hm-hero-grid">
   <div class="hm-hero-text">
    <h1 class="hm-h1" id="hm-h1">{e(t["hero_h1"])} <span class="hm-h1s">{e(t["hero_h1s"])}</span></h1>
    <p class="hm-hand">{e(t["hero_hand"])}</p>
    <p class="hm-trust">{trust}</p>
    <p class="hm-lead">{re.sub(r"\[([agb])\|(.*?)\]", r'<span class="hm-hl is-\1">\2</span>', e(t["hero_body"]))}</p>
    <div class="hm-btns" style="justify-content:center"><a class="hm-btn" href="#packages">{e(t["hero_b1"])} <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="vertical-align:-2px"><path d="M12 5v14M6 13l6 6 6-6"/></svg></a></div>
   </div>
   <div class="hm-hero-photo">
    {frame(P["hero"], t["hero_alt"], t["hero_cap"], "is-pink", "1.5deg", " hm-hero-frame", eager=True)}
    <button type="button" class="hm-ernesto-cam" aria-label="{e(t["cam_label"])}"><img src="{P["cam"]}" alt="" width="92" loading="lazy" decoding="async"><span class="hm-cam-flash" aria-hidden="true"></span></button>
   </div>
  </div>
 </div>
</section>'''


def hub(t, lang):
    cards = []
    for d in t["doors"]:
        pills = "".join("<li>%s</li>" % e(p) for p in d["pills"])
        checks = "".join("<li>%s</li>" % e(c) for c in d["checks"])
        cards.append(f'''  <article class="hm-door {d["cls"]}">
   {frame(P[d["img"]], d["alt"], d["cap"], d["frame"], d["rot"], pos=d.get("pos"))}
   <h3 class="hm-h3">{e(d["title"])}</h3>
   <ul class="hm-pills" aria-label="{'Para' if lang == 'es' else 'For'}">{pills}</ul>
   <p class="hm-body">{e(d["body"])}</p>
   <ul class="hm-checks">{checks}</ul>
   <a class="hm-btn is-full" href="{d["href"]}">{e(d["btn"])}</a>
  </article>''')
    return f'''<section class="hm hm-hub" id="packages" lang="{lang}" aria-labelledby="hm-hub-h">
 <div class="hm-surf hm-pc is-sun">
  <h2 class="hm-h2" id="hm-hub-h">{e(t["hub_h2"])}</h2>
  <p class="hm-hand">{e(t["hub_hand"])}</p>
  <p class="hm-intro">{e(t["hub_intro"])}</p>
  <div class="hm-doors">
{chr(10).join(cards)}
  </div>
 </div>
</section>'''


def reviews(t, lang):
    qs = []
    for q, who, site, note in t["quotes"]:
        n = ' <span>(%s)</span>' % e(note) if note else ""
        qs.append(f'''  <figure class="hm-quote"><p class="hm-stars" role="img" aria-label="{e(t["stars_label"])}">{STARS}</p><blockquote>&ldquo;{e(q)}&rdquo;</blockquote><figcaption>{e(who)}, {e(site)}{n}</figcaption></figure>''')
    star = '<span aria-hidden="true">&#9733;</span>'
    return f'''<section class="hm hm-reviews rv-banner" lang="{lang}" aria-label="{e(t["rv_label"])}">
 <div class="hm-open">
  <div class="hm-rv-top">
   <div>
    <div class="hm-rv-big"><span class="rv-num" data-count="534">534</span><span class="hm-rv-word">{e(t["rv_word"])}</span></div>
    <p class="hm-rv-line"><span class="hm-stars" aria-hidden="true">{STARS}</span><strong>{e(t["rv_avg"])}</strong> &middot; <span class="rv-num" data-count="496">496</span> {e(t["rv_five"])}</p>
    <p class="hm-rv-sub">{e(t["rv_sub"])}</p>
   </div>
   <div class="hm-rv-side">
    <a class="hm-rv-google" href="https://search.google.com/local/reviews?placeid=ChIJh5fQpBu_9qURkk_LmXUk7iI" target="_blank" rel="noopener noreferrer">{GOOGLE_SVG}<span><strong><span class="rv-num" data-count="338">338</span> {e(t["rv_g"])}</strong><em>{e(t["rv_g2"])}</em></span></a>
    <ul class="hm-rv-tags">
     <li><strong>4.7 {star}</strong> Civitatis &middot; 130</li>
     <li><strong>4.9 {star}</strong> GuruWalk &middot; 37</li>
     <li><strong>4.8 {star}</strong> FreeTour.com &middot; 28</li>
     <li><strong>5.0 {star}</strong> Viator &middot; 1</li>
    </ul>
   </div>
  </div>
  <div class="hm-quotes">
{chr(10).join(qs)}
  </div>
 </div>
</section>'''


def book(t, lang):
    stops = "".join('<li><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg><div>%s</div></li>' % (ICONS[i], h) for i, h in t["stops"])
    es_on = lang == "es"
    a = lambda on: (' is-active', 'true') if on else ('', 'false')
    ae, aen = a(es_on), a(not es_on)
    return f'''<link rel="stylesheet" href="{SLIDER_CSS}">
<script src="{SLIDER_JS}" defer></script>
<!-- Free tour booking: Cal.com inline calendars (EN cal.com/marlonwalksla/free-tour-dtla, ES .../free-tour-dtla-espanol). Live times and calendar logic unchanged; script in home-sunlit.js. Dec 21: plain backup link to the Cal.com page, hidden by the script once the calendar shows, so a guest can always book. -->
<section class="hm hm-book" lang="{lang}" aria-labelledby="hm-book-h">
 <div class="hm-surf hm-pc is-sky">
  <div class="mwla-book" id="book">
   <div class="mwla-fgrid">
    <div class="mwla-fleft">
     <h2 class="mwla-book-title" id="hm-book-h">{e(t["book_h2"])}</h2>
     <p class="mwla-book-tag">{e(t["book_tag"])}</p>
     <p class="pc-line">{e(t["book_line"])}</p>
     <div class="mwla-inc" id="mwla-inc">
      <div class="mws" data-mws aria-label="{e(t["book_alt"])}"><div class="mws-stage"><div class="mws-slide">{frame(P["book"], t["book_alt"], t["book_cap"], "is-cream", "-1.2deg", " mwla-photo")}</div></div></div>
     </div>
     <ul class="mwla-stops">{stops}</ul>
    </div>
    <div class="mwla-fcard">
     <h3 class="mwla-card-h" data-i18n="cardh">{e(t["cardh"])}</h3>
     <div class="mwla-lang-switch" role="group" aria-label="{e(t["lang_label"])}">
      <div class="mwla-lang-pill">
       <button type="button" class="mwla-lang-opt{ae[0]}" id="mwla-lang-es" onclick="mwlaBookSet('es')" aria-pressed="{ae[1]}"><span class="mwla-lang-name">Espa&ntilde;ol</span><span class="mwla-lang-time">9:30 AM</span></button>
       <button type="button" class="mwla-lang-opt{aen[0]}" id="mwla-lang-en" onclick="mwlaBookSet('en')" aria-pressed="{aen[1]}"><span class="mwla-lang-name">English</span><span class="mwla-lang-time">12:30 PM</span></button>
      </div>
     </div>
     <div class="mwla-book-cals">
      <div class="mwla-book-cal" id="mwla-cal-en"{' style="display:none"' if es_on else ''}></div>
      <div class="mwla-book-cal" id="mwla-cal-es"{'' if es_on else ' style="display:none"'}></div>
     </div>
     <p class="mwla-cal-alt" id="mwla-cal-alt"><a id="mwla-cal-alt-link" href="https://cal.com/marlonwalksla/{'free-tour-dtla-espanol' if es_on else 'free-tour-dtla'}" target="_blank" rel="noopener">{e(t["cal_alt"])}</a></p>
     <p class="mwla-meet">{e(t["book_meet"])}</p>
    </div>
   </div>
  </div>
 </div>
</section>'''


def guides(t, lang):
    cards = []
    for tag, tb, tc, title, teaser, href, img, alt in t["gcards"]:
        pos = {"food": ' style="object-position:50% 20%"', "tourist": ' style="object-position:50% 30%"'}.get(img, "")
        cards.append(f'''   <a class="hm-gcard" style="{GC[img]}" href="{href}"><img src="{P[img]}" alt="{e(alt)}" width="112" height="112"{pos} loading="lazy" decoding="async"><span><span class="hm-h3" style="display:block">{e(title)}</span><p>{e(teaser)}</p><span class="hm-gfoot"><span class="hm-gcue">{e(t["g_cue"])} &rarr;</span><span class="hm-gtag" style="background:{tb};color:{tc}">{e(tag)}</span></span></span></a>''')
    return f'''<section class="hm hm-guides-sec" lang="{lang}" aria-labelledby="hm-g-h">
 <div class="hm-surf hm-pc is-blush">
  <div class="hm-guides">
   <div class="hm-guides-l">
    <h2 class="hm-h2" id="hm-g-h">{e(t["g_h2"])}</h2>
    <p class="hm-hand">{e(t["g_hand"])}</p>
    <p class="hm-body">{e(t["g_body"])}</p>
    <div class="hm-guide-act">
     <span class="hm-ernesto-guide-wrap"><span class="hm-tip-bubble"></span><button type="button" class="hm-ernesto-guide-btn" aria-label="{e(t["g_ern_label"])}" aria-expanded="false"><img src="{P["hike"]}" alt="" width="92" loading="lazy" decoding="async"></button></span>
     <span class="hm-tapcue" aria-hidden="true">{e(t["g_tap"])}</span>
    </div>
   </div>
   <div class="hm-guides-r">
    <div class="hm-gcards">
{chr(10).join(cards)}
    </div>
    <p class="hm-guides-more"><a class="hm-btn" href="{t["g_href"]}">{e(t["g_btn"])}</a></p>
   </div>
  </div>
 </div>
</section>'''


def meet(t, lang):
    # Embed slot "meet" holds Instagram + Meet (Dec 11: Instagram moved above Meet so the two pink cards never touch).
    return ig(t, lang) + "\n" + f'''<section class="hm hm-meet-sec" lang="{lang}" aria-labelledby="hm-m-h">
 <div class="hm-surf hm-pc is-blush">
  <div class="hm-meet">
   <figure class="hm-frame is-cream" style="--rot:1.5deg;--zoom:1.15;--origin:62% 80%;--pos:50% 85%"><span class="hm-crop"><img src="{P["meet"]}" alt="{e(t["m_alt"])}" loading="lazy" decoding="async"></span><figcaption>{e(t["m_cap"])}</figcaption></figure>
   <div class="hm-meet-r">
    <h2 class="hm-h2" id="hm-m-h">{e(t["m_h2"])}</h2>
    <p class="hm-hand">{e(t["m_hand"])}</p>
    {"".join('<p class="hm-body">%s</p>' % x for x in t["m_body"])}
    <a class="hm-btn" href="{t["m_href"]}">{e(t["m_link"])}</a>
   </div>
  </div>
 </div>
</section>'''


def ig(t, lang):
    i = 1 if lang == "en" else 2
    ph = "".join('<a class="hm-print" style="--rot:%s" href="%s" target="_blank" rel="noopener"><img src="%s" alt="%s" loading="lazy" decoding="async"></a>'
                 % (rot, IGURL, IMG + src, e(alts[i - 1])) for src, *alts, fr, rot in IG)
    return f'''<section class="hm hm-ig" lang="{lang}" aria-labelledby="hm-ig-h">
 <div class="hm-open">
  <h2 class="hm-h2" id="hm-ig-h">{e(t["ig_h2"])}</h2>
  <a class="hm-ig-handle" href="{IGURL}" target="_blank" rel="noopener">@MarlonWalksLA</a>
  <p class="hm-intro">{e(t["ig_intro"])}</p>
  <div class="hm-ig-grid">{ph}</div>
  <p class="hm-center"><a class="hm-btn" href="{IGURL}" target="_blank" rel="noopener">{e(t["ig_btn"])}</a></p>
 </div>
</section>'''


def igfaq(t, lang):
    i = 1 if lang == "en" else 2
    ph = "".join('<a class="hm-print" style="--rot:%s" href="%s" target="_blank" rel="noopener"><img src="%s" alt="%s" loading="lazy" decoding="async"></a>'
                 % (rot, IGURL, IMG + src, e(alts[i - 1])) for src, *alts, fr, rot in IG)
    items = []
    for k, (q, a) in enumerate(t["faq"]):
        items.append(f'''    <div class="hm-faq-item"><h3><button type="button" class="hm-faq-trigger" id="hm-fq{k}" aria-controls="hm-fa{k}" aria-expanded="false"><span>{e(q)}</span><span class="hm-faq-ico" aria-hidden="true"></span></button></h3><div class="hm-faq-panel" id="hm-fa{k}" role="region" aria-labelledby="hm-fq{k}"><div class="hm-faq-panel-inner"><p>{e(a)}</p></div></div></div>''')
    return f'''<section class="hm hm-faq-sec hm-last" id="faq" lang="{lang}" aria-labelledby="hm-f-h">
 <div class="hm-surf hm-bookend"><span class="hm-banner" aria-hidden="true"></span>
  <div class="hm-faq">
   <div class="hm-faq-l">
    <h2 class="hm-h2" id="hm-f-h">{e(t["f_h2"])}</h2>
    <p class="hm-body">{e(t["f_intro"])}</p>
    <span class="hm-ernesto-fact-wrap">
     <span class="hm-fact-bubble" role="status" aria-live="polite"></span>
     <button type="button" class="hm-ernesto-fact-btn" aria-label="{e(t["f_fact"][1])}" aria-expanded="false"><img class="hm-ernesto-fact-img" src="{P["frame"]}" alt="" width="104" loading="lazy" decoding="async"><span class="hm-ernesto-fact-pill">{e(t["f_fact"][0])}</span></button>
    </span>
    <div class="hm-faq-ctas">
     <a class="hm-btn" href="{t["f_b1"][1]}">{e(t["f_b1"][0])}</a>
     <a class="hm-btn is-agency" href="{t["f_link"][1]}">{e(t["f_link"][0])}</a>
    </div>
   </div>
   <div class="hm-faq-list">
{chr(10).join(items)}
   </div>
  </div>
 </div>
</section>
<script src="{CDN_JS}home-sunlit.js" defer></script>'''


BUILD = {"hero": hero, "hub": hub, "reviews": reviews, "book": book, "guides": guides, "meet": meet, "igfaq": igfaq}
BANNED = [r"—", r"hidden history", r"polaroid", r"instax", r"stamp", r"passport", r"\bteam\b", r"tour gratis"]


def visible_text(h):
    h = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", h)
    alts = " ".join(re.findall(r'(?:alt|aria-label)="([^"]*)"', h))
    return re.sub(r"<[^>]+>", " ", h) + " " + alts


DIMS = json.load(open(Path(__file__).with_name("home-sunlit-img-dims.json")))

def add_dims(h):
    """Give every <img> explicit width and height (from the image's real size) so the page does not jump while loading."""
    def fix(m):
        t = m.group(0)
        src = re.search(r'src="([^"]*)"', t)
        if not src or " height=" in t:
            return t
        d = DIMS.get(src.group(1).split("/")[-1])
        if not d:
            print("NO DIMS", src.group(1)); return t
        w = re.search(r' width="(\d+)"', t)
        if w:
            return t.replace(w.group(0), ' width="%s" height="%d"' % (w.group(1), round(int(w.group(1)) * d[1] / d[0])), 1)
        return t.replace("<img ", '<img width="%d" height="%d" ' % (d[0], d[1]), 1)
    return re.sub(r"<img [^>]*>", fix, h)

def main():
    OUT.mkdir(exist_ok=True)
    for lang, embeds in EMBEDS.items():
        t = T[lang]
        for n, (eid, name) in enumerate(embeds, 1):
            h = BUILD[name](t, lang) + "\n"
            txt = visible_text(h).lower()
            for b in BANNED:
                assert not re.search(b, txt), (lang, name, b)
            assert "LA Latin" not in h
            assert len(h) < 45000, (lang, name, len(h))
            (OUT / ("%s-%d-%s.html" % (lang, n, name))).write_text(add_dims(h))
    js = (ROOT / "page-embeds" / "home-sunlit.js").read_text()
    css = (ROOT / "page-embeds" / "home-sunlit.css").read_text()
    assert css.count("{") == css.count("}"), "css braces"
    for b in (r"—",):
        assert not re.search(b, js + css)
    print("wrote", len(list(OUT.glob("*.html"))), "embeds; assets pinned to", SHA)


if __name__ == "__main__":
    main()
