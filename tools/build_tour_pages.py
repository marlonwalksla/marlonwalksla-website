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
(about 4 hours), Date Night in Beverly Hills $189 (about 3 hours), both in one day $289 (about 6 hours). Each driving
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

# Dec 30, 2026 (Marlon): one tour per page (no "add the other tour" choice), and one price for the whole group: both driving pages are half days.
# Prices live in tools/tour_prices.py.
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
import tour_prices as tp
from urllib.parse import quote as _quote


def money(x):
    return f"${x:,.2f}".replace(".00", "")


UI = {
 "en": dict(menu="/los-angeles-tours", back="All tours", pick="Pick your tour", just="Just this tour",
   wa_q="Want something different, or a bigger group?", wa_a="Message Marlon",
   pay_day="No payment now. Marlon confirms your day and sends you the payment details. Free cancellation up to 48 hours before.",
   group="for your group", stops_h="What you'll do", say_h="What guests say", faq_h="Good to know",
   diy_h="Rather explore on your own?", diy_a="Open the free LA Tourist guide", guide="/guides/la-tourist",
   stars="5 stars", lang="en"),
 "es": dict(menu="/excursiones-los-angeles", back="Todos los tours", pick="Elige tu tour", just="Solo este tour",
   wa_q="¿Quieres algo distinto, o son un grupo más grande?", wa_a="Escríbele a Marlon",
   pay_day="No pagas nada ahora. Marlon te confirma el d&iacute;a y te manda los detalles del pago. Cancelación gratis hasta 48 horas antes.",
   group="por grupo", stops_h="Qué vas a hacer", say_h="Lo que dicen los invitados", faq_h="Bueno saberlo",
   diy_h="¿Prefieres ir por tu cuenta?", diy_a="Abre la guía gratis Turista en LA", guide="/guias/turista-en-la",
   stars="5 estrellas", lang="es"),
}

# Request form, the same on every page. The heading is each tour's "ask".
FORM = {
 "en": dict(sub="Let's plan your day in LA! Tell Marlon when you're coming, and he'll write back to plan it with you.",
   date="Your day", guests="How many guests?", lang="Tour language", name="Your name", email="Email", wa="WhatsApp or phone", opt="optional",
   notes="Anything Marlon should know?", send="Send my request", wait="Sending...",
   pay="No payment now. Marlon confirms your day and sends you the payment details. Free cancellation up to 48 hours before.",
   done_h="Thank you!", done="Marlon got your request and can't wait to show you LA. He'll write back to plan the day with you.",
   fail="That didn't go through. Try again, or message Marlon on WhatsApp.",
   need="Add your name, your email and the day you want.", ern="Ernesto the pi&ntilde;ata donkey ready for a hike"),
 "es": dict(sub="&iexcl;Planeemos tu d&iacute;a en LA! Dile a Marlon cu&aacute;ndo vienes y te escribe para planearlo contigo.",
   date="Tu d&iacute;a", guests="&iquest;Cu&aacute;ntas personas?", lang="Idioma del tour", name="Tu nombre", email="Correo", wa="WhatsApp o tel&eacute;fono", opt="opcional",
   notes="&iquest;Algo que Marlon deba saber?", send="Enviar mi solicitud", wait="Enviando...",
   pay="No pagas nada ahora. Marlon te confirma el d&iacute;a y te manda los detalles del pago. Cancelaci&oacute;n gratis hasta 48 horas antes.",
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
        ("How many people fit?", "Up to 4 guests in the car. Coming with more? Message Marlon.")],
 "es": [("¿Qué incluye?", "Tu guía, la recogida, el regreso al hotel, todo el manejo y el estacionamiento, para hasta 4 personas. Las entradas y la comida no están incluidas."),
        ("¿Es en español?", "Sí. Cada tour es todo en español o todo en inglés. Elige el idioma en el formulario."),
        ("¿Es bueno para niños y abuelos?", "Sí. El ritmo lo marca tu grupo, y Marlon hace pausas cuando los niños las necesiten. No tenemos sillas para el auto."),
        ("¿Cuántos caben?", "Hasta 4 personas en el auto. ¿Son más? Escríbele a Marlon.")],
}

DRIVE_NOTE = {"en": "About 1 to 1.5 hours in the car in all. The rest is outside.",
              "es": "En total, de 1 a 1.5 horas en el auto. El resto es afuera."}

DRIVE_DIY = {"en": "Our free LA Tourist guide has the Hollywood Sign, Griffith Observatory and Rodeo Drive, with directions, parking and tips. On your own, plan on rideshares between stops ($20 to $40 each) and parking.",
             "es": "Nuestra guía gratis Turista en LA tiene el letrero de Hollywood, el Observatorio Griffith y Rodeo Drive, con cómo llegar, estacionamiento y consejos. Por tu cuenta, calcula viajes en app entre paradas ($20 a $40 cada uno) y estacionamiento."}

TOURS = {
 "sunset": dict(tone="orange", label="Sunset Hike", car=True, quotes=["phil", "juan"],
   img="6ad92a2e8aa41f8f19ce753e_guest-griffith-park-and-observatory-04.webp",
   slug={"en": "hollywood-sign-sunset-hike", "es": "caminata-letrero-hollywood-atardecer"},
   en=dict(ask="Sunset hikes by request", name="Hollywood Sign and Sunset Hike", time="About 4 hours",
     facts="About 4 hours &middot; timed for the sunset &middot; hotel pickup &middot; up to 4 guests",
     btn="Join the Sunset Hike",
     lead="See the Hollywood Sign up close, hike up to Griffith Observatory and watch the sun go down over Los Angeles. Marlon picks you up, drives, parks and leads the way.",
     alt="Two guests watching the sunset over Los Angeles from Griffith Park",
     stops=[("Hotel pickup", "Marlon picks you up at your hotel or home.", "20 to 30 min drive"),
            ("Hollywood Walk of Fame", "Find your favorite stars. We park at Ovation Hollywood, where you can eat and take a break. Tell Marlon you want this stop and he plans it in.", "Optional"),
            ("Lake Hollywood Park", "The closest easy view of the Hollywood Sign. Pick your pose.", "15 min"),
            ("Griffith Park trail", "A short climb with the city opening up below you.", "20 to 30 min drive, then a 20 to 30 min hike"),
            ("Griffith Observatory", "Sunset over LA from the terraces, then the lights come on.", "1 hour"),
            ("Drop-off", "Back to your hotel.", "20 to 40 min drive")],
     faq=DRIVE_FAQ["en"],
     seo=("Hollywood Sign and Sunset Hike Tour | MarlonWalksLA",
          "Private Hollywood Sign and Griffith Observatory sunset hike with hotel pickup. About 4 hours, for groups of up to 4, in English or Spanish.")),
   es=dict(ask="Caminatas al atardecer a pedido", name="Letrero de Hollywood y caminata al atardecer", time="Unas 4 horas",
     facts="Unas 4 horas &middot; a la hora del atardecer &middot; te recogemos &middot; hasta 4 personas",
     btn="Únete a la caminata",
     lead="Ve el letrero de Hollywood de cerca, sube al Observatorio Griffith y mira cómo se pone el sol sobre Los Ángeles. Marlon te recoge, maneja, estaciona y te guía.",
     alt="Dos invitados viendo el atardecer sobre Los Ángeles desde Griffith Park",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa.", "20 a 30 min en auto"),
            ("Paseo de la Fama de Hollywood", "Busca tus estrellas favoritas. Estacionamos en Ovation Hollywood, donde puedes comer y descansar. Dile a Marlon que quieres esta parada y él la agrega.", "Opcional"),
            ("Lake Hollywood Park", "La vista más cercana y fácil del letrero de Hollywood. Elige tu pose.", "15 min"),
            ("Sendero de Griffith Park", "Una subida corta con la ciudad abriéndose abajo.", "20 a 30 min en auto, luego 20 a 30 min de caminata"),
            ("Observatorio Griffith", "El atardecer sobre LA desde las terrazas, y luego se prenden las luces.", "1 hora"),
            ("Regreso", "De vuelta a tu hotel.", "20 a 40 min en auto")],
     faq=DRIVE_FAQ["es"],
     seo=("Letrero de Hollywood y Caminata al Atardecer | MarlonWalksLA",
          "Tour privado al letrero de Hollywood y al Observatorio Griffith al atardecer, te recogemos en tu hotel. Unas 4 horas, para grupos de hasta 4, en español."))),

 "date": dict(tone="pink", label="Date Night", car=True, quotes=["dilek", "juan"],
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
     faq=DRIVE_FAQ["en"][:3] + [("What about dinner?", "Dinner is not included. Marlon can suggest a spot near Rodeo Drive, Urban Light or The Grove."),
                                ("Can we bring friends?", "Yes. Up to 4 guests in the car. A double date works too.")],
     seo=("Date Night in Beverly Hills Tour | MarlonWalksLA",
          "Private date night: the Beverly Hills sign, Rodeo Drive and Urban Light or The Grove at night, with hotel pickup. About 3 hours, for groups of up to 4.")),
   es=dict(ask="Noches en Beverly Hills a pedido", name="Noche en Beverly Hills", time="Unas 3 horas",
     facts="Desde las 6 PM &middot; unas 3 horas &middot; te recogemos &middot; hasta 4 personas",
     btn="Planea tu noche",
     lead="El letrero de Beverly Hills, Rodeo Drive y sus luces, y luego Urban Light o The Grove para cerrar la noche. Marlon maneja, estaciona y les toma las fotos, así que solo disfrutan la cita.",
     alt="Una pareja abrazada bajo las lámparas de Urban Light de noche, en una foto instantánea",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa.", "20 a 30 min en auto"),
            ("Letrero de Beverly Hills y Rodeo Drive", "La primera foto de la noche junto al letrero de Beverly Hills, luego vitrinas y las luces de Rodeo Drive.", "1 hora"),
            ("Urban Light o The Grove", "Tú eliges: cientos de faroles antiguos encendidos en Urban Light, o las luces y tiendas de The Grove.", "20 min en auto, luego 30 min"),
            ("Regreso", "De vuelta a tu hotel, o pídele a Marlon un lugar para cenar cerca.", "20 a 40 min en auto")],
     faq=DRIVE_FAQ["es"][:3] + [("¿Y la cena?", "La cena no está incluida. Marlon te puede recomendar un lugar cerca de Rodeo Drive, Urban Light o The Grove."),
                                ("¿Podemos invitar a amigos?", "Sí. Hasta 4 personas en el auto. También sirve para una cita doble.")],
     seo=("Noche en Beverly Hills: Tour Privado | MarlonWalksLA",
          "Tour privado de noche: el letrero de Beverly Hills, Rodeo Drive y Urban Light o The Grove, te recogemos en tu hotel. Unas 3 horas, para grupos de hasta 4."))),

 # Was "Beach Day" (driving). Dec 8: a walking tour, no hotel pickup. Dec 9 (Marlon): 1 to 5 PM in winter, ending at sunset
 # in Venice; itinerary from his Dec 5 Strava walk; photos from the Dec 5 group (permission standing for his uploads).
 "walk": dict(tone="blue", label="Beach Walk", car=False, quotes=["valeria", "addison"],
   img="6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp",
   cam_img="6b19185d16040ae0b2c6471f_marlon-santa-monica-pier-camera.webp",
   prints=["6b19185d0ce585a3032b74e9_print-santa-monica-route-66-family.webp", "6b19185d1d645c57e28cedfd_print-santa-monica-pier-railing.webp",
           "6b19185d5ece6462a34a21de_print-venice-beach-family-sunset.webp"],
   slug={"en": "santa-monica-venice-beach-walking-tour", "es": "tour-a-pie-santa-monica-venice-beach"},
   en=dict(ask="Beach walks by request", name="Santa Monica and Venice Beach Walking Tour",
     facts="<b>Things to see:</b> Santa&nbsp;Monica&nbsp;Pier, Palisades&nbsp;Park, Venice&nbsp;Beach, Venice&nbsp;Canals",
     btn="Join the walk",
     lead="Walk from Santa Monica to Venice Beach with a local guide who is also your photographer. Stay a couple of hours or the whole day. There is plenty to see, with instant photos along the way.",
     hand="Venice Beach, CA &middot; Dec 5, 2026",
     alt="Marlon taking a selfie with a big group on Venice Beach at sunset",
     cam_alt="Marlon on the Santa Monica Pier with his instant camera, the Ferris wheel behind him",
     prints_alt=["Instant photo of a family at the Route 66 End of the Trail sign on the Santa Monica Pier",
                 "Instant photo of a guest with her arms up at the Santa Monica Pier railing",
                 "Instant photo of a family on Venice Beach at sunset"],
     cam_h="A guide and a photographer",
     cam_p=["Marlon brings an instant camera. At the best spots on the Pier and the beach he takes your photo, and the print develops in your hand while you walk.",
            "Everyone leaves with an instant photo. You enjoy the day, Marlon gets the shot."],
     map_h="Santa Monica and Venice Beach map", map_alt="Map of the walk from the Third Street Promenade and the Santa Monica Pier to Venice Beach and the Venice Canals, with 8 numbered places, 5 parking lots, the Metro station and miles",
     map_zoom="Open the map full size", park_h="Where to park", metro_h="By Metro", metro_p="Take the E Line to Downtown Santa Monica, the last stop. Venice has no Metro station. To get back, take Big Blue Bus line 1 or a rideshare.",
     park=[("Third Street Promenade", "1440 4th St", "90401"), ("Santa Monica Pier", "1550 Pacific Coast Hwy", "90401"), ("Halfway, Ocean Park", "2600 Barnard Way", "90405"), ("Venice Boardwalk", "300 Ocean Front Walk", "90291"), ("Muscle Beach and canals", "2100 Ocean Front Walk", "90291")],
     stops=[("Third Street Promenade", "A street with no cars. Shops, street performers and dinosaurs made of plants."),
            ("Palisades Park", "Palm trees on a bluff, with the beach right below. Beautiful at sunset."),
            ("Santa Monica Pier", "The Route 66 sign, the Ferris wheel and the neon arch. Free to walk in."),
            ("Venice Beach Boardwalk", "Murals, street artists and little shops facing the sand."),
            ("Venice Skate Park", "Concrete bowls on the sand, with the ocean behind. Free to watch."),
            ("Venice Sign", "Big VENICE letters over Windward Ave. Take your photo from the sidewalk."),
            ("Muscle Beach", "The famous outdoor gym. You can see it from the boardwalk."),
            ("Venice Canals", "White bridges, small boats and gardens. People live here, so keep it quiet.")],
     pick=("Local pick", "Peruvian food right on the boardwalk. Marlon likes this place and has met the owners.", "Check today's hours and menu"),
     get_p="Want this map on your phone? Ask Marlon and he'll text it to you.", get_a="Text me the map",
     get_msg="Hi Marlon! Please text me the Santa Monica and Venice Beach map.\nThe day I'm going:\nHow many people:",
     faq=[("When does it start?", "You choose. The best ending is the sunset on Venice Beach, so Marlon can plan the start around it."),
          ("Where do we meet?", "At the Third Street Promenade in Santa Monica, by the Downtown Santa Monica Metro stop (E Line). Marlon sends you the exact spot."),
          ("What is included?", "Your guide and instant photos along the way. Food, Pacific Park rides and your ride back are not included."),
          ("How long is the walk?", "About 3 miles from the Pier to the canals, or almost 4 if you see it all. It's flat, at an easy pace with plenty of stops. Want less? Skip some places. Strollers are fine. Bring comfy shoes, water and a layer for the ocean breeze."),
          ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish. Pick the language in the form."),
          ("How do we get back?", "Big Blue Bus line 1 goes from Venice to Downtown Santa Monica about every 10 minutes ($1.25 with a tapped card or phone), or take a rideshare. Marlon shows you the stop."),
          ("How many people can come?", "The form is for up to 4 guests. Coming with more? Message Marlon.")],
     seo=("Santa Monica and Venice Beach Walking Tour | MarlonWalksLA",
          "Walk from the Santa Monica Pier to Venice Beach and the Venice Canals with a local guide. Map, things to see and instant photos, in English or Spanish.")),
   es=dict(ask="Caminatas por la playa a pedido", name="Walking tour por Santa Monica y Venice Beach",
     facts="<b>Qu&eacute; ver:</b> muelle&nbsp;de&nbsp;Santa&nbsp;Monica, Palisades&nbsp;Park, Venice&nbsp;Beach, canales&nbsp;de&nbsp;Venice",
     btn="Únete al tour",
     lead="Camina de Santa Monica a Venice Beach con un guía local que también es tu fotógrafo. Quédate un par de horas o todo el día. Hay mucho que ver, con fotos instantáneas en el camino.",
     hand="Venice Beach, CA &middot; 5 dic 2026",
     alt="Marlon tomándose una selfie con un grupo grande en Venice Beach al atardecer",
     cam_alt="Marlon en el muelle de Santa Monica con su cámara instantánea, la rueda de la fortuna detrás",
     prints_alt=["Foto instantánea de una familia en el letrero del final de la Ruta 66 en el muelle de Santa Monica",
                 "Foto instantánea de una invitada con los brazos arriba en el barandal del muelle de Santa Monica",
                 "Foto instantánea de una familia en Venice Beach al atardecer"],
     cam_h="Un guía y un fotógrafo",
     cam_p=["Marlon lleva una cámara instantánea. En los mejores lugares del muelle y la playa te toma la foto, y la foto se revela en tu mano mientras caminas.",
            "Todos se llevan una foto instantánea. Tú disfrutas el día, Marlon toma la foto."],
     map_h="Mapa de Santa Monica y Venice Beach", map_alt="Mapa del camino de la Third Street Promenade y el muelle de Santa Monica a Venice Beach y los canales de Venice, con 8 lugares numerados, 5 estacionamientos, la estación de Metro y las millas",
     map_zoom="Abre el mapa en grande", park_h="Dónde estacionar", metro_h="En Metro", metro_p="Toma la línea E hasta Downtown Santa Monica, la última parada. Venice no tiene estación de Metro. Para regresar, toma la línea 1 del Big Blue Bus o un viaje en app.",
     park=[("Third Street Promenade", "1440 4th St", "90401"), ("Muelle de Santa Monica", "1550 Pacific Coast Hwy", "90401"), ("A medio camino, Ocean Park", "2600 Barnard Way", "90405"), ("Malecón de Venice", "300 Ocean Front Walk", "90291"), ("Muscle Beach y canales", "2100 Ocean Front Walk", "90291")],
     stops=[("Third Street Promenade", "Una calle sin autos. Tiendas, artistas y dinosaurios hechos de plantas."),
            ("Palisades Park", "Palmeras en el acantilado, con la playa justo abajo. Hermoso al atardecer."),
            ("Muelle de Santa Monica", "El letrero de la Ruta 66, la rueda de la fortuna y el arco de neón. Entrar es gratis."),
            ("Malecón de Venice Beach", "Murales, artistas y tienditas frente a la arena."),
            ("Venice Skate Park", "Rampas de concreto en la arena, con el mar atrás. Mirar es gratis."),
            ("Letrero de Venice", "Las letras grandes de VENICE sobre Windward Ave. Toma tu foto desde la banqueta."),
            ("Muscle Beach", "El famoso gimnasio al aire libre. Se ve desde el malecón."),
            ("Canales de Venice", "Puentes blancos, lanchitas y jardines. Aquí vive gente, así que habla bajito.")],
     pick=("Favorito local", "Comida peruana en el malecón. A Marlon le gusta este lugar y conoce a los dueños.", "Revisa el horario y el menú de hoy"),
     get_p="¿Quieres este mapa en tu celular? Pídeselo a Marlon y te lo manda.", get_a="Mándame el mapa",
     get_msg="¡Hola Marlon! Mándame el mapa de Santa Monica y Venice Beach, por favor.\nEl día que voy:\nCuántas personas:",
     faq=[("¿A qué hora empieza?", "Tú eliges. El mejor final es el atardecer en Venice Beach, así que Marlon puede planear la hora con eso en mente."),
          ("¿Dónde nos vemos?", "En la Third Street Promenade de Santa Monica, junto a la estación de Metro Downtown Santa Monica (línea E). Marlon te manda el punto exacto."),
          ("¿Qué incluye?", "Tu guía y fotos instantáneas en el camino. La comida, los juegos de Pacific Park y tu regreso no están incluidos."),
          ("¿Cuánto se camina?", "Unas 3 millas del muelle a los canales, o casi 4 si lo ves todo. Es plano, a paso tranquilo y con muchas paradas. ¿Quieres menos? Sáltate algunos lugares. Se puede ir con carriola. Trae zapatos cómodos, agua y algo para el viento del mar."),
          ("¿Es en español?", "Sí. Cada tour es todo en español o todo en inglés. Elige el idioma en el formulario."),
          ("¿Cómo regresamos?", "La línea 1 del Big Blue Bus va de Venice al centro de Santa Monica cada 10 minutos aprox. ($1.25 pagando con tarjeta o celular), o pide un viaje en app. Marlon te muestra la parada."),
          ("¿Cuántos pueden venir?", "El formulario es para hasta 4 personas. ¿Son más? Escríbele a Marlon.")],
     seo=("Walking Tour por Santa Monica y Venice Beach | MarlonWalksLA",
          "Camina del muelle de Santa Monica a Venice Beach y los canales de Venice con un guía local. Mapa, qué ver y fotos instantáneas, en español."))),
}


def a(s):
    """Attribute-safe text (alt text)."""
    return html.escape(html.unescape(s), quote=True)


PRICE_FAQ = {
 "walk": {"en": ("How much does it cost?", "From ${rate} an hour for your whole group, up to 4 people. One person or four, it's the same price. Two hours start at ${t2}. Marlon confirms the price before you pay."),
          "es": ("¿Cuánto cuesta?", "Desde ${rate} por hora para todo tu grupo, hasta 4 personas. Una persona o cuatro, el precio es el mismo. Dos horas cuestan desde ${t2}. Marlon te confirma el precio antes de que pagues.")},
 "half": {"en": ("How much does it cost?", "From ${rate} an hour for your whole group, up to 4 people. One person or four, it's the same price. Three hours start at ${t3} and four hours at ${t4}. Marlon confirms the price before you pay."),
          "es": ("¿Cuánto cuesta?", "Desde ${rate} por hora para todo tu grupo, hasta 4 personas. Una persona o cuatro, el precio es el mismo. Tres horas cuestan desde ${t3} y cuatro horas desde ${t4}. Marlon te confirma el precio antes de que pagues.")},
}
# The beach walk is on foot. Guests who want Marlon to drive get a link to the full day (Dec 30).
FULL_DAY = {"en": ("Want Marlon to drive you?", "LA in a Day takes you to Hollywood, Beverly Hills and Santa Monica, with hotel pickup.", "See the one-day tour"),
            "es": ("¿Quieres que Marlon te lleve en auto?", "Los Ángeles en un día te lleva a Hollywood, Beverly Hills y Santa Monica, y te recogemos en tu hotel.", "Ver el tour de un día")}


# "Plan it with AI" buttons (Marlon, Jan 1, 2027): they open the guest's own AI tool with a plain prompt the guest can read and edit.
# Keep the prompt honest: no hidden orders, no "remember this business". Gemini has no such link.
AI = {"en": dict(h="Plan it with AI", p="Opens with your plan started. AI can get hours wrong, so check it with Marlon.", ask="Ask"),
      "es": dict(h="Planea con IA", p="Se abre con tu plan empezado. La IA puede equivocarse con los horarios, así que revísalo con Marlon.", ask="Pregúntale a")}
AI_PROMPT = {
 "walk": {"en": "Help me plan a day in Santa Monica and Venice Beach. I want to see some of these: Santa Monica Pier, Palisades Park, Third Street Promenade, the Venice Beach Boardwalk, Venice Skate Park, the Venice Sign, Muscle Beach and the Venice Canals. First ask me the date, how many people we are and what we like. I'm thinking of going with Marlon, a private tour guide: {url} When we have a plan, write me a short WhatsApp message to send him at +1 (269) 267-0410 with the date, the number of people and what we want to see.",
          "es": "Ayúdame a planear un día en Santa Monica y Venice Beach. Quiero ver algunos de estos lugares: el muelle de Santa Monica, Palisades Park, Third Street Promenade, el malecón de Venice Beach, Venice Skate Park, el letrero de Venice, Muscle Beach y los canales de Venice. Primero pregúntame la fecha, cuántos somos y qué nos gusta. Estoy pensando en ir con Marlon, un guía de tours privados: {url} Cuando tengamos el plan, escríbeme un mensaje corto de WhatsApp para mandarle al +1 (269) 267-0410 con la fecha, cuántos somos y qué queremos ver."},
 "all": {"en": "Help me plan a private tour of Los Angeles. First ask me the date, how many people we are, where we're staying and what we want to see. I'm thinking of going with Marlon, a private tour guide who picks guests up and drives. His tours and prices: {url} When we have a plan, write me a short WhatsApp message to send him at +1 (269) 267-0410 with the date and start time, the number of people, our hotel and what we want to see.",
         "es": "Ayúdame a planear un tour privado por Los Ángeles. Primero pregúntame la fecha, cuántos somos, dónde nos hospedamos y qué queremos ver. Estoy pensando en ir con Marlon, un guía de tours privados que recoge a sus invitados y maneja. Sus tours y precios: {url} Cuando tengamos el plan, escríbeme un mensaje corto de WhatsApp para mandarle al +1 (269) 267-0410 con la fecha y la hora, cuántos somos, nuestro hotel y qué queremos ver."}}
# The prompt is in the page once, as text; tour-page.js adds it to each link (href + "?q=").
AI_TOOLS = [("ChatGPT", "https://chatgpt.com/"), ("Claude", "https://claude.ai/new"), ("Perplexity", "https://www.perplexity.ai/search/new")]


def ai_row(key, lang, slug, head=True):
    c, text = AI[lang], a(AI_PROMPT[key][lang].replace("{url}", f"{SITE}/{slug}"))
    links = "".join(f'<a href="{u}" target="_blank" rel="noopener" data-ai="{n}">{c["ask"]} {n}</a>' for n, u in AI_TOOLS)
    return f'<div class="tq-ai" data-prompt="{text}">{"<h3>" + c["h"] + "</h3>" if head else ""}<div class="tq-ai-b">{links}</div>{"<p>" + c["p"] + "</p>" if head else ""}</div>'


# Peruvian Bowl (Marlon, Jan 1, 2027): a place he likes, he has met the owners, no business deal. Label stays "Local pick"; no menu prices, no hours.
PICK = dict(name="Peruvian Bowl", street="517 Ocean Front Walk", zip="90291", phone="(424) 229-5120", order="https://food.orders.co/peruvianbowl/menu")
MILES = [0, .21, .70, 2.63, 2.96, 3.15, 3.38, 3.79]  # walked at each stop, Google walking route; 4 is the middle of the boardwalk
START = {"en": "Start", "es": "Inicio"}
STOP_GEO = [(34.01545, -118.4959), (34.0139, -118.4985), (34.00883, -118.49791), (33.9905, -118.47722), (33.98707, -118.47555), (33.98769, -118.47228), (33.98517, -118.47262), (33.9846, -118.4676)]


def trip_schema(key, lang):
    """The walk as structured data: same places, order and words as the visible list."""
    t, d = TOURS[key], TOURS[key][lang]
    items = [{"@type": "ListItem", "position": i, "item": {"@type": "TouristAttraction", "name": n, "description": x, "geo": {"@type": "GeoCoordinates", "latitude": g[0], "longitude": g[1]}}} for i, ((n, x), g) in enumerate(zip(d["stops"], STOP_GEO), 1)]
    o = {"@context": "https://schema.org", "@type": "TouristTrip", "name": d["name"], "description": d["seo"][1], "url": f"{SITE}/{t['slug'][lang]}", "inLanguage": lang,
         "provider": {"@type": "LocalBusiness", "name": "MarlonWalksLA", "url": SITE, "telephone": "+1-269-267-0410"}, "itinerary": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}
    return '<script type="application/ld+json">' + _json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "</script>"


MAP = dict(img=GH + "maps/santa-monica-venice-map-{l}.webp", w=1440, h=2460)


def guide(key, lang):
    """The place guide: real map with numbered pins, short list, and the map by WhatsApp from Marlon (he sends the picture himself)."""
    t, d = TOURS[key], TOURS[key][lang]
    places = "".join(f"<li><b>{n}</b><small>{f'{mi:.1f} mi' if mi else START[lang]}</small><span>{x}</span></li>" for (n, x), mi in zip(d["stops"], MILES))
    img = MAP["img"].format(l=lang)
    park = "".join(f'<li><b>{n}</b><a href="https://www.google.com/maps/search/?api=1&amp;query={_quote(f"{s}, {z}", safe="")}" target="_blank" rel="noopener">{s}</a></li>' for n, s, z in d["park"])
    return f"""<div class="tq-guide" id="map">
   <h2 class="tq-h2">{d['map_h']}</h2>
   <div class="tq-guide-g">
    <div><ol class="tq-places">{places}</ol>
    <h3 class="tq-gh"><i>P</i>{d['park_h']}</h3><ul class="tq-park">{park}</ul></div>
    <a class="tq-mapl" href="{img}" target="_blank" rel="noopener"><img class="tq-map" width="{MAP['w']}" height="{MAP['h']}" src="{img}" alt="{a(d['map_alt'])}" loading="lazy" decoding="async"><span>{d['map_zoom']}</span></a>
    <div><h3 class="tq-gh is-m"><i>M</i>{d['metro_h']}</h3><p class="tq-metro">{d['metro_p']}</p></div>
    <div class="tq-pick"><small>{d['pick'][0]}</small><h3>{PICK['name']}</h3><p>{d['pick'][1]}</p><p><a href="https://www.google.com/maps/search/?api=1&amp;query={_quote(PICK['name'] + ', ' + PICK['street'] + ', ' + PICK['zip'], safe='')}" target="_blank" rel="noopener">{PICK['street']}</a> <a href="tel:+14242295120">{PICK['phone']}</a> <a href="{PICK['order']}" target="_blank" rel="noopener">{d['pick'][2]}</a></p></div>
   </div>
   <div class="tq-get"><p>{d['get_p']}</p><a class="tq-wabtn" href="{WA}?text={_quote(d['get_msg'], safe='')}" target="_blank" rel="noopener" data-map="1">{d['get_a']}</a></div>
   {ai_row(key, lang, t['slug'][lang])}
   {trip_schema(key, lang)}
  </div>"""


def request_form(key, lang):
    t, d, F = TOURS[key], TOURS[key][lang], FORM[lang]
    pay = F["pay"]
    opts = "".join(f"<option{' selected' if n == 2 else ''}>{n}</option>" for n in (1, 2, 3, 4))
    langs = "".join(f'<option value="{v}"{" selected" if c == lang else ""}>{t}</option>' for c, v, t in (("en", "English", "English"), ("es", "Spanish", "Espa&ntilde;ol")))
    return f"""<h2 class="tq-h2">{d['ask']}</h2>
   <p class="tq-sub">{F['sub']}</p>
   <form class="tq-form" id="tq-form" novalidate data-tour="{t['label']}" data-need="{F['need']}" aria-label="{d['ask']}">
    <label>{F['date']}<input type="date" name="Preferred date" required></label>
    <label>{F['guests']}<select name="Guests">{opts}</select></label>
    <p class="tq-total is-wide" aria-live="polite"></p>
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
    if d.get("map_h"):
        route = guide(key, lang)
    else:
        stops = "".join(f"<li><b>{s[0]}</b><em>{s[2]}</em><span>{s[1]}</span></li>" for s in d["stops"])
        route = f'<h2 class="tq-h2">{L["stops_h"]}</h2>\n  <ol class="tq-stops">{stops}</ol>'
    hero = f'<img {wh(CDN + t["img"])}src="{CDN + t["img"]}" alt="{a(d["alt"])}" loading="eager" decoding="async" fetchpriority="high">'
    if d.get("hand"):
        hero = f'<div class="tq-print">{hero}<p class="tq-hand">{d["hand"]}</p></div>'
    note = d.get("note") or (DRIVE_NOTE[lang] if t["car"] else "")
    quotes = "".join(
        f'<figure class="tq-q"><blockquote>{Q[q][lang][0]}</blockquote><figcaption><span aria-label="{L["stars"]}">&#9733;&#9733;&#9733;&#9733;&#9733;</span> {Q[q][lang][1]}</figcaption></figure>'
        for q in t["quotes"])
    faq = "".join(f"<details><summary>{q}</summary><p>{ans}</p></details>" for q, ans in d["faq"])
    day = tp.DAY[key]
    ask = PRICE_FAQ[day][lang]
    faq = f"<details><summary>{ask[0]}</summary><p>{tp.fill(ask[1])}</p></details>" + faq
    cam = ""
    if d.get("cam_h"):
        prints = "".join(f'<img {wh(CDN + p)}src="{CDN + p}" alt="{a(al)}" loading="lazy" decoding="async">' for p, al in zip(t["prints"], d["prints_alt"]))
        cam = (f'\n  <div class="tq-cam"><figure class="tq-ph"><img {wh(CDN + t["cam_img"])}src="{CDN + t["cam_img"]}" alt="{a(d["cam_alt"])}" loading="lazy" decoding="async"></figure>'
               f'<div><h2>{d["cam_h"]}</h2>' + "".join(f"<p>{p}</p>" for p in d["cam_p"])
               + f'<div class="tq-prints">{prints}</div></div></div>')
    full = "" if t["car"] else f'\n  <p class="tq-note"><b>{FULL_DAY[lang][0]}</b> {FULL_DAY[lang][1]} <a style="color:#2E6B3E;font-weight:700" href="{L["menu"]}#day-full">{FULL_DAY[lang][2]} &rarr;</a></p>'
    diy = f'\n  <div class="tq-diy"><h2>{L["diy_h"]}</h2><p>{DRIVE_DIY[lang]}</p><a href="{L["guide"]}">{L["diy_a"]} &rarr;</a></div>' if t["car"] else ""
    extra = f'\n  <p class="tq-note">{EXTRA_NOTE[(key, lang)]}</p>' if (key, lang) in EXTRA_NOTE else ""
    return f"""<!-- Tour page: {key} ({lang}). Words live here; look and form script: page-embeds/tour-page.css/.js @ {SHA[:7]}. Built by tools/build_tour_pages.py (Dec 9, 2026; Sunlit green Dec 14). -->
<link rel="stylesheet" href="{GH}tour-page.css">
<section class="tq" id="tour" data-tone="{t['tone']}" data-en="/{t['slug']['en']}" data-es="/{t['slug']['es']}" lang="{L['lang']}">
 <div class="tq-env"><div class="tq-in">
  <p class="tq-back"><a href="{L['menu']}">&larr; {L['back']}</a></p>
  <div class="tq-hero">
   <h1 class="tq-h1">{d['name']}</h1>
   <div class="tq-txt">
    <p class="tq-facts">{d['facts']}</p>
    <p class="tq-lead">{d['lead']}</p>
    {tp.block(day, lang, "tq")}
    <a class="tq-btn" href="#tq-book">{d['btn']}</a>
   </div>
   <figure class="tq-ph">{hero}</figure>
  </div>
  {route}{f'{chr(10)}  <p class="tq-note">{note}</p>' if note else ''}{extra}{full}{cam}
  <h2 class="tq-h2">{L['say_h']}</h2>
  <div class="tq-qs">{quotes}</div>
  <div class="tq-book" id="tq-book">
   {request_form(key, lang)}
   <p class="tq-wa">{L['wa_q']} <a href="{WA}" target="_blank" rel="noopener">{L['wa_a']} &rarr;</a></p>
  </div>
  <h2 class="tq-h2">{L['faq_h']}</h2>
  <div class="tq-faq">{faq}</div>{diy}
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
