#!/usr/bin/env python3
"""Individual tour pages, new pattern (Dec 9, 2026): words in Webflow, code in GitHub.

Each Webflow tour page holds ONE embed with the real text (headings, prices, stops, reviews, FAQ answers, alt text), so
the words are in the page HTML on load (search engines and AI tools that don't run scripts see them). The look and the
booking script come from page-embeds/tour-page.css and page-embeds/tour-page.js, loaded from jsDelivr pinned to the
commit in tools/tour-assets-sha.txt.

Writes:
  tools/tour-embeds/<slug>.html       paste into the page's embed (element 1a57a50a-3883-dd48-647e-cedea579fac9)
  tools/tour-embeds/<slug>.head.html  paste into the page's head code (hreflang, Spanish page language)

If tour-page.css or .js change: commit, put the new hash in tools/tour-assets-sha.txt, run this again, paste.
Copy edits can be made straight in Webflow (then copy them back here) or here and re-pasted.

Booking: Cal.com inline calendar per tour (event types made Dec 4). Sunset and Date pages offer "Make it a full day".
Deposit wording shows once DEPOSIT is set (Stripe is connected in Cal.com, amount still to pick).
Prices are placeholders (Marlon, Dec 8: "Put some numbers for now and we'll return to this").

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
# Card payment taken by Cal.com (Stripe) at booking, per event type, as Marlon set it in Cal.com (checked Dec 9, 2026).
# Keep in step with Cal.com: an event type not listed here takes no payment at booking.
DEPOSIT = {"marlonwalksla/date-night-beverly-hills": 249, "marlonwalksla/full-day-la": 349}

UI = {
 "en": dict(menu="/los-angeles-tours", back="All tours", book_h="Pick your date", just="Just this tour",
   wa_q="Want something different, or a bigger group?", wa_a="Message Marlon",
   pay="Pay the rest on the day: cash, card, Venmo, PayPal or Revolut. Free cancellation up to 48 hours before.",
   pay_nodep="No payment now. Pay on the day: cash, card, Venmo, PayPal or Revolut. Free cancellation up to 48 hours before.",
   dep="Reserve with a ${d} deposit by card when you book.", stops_h="What you'll do", say_h="What guests say", faq_h="Good to know", fit="Perfect for",
   stars="5 stars", lang="en"),
 "es": dict(menu="/excursiones-los-angeles", back="Todos los tours", book_h="Elige tu fecha", just="Solo este tour",
   wa_q="¿Quieres algo distinto, o son un grupo más grande?", wa_a="Escríbele a Marlon",
   pay="El resto se paga el día del tour: efectivo, tarjeta, Venmo, PayPal o Revolut. Cancelación gratis hasta 48 horas antes.",
   pay_nodep="No pagas nada ahora. Pagas el día del tour: efectivo, tarjeta, Venmo, PayPal o Revolut. Cancelación gratis hasta 48 horas antes.",
   dep="Reserva con un depósito de ${d} con tarjeta al reservar.", stops_h="Qué vas a hacer", say_h="Lo que dicen los invitados", faq_h="Bueno saber", fit="Ideal para",
   stars="5 estrellas", lang="es"),
}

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

# Full day = Sunset Hike + Date Night. $549 per couple (Marlon, Dec 9) vs 2 x $49 + $499 = $597 bought apart.
FULL = {"en": dict(name="Make it a full day", line="Sunset Hike + Date Night in Beverly Hills, about 4 PM to 10 PM", price="$549 per couple", was="instead of $597"),
        "es": dict(name="Haz un día completo", line="Caminata al atardecer + Noche en Beverly Hills, de 4 PM a 10 PM aprox.", price="$549 por pareja", was="en vez de $597")}

DRIVE_FAQ = {
 "en": [("What is included?", "Your guide, hotel pickup, drop-off, all the driving and parking. Tickets and food at stops are not included."),
        ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish. Pick the language when you book."),
        ("Is it good for kids and grandparents?", "Yes. Your group sets the pace, and the Ernesto photo hunt keeps kids busy. We don't provide car seats."),
        ("How many people fit?", "Up to 4 guests in the car. Coming with more? Message Marlon.")],
 "es": [("¿Qué incluye?", "Tu guía, la recogida, el regreso al hotel, todo el manejo y el estacionamiento. Las entradas y la comida no están incluidas."),
        ("¿Es en español?", "Sí. Cada tour es todo en español o todo en inglés. Elige el idioma al reservar."),
        ("¿Es bueno para niños y abuelos?", "Sí. El ritmo lo marca tu grupo, y la búsqueda de fotos de Ernesto entretiene a los niños. No tenemos sillas para el auto."),
        ("¿Cuántos caben?", "Hasta 4 personas en el auto. ¿Son más? Escríbele a Marlon.")],
}

TOURS = {
 "sunset": dict(tone="orange", cal="marlonwalksla/sunset-hike", full=True, quotes=["phil", "juan"],
   img="6ad92a2e8aa41f8f19ce753e_guest-griffith-park-and-observatory-04.webp",
   slug={"en": "hollywood-sign-sunset-hike", "es": "caminata-letrero-hollywood-atardecer"},
   en=dict(area="Hollywood", name="Hollywood Sign and Sunset Hike", price="$49", per="per person",
     facts="About 2 hours &middot; timed for the sunset &middot; hotel pickup &middot; up to 4 guests",
     fit="friends and families who like a walk", btn="Join the Sunset Hike",
     lead="See the Hollywood Sign up close, hike up to Griffith Observatory and watch the sun go down over Los Angeles. Marlon picks you up, drives, parks and leads the way.",
     alt="Guests at Griffith Observatory with the city behind them",
     stops=[("Hotel pickup", "Marlon picks you up at your hotel or home."), ("Lake Hollywood Park", "The closest easy view of the Hollywood Sign. Pick your pose."),
            ("Boy Scout trail", "A short climb with the city opening up below you."), ("Griffith Observatory", "Sunset over LA from the terraces, then the lights come on."),
            ("Drop-off", "Back to your hotel, or stay out: make it a full day with Date Night in Beverly Hills.")],
     faq=DRIVE_FAQ["en"],
     seo=("Hollywood Sign and Sunset Hike Tour | MarlonWalksLA",
          "Private Hollywood Sign and Griffith Observatory sunset hike with hotel pickup. About 2 hours, $49 per person, up to 4 guests, in English or Spanish.")),
   es=dict(area="Hollywood", name="Letrero de Hollywood y caminata al atardecer", price="$49", per="por persona",
     facts="Unas 2 horas &middot; a la hora del atardecer &middot; te recogemos &middot; hasta 4 personas",
     fit="amigos y familias a quienes les gusta caminar", btn="Únete a la caminata",
     lead="Ve el letrero de Hollywood de cerca, sube al Observatorio Griffith y mira cómo se pone el sol sobre Los Ángeles. Marlon te recoge, maneja, estaciona y te guía.",
     alt="Invitados en el Observatorio Griffith con la ciudad detrás",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa."), ("Lake Hollywood Park", "La vista más cercana y fácil del letrero de Hollywood. Elige tu pose."),
            ("Sendero Boy Scout", "Una subida corta con la ciudad abriéndose abajo."), ("Observatorio Griffith", "El atardecer sobre LA desde las terrazas, y luego se prenden las luces."),
            ("Regreso", "De vuelta a tu hotel, o sigue la noche: haz un día completo con la Noche en Beverly Hills.")],
     faq=DRIVE_FAQ["es"],
     seo=("Letrero de Hollywood y Caminata al Atardecer | MarlonWalksLA",
          "Tour privado al letrero de Hollywood y al Observatorio Griffith al atardecer, te recogemos en tu hotel. Unas 2 horas, $49 por persona, en español."))),

 "date": dict(tone="pink", cal="marlonwalksla/date-night-beverly-hills", full=True, quotes=["dilek", "juan"],
   img="6ae45115ea1a111698dba65e_private%20urban%20lights.avif",
   slug={"en": "date-night-beverly-hills", "es": "noche-en-beverly-hills"},
   en=dict(area="Beverly Hills", name="Date Night in Beverly Hills", price="$499", per="per couple",
     facts="From 6 PM &middot; about 4 hours &middot; hotel pickup &middot; made for two",
     fit="couples", btn="Plan your Date Night",
     lead="The Beverly Hills sign, Rodeo Drive and its lights, dinner time at The Grove, then Urban Light for the photo of the night. Marlon drives, parks and takes the pictures, so you just enjoy the date.",
     alt="A couple hugging under the lamps of Urban Light at night, on an instant photo",
     stops=[("Hotel pickup", "Marlon picks you up at your hotel or home."), ("Beverly Hills sign", "Your first photo of the night, by the lily pond."),
            ("Rodeo Drive", "Window shopping and the lights of Beverly Hills."), ("The Grove", "The fountain, the trolley and time for dinner. Food is not included."),
            ("Urban Light", "Hundreds of old street lamps lit up at night. The photo of the night."), ("Drop-off", "Back to your hotel.")],
     faq=DRIVE_FAQ["en"][:2] + [("What about dinner?", "Dinner time is at The Grove, with the Original Farmers Market next door for lots of choices. Food is not included."), ("Can we bring friends?", "This one is made for two. Planning a double date? Message Marlon.")],
     seo=("Date Night in Beverly Hills Tour | MarlonWalksLA",
          "Private date night for two: the Beverly Hills sign, Rodeo Drive, The Grove and Urban Light at night, with hotel pickup. About 4 hours, $499 per couple.")),
   es=dict(area="Beverly Hills", name="Noche en Beverly Hills", price="$499", per="por pareja",
     facts="Desde las 6 PM &middot; unas 4 horas &middot; te recogemos &middot; para dos",
     fit="parejas", btn="Planea tu noche",
     lead="El letrero de Beverly Hills, Rodeo Drive y sus luces, tiempo para cenar en The Grove y luego Urban Light para la foto de la noche. Marlon maneja, estaciona y les toma las fotos, así que solo disfrutan la cita.",
     alt="Una pareja abrazada bajo las lámparas de Urban Light de noche, en una foto instantánea",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa."), ("Letrero de Beverly Hills", "La primera foto de la noche, junto al estanque."),
            ("Rodeo Drive", "Vitrinas y las luces de Beverly Hills."), ("The Grove", "La fuente, el tranvía y tiempo para cenar. La comida no está incluida."),
            ("Urban Light", "Cientos de faroles antiguos encendidos de noche. La foto de la noche."), ("Regreso", "De vuelta a tu hotel.")],
     faq=DRIVE_FAQ["es"][:2] + [("¿Y la cena?", "Cenan en The Grove, con el Original Farmers Market al lado y muchas opciones. La comida no está incluida."), ("¿Podemos invitar a amigos?", "Este tour es para dos. ¿Una cita doble? Escríbele a Marlon.")],
     seo=("Noche en Beverly Hills: Tour Privado en Pareja | MarlonWalksLA",
          "Tour privado de noche para dos: el letrero de Beverly Hills, Rodeo Drive, The Grove y Urban Light, te recogemos en tu hotel. Unas 4 horas, $499 por pareja."))),

 # Was "Beach Day" (driving). Dec 8: a walking tour, no hotel pickup. Dec 9 (Marlon): 1 to 5 PM in winter, ending at sunset in Venice; itinerary from his Dec 5 Strava walk.
 "walk": dict(tone="blue", cal="marlonwalksla/santa-monica-venice-walking-tour", full=False, quotes=["valeria", "addison"],
   img="6ad929e61c74efa5d6a35519_guest-santa-monica-01.avif",
   # Stand-in until the Dec 5 photo of Marlon on the Pier with the camera is uploaded (3.37.12 PM).
   cam_img="6ae4300b9212a0209aa9528b_Santa%20Monica.avif",
   slug={"en": "santa-monica-venice-walking-tour", "es": "tour-a-pie-santa-monica-venice"},
   en=dict(area="Santa Monica + Venice", name="Santa Monica and Venice Walking Tour", price="$69", per="per person",
     facts="About 4 hours &middot; about 4.5 flat miles &middot; starts at the Third Street Promenade &middot; ends at sunset in Venice",
     fit="friends, couples and families who like to walk", btn="Join the walk",
     lead="Walk from Santa Monica to Venice Beach with a local guide who is also your photographer. The Pier, the beach path and the Venice boardwalk, with instant photos along the way, ending with the sunset on Venice Beach.",
     alt="Guests smiling on the pier at Santa Monica",
     cam_alt="Ernesto in a Hawaiian shirt and sunglasses, giving a thumbs up",
     cam_h="A guide and a photographer",
     cam_p=["Marlon brings an instant camera. At the best spots on the Pier and the beach he takes your photo, and the print develops in your hand while you walk.",
            "Everyone leaves with an instant photo. You enjoy the day, Marlon gets the shot."],
     stops=[("Third Street Promenade", "We meet by the Downtown Santa Monica Metro stop. Hello, and how the instant photos work.", "15 min"),
            ("Palisades Park", "The ocean view from the bluff, then down to the Pier.", "15 min"),
            ("Santa Monica Pier", "The Route 66 End of the Trail sign, Pacific Park and the end of the Pier. Instant photos here.", "75 min"),
            ("Beach path to Venice", "About 2 miles by the sand, with a stop on the beach. Marlon tells you how far before you ask.", "50 min"),
            ("Venice Beach", "The boardwalk, the Venice sign, Muscle Beach and the skate park.", "60 min"),
            ("Sunset on Venice Beach", "One last instant photo at golden hour, then Marlon's picks for food nearby. The tour ends at sunset.", "25 min")],
     note="Getting back: the bus or a rideshare from Venice, paid by guests. Marlon shows you the stop.",
     faq=[("When does it start?", "At 1 PM in winter, so we reach Venice Beach for the sunset. Later in spring and summer, when the sun sets later. You see the times in the calendar."),
          ("Where do we meet?", "At the Third Street Promenade in Santa Monica, by the Downtown Santa Monica Metro stop (E Line). The exact spot is in your booking email."),
          ("What is included?", "Your guide and instant photos along the way. Food, Pacific Park rides and your ride back are not included."),
          ("How long is the walk?", "About 4.5 miles in 4 hours, all flat, at an easy pace with plenty of stops. Strollers are fine. Bring comfy shoes, water and a layer for the ocean breeze."),
          ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish. Pick the language when you book."),
          ("How do we get back?", "The tour ends in Venice. Take the bus or a rideshare back (not included). Marlon shows you the stop."),
          ("How many people can come?", "Book for up to 4 guests here. Coming with more? Message Marlon.")],
     seo=("Santa Monica and Venice Walking Tour | MarlonWalksLA",
          "Walk from the Santa Monica Pier to Venice Beach with a local guide, with instant photos along the way. About 4 hours, $69 per person, English or Spanish.")),
   es=dict(area="Santa Monica + Venice", name="Tour a pie por Santa Monica y Venice", price="$69", per="por persona",
     facts="Unas 4 horas &middot; unas 4.5 millas planas &middot; empieza en la Third Street Promenade &middot; termina al atardecer en Venice",
     fit="amigos, parejas y familias a quienes les gusta caminar", btn="Únete al tour",
     lead="Camina de Santa Monica a Venice Beach con un guía local que también es tu fotógrafo. El muelle, el camino junto a la playa y el malecón de Venice, con fotos instantáneas en el camino y el atardecer en Venice Beach para cerrar.",
     alt="Invitados sonriendo en el muelle de Santa Monica",
     cam_alt="Ernesto con camisa hawaiana y lentes de sol, con el pulgar arriba",
     cam_h="Un guía y un fotógrafo",
     cam_p=["Marlon lleva una cámara instantánea. En los mejores lugares del muelle y la playa te toma la foto, y la foto se revela en tu mano mientras caminas.",
            "Todos se llevan una foto instantánea. Tú disfrutas el día, Marlon toma la foto."],
     stops=[("Third Street Promenade", "Nos vemos junto a la estación de Metro Downtown Santa Monica. Saludos, y cómo funcionan las fotos instantáneas.", "15 min"),
            ("Palisades Park", "La vista al mar desde el acantilado, y luego bajamos al muelle.", "15 min"),
            ("Muelle de Santa Monica", "El letrero del final de la Ruta 66, Pacific Park y la punta del muelle. Aquí van las fotos instantáneas.", "75 min"),
            ("Camino a Venice por la playa", "Unas 2 millas junto a la arena, con una parada en la playa. Marlon te dice cuánto falta antes de que preguntes.", "50 min"),
            ("Venice Beach", "El malecón, el letrero de Venice, Muscle Beach y el skate park.", "60 min"),
            ("Atardecer en Venice Beach", "Una última foto instantánea con la luz dorada y las recomendaciones de Marlon para comer cerca. El tour termina al atardecer.", "25 min")],
     note="Para regresar: el autobús o un viaje en app desde Venice, pagado por los invitados. Marlon te muestra la parada.",
     faq=[("¿A qué hora empieza?", "A la 1 PM en invierno, para llegar a Venice Beach con el atardecer. Más tarde en primavera y verano, cuando el sol se pone más tarde. Ves los horarios en el calendario."),
          ("¿Dónde nos vemos?", "En la Third Street Promenade de Santa Monica, junto a la estación de Metro Downtown Santa Monica (línea E). El punto exacto llega en tu correo de reserva."),
          ("¿Qué incluye?", "Tu guía y fotos instantáneas en el camino. La comida, los juegos de Pacific Park y tu regreso no están incluidos."),
          ("¿Cuánto se camina?", "Unas 4.5 millas en 4 horas, todo plano, a paso tranquilo y con muchas paradas. Se puede ir con carriola. Trae zapatos cómodos, agua y algo para el viento del mar."),
          ("¿Es en español?", "Sí. Cada tour es todo en español o todo en inglés. Elige el idioma al reservar."),
          ("¿Cómo regresamos?", "El tour termina en Venice. Regresa en autobús o en un viaje en app (no incluido). Marlon te muestra la parada."),
          ("¿Cuántos pueden venir?", "Aquí reservas para hasta 4 personas. ¿Son más? Escríbele a Marlon.")],
     seo=("Tour a Pie por Santa Monica y Venice | MarlonWalksLA",
          "Camina del muelle de Santa Monica a Venice Beach con un guía local y fotos instantáneas en el camino. Unas 4 horas, $69 por persona, en español."))),
}


def a(s):
    """Attribute-safe text (alt text)."""
    return html.escape(html.unescape(s), quote=True)


def embed(key, lang):
    t, L, d = TOURS[key], UI[lang], TOURS[key][lang]
    other = "es" if lang == "en" else "en"
    stops = "".join(
        f"<li><b>{s[0]}</b>" + (f"<em>{s[2]}</em>" if len(s) > 2 else "") + f"<span>{s[1]}</span></li>" for s in d["stops"])
    quotes = "".join(
        f'<figure class="tq-q"><blockquote>{Q[q][lang][0]}</blockquote><figcaption><span aria-label="{L["stars"]}">&#9733;&#9733;&#9733;&#9733;&#9733;</span> {Q[q][lang][1]}</figcaption></figure>'
        for q in t["quotes"])
    faq = "".join(f"<details><summary>{q}</summary><p>{ans}</p></details>" for q, ans in d["faq"])
    def pay_for(cal):
        d = DEPOSIT.get(cal)
        return (L["dep"].replace("{d}", str(d)) + " " + L["pay"]) if d else L["pay_nodep"]
    FULL_CAL = "marlonwalksla/full-day-la"
    pay = f'<p class="tq-pay" data-for="tour">{pay_for(t["cal"])}</p>'
    if t["full"] and pay_for(FULL_CAL) != pay_for(t["cal"]):
        pay += f'\n   <p class="tq-pay" data-for="full">{pay_for(FULL_CAL)}</p>'
    full_attr, choice = "", ""
    if t["full"]:
        F = FULL[lang]
        full_attr = f' data-cal-full="{FULL_CAL}"'
        choice = (f'\n   <div class="tq-choice" role="radiogroup" aria-label="{L["book_h"]}">'
                  f'<button type="button" class="tq-opt is-on" role="radio" aria-checked="true" data-cal="tour"><b>{L["just"]}</b><span>{d["name"]}</span><em>{d["price"]} {d["per"]}</em></button>'
                  f'<button type="button" class="tq-opt" role="radio" aria-checked="false" data-cal="full"><b>{F["name"]}</b><span>{F["line"]}</span><em>{F["price"]} <s>{F["was"]}</s></em></button></div>')
    cam = ""
    if d.get("cam_h"):
        cam = (f'\n  <div class="tq-cam"><figure class="tq-ph tq-art"><img src="{CDN + t["cam_img"]}" alt="{a(d["cam_alt"])}" loading="lazy" decoding="async"></figure>'
               f'<div><h2>{d["cam_h"]}</h2>' + "".join(f"<p>{p}</p>" for p in d["cam_p"]) + "</div></div>")
    note = f'\n  <p class="tq-note">{d["note"]}</p>' if d.get("note") else ""
    return f"""<!-- Tour page: {key} ({lang}). Words live here; look and booking script: page-embeds/tour-page.css/.js @ {SHA[:7]}. Built by tools/build_tour_pages.py (Dec 9, 2026). -->
<link rel="stylesheet" href="{GH}tour-page.css">
<section class="tq" id="tour" data-tone="{t['tone']}" data-cal-tour="{t['cal']}"{full_attr} data-en="/{t['slug']['en']}" data-es="/{t['slug']['es']}" lang="{L['lang']}">
 <div class="tq-env"><div class="tq-in">
  <p class="tq-back"><a href="{L['menu']}">&larr; {L['back']}</a></p>
  <div class="tq-hero">
   <div class="tq-txt">
    <p class="tq-area">{d['area']}</p>
    <h1 class="tq-h1">{d['name']}</h1>
    <p class="tq-price">{d['price']} <small>{d['per']}</small></p>
    <p class="tq-facts">{d['facts']}</p>
    <p class="tq-fit"><b>{L['fit']}</b> {d['fit']}</p>
    <p class="tq-lead">{d['lead']}</p>
    <a class="tq-btn" href="#tq-book">{d['btn']}</a>
   </div>
   <figure class="tq-ph"><img src="{CDN + t['img']}" alt="{a(d['alt'])}" decoding="async" fetchpriority="high"></figure>
  </div>{cam}
  <h2 class="tq-h2">{L['stops_h']}</h2>
  <ol class="tq-stops">{stops}</ol>{note}
  <h2 class="tq-h2">{L['say_h']}</h2>
  <div class="tq-qs">{quotes}</div>
  <div class="tq-book" id="tq-book">
   <h2 class="tq-h2">{L['book_h']}</h2>{choice}
   {pay}
   <div class="tq-cal" id="tq-cal"></div>
   <p class="tq-wa">{L['wa_q']} <a href="{WA}" target="_blank" rel="noopener">{L['wa_a']} &rarr;</a></p>
  </div>
  <h2 class="tq-h2">{L['faq_h']}</h2>
  <div class="tq-faq">{faq}</div>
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
