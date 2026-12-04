#!/usr/bin/env python3
"""Los Angeles Tours page v4 (Dec 4, 2026): small private tours for couples, families and friends.
- $69 per person per tour, bundle (Sunset Hike + Date Night in Beverly Hills) $119 per person.
- Booking happens inside each card: the native Webflow form ("Private Tour Inquiry") moves into the
  card you tap, with that tour filled in. No standalone booking section, no food walk calendar
  (the food walk becomes a B2B group tour later).
- Real photos keep their own shape with a tape strip (no CSS frames).
- "Why go with Marlon": the host pitch ("Just relax. I'll get you there.").
Writes the EN files for /los-angeles-tours and the ES files for /excursiones-los-angeles
(the Webflow placeholders keep their old names). Run from the repo root:  python3 tools/build_tours_v4.py
Facts marked DEFAULT are Claude's guesses for Marlon to confirm (see claude/tours-decisions-dec4.md).
"""
import json
from pathlib import Path

PE = Path(__file__).resolve().parent.parent / "page-embeds"
CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
IMG = {
    "sunset": CDN + "6ad92a2e8aa41f8f19ce753e_guest-griffith-park-and-observatory-04.webp",
    "date": CDN + "6ae45115ea1a111698dba65e_private%20urban%20lights.avif",  # a real print: couple at Urban Light
    "beach": CDN + "6ad929e61c74efa5d6a35519_guest-santa-monica-01.avif",
    "build": CDN + "6ad92cb571259b0be160b001_guest-la-07.webp",
    "pol1": CDN + "6ae4d281873b755733479665_team-guest-grand-central-market-02.avif",
    "pol2": CDN + "6ae4d197f8f47ca514c8b838_team-guest-olvera-street-01.avif",
    "pol3": CDN + "6ae4d1ea5e1cbbadb0582116_team-ernesto-city-hall-grand-park-01.avif",
}
WA = "https://wa.me/12692670410"

T = {
 "en": dict(
  lang="en", free="/#book", tag="Private tours for couples, families and friends",
  h1a="Private Los Angeles tours", h1b="Just relax. I'll get you there.",
  lead="Sunset hikes, date nights in Beverly Hills and beach days, in English or Spanish. Marlon picks you up, drives, parks and plans, so all you do is enjoy LA.",
  chips=["&#9733; 4.9 from 525+ reviews", "$69 per person", "Hotel pickup", "Up to 4 guests"],
  per="per person", book="Book this tour", close="Close", perfect="Perfect for",
  cards=[
   dict(k="sunset", tone="orange", name="Hollywood Sign and Sunset Hike", place="Lake Hollywood Park + Griffith Observatory",
        facts="From 4 PM &middot; about 3 hours &middot; hotel pickup", price="$69", fit="friends and families who like a walk",
        text="See the Hollywood Sign up close, hike the Boy Scout trail up to Griffith Observatory and watch the sun go down over the city.",
        q="Marlon is a fun guide. As a lifetime resident of LA, he is very knowledgeable about the city's history and geography.", qby="Phil G., Google",
        alt="Guests at Griffith Observatory with the city behind them"),
   dict(k="date", tone="pink", name="Date Night in Beverly Hills", place="Rodeo Drive + The Grove + Urban Light",
        facts="From 6 PM &middot; about 3 hours &middot; hotel pickup", price="$69", fit="couples",
        text="Stroll Rodeo Drive and the lights of Beverly Hills, walk The Grove, then finish under Urban Light for the photo of the night. Marlon drives, parks and takes the pictures.",
        q="He was so friendly and patient, my husband loved the little game.", qby="Dilek K., FreeTour.com",
        alt="A couple hugging under the lamps of Urban Light at night, on an instant photo"),
   dict(k="full", tone="yellow", name="Make it a full day", place="Sunset Hike + Date Night in Beverly Hills",
        facts="About 4 PM to 10 PM &middot; hotel pickup", price="$119", was="instead of $138", fit=None,
        text="Watch the sunset from Griffith Observatory, then head to Beverly Hills for the lights. Both tours in one day, and you save $19 each.",
        q=None, qby=None, alt=None),
   dict(k="beach", tone="blue", name="Beach Day", place="Santa Monica + Venice Beach",
        facts="From 12 PM &middot; about 4 hours &middot; hotel pickup", price="$69", fit="families",
        text="The Santa Monica Pier, the Venice boardwalk and the quiet Venice Canals. Stay for the sunset if you want.",
        q="We went with our 8 and 10-year-old children, and it was a lot of fun.", qby="Valeria B., Google (translated from Spanish)",
        alt="Guests smiling on the beach at Santa Monica"),
   dict(k="build", tone="green", name="Build your own day", place="Your stops, your pace",
        facts="Any day &middot; you pick the hours &middot; hotel pickup", price=None, fit="birthdays and big plans",
        text="The Getty with the family, tacos, a birthday: tell Marlon what you want to see and he plans the day around you.",
        q="I booked him to lead a birthday tour for me and my friends and he went above and beyond.", qby="Kara F., Google",
        alt="Guests exploring Los Angeles with Marlon"),
  ],
  build_price="Marlon sends you a price",
  form_h="Send Marlon your date", form_p="He replies within one business day. No payment now.",
  free_b="Free walking tour of Downtown LA", free_s="Every day &middot; 9:30 AM in Spanish, 12:30 PM in English &middot; tip-based", free_btn="Book the free tour",
  big="Coming with 10 or more, or planning a company outing?", big_a="Message Marlon", bigmsg="Hi Marlon, I'm planning a tour for a bigger group",
  why_h="Why go with Marlon", why=[
   ("No Ubers, no parking", "Ubers between stops run $20 to $40 each, and parking is $10 or more an hour. Marlon picks you up, drives and parks."),
   ("He knows LA", "Born and raised here. He knows the streets, the lots and the best time to go."),
   ("He's on your side", "He picks what's best for your group, not what's easiest for him, and changes the plan when you want."),
   ("Leave loving LA", "That's the goal of every tour. Guests talk about the fun, the games and the photos Marlon takes for them."),
  ],
  pol_h="The photos are the proof", pol_sub="Real photos from real tours.",
  pols=[("pol1", "Lunch at Grand Central Market", "Four friends with a pi&ntilde;ata at Grand Central Market", "Had so much fun and enjoyed his company.", "Juan Manuel A., Google"),
        ("pol2", "Team Ernesto on Olvera Street", "Four friends posing with their photo on Olvera Street", "He also set up fun games that kept everyone engaged and frenzied in competition.", "Addison R., Google"),
        ("pol3", "Ernesto hides all over downtown", "An Ernesto sticker on the railing in front of Los Angeles City Hall", "Marlon is a fun guide. He also plays fun games.", "Phil G., Google")],
  faq_h="Good to know", faq=[
   ("How much does it cost?", "Each tour is $69 per person, for up to 4 guests in the car. Do the Sunset Hike and Date Night in Beverly Hills on the same day for $119 per person. For a build-your-own day, Marlon sends you a price."),
   ("What is included?", "Your guide, hotel pickup, drop-off and all the driving. Tickets and food at stops are not included."),
   ("When do the tours start?", "The Sunset Hike starts around 4 PM so you reach the Observatory for the sunset. Date Night starts around 6 PM. The Beach Day starts around noon. Need another time? Ask Marlon."),
   ("Can we change the stops?", "Yes. Every tour is a starting point. Tell Marlon what matters to you and he plans around it."),
   ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish."),
   ("Is it good for kids and grandparents?", "Yes. Your group sets the pace, and the Ernesto photo hunt keeps kids busy. We don't provide car seats."),
   ("How do we pay, and can we cancel?", "Cash, card, Venmo, PayPal or Revolut. Free cancellation up to 48 hours before. Later than that, 50% is charged."),
  ],
  more_top="Back to all tours", more_wa="Message Marlon", send="Send my postcard", lang_word="English",
 ),
 "es": dict(
  lang="es", free="/es#book", tag="Tours privados para parejas, familias y amigos",
  h1a="Tours privados en Los &Aacute;ngeles", h1b="T&uacute; rel&aacute;jate. Yo te llevo.",
  lead="Caminatas al atardecer, noches en Beverly Hills y d&iacute;as de playa, en espa&ntilde;ol o en ingl&eacute;s. Marlon te recoge, maneja, estaciona y planea, as&iacute; que t&uacute; solo disfrutas LA.",
  chips=["&#9733; 4,9 en 525+ rese&ntilde;as", "$69 por persona", "Te recogemos en tu hotel", "Hasta 4 personas"],
  per="por persona", book="Reserva este tour", close="Cerrar", perfect="Ideal para",
  cards=[
   dict(k="sunset", tone="orange", name="Letrero de Hollywood y caminata al atardecer", place="Lake Hollywood Park + Observatorio Griffith",
        facts="Desde las 4 PM &middot; unas 3 horas &middot; te recogemos", price="$69", fit="amigos y familias a quienes les gusta caminar",
        text="Ve el letrero de Hollywood de cerca, sube por el sendero Boy Scout hasta el Observatorio Griffith y mira c&oacute;mo se pone el sol sobre la ciudad.",
        q="Marlon es un gu&iacute;a divertido. Como vive en LA de toda la vida, sabe mucho de la historia y la geograf&iacute;a de la ciudad.", qby="Phil G., Google (traducido del ingl&eacute;s)",
        alt="Invitados en el Observatorio Griffith con la ciudad detr&aacute;s"),
   dict(k="date", tone="pink", name="Noche en Beverly Hills", place="Rodeo Drive + The Grove + Urban Light",
        facts="Desde las 6 PM &middot; unas 3 horas &middot; te recogemos", price="$69", fit="parejas",
        text="Pasea por Rodeo Drive y las luces de Beverly Hills, camina por The Grove y termina bajo Urban Light con la foto de la noche. Marlon maneja, estaciona y les toma las fotos.",
        q="Fue muy amable y paciente, a mi esposo le encant&oacute; el juego.", qby="Dilek K., FreeTour.com (traducido del ingl&eacute;s)",
        alt="Una pareja abrazada bajo las l&aacute;mparas de Urban Light de noche, en una foto instant&aacute;nea"),
   dict(k="full", tone="yellow", name="Haz un d&iacute;a completo", place="Caminata al atardecer + Noche en Beverly Hills",
        facts="De 4 PM a 10 PM aprox. &middot; te recogemos", price="$119", was="en vez de $138", fit=None,
        text="Mira el atardecer desde el Observatorio Griffith y luego ve a Beverly Hills por las luces. Los dos tours en un d&iacute;a, y cada quien ahorra $19.",
        q=None, qby=None, alt=None),
   dict(k="beach", tone="blue", name="D&iacute;a de playa", place="Santa Monica + Venice Beach",
        facts="Desde las 12 PM &middot; unas 4 horas &middot; te recogemos", price="$69", fit="familias",
        text="El muelle de Santa Monica, el malec&oacute;n de Venice y los tranquilos canales de Venice. Qu&eacute;date al atardecer si quieres.",
        q="Fuimos con nuestros hijos de 8 y 10 a&ntilde;os y fue muy divertido.", qby="Valeria B., Google",
        alt="Invitados sonriendo en la playa de Santa Monica"),
   dict(k="build", tone="green", name="Arma tu d&iacute;a", place="Tus paradas, a tu ritmo",
        facts="Cualquier d&iacute;a &middot; t&uacute; eliges las horas &middot; te recogemos", price=None, fit="cumplea&ntilde;os y planes grandes",
        text="El Getty en familia, tacos, un cumplea&ntilde;os: dile a Marlon qu&eacute; quieres ver y &eacute;l planea el d&iacute;a para ti.",
        q="Lo contrat&eacute; para un tour de cumplea&ntilde;os para m&iacute; y mis amigos y dio mucho m&aacute;s de lo esperado.", qby="Kara F., Google (traducido del ingl&eacute;s)",
        alt="Invitados explorando Los &Aacute;ngeles con Marlon"),
  ],
  build_price="Marlon te manda un precio",
  form_h="M&aacute;ndale tu fecha a Marlon", form_p="Responde en un d&iacute;a h&aacute;bil. No pagas nada ahora.",
  free_b="Free tour a pie por el centro de LA", free_s="Todos los d&iacute;as &middot; 9:30 AM en espa&ntilde;ol, 12:30 PM en ingl&eacute;s &middot; a propinas", free_btn="Reserva el free tour",
  big="&iquest;Vienen 10 o m&aacute;s, o es un paseo de empresa?", big_a="Escr&iacute;bele a Marlon", bigmsg="Hola Marlon, estoy planeando un tour para un grupo grande",
  why_h="Por qu&eacute; ir con Marlon", why=[
   ("Sin Ubers, sin estacionamiento", "Un Uber entre paradas cuesta de $20 a $40 cada uno, y estacionar cuesta $10 o m&aacute;s por hora. Marlon te recoge, maneja y estaciona."),
   ("Conoce LA", "Naci&oacute; y creci&oacute; aqu&iacute;. Conoce las calles, los estacionamientos y la mejor hora para ir."),
   ("Est&aacute; de tu lado", "Elige lo mejor para tu grupo, no lo m&aacute;s f&aacute;cil para &eacute;l, y cambia el plan cuando quieras."),
   ("Te vas enamorado de LA", "Esa es la meta de cada tour. Los invitados hablan de la diversi&oacute;n, los juegos y las fotos que Marlon les toma."),
  ],
  pol_h="Las fotos son la prueba", pol_sub="Fotos reales de tours reales.",
  pols=[("pol1", "Almuerzo en Grand Central Market", "Cuatro amigos con una pi&ntilde;ata en Grand Central Market", "Nos divertimos much&iacute;simo y disfrutamos su compa&ntilde;&iacute;a.", "Juan Manuel A., Google (traducido del ingl&eacute;s)"),
        ("pol2", "Equipo Ernesto en la calle Olvera", "Cuatro amigos posando con su foto en la calle Olvera", "Tambi&eacute;n organiz&oacute; juegos divertidos que mantuvieron a todos animados y compitiendo.", "Addison R., Google (traducido del ingl&eacute;s)"),
        ("pol3", "Ernesto se esconde por todo el centro", "Un sticker de Ernesto en el barandal frente al City Hall de Los &Aacute;ngeles", "Marlon es un gu&iacute;a divertido. Tambi&eacute;n pone juegos divertidos.", "Phil G., Google (traducido del ingl&eacute;s)")],
  faq_h="Bueno saber", faq=[
   ("&iquest;Cu&aacute;nto cuesta?", "Cada tour cuesta $69 por persona, para hasta 4 personas en el auto. Haz la caminata al atardecer y la Noche en Beverly Hills el mismo d&iacute;a por $119 por persona. Si armas tu d&iacute;a, Marlon te manda un precio."),
   ("&iquest;Qu&eacute; incluye?", "Tu gu&iacute;a, la recogida, el regreso al hotel y todo el manejo. Las entradas y la comida no est&aacute;n incluidas."),
   ("&iquest;A qu&eacute; hora empiezan?", "La caminata al atardecer empieza como a las 4 PM para llegar al Observatorio con la puesta de sol. La Noche en Beverly Hills empieza como a las 6 PM. El d&iacute;a de playa empieza como a mediod&iacute;a. &iquest;Otra hora? Preg&uacute;ntale a Marlon."),
   ("&iquest;Podemos cambiar las paradas?", "S&iacute;. Cada tour es un punto de partida. Dile a Marlon qu&eacute; es importante para ti y &eacute;l lo planea."),
   ("&iquest;Es en espa&ntilde;ol?", "S&iacute;. Cada tour es todo en espa&ntilde;ol o todo en ingl&eacute;s."),
   ("&iquest;Es bueno para ni&ntilde;os y abuelos?", "S&iacute;. El ritmo lo marca tu grupo, y la b&uacute;squeda de fotos de Ernesto entretiene a los ni&ntilde;os. No tenemos sillas para el auto."),
   ("&iquest;C&oacute;mo se paga y se puede cancelar?", "En efectivo, con tarjeta, Venmo, PayPal o Revolut. Cancelaci&oacute;n gratis hasta 48 horas antes. Despu&eacute;s de eso se cobra el 50 %."),
  ],
  more_top="Volver a todos los tours", more_wa="Escr&iacute;bele a Marlon", send="Enviar mi postal", lang_word="Espa&ntilde;ol",
 ),
}

STRIPES = "repeating-linear-gradient(-45deg, #D9412B 0 16px, #FFF6E6 16px 26px, #2890B6 26px 42px, #FFF6E6 42px 52px)"
INK = "#27302E"

CSS = """<style>
  /* Tours page v4 (Dec 4, 2026). Built by tools/build_tours_v4.py. */
  body:has(#tours) { background: #FFF6E6; }
  /* No standalone booking sections: the form moves into the card you tap; the food walk calendar is gone */
  body:has(#tours) .mw-bg-private, body:has(#tours) .mw-bg-team, body:has(#tours) .tv-hide { display: none !important; }
  .tv { background: #FFF6E6; padding: 22px 14px 18px; font-family: "Nunito", system-ui, sans-serif; color: __INK__; scroll-margin-top: 70px; }
  .tv *, .tvq * { box-sizing: border-box; }
  .tv-env { max-width: 1160px; margin: 0 auto; padding: 10px; border-radius: 22px; background: __STRIPES__; }
  .tv-in { background: #FFF6E6; border-radius: 14px; padding: 30px 26px; }
  .tv-hero { text-align: center; max-width: 780px; margin: 0 auto 28px; }
  .tv-tag { display: inline-block; margin: 0 0 10px; font-weight: 800; font-size: .78rem; letter-spacing: .06em; text-transform: uppercase; background: #FFE58A; border-radius: 999px; padding: 5px 14px; }
  .tv-h1 { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(2.1rem, 5.4vw, 3.6rem); line-height: 1.02; margin: 0; }
  .tv-h1 span { display: block; font-family: "Caveat", "Segoe Script", cursive; font-weight: 700; color: #D2362A; font-size: .7em; margin-top: 6px; }
  .tv-lead { font-size: 1.12rem; line-height: 1.6; margin: 14px auto 14px; }
  .tv-chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin: 0; padding: 0; list-style: none; }
  .tv-chips li { font-family: "Fredoka", sans-serif; font-weight: 600; font-size: .9rem; background: #FFFDF7; border: 2px solid __INK__; border-radius: 999px; padding: 6px 14px; }
  .tv-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; align-items: start; }
  .tv-card { display: flex; flex-direction: column; min-width: 0; background: #FFFDF7; border: 2.5px solid __INK__; border-radius: 18px; box-shadow: 4px 4px 0 __INK__; padding: 20px; scroll-margin-top: 80px; }
  .tv-card[data-tone="orange"] { background: #FFE9D9; } .tv-card[data-tone="blue"] { background: #E0F1F8; } .tv-card[data-tone="green"] { background: #E8F6DF; } .tv-card[data-tone="pink"] { background: #FFE6EF; } .tv-card[data-tone="yellow"] { background: #FFF6D6; }
  .tv-card.is-wide, .tv-card.is-open { grid-column: 1 / -1; }
  .tv-top { display: grid; grid-template-columns: minmax(0, 1fr) 150px; gap: 16px; align-items: start; }
  .tv-card.is-wide .tv-top { grid-template-columns: 1fr; }
  .tv-name { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.55rem; line-height: 1.1; margin: 0; }
  .tv-place { font-family: "Caveat", "Segoe Script", cursive; font-weight: 700; font-size: 1.3rem; line-height: 1.15; margin: 3px 0 10px; }
  .tv-card[data-tone="orange"] .tv-place { color: #B4531A; } .tv-card[data-tone="blue"] .tv-place { color: #1D6F8F; } .tv-card[data-tone="green"] .tv-place { color: #1E6B3A; } .tv-card[data-tone="pink"] .tv-place { color: #A63470; } .tv-card[data-tone="yellow"] .tv-place { color: #8A5A00; }
  .tv-price { font-family: "Lilita One", sans-serif; font-size: 2.3rem; line-height: 1; margin: 0 0 6px; }
  .tv-price small { font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1rem; margin-left: 6px; }
  .tv-price s { font-family: "Fredoka", sans-serif; font-weight: 500; font-size: .95rem; margin-left: 8px; color: #5B6663; text-decoration: none; }
  .tv-price.is-ask { font-family: "Fredoka", sans-serif; font-weight: 700; font-size: 1.15rem; }
  .tv-facts { font-family: "Fredoka", sans-serif; font-weight: 500; font-size: .95rem; margin: 0; }
  /* Real photos keep their own shape: tape on top, a soft shadow, no frame */
  .tv-ph { position: relative; margin: 8px 0 0; transform: rotate(var(--rot, 2deg)); }
  .tv-ph img { display: block; width: 100% !important; height: auto !important; border-radius: 4px; box-shadow: 0 6px 14px rgba(0,0,0,.2); }
  .tv-ph::before { content: ""; position: absolute; z-index: 1; top: -9px; left: 50%; width: 64px; height: 18px; transform: translateX(-50%) rotate(-3deg); background: rgba(255,212,59,.7); }
  .tv-fit { font-size: .95rem; margin: 12px 0 0; } .tv-fit b { font-weight: 800; }
  .tv-text { font-size: 1rem; line-height: 1.55; margin: 8px 0 12px; }
  .tv-q { margin: 0 0 16px; }
  .tv-q blockquote { margin: 0; padding: 0 0 0 12px; border-left: 4px solid rgba(39,48,46,.22); font-size: .95rem; line-height: 1.5; font-style: italic; color: #3B4440; }
  .tv-q figcaption { margin-top: 4px; padding-left: 16px; font-size: .85rem; color: #5B6663; }
  .tv-q figcaption span { color: #E89B00; letter-spacing: 1px; }
  .tv-foot { margin-top: auto; }
  .tv-btn { display: inline-block; font-family: "Lilita One", sans-serif; font-size: 1.15rem; color: __INK__ !important; text-decoration: none !important; background: #FFD43B; border: 2.5px solid __INK__; border-radius: 999px; padding: 11px 24px; min-height: 44px; box-shadow: 4px 4px 0 __INK__; transition: transform .18s ease-out, box-shadow .18s ease-out; cursor: pointer; }
  .tv-btn:hover { transform: translate(-2px,-2px); box-shadow: 6px 6px 0 __INK__; }
  .tv-card.is-open .tv-btn { background: #FFFDF7; }
  .tv-btn:focus-visible { outline: 3px solid #2890B6; outline-offset: 3px; }
  .tv-slot { margin-top: 18px; }
  .tv-slot[hidden] { display: none; }
  .tv-slot-h { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.35rem; margin: 0 0 2px; }
  .tv-slot-p { margin: 0 0 10px; font-size: .95rem; }
  .tv-slot .mw-form-card { margin: 0 !important; max-width: none !important; width: 100% !important; }
  @media (max-width: 560px) { .tv-slot .mw-form-card { padding: 18px 14px !important; } .tv-slot .pc-cta-ern { height: 54px; } .tv-slot .mw-form-submit { font-size: 1.05rem !important; padding: 12px 10px !important; white-space: normal; } }
  .tv-free { display: flex; align-items: center; justify-content: space-between; gap: 14px; flex-wrap: wrap; margin: 26px 0 0; padding: 14px 18px; background: #FFFDF7; border: 2px dashed __INK__; border-radius: 14px; }
  .tv-free b { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.2rem; display: block; }
  .tv-free span { font-size: .95rem; }
  .tv-free a, .tv-big a { font-weight: 800; color: #1B6688 !important; text-decoration: none; white-space: nowrap; }
  .tv-big { text-align: center; margin: 14px 0 0; font-size: .98rem; }
  @media (max-width: 860px) { .tv-grid { grid-template-columns: 1fr; } }
  @media (max-width: 560px) {
    .tv { padding: 14px 8px; } .tv-env { padding: 7px; border-radius: 18px; } .tv-in { padding: 22px 12px; }
    .tv-card { padding: 16px 15px 18px; }
    .tv-top { grid-template-columns: 1fr; gap: 6px; }
    .tv-top .tv-ph { order: -1; width: 74%; margin: 6px auto 12px; }
    .tv-name { font-size: 1.4rem; }
    .tv-btn { display: block; text-align: center; }
    .tv-free { flex-direction: column; align-items: flex-start; }
  }
  @media (prefers-reduced-motion: reduce) { .tv-btn { transition: none; } }
</style>""".replace("__STRIPES__", STRIPES).replace("__INK__", INK)


def js_cards(L):
    names = {c["k"]: c["name"] for c in L["cards"]}
    plain = {k: (v.replace("&iacute;", "í").replace("&aacute;", "á").replace("&eacute;", "é").replace("&oacute;", "ó")
                  .replace("&uacute;", "ú").replace("&ntilde;", "ñ").replace("&iquest;", "¿").replace("&Aacute;", "Á")) for k, v in names.items()}
    price = {c["k"]: (c["price"] + " " + L["per"].replace("&iacute;", "í")) if c["price"] else "Marlon quotes" for c in L["cards"]}
    return """<script>
/* Tours v4: booking inside each card. Tapping "Book this tour" moves the native Webflow form
   (#private-tour-form, inside .mw-form-card) into that card and fills in the tour.
   Old links (#private-inquiry, #book-private, #group-tour, ?tour=sunset|date|full|beach|build, #tour-*) still work. */
(function () {
  var root = document.getElementById('tours'); if (!root || root.dataset.on) return; root.dataset.on = '1';
  var NAMES = __NAMES__, PRICE = __PRICE__, LBL = __LBL__, LANG = '__LANG__';
  function ga(ev, p) { try { if (window.gtag) gtag('event', ev, Object.assign({ page_path: location.pathname }, p || {})); } catch (e) {} }
  function formCard() { var f = document.getElementById('private-tour-form'); return f ? (f.closest('.mw-form-card') || f.closest('.w-form')) : null; }
  function fill(k) {
    var f = document.getElementById('private-tour-form'); if (!f) return;
    var h = f.querySelector('input[name="Tour Plan"]');
    if (!h) { h = document.createElement('input'); h.type = 'hidden'; h.name = 'Tour Plan'; h.setAttribute('data-name', 'Tour Plan'); f.appendChild(h); }
    h.value = 'Tour: ' + NAMES[k] + ' | ' + PRICE[k];
    var o = document.getElementById('priv-occasion'); if (o && (!o.value || o.dataset.auto)) { o.value = NAMES[k]; o.dataset.auto = '1'; }
    var s = document.getElementById('priv-size'); if (s) { s.min = 1; s.max = 4; if (!s.value) s.value = (k === 'date' ? 2 : ''); }
    var l = document.getElementById('priv-lang'); if (l && !l.dataset.set) { [].forEach.call(l.options, function (op) { if (new RegExp(LANG === 'es' ? 'spa|esp' : 'eng|ingl', 'i').test(op.text)) l.value = op.value; }); l.dataset.set = '1'; }
    f.querySelectorAll('.mw-form-submit').forEach(function (b) { b.value = LBL.send; });
  }
  function closeAll(except) {
    root.querySelectorAll('.tv-card.is-open').forEach(function (c) {
      if (c === except) return; c.classList.remove('is-open');
      var s = c.querySelector('.tv-slot'); if (s) s.hidden = true;
      var b = c.querySelector('[data-book]'); if (b) { b.textContent = LBL.book; b.setAttribute('aria-expanded', 'false'); }
    });
  }
  function open(k, from) {
    var card = document.getElementById('tour-' + k), fc = formCard(); if (!card) return;
    var slot = card.querySelector('.tv-slot'), btn = card.querySelector('[data-book]');
    if (card.classList.contains('is-open') && from === 'card') { closeAll(); return; }
    closeAll(card);
    if (fc && slot && fc.parentNode !== slot.querySelector('.tv-slot-form')) slot.querySelector('.tv-slot-form').appendChild(fc);
    card.classList.add('is-open'); if (slot) slot.hidden = false;
    if (btn) { btn.textContent = LBL.close; btn.setAttribute('aria-expanded', 'true'); }
    fill(k);
    setTimeout(function () { card.scrollIntoView({ behavior: 'smooth', block: 'start' }); var n = document.getElementById('priv-name'); if (n && from === 'card') try { n.focus({ preventScroll: true }); } catch (e) {} }, 60);
    ga('tours_card_book', { tour: k, from: from });
  }
  window.mwPickTour = function (k) { open(k, 'link'); };
  root.addEventListener('click', function (e) {
    var b = e.target.closest('[data-book]'); if (!b) return;
    e.preventDefault(); open(b.getAttribute('data-book'), 'card');
  });
  var f = document.getElementById('private-tour-form');
  if (f) f.addEventListener('submit', function () { var c = root.querySelector('.tv-card.is-open'); ga('private_form_submit', { tour: c ? c.id.slice(5) : 'none' }); });
  function fromUrl() {
    var h = location.hash, t = new URLSearchParams(location.search).get('tour');
    if (t === 'food') t = null;
    if (t && NAMES[t]) setTimeout(function () { open(t, 'url'); }, 300);
    else if (h === '#private-inquiry' || h === '#book-private') setTimeout(function () { open('sunset', 'url'); }, 300);
    else if (/^#tour-(sunset|date|full|beach|build)$/.test(h)) setTimeout(function () { document.getElementById(h.slice(1)).scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 300);
  }
  if (document.readyState === 'complete') fromUrl(); else window.addEventListener('load', fromUrl);
})();
</script>""".replace("__NAMES__", json.dumps(plain, ensure_ascii=False)).replace("__PRICE__", json.dumps(price, ensure_ascii=False)) \
        .replace("__LBL__", json.dumps({"book": L["book"], "close": L["close"], "send": L["send"]}, ensure_ascii=False).replace("&iacute;", "í").replace("&aacute;", "á")) \
        .replace("__LANG__", L["lang"])


def card(c, L, rot):
    wide = c["k"] == "full"
    if c["price"]:
        was = '<s>%s</s>' % c["was"] if c.get("was") else ""
        price = '<p class="tv-price">%s <small>%s</small> %s</p>' % (c["price"], L["per"], was)
    else:
        price = '<p class="tv-price is-ask">%s</p>' % L["build_price"]
    photo = "" if wide else f"""<figure class="tv-ph" style="--rot:{rot}"><img src="{IMG[c['k']]}" alt="{c['alt']}" loading="lazy" decoding="async"></figure>"""
    fit = f'<p class="tv-fit"><b>{L["perfect"]}</b> {c["fit"]}</p>' if c.get("fit") else ""
    quote = f"""<figure class="tv-q"><blockquote>{c['q']}</blockquote><figcaption><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span> {c['qby']}</figcaption></figure>""" if c.get("q") else ""
    return f"""<article class="tv-card{' is-wide' if wide else ''}" data-tone="{c['tone']}" id="tour-{c['k']}">
  <div class="tv-top"><div><h2 class="tv-name">{c['name']}</h2><p class="tv-place">{c['place']}</p>{price}<p class="tv-facts">{c['facts']}</p>{fit}</div>{photo}</div>
  <p class="tv-text">{c['text']}</p>
  {quote}
  <div class="tv-foot"><a class="tv-btn" href="#tour-{c['k']}" data-book="{c['k']}" aria-expanded="false">{L['book']}</a></div>
  <div class="tv-slot" hidden><div class="tv-slot-form"></div></div>
</article>"""


def top(L, note):
    chips = "".join("<li>%s</li>" % c for c in L["chips"])
    rots = ["1.5deg", "-2deg", "0deg", "2deg", "-1.5deg"]
    cards = "\n".join(card(c, L, r) for c, r in zip(L["cards"], rots))
    big = f'<p class="tv-big">{L["big"]} <a href="{WA}?text={L["bigmsg"].replace(" ", "%20")}" target="_blank" rel="noopener">{L["big_a"]} &rarr;</a></p>'
    return f"""<!-- {note} Built by tools/build_tours_v4.py (Dec 4, 2026). Edit the builder, not this file. -->
<section class="tv" id="tours">
 <div class="tv-env"><div class="tv-in">
  <div class="tv-hero">
   <p class="tv-tag">{L['tag']}</p>
   <h1 class="tv-h1">{L['h1a']}<span>{L['h1b']}</span></h1>
   <p class="tv-lead">{L['lead']}</p>
   <ul class="tv-chips">{chips}</ul>
  </div>
  <div class="tv-grid">
{cards}
  </div>
  <div class="tv-free"><div><b>{L['free_b']}</b><span>{L['free_s']}</span></div><a href="{L['free']}">{L['free_btn']} &rarr;</a></div>
  {big}
 </div></div>
</section>
{CSS}
{js_cards(L)}
"""


def bottom(L, note):
    why = "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in L["why"])
    pols = "".join(f"""<figure class="tvq-pol" style="--rot:{r}"><img src="{IMG[k]}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption><blockquote>{q}</blockquote><p class="tvq-by"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span> {by}</p></figure>"""
                   for (k, cap, alt, q, by), r in zip(L["pols"], ["-2deg", "1.5deg", "-1deg"]))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])
    return f"""<!-- {note} Built by tools/build_tours_v4.py (Dec 4, 2026). -->
<section class="tvq t2q">
  <h2 class="tvq-h">{L['why_h']}</h2>
  <ul class="tvq-why">{why}</ul>
  <h2 class="tvq-h">{L['pol_h']}</h2>
  <p class="tvq-sub">{L['pol_sub']}</p>
  <div class="tvq-pols">{pols}</div>
  <h2 class="tvq-h">{L['faq_h']}</h2>
  <div class="tvq-faq">{faq}</div>
  <p class="tvq-more"><a href="#tours">&#8593; {L['more_top']}</a> &middot; <a href="{WA}" target="_blank" rel="noopener">{L['more_wa']}</a></p>
</section>
<style>
  .tvq {{ max-width: 1080px; margin: 0 auto; padding: 30px 18px 44px; font-family: "Nunito", sans-serif; color: {INK}; }}
  .tvq-h {{ font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(1.8rem, 4vw, 2.4rem); text-align: center; margin: 26px 0 14px; }}
  .tvq-sub {{ text-align: center; margin: -6px 0 18px; font-family: "Caveat", cursive; font-weight: 700; font-size: 1.4rem; color: #2890B6; }}
  .tvq-why {{ list-style: none; padding: 0; margin: 0 auto; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; max-width: 900px; }}
  .tvq-why li {{ background: #FFFDF7; border: 2px solid {INK}; border-radius: 14px; padding: 16px; line-height: 1.5; }}
  .tvq-why b {{ display: block; font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.2rem; margin-bottom: 4px; }}
  .tvq-pols {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 30px; }}
  .tvq-pol {{ position: relative; margin: 0; transform: rotate(var(--rot)); }}
  .tvq-pol::before {{ content: ""; position: absolute; z-index: 1; top: -9px; left: 50%; width: 64px; height: 18px; transform: translateX(-50%) rotate(-3deg); background: rgba(255,212,59,.7); }}
  .tvq-pol img {{ display: block; width: 100%; height: auto; border-radius: 4px; box-shadow: 0 8px 18px rgba(0,0,0,.2); }}
  .tvq-pol figcaption {{ font-family: "Caveat", cursive; font-weight: 700; font-size: 1.3rem; text-align: center; margin: 10px 0 6px; }}
  .tvq-pol blockquote {{ margin: 0; font-size: .95rem; line-height: 1.5; font-style: italic; color: #3B4440; }}
  .tvq-by {{ margin: 6px 0 0; font-size: .85rem; color: #5B6663; }} .tvq-by span {{ color: #E89B00; letter-spacing: 1px; }}
  .tvq-faq {{ max-width: 760px; margin: 0 auto; }}
  .tvq details {{ background: #FFFDF7; border: 2px solid {INK}; border-radius: 12px; margin: 0 0 10px; }}
  .tvq summary {{ cursor: pointer; font-weight: 800; padding: 12px 14px; min-height: 44px; }}
  .tvq details p {{ margin: 0; padding: 0 14px 14px; line-height: 1.55; }}
  .tvq-more {{ text-align: center; font-weight: 800; margin-top: 18px; }}
  .tvq-more a {{ color: #1B6688; text-decoration: none; }}
  @media (max-width: 820px) {{ .tvq-why, .tvq-pols {{ grid-template-columns: 1fr; }} .tvq-pols {{ max-width: 320px; margin: 0 auto; }} }}
</style>
<script>
(function () {{
  var q = document.querySelector('.tvq'); if (!q || q.dataset.on) return; q.dataset.on = '1';
  var all = q.querySelectorAll('details');
  all.forEach(function (d) {{ d.addEventListener('toggle', function () {{
    if (!d.open) return; all.forEach(function (o) {{ if (o !== d) o.open = false; }});
    try {{ if (window.gtag) gtag('event', 'tours_faq_open', {{ question: d.querySelector('summary').textContent, page_path: location.pathname }}); }} catch (e) {{}}
  }}); }});
}})();
</script>
"""


def keep_tail(fname, marker):
    s = (PE / fname).read_text()
    i = s.find(marker)
    assert i > 0, (fname, marker)
    return s[i:]


EMPTY = "<!-- Tours v4 (Dec 4, 2026): empty on purpose. Booking now happens inside each tour card (tools/build_tours_v4.py). -->\n"
FORM_HELPER = """<!-- Tours v4 (Dec 4, 2026): no tour picker here any more. The form card moves into the tour card the guest taps
     (script in the tours top embed). This file keeps the postcard form styles and button scripts. Built by tools/build_tours_v4.py. -->
"""


def main():
    en, es = T["en"], T["es"]
    MW = '<script>\n  /* Oct 17, 2026: the inquiry form is a postcard'
    w = lambda n, s: (PE / n).write_text(s)
    # EN /los-angeles-tours
    w("tours-v2.html", top(en, "LOS ANGELES TOURS v4: hero and tour cards with booking inside."))
    w("tours-v2-private.html", EMPTY)
    w("private-form-intro.html", FORM_HELPER + keep_tail("private-form-intro.html", MW))
    w("tours-v2-group.html", EMPTY)
    w("tours-v2-group-intro.html", EMPTY)
    w("tours-v2-faq.html", bottom(en, "LOS ANGELES TOURS v4: why Marlon, photos, FAQ."))
    # ES /excursiones-los-angeles (Webflow placeholders keep the old names)
    w("tours-top-es.html", top(es, "EXCURSIONES v4: hero y tarjetas con reserva adentro."))
    w("tours-group-head-es.html", EMPTY)
    w("team-form-intro-es.html", EMPTY)
    w("team-bottom-es.html", EMPTY)
    w("tours-private-head-es.html", EMPTY)
    w("private-form-intro-es.html", FORM_HELPER + keep_tail("private-form-intro-es.html", MW))
    w("private-bottom-es.html", bottom(es, "EXCURSIONES v4: por qué Marlon, fotos, preguntas."))
    print("ok")


if __name__ == "__main__":
    main()
