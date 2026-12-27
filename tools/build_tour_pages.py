#!/usr/bin/env python3
"""Individual tour pages, new pattern (Dec 9, 2026): words in Webflow, code in GitHub.

Each Webflow tour page holds ONE embed with the real text (headings, prices, stops, reviews, FAQ answers, alt text), so
the words are in the page HTML on load (search engines and AI tools that don't run scripts see them). The look and the
form script come from page-embeds/tour-page.css and page-embeds/tour-page.js, loaded from jsDelivr pinned to the
commit in tools/tour-assets-sha.txt.

Writes:
  tools/tour-embeds/<slug>.html       paste into the page's embed (element 1a57a50a-3883-dd48-647e-cedea579fac9)
  tools/tour-embeds/<slug>.head.html  paste into the page's head code (hreflang, Spanish page language)

If tour-page.css or .js change: commit, put the new hash in tools/tour-assets-sha.txt, run this again, paste.
Copy edits can be made straight in Webflow (then copy them back here) or here and re-pasted.

Dec 9 round 2 (Marlon): driving tours are a flat price for the group (he drives): Hollywood Sign and Sunset Hike $189
(about 3 hours), Date Night in Beverly Hills $189 (about 3 hours), both in one day $289 (about 6 hours). Each driving
page sells its own tour first; the other one is the add-on ("Add ..."). Booking box: one card per choice, laid out as
title / tour / time / price. Every page links to the free LA Tourist guide for people who
would rather go on their own.

Dec 26 (Marlon): no calendars on private tours, because he can't promise dates once his job starts. Every page has a request
form instead ("by request"); nothing is booked until Marlon confirms. The form hands its answers to a hidden native Webflow form
(#tour-native, e.g. "Sunset Hike Inquiry EN"), a separate element right after the embed. A new page needs that form added in Webflow.

Run from the repo root:  python3 tools/build_tour_pages.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "tour-embeds"
SHA = (ROOT / "tools" / "tour-assets-sha.txt").read_text().strip()
GH = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{SHA}/page-embeds/"
CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
SITE = "https://www.marlonwalksla.com"
WA = "https://wa.me/12692670410"

# Dec 14, 2026: explicit width/height on every photo (no layout jump; QA linter). Sizes cached in tools/tour-img-dims.json.
import json as _json, io as _io, urllib.request as _ur
_DIMS_F = ROOT / "tools" / "tour-img-dims.json"
_DIMS = _json.loads(_DIMS_F.read_text()) if _DIMS_F.exists() else {}
def wh(url):
    if url not in _DIMS:
        from PIL import Image
        data = _ur.urlopen(_ur.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
        w, h = Image.open(_io.BytesIO(data)).size
        _DIMS[url] = [w, h]
        _DIMS_F.write_text(_json.dumps(_DIMS, indent=1))
    w, h = _DIMS[url]
    return f'width="{w}" height="{h}" '
# Dec 14, 2026: notes added in Webflow after Dec 9, kept here so a rebuild does not drop them.
EXTRA_NOTE = {("sunset", "en"): "Bring comfortable shoes and water. If extreme heat or rain is expected, Marlon messages your group before the tour and you decide together."}

# What each tour costs the group (None = priced per person on the page).
PRICE = {"sunset": 189, "date": 189, "full": 289, "walk": None}


def money(x):
    return f"${x:,.2f}".replace(".00", "")


UI = {
 "en": dict(menu="/los-angeles-tours", back="All tours", pick="Pick your tour", just="Just this tour",
   wa_q="Want something different, or a bigger group?", wa_a="Message Marlon",
   pay_day="No payment now. Marlon will contact you with the payment details. Free cancellation up to 48 hours before.",
   group="for your group", stops_h="What you'll do", say_h="What guests say", faq_h="Good to know",
   diy_h="Rather explore on your own?", diy_a="Open the free LA Tourist guide", guide="/guides/la-tourist",
   stars="5 stars", lang="en"),
 "es": dict(menu="/excursiones-los-angeles", back="Todos los tours", pick="Elige tu tour", just="Solo este tour",
   wa_q="¿Quieres algo distinto, o son un grupo más grande?", wa_a="Escríbele a Marlon",
   pay_day="No pagas nada ahora. Marlon te contacta con los detalles del pago. Cancelación gratis hasta 48 horas antes.",
   group="por grupo", stops_h="Qué vas a hacer", say_h="Lo que dicen los invitados", faq_h="Bueno saberlo",
   diy_h="¿Prefieres ir por tu cuenta?", diy_a="Abre la guía gratis Turista en LA", guide="/guias/turista-en-la",
   stars="5 estrellas", lang="es"),
}

# Request form, the same on every page. The heading is each tour's "ask".
FORM = {
 "en": dict(sub="Let's plan your day in LA! Tell Marlon when you're coming, and he'll write back to plan it with you.",
   date="Your day", guests="How many guests?", lang="Tour language", name="Your name", email="Email", wa="WhatsApp or phone", opt="optional",
   notes="Anything Marlon should know?", send="Send my request", wait="Sending...",
   pay="No payment now. Marlon will contact you with the payment details. Free cancellation up to 48 hours before.",
   done_h="Thank you!", done="Marlon got your request and can't wait to show you LA. He'll write back to plan the day with you.",
   fail="That didn't go through. Try again, or message Marlon on WhatsApp.",
   need="Add your name, your email and the day you want.", ern="Ernesto the pi&ntilde;ata donkey ready for a hike"),
 "es": dict(sub="&iexcl;Planeemos tu d&iacute;a en LA! Dile a Marlon cu&aacute;ndo vienes y te escribe para planearlo contigo.",
   date="Tu d&iacute;a", guests="&iquest;Cu&aacute;ntas personas?", lang="Idioma del tour", name="Tu nombre", email="Correo", wa="WhatsApp o tel&eacute;fono", opt="opcional",
   notes="&iquest;Algo que Marlon deba saber?", send="Enviar mi solicitud", wait="Enviando...",
   pay="No pagas nada ahora. Marlon te contacta con los detalles del pago. Cancelaci&oacute;n gratis hasta 48 horas antes.",
   done_h="&iexcl;Gracias!", done="Marlon recibi&oacute; tu solicitud y tiene muchas ganas de mostrarte LA. Te va a escribir para planear el d&iacute;a contigo.",
   fail="No se pudo enviar. Intenta otra vez o escr&iacute;bele a Marlon por WhatsApp.",
   need="Pon tu nombre, tu correo y el d&iacute;a que quieres ir.", ern="Ernesto, el burrito pi&ntilde;ata, listo para la caminata"),
}
ERN_HIKE = "6ae4300bb3475c17e0bb3730_Hiking.avif"

# Real reviews (Marlon's review sheet). Translations are marked.
Q = {
 "phil": {"en": ("Marlon is a fun guide. As a lifetime resident of LA, he is very knowledgeable about the city's history and geography.", "Phil G., Google"),
          "es": ("Marlon es un guía divertido. Como vive en LA de toda la vida, sabe mucho de la historia y la geografía de la ciudad.", "Phil G., Google (traducido del inglés)")},
 "dilek": {"en": ("He was so friendly and patient, my husband loved the little game.", "Dilek K., FreeTour.com"),
           "es": ("Fue muy amable y paciente, a mi esposo le encantó el juego.", "Dilek K., FreeTour.com (traducido del inglés)")},
 "valeria": {"en": ("We went with our 8 and 10-year-old children, and it was a lot of fun.", "Valeria B., Google (translated from Spanish)"),
             "es": ("Fuimos con nuestros hijos de 8 y 10 años y fue muy divertido.", "Valeria B., Google")},
 "juan": {"en": ("Had so much fun and enjoyed his company.", "Juan Manuel A., Google"),
          "es": ("Nos divertimos muchísimo y disfrutamos su compañía.", "Juan Manuel A., Google (traducido del inglés)")},
 "addison": {"en": ("He also set up fun games that kept everyone engaged and frenzied in competition.", "Addison R., Google"),
             "es": ("También organizó juegos divertidos que mantuvieron a todos animados y compitiendo.", "Addison R., Google (traducido del inglés)")},
}

DRIVE_FAQ = {
 "en": [("What is included?", "Your guide, hotel pickup, drop-off, all the driving and parking, for up to 4 guests. Tickets and food are not included."),
        ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish. Pick the language in the form."),
        ("Is it good for kids and grandparents?", "Yes. Your group sets the pace, and Marlon plans breaks whenever the kids need them. We don't provide car seats."),
        ("How many people fit?", "Up to 4 guests in the car, one price for the group. Coming with more? Message Marlon.")],
 "es": [("¿Qué incluye?", "Tu guía, la recogida, el regreso al hotel, todo el manejo y el estacionamiento, para hasta 4 personas. Las entradas y la comida no están incluidas."),
        ("¿Es en español?", "Sí. Cada tour es todo en español o todo en inglés. Elige el idioma en el formulario."),
        ("¿Es bueno para niños y abuelos?", "Sí. El ritmo lo marca tu grupo, y Marlon hace pausas cuando los niños las necesiten. No tenemos sillas para el auto."),
        ("¿Cuántos caben?", "Hasta 4 personas en el auto, un solo precio por grupo. ¿Son más? Escríbele a Marlon.")],
}

DRIVE_NOTE = {"en": "About 1 to 1.5 hours in the car in all. The rest is outside.",
              "es": "En total, de 1 a 1.5 horas en el auto. El resto es afuera."}

DRIVE_DIY = {"en": "Our free LA Tourist guide has the Hollywood Sign, Griffith Observatory and Rodeo Drive, with directions, parking and tips. On your own, plan on rideshares between stops ($20 to $40 each) and parking.",
             "es": "Nuestra guía gratis Turista en LA tiene el letrero de Hollywood, el Observatorio Griffith y Rodeo Drive, con cómo llegar, estacionamiento y consejos. Por tu cuenta, calcula viajes en app entre paradas ($20 a $40 cada uno) y estacionamiento."}

TOURS = {
 "sunset": dict(tone="orange", label="Sunset Hike", add="full", quotes=["phil", "juan"],
   img="6ad92a2e8aa41f8f19ce753e_guest-griffith-park-and-observatory-04.webp",
   slug={"en": "hollywood-sign-sunset-hike", "es": "caminata-letrero-hollywood-atardecer"},
   en=dict(ask="Sunset hikes by request", name="Hollywood Sign and Sunset Hike", time="About 3 hours",
     facts="About 3 hours &middot; timed for the sunset &middot; hotel pickup &middot; up to 4 guests",
     btn="Join the Sunset Hike",
     lead="See the Hollywood Sign up close, hike up to Griffith Observatory and watch the sun go down over Los Angeles. Marlon picks you up, drives, parks and leads the way.",
     alt="Two guests watching the sunset over Los Angeles from Griffith Park",
     stops=[("Hotel pickup", "Marlon picks you up at your hotel or home.", "20 to 30 min drive"),
            ("Hollywood Walk of Fame", "Find your favorite stars. We park at Ovation Hollywood, where you can eat and take a break. Tell Marlon you want this stop and he plans it in.", "Optional"),
            ("Lake Hollywood Park", "The closest easy view of the Hollywood Sign. Pick your pose.", "15 min"),
            ("Griffith Park trail", "A short climb with the city opening up below you.", "20 to 30 min drive, then a 20 to 30 min hike"),
            ("Griffith Observatory", "Sunset over LA from the terraces, then the lights come on.", "1 hour"),
            ("Drop-off", "Back to your hotel, or keep going: add Date Night in Beverly Hills.", "20 to 40 min drive")],
     add_t="Add Date Night in Beverly Hills", add_line="After the sunset, Rodeo Drive and Urban Light or The Grove at night.", add_time="About 6 hours in all",
     faq=DRIVE_FAQ["en"],
     seo=("Hollywood Sign and Sunset Hike Tour | MarlonWalksLA",
          "Private Hollywood Sign and Griffith Observatory sunset hike with hotel pickup. About 3 hours, $189 for your group of up to 4, in English or Spanish.")),
   es=dict(ask="Caminatas al atardecer a pedido", name="Letrero de Hollywood y caminata al atardecer", time="Unas 3 horas",
     facts="Unas 3 horas &middot; a la hora del atardecer &middot; te recogemos &middot; hasta 4 personas",
     btn="Únete a la caminata",
     lead="Ve el letrero de Hollywood de cerca, sube al Observatorio Griffith y mira cómo se pone el sol sobre Los Ángeles. Marlon te recoge, maneja, estaciona y te guía.",
     alt="Dos invitados viendo el atardecer sobre Los Ángeles desde Griffith Park",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa.", "20 a 30 min en auto"),
            ("Paseo de la Fama de Hollywood", "Busca tus estrellas favoritas. Estacionamos en Ovation Hollywood, donde puedes comer y descansar. Dile a Marlon que quieres esta parada y él la agrega.", "Opcional"),
            ("Lake Hollywood Park", "La vista más cercana y fácil del letrero de Hollywood. Elige tu pose.", "15 min"),
            ("Sendero de Griffith Park", "Una subida corta con la ciudad abriéndose abajo.", "20 a 30 min en auto, luego 20 a 30 min de caminata"),
            ("Observatorio Griffith", "El atardecer sobre LA desde las terrazas, y luego se prenden las luces.", "1 hora"),
            ("Regreso", "De vuelta a tu hotel, o sigue la noche: agrega la Noche en Beverly Hills.", "20 a 40 min en auto")],
     add_t="Agrega la Noche en Beverly Hills", add_line="Después del atardecer, Rodeo Drive y Urban Light o The Grove de noche.", add_time="Unas 6 horas en total",
     faq=DRIVE_FAQ["es"],
     seo=("Letrero de Hollywood y Caminata al Atardecer | MarlonWalksLA",
          "Tour privado al letrero de Hollywood y al Observatorio Griffith al atardecer, te recogemos en tu hotel. Unas 3 horas, $189 por grupo de hasta 4, en español."))),

 "date": dict(tone="pink", label="Date Night", add="full", quotes=["dilek", "juan"],
   img="6ae45115ea1a111698dba65e_private%20urban%20lights.avif",
   slug={"en": "date-night-beverly-hills", "es": "noche-en-beverly-hills"},
   en=dict(ask="Date nights by request", name="Date Night in Beverly Hills", time="About 3 hours",
     facts="From 6 PM &middot; about 3 hours &middot; hotel pickup &middot; up to 4 guests",
     btn="Plan your Date Night",
     lead="The Beverly Hills sign, Rodeo Drive and its lights, then Urban Light or The Grove to end the night. Marlon drives, parks and takes the pictures, so you just enjoy the date.",
     alt="A couple hugging under the lamps of Urban Light at night, on an instant photo",
     stops=[("Hotel pickup", "Marlon picks you up at your hotel or home.", "20 to 30 min drive"),
            ("Beverly Hills sign and Rodeo Drive", "Your first photo of the night by the Beverly Hills sign, then window shopping and the lights of Rodeo Drive.", "1 hour"),
            ("Urban Light or The Grove", "Your pick: hundreds of old street lamps lit up at Urban Light, or the lights and shops of The Grove.", "20 min drive, then 30 min"),
            ("Drop-off", "Back to your hotel, or ask Marlon for a dinner spot nearby.", "20 to 40 min drive")],
     add_t="Add Hollywood Sign and Sunset Hike", add_line="Start earlier with the Hollywood Sign and a sunset hike to Griffith Observatory, then Date Night.", add_time="About 6 hours in all",
     faq=DRIVE_FAQ["en"][:3] + [("What about dinner?", "Dinner is not included. Marlon can suggest a spot near Rodeo Drive, Urban Light or The Grove."),
                                ("Can we bring friends?", "Yes. Up to 4 guests in the car, one price for the group. A double date works too.")],
     seo=("Date Night in Beverly Hills Tour | MarlonWalksLA",
          "Private date night: the Beverly Hills sign, Rodeo Drive and Urban Light or The Grove at night, with hotel pickup. About 3 hours, $189 for your group of up to 4.")),
   es=dict(ask="Noches en Beverly Hills a pedido", name="Noche en Beverly Hills", time="Unas 3 horas",
     facts="Desde las 6 PM &middot; unas 3 horas &middot; te recogemos &middot; hasta 4 personas",
     btn="Planea tu noche",
     lead="El letrero de Beverly Hills, Rodeo Drive y sus luces, y luego Urban Light o The Grove para cerrar la noche. Marlon maneja, estaciona y les toma las fotos, así que solo disfrutan la cita.",
     alt="Una pareja abrazada bajo las lámparas de Urban Light de noche, en una foto instantánea",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa.", "20 a 30 min en auto"),
            ("Letrero de Beverly Hills y Rodeo Drive", "La primera foto de la noche junto al letrero de Beverly Hills, luego vitrinas y las luces de Rodeo Drive.", "1 hora"),
            ("Urban Light o The Grove", "Tú eliges: cientos de faroles antiguos encendidos en Urban Light, o las luces y tiendas de The Grove.", "20 min en auto, luego 30 min"),
            ("Regreso", "De vuelta a tu hotel, o pídele a Marlon un lugar para cenar cerca.", "20 a 40 min en auto")],
     add_t="Agrega el letrero de Hollywood y la caminata al atardecer", add_line="Empieza más temprano con el letrero de Hollywood y una caminata al Observatorio Griffith al atardecer, y luego la Noche en Beverly Hills.", add_time="Unas 6 horas en total",
     faq=DRIVE_FAQ["es"][:3] + [("¿Y la cena?", "La cena no está incluida. Marlon te puede recomendar un lugar cerca de Rodeo Drive, Urban Light o The Grove."),
                                ("¿Podemos invitar a amigos?", "Sí. Hasta 4 personas en el auto, un solo precio por grupo. También sirve para una cita doble.")],
     seo=("Noche en Beverly Hills: Tour Privado | MarlonWalksLA",
          "Tour privado de noche: el letrero de Beverly Hills, Rodeo Drive y Urban Light o The Grove, te recogemos en tu hotel. Unas 3 horas, $189 por grupo de hasta 4."))),

 # Was "Beach Day" (driving). Dec 8: a walking tour, no hotel pickup. Dec 9 (Marlon): 1 to 5 PM in winter, ending at sunset
 # in Venice; itinerary from his Dec 5 Strava walk; photos from the Dec 5 group (permission standing for his uploads).
 "walk": dict(tone="blue", label="Beach Walk", add=None, quotes=["valeria", "addison"],
   img="6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp",
   cam_img="6b19185d16040ae0b2c6471f_marlon-santa-monica-pier-camera.webp",
   prints=["6b19185d0ce585a3032b74e9_print-santa-monica-route-66-family.webp", "6b19185d1d645c57e28cedfd_print-santa-monica-pier-railing.webp",
           "6b19185d5ece6462a34a21de_print-venice-beach-family-sunset.webp"],
   slug={"en": "santa-monica-venice-beach-walking-tour", "es": "tour-a-pie-santa-monica-venice-beach"},
   en=dict(ask="Beach walks by request", name="Santa Monica and Venice Beach Walking Tour", price="$69", per="per person",
     facts="About 4 hours &middot; about 4.5 flat miles &middot; starts at the Third Street Promenade &middot; ends at sunset in Venice",
     btn="Join the walk",
     lead="Walk from Santa Monica to Venice Beach with a local guide who is also your photographer. The Pier, the beach path and the Venice boardwalk, with instant photos along the way, ending with the sunset on Venice Beach.",
     alt="Marlon taking a selfie with a big group on Venice Beach at sunset",
     cam_alt="Marlon on the Santa Monica Pier with his instant camera, the Ferris wheel behind him",
     prints_alt=["Instant photo of a family at the Route 66 End of the Trail sign on the Santa Monica Pier",
                 "Instant photo of a guest with her arms up at the Santa Monica Pier railing",
                 "Instant photo of a family on Venice Beach at sunset"],
     cam_h="A guide and a photographer",
     cam_p=["Marlon brings an instant camera. At the best spots on the Pier and the beach he takes your photo, and the print develops in your hand while you walk.",
            "Everyone leaves with an instant photo. You enjoy the day, Marlon gets the shot."],
     stops=[("Third Street Promenade", "We meet by the Downtown Santa Monica Metro stop. Hello, and how the instant photos work.", "15 min"),
            ("Palisades Park", "The ocean view from the bluff, then down to the Pier.", "15 min"),
            ("Santa Monica Pier", "The Route 66 End of the Trail sign, Pacific Park and the end of the Pier. Instant photos here.", "75 min"),
            ("Beach path to Venice", "About 2 miles by the sand, with a stop on the beach. Marlon tells you how far before you ask.", "50 min"),
            ("Venice Beach", "The boardwalk, the Venice sign, Muscle Beach and the skate park.", "60 min"),
            ("Sunset on Venice Beach", "One last instant photo at golden hour, then Marlon's picks for food nearby. The tour ends at sunset.", "25 min")],
     note="Getting back: Big Blue Bus line 1 runs from Venice up Main Street to Downtown Santa Monica about every 10 minutes. $1.25 a ride when you tap a card or phone, and one card can pay for up to 5 people. Or take a rideshare. Marlon shows you the stop.",
     faq=[("When does it start?", "At 1 PM in winter, so we reach Venice Beach for the sunset. Later in spring and summer, when the sun sets later. Marlon confirms the time with you."),
          ("Where do we meet?", "At the Third Street Promenade in Santa Monica, by the Downtown Santa Monica Metro stop (E Line). Marlon sends you the exact spot."),
          ("What is included?", "Your guide and instant photos along the way. Food, Pacific Park rides and your ride back are not included."),
          ("How long is the walk?", "About 4.5 miles in 4 hours, all flat, at an easy pace with plenty of stops. Strollers are fine. Bring comfy shoes, water and a layer for the ocean breeze."),
          ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish. Pick the language in the form."),
          ("How do we get back?", "Big Blue Bus line 1 goes from Venice to Downtown Santa Monica about every 10 minutes ($1.25 with a tapped card or phone), or take a rideshare. Marlon shows you the stop."),
          ("How many people can come?", "The form is for up to 4 guests. Coming with more? Message Marlon.")],
     diy="Our free LA Tourist guide has the Santa Monica Pier and Venice Beach, with directions and tips, so you can walk it at your own pace.",
     seo=("Santa Monica and Venice Beach Walking Tour | MarlonWalksLA",
          "Walk from the Santa Monica Pier to Venice Beach with a local guide, with instant photos along the way. About 4 hours, $69 per person, English or Spanish.")),
   es=dict(ask="Caminatas por la playa a pedido", name="Walking tour por Santa Monica y Venice Beach", price="$69", per="por persona",
     facts="Unas 4 horas &middot; unas 4.5 millas planas &middot; empieza en la Third Street Promenade &middot; termina al atardecer en Venice",
     btn="Únete al tour",
     lead="Camina de Santa Monica a Venice Beach con un guía local que también es tu fotógrafo. El muelle, el camino junto a la playa y el malecón de Venice, con fotos instantáneas en el camino y el atardecer en Venice Beach para cerrar.",
     alt="Marlon tomándose una selfie con un grupo grande en Venice Beach al atardecer",
     cam_alt="Marlon en el muelle de Santa Monica con su cámara instantánea, la rueda de la fortuna detrás",
     prints_alt=["Foto instantánea de una familia en el letrero del final de la Ruta 66 en el muelle de Santa Monica",
                 "Foto instantánea de una invitada con los brazos arriba en el barandal del muelle de Santa Monica",
                 "Foto instantánea de una familia en Venice Beach al atardecer"],
     cam_h="Un guía y un fotógrafo",
     cam_p=["Marlon lleva una cámara instantánea. En los mejores lugares del muelle y la playa te toma la foto, y la foto se revela en tu mano mientras caminas.",
            "Todos se llevan una foto instantánea. Tú disfrutas el día, Marlon toma la foto."],
     stops=[("Third Street Promenade", "Nos vemos junto a la estación de Metro Downtown Santa Monica. Saludos, y cómo funcionan las fotos instantáneas.", "15 min"),
            ("Palisades Park", "La vista al mar desde el acantilado, y luego bajamos al muelle.", "15 min"),
            ("Muelle de Santa Monica", "El letrero del final de la Ruta 66, Pacific Park y la punta del muelle. Aquí van las fotos instantáneas.", "75 min"),
            ("Camino a Venice por la playa", "Unas 2 millas junto a la arena, con una parada en la playa. Marlon te dice cuánto falta antes de que preguntes.", "50 min"),
            ("Venice Beach", "El malecón, el letrero de Venice, Muscle Beach y el skate park.", "60 min"),
            ("Atardecer en Venice Beach", "Una última foto instantánea con la luz dorada y las recomendaciones de Marlon para comer cerca. El tour termina al atardecer.", "25 min")],
     note="Para regresar: la línea 1 del Big Blue Bus va de Venice por Main Street al centro de Santa Monica cada 10 minutos aprox. Cuesta $1.25 por viaje pagando con tarjeta o celular, y una tarjeta paga hasta 5 personas. O pide un viaje en app. Marlon te muestra la parada.",
     faq=[("¿A qué hora empieza?", "A la 1 PM en invierno, para llegar a Venice Beach con el atardecer. Más tarde en primavera y verano, cuando el sol se pone más tarde. Marlon te confirma la hora."),
          ("¿Dónde nos vemos?", "En la Third Street Promenade de Santa Monica, junto a la estación de Metro Downtown Santa Monica (línea E). Marlon te manda el punto exacto."),
          ("¿Qué incluye?", "Tu guía y fotos instantáneas en el camino. La comida, los juegos de Pacific Park y tu regreso no están incluidos."),
          ("¿Cuánto se camina?", "Unas 4.5 millas en 4 horas, todo plano, a paso tranquilo y con muchas paradas. Se puede ir con carriola. Trae zapatos cómodos, agua y algo para el viento del mar."),
          ("¿Es en español?", "Sí. Cada tour es todo en español o todo en inglés. Elige el idioma en el formulario."),
          ("¿Cómo regresamos?", "La línea 1 del Big Blue Bus va de Venice al centro de Santa Monica cada 10 minutos aprox. ($1.25 pagando con tarjeta o celular), o pide un viaje en app. Marlon te muestra la parada."),
          ("¿Cuántos pueden venir?", "El formulario es para hasta 4 personas. ¿Son más? Escríbele a Marlon.")],
     diy="Nuestra guía gratis Turista en LA tiene el muelle de Santa Monica y Venice Beach, con cómo llegar y consejos, para que lo camines a tu ritmo.",
     seo=("Walking Tour por Santa Monica y Venice Beach | MarlonWalksLA",
          "Camina del muelle de Santa Monica a Venice Beach con un guía local y fotos instantáneas en el camino. Unas 4 horas, $69 por persona, en español."))),
}


def a(s):
    """Attribute-safe text (alt text)."""
    return html.escape(html.unescape(s), quote=True)


def option(L, key, title, name, time, price, on):
    return (f'<button type="button" class="tq-opt{" is-on" if on else ""}" role="radio" aria-checked="{"true" if on else "false"}" data-pick="{key}">'
            f'<b>{title}</b><span>{name}</span><i>{time}</i><em>{price}</em></button>')


def request_form(key, lang, choice):
    t, d, F = TOURS[key], TOURS[key][lang], FORM[lang]
    price = f"${PRICE[key]}" if PRICE[key] else d["price"] + " per person"
    both = f' data-tour-full="Full Day: Sunset Hike + Date Night (${PRICE["full"]})"' if t["add"] else ""
    pay = F["pay"] if t["add"] else UI[lang]["pay_day"]
    opts = "".join(f"<option>{n}</option>" for n in (1, 2, 3, 4))
    langs = "".join(f'<option value="{v}"{" selected" if c == lang else ""}>{t}</option>' for c, v, t in (("en", "English", "English"), ("es", "Spanish", "Espa&ntilde;ol")))
    return f"""<h2 class="tq-h2">{d['ask']}</h2>
   <p class="tq-sub">{F['sub']}</p>{choice}
   <form class="tq-form" id="tq-form" novalidate data-tour="{t['label']} ({price})"{both} data-need="{F['need']}" aria-label="{d['ask']}">
    <label>{F['date']}<input type="date" name="Preferred date" required></label>
    <label>{F['guests']}<select name="Guests">{opts}</select></label>
    <label>{F['name']}<input type="text" name="Name" autocomplete="name" required></label>
    <label>{F['email']}<input type="email" name="Email" autocomplete="email" required></label>
    <label><span>{F['wa']} <small>({F['opt']})</small></span><input type="tel" name="WhatsApp" autocomplete="tel"></label>
    <label>{F['lang']}<select name="Language">{langs}</select></label>
    <label class="is-wide"><span>{F['notes']} <small>({F['opt']})</small></span><textarea name="Notes" rows="3"></textarea></label>
    <p class="tq-err is-wide" role="alert"></p>
    <button type="submit" class="tq-btn is-wide" data-wait="{F['wait']}">{F['send']}</button>
    <p class="tq-pay is-wide">{pay}</p>
   </form>
   <div class="tq-done" tabindex="-1" hidden><img {wh(CDN + ERN_HIKE)}src="{CDN + ERN_HIKE}" alt="{F['ern']}" loading="lazy" decoding="async"><h3>{F['done_h']}</h3><p>{F['done']}</p></div>
   <p class="tq-fail" tabindex="-1" hidden>{F['fail']}</p>"""


def embed(key, lang):
    t, L, d = TOURS[key], UI[lang], TOURS[key][lang]
    price = d.get("price") or money(PRICE[key])
    per = d.get("per") or L["group"]
    stops = "".join(f"<li><b>{s[0]}</b><em>{s[2]}</em><span>{s[1]}</span></li>" for s in d["stops"])
    note = d.get("note") or (DRIVE_NOTE[lang] if t["add"] else "")
    quotes = "".join(
        f'<figure class="tq-q"><blockquote>{Q[q][lang][0]}</blockquote><figcaption><span aria-label="{L["stars"]}">&#9733;&#9733;&#9733;&#9733;&#9733;</span> {Q[q][lang][1]}</figcaption></figure>'
        for q in t["quotes"])
    faq = "".join(f"<details><summary>{q}</summary><p>{ans}</p></details>" for q, ans in d["faq"])
    choice = ""
    if t["add"]:
        choice = ('\n   <div class="tq-choice" role="radiogroup" aria-label="' + L["pick"] + '">'
                  + option(L, "tour", L["just"], d["name"], d["time"], f'{money(PRICE[key])} {L["group"]}', True)
                  + option(L, "full", d["add_t"], d["add_line"], d["add_time"], f'{money(PRICE[t["add"]])} {L["group"]}', False)
                  + '</div>')
    cam = ""
    if d.get("cam_h"):
        prints = "".join(f'<img {wh(CDN + p)}src="{CDN + p}" alt="{a(al)}" loading="lazy" decoding="async">' for p, al in zip(t["prints"], d["prints_alt"]))
        cam = (f'\n  <div class="tq-cam"><figure class="tq-ph"><img {wh(CDN + t["cam_img"])}src="{CDN + t["cam_img"]}" alt="{a(d["cam_alt"])}" loading="lazy" decoding="async"></figure>'
               f'<div><h2>{d["cam_h"]}</h2>' + "".join(f"<p>{p}</p>" for p in d["cam_p"])
               + f'<div class="tq-prints">{prints}</div></div></div>')
    diy = d.get("diy") or DRIVE_DIY[lang]
    extra = f'\n  <p class="tq-note">{EXTRA_NOTE[(key, lang)]}</p>' if (key, lang) in EXTRA_NOTE else ""
    return f"""<!-- Tour page: {key} ({lang}). Words live here; look and form script: page-embeds/tour-page.css/.js @ {SHA[:7]}. Built by tools/build_tour_pages.py (Dec 9, 2026; Sunlit green Dec 14). -->
<link rel="stylesheet" href="{GH}tour-page.css">
<section class="tq" id="tour" data-tone="{t['tone']}" data-en="/{t['slug']['en']}" data-es="/{t['slug']['es']}" lang="{L['lang']}">
 <div class="tq-env"><div class="tq-in">
  <p class="tq-back"><a href="{L['menu']}">&larr; {L['back']}</a></p>
  <div class="tq-hero">
   <div class="tq-txt">
    <h1 class="tq-h1">{d['name']}</h1>
    <p class="tq-price">{price} <small>{per}</small></p>
    <p class="tq-facts">{d['facts']}</p>
    <p class="tq-lead">{d['lead']}</p>
    <a class="tq-btn" href="#tq-book">{d['btn']}</a>
   </div>
   <figure class="tq-ph"><img {wh(CDN + t['img'])}src="{CDN + t['img']}" alt="{a(d['alt'])}" loading="eager" decoding="async" fetchpriority="high"></figure>
  </div>{cam}
  <h2 class="tq-h2">{L['stops_h']}</h2>
  <ol class="tq-stops">{stops}</ol>
  <p class="tq-note">{note}</p>{extra}
  <h2 class="tq-h2">{L['say_h']}</h2>
  <div class="tq-qs">{quotes}</div>
  <div class="tq-book" id="tq-book">
   {request_form(key, lang, choice)}
   <p class="tq-wa">{L['wa_q']} <a href="{WA}" target="_blank" rel="noopener">{L['wa_a']} &rarr;</a></p>
  </div>
  <h2 class="tq-h2">{L['faq_h']}</h2>
  <div class="tq-faq">{faq}</div>
  <div class="tq-diy"><h2>{L['diy_h']}</h2><p>{diy}</p><a href="{L['guide']}">{L['diy_a']} &rarr;</a></div>
  <p class="tq-back tq-back-end"><a href="{L['menu']}">&larr; {L['back']}</a></p>
 </div></div>
</section>
<script src="{GH}tour-page.js" defer></script>
"""


def head(key, lang):
    s = TOURS[key]["slug"]
    out = [f"<!-- Tour page head (Dec 9, 2026, tools/build_tour_pages.py): hreflang pair{' and Spanish page language' if lang == 'es' else ''}. -->",
           f'<link rel="alternate" hreflang="en" href="{SITE}/{s["en"]}" />',
           f'<link rel="alternate" hreflang="es" href="{SITE}/{s["es"]}" />',
           f'<link rel="alternate" hreflang="x-default" href="{SITE}/{s["en"]}" />']
    if lang == "es":
        out.append("<script>document.documentElement.lang='es';</script>")
    return "\n".join(out) + "\n"


def main():
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.html"):
        f.unlink()
    for k in TOURS:
        for lang in ("en", "es"):
            slug = TOURS[k]["slug"][lang]
            e = embed(k, lang)
            assert "—" not in e, (k, lang, "em dash")
            words = re.sub(r'src="[^"]*"', "", e)  # file names may keep their old names
            assert "olaroid" not in words and "Instax" not in words, (k, lang, "photo wording")
            assert len(e) < 45000, (k, lang, len(e))
            (OUT / f"{slug}.html").write_text(e)
            (OUT / f"{slug}.head.html").write_text(head(k, lang))
            print(f"{slug}: {len(e)} characters")


if __name__ == "__main__":
    main()
