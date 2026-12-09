#!/usr/bin/env python3
"""Los Angeles Tours page v3 (Dec 3, 2026): envelope look, four tour cards, $89 per person,
one booking flow (the card you tap picks the tour in the private form), food walk calendar.
Writes the EN section files for /los-angeles-tours and the ES files for /excursiones-los-angeles
(the ES page keeps its Webflow placeholders, so the ES files keep their old names).
Run from the repo root:  python3 tools/build_tours_v3.py
Facts marked DEFAULT in the T dict are Claude's guesses for Marlon to confirm (see claude/review-roadmap-dec4.md).
"""
import re
from pathlib import Path

PE = Path(__file__).resolve().parent.parent / "page-embeds"
CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
IMG = {
    "sunset": CDN + "6ad92a2e8aa41f8f19ce753e_guest-griffith-park-and-observatory-04.webp",
    "beach": CDN + "6ad929e61c74efa5d6a35519_guest-santa-monica-01.avif",
    "food": CDN + "6ae4441660c929ab6108a7d5_birthday.avif",
    "build": CDN + "6ad92cb571259b0be160b001_guest-la-07.webp",
    "pol1": CDN + "6ae4d281873b755733479665_team-guest-grand-central-market-02.avif",
    "pol2": CDN + "6ae4d197f8f47ca514c8b838_team-guest-olvera-street-01.avif",
    "pol3": CDN + "6ae4d1ea5e1cbbadb0582116_team-ernesto-city-hall-grand-park-01.avif",
}
WA = "https://wa.me/12692670410"

T = {
 "en": dict(
  lang="en", free="/#book", tag="Los Angeles tours with Marlon",
  h1a="Fun Los Angeles tours", h1b="with a local",
  lead="Sunset hikes, beach days and a food walk downtown, in English or Spanish. One guest called it <q>one of the most fun I've done around the world.</q>",
  lead_by="Scorpio Promotions, Google",
  chips=["&#9733; 4.9 from 525+ reviews", "$89 per person", "Hotel pickup on private tours"],
  per="per person", book="Book this tour", pick="Pick a date",
  cards=[
   dict(k="sunset", tone="orange", name="Hollywood Sign and Sunset Hike", place="Lake Hollywood Park + Griffith Observatory",
        facts=["From 4 PM", "About 3 hours + drop-off", "Every day"], price="$89",
        text="See the Hollywood Sign up close, hike the Boy Scout trail up to Griffith Observatory and watch the sun go down over the city. If there's time, we finish in Beverly Hills, at The Grove or at Urban Light.",
        q="Marlon is a fun guide. As a lifetime resident of LA, he is very knowledgeable about the city's history and geography.", qby="Phil G., Google",
        alt="Guests at Griffith Observatory with the city behind them"),
   dict(k="beach", tone="blue", name="Beach Day", place="Santa Monica + Venice Beach",
        facts=["From 12 PM", "About 4 hours + drop-off", "Every day"], price="$89",
        text="The Santa Monica Pier, the Venice boardwalk and the quiet Venice Canals. Stay for the sunset if you want.",
        q="He went above and beyond. He's got the best energy, he's knowledgeable and just an all around nice guy.", qby="Kara F., Google",
        alt="Guests smiling on the beach at Santa Monica"),
   dict(k="food", tone="green", name="Downtown Food Walk", place="Angels Flight + Grand Central Market",
        facts=["Weekdays at 11 AM", "About 3 hours", "On foot"], price="$30",
        text="Ride Angels Flight, walk the historic center and finish with lunch at Grand Central Market. Lunch isn't in the price: everyone picks from 30+ stalls.",
        q="We are locals and still learned a ton. He also set up fun games that kept everyone engaged.", qby="Addison R., Google",
        alt="A birthday group under the neon lights at Grand Central Market"),
   dict(k="build", tone="pink", name="Build your own day", place="Your stops, your pace",
        facts=["Any day", "You pick the hours", "Up to 4 guests"], price=None,
        text="Date night, the Getty with the family, Rodeo Drive, tacos: tell Marlon what you want to see and he plans the day around you.",
        q="I booked him to lead a birthday tour for me and my friends and he went above and beyond.", qby="Kara F., Google",
        alt="Guests exploring Los Angeles with Marlon"),
  ],
  build_price="Talk to Marlon for a price",
  free_b="Free walking tour of Downtown LA", free_s="Every day &middot; 9:30 AM in Spanish, 12:30 PM in English &middot; tip-based", free_btn="Book the free tour",
  # private booking
  ptag="Private &middot; by car &middot; up to 4 guests", ph="Book a private tour",
  pp="Pick a tour, then send your date and hotel. Marlon replies within one business day. No payment now.",
  picked="Your tour: ",
  pick_h="Which tour?", opts=[("sunset", "Hollywood Sign and Sunset Hike", "From 4 PM &middot; about 3 hours + drop-off &middot; $89 per person"),
                              ("beach", "Beach Day", "From 12 PM &middot; about 4 hours + drop-off &middot; $89 per person"),
                              ("build", "Build your own day", "Your stops and hours &middot; Marlon sends a price")],
  steps=["Pick a tour", "Send your date and hotel", "Marlon replies with the plan"],
  incl="Hotel pickup, drop-off and all the driving are included. Parking and tickets at stops aren't.",
  waq="Quick question? Chat on WhatsApp", wamsg="Hi Marlon, I have a question about a private tour",
  # group booking
  gtag="Group walk &middot; Downtown LA", gh="Book the Downtown Food Walk",
  gp="Pick a date on the calendar. Marlon confirms by email. No payment now.",
  gprice="$30", gper="per person", gline="About 3 hours, weekdays at 11 AM. We start and finish at Grand Central Market (317 S Broadway), with lunch as the last stop.",
  glunch="Lunch isn't in the price: everyone picks from 30+ stalls. Companies get an invoice, receipts and a W-9.",
  gwa="Quick question? Chat on WhatsApp", gwamsg="Hi Marlon, I have a question about the food walk",
  # why + polaroids + faq
  why_h="Why go with Marlon", why=[
   ("No Ubers, no parking", "Marlon picks you up at your hotel and drives between stops, so you see more in less time."),
   ("A guide who grew up here", "Born in LA, he knows when to go, where to park and where locals eat."),
   ("Fun, games and photos", "Guests talk about the games, the jokes and the photos Marlon takes for them."),
  ],
  pol_h="The photos are the proof", pol_sub="Real photos from real tours.",
  pols=[("pol1", "Lunch at Grand Central Market", "Four friends with a piñata at Grand Central Market", "Had so much fun and enjoyed his company.", "Juan Manuel A., Google"),
        ("pol2", "Team Ernesto on Olvera Street", "Four friends posing with their photo on Olvera Street", "He also set up fun games that kept everyone engaged and frenzied in competition.", "Addison R., Google"),
        ("pol3", "Ernesto hides all over downtown", "An Ernesto sticker on the railing in front of Los Angeles City Hall", "Marlon is a fun guide. He also plays fun games.", "Phil G., Google")],
  faq_h="Good to know", faq=[
   ("How much does it cost?", "Private tours are $89 per person, for up to 4 guests in the car. The Downtown Food Walk is $30 per person. For a build-your-own day, Marlon sends you a price."),
   ("What is included?", "Your guide, and on private tours hotel pickup, drop-off and all the driving. Parking, tickets and food at stops are not included."),
   ("When do the tours start?", "The Sunset Hike starts around 4 PM so you reach the Observatory for the sunset. The Beach Day starts around noon. The Food Walk runs weekdays at 11 AM. Need another time? Ask Marlon."),
   ("Can we change the stops?", "Yes. Every tour is a starting point. Tell Marlon what matters to you and he plans around it."),
   ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish."),
   ("Is it good for kids and grandparents?", "Yes. Your group sets the pace, and the Ernesto photo hunt keeps kids busy. We don't provide car seats."),
   ("How do we pay, and can we cancel?", "Cash, card, Venmo, PayPal or Revolut. Free cancellation up to 48 hours before. Later than that, 50% is charged."),
  ],
  more_top="Back to all tours", more_wa="Message Marlon",
 ),
 "es": dict(
  lang="es", free="/es#book", tag="Excursiones en Los &Aacute;ngeles con Marlon",
  h1a="Tours divertidos por Los &Aacute;ngeles", h1b="con un local",
  lead="Caminatas al atardecer, d&iacute;as de playa y una ruta de comida en el centro, en espa&ntilde;ol o en ingl&eacute;s. Un invitado dijo que fue <q>uno de los tours m&aacute;s divertidos que he hecho en el mundo.</q>",
  lead_by="Scorpio Promotions, Google (traducido del ingl&eacute;s)",
  chips=["&#9733; 4,9 en 525+ rese&ntilde;as", "$89 por persona", "Te recogemos en tu hotel"],
  per="por persona", book="Reserva este tour", pick="Elige una fecha",
  cards=[
   dict(k="sunset", tone="orange", name="Caminata al atardecer: letrero de Hollywood y Griffith", place="Lake Hollywood Park + Observatorio Griffith",
        facts=["Desde las 4 PM", "Unas 3 horas + regreso", "Todos los d&iacute;as"], price="$89",
        text="Ve el letrero de Hollywood de cerca, sube por el sendero Boy Scout hasta el Observatorio Griffith y mira c&oacute;mo se pone el sol sobre la ciudad. Si hay tiempo, terminamos en Beverly Hills, The Grove o Urban Light.",
        q="Marlon es un gu&iacute;a divertido. Como vive en LA de toda la vida, sabe mucho de la historia y la geograf&iacute;a de la ciudad.", qby="Phil G., Google (traducido del ingl&eacute;s)",
        alt="Invitados en el Observatorio Griffith con la ciudad detr&aacute;s"),
   dict(k="beach", tone="blue", name="D&iacute;a de playa", place="Santa Monica + Venice Beach",
        facts=["Desde las 12 PM", "Unas 4 horas + regreso", "Todos los d&iacute;as"], price="$89",
        text="El muelle de Santa Monica, el malec&oacute;n de Venice y los tranquilos canales de Venice. Qu&eacute;date al atardecer si quieres.",
        q="Dio mucho m&aacute;s de lo esperado. Tiene la mejor energ&iacute;a, sabe un mont&oacute;n y es una excelente persona.", qby="Kara F., Google (traducido del ingl&eacute;s)",
        alt="Invitados sonriendo en la playa de Santa Monica"),
   dict(k="food", tone="green", name="Ruta de comida en el centro", place="Angels Flight + Grand Central Market",
        facts=["Entre semana a las 11 AM", "Unas 3 horas", "A pie"], price="$30",
        text="Sube en Angels Flight, camina por el centro hist&oacute;rico y termina con el almuerzo en Grand Central Market. El almuerzo no est&aacute; en el precio: cada quien elige entre m&aacute;s de 30 puestos.",
        q="Somos de aqu&iacute; y aun as&iacute; aprendimos un mont&oacute;n. Tambi&eacute;n organiz&oacute; juegos divertidos.", qby="Addison R., Google (traducido del ingl&eacute;s)",
        alt="Un grupo de cumplea&ntilde;os bajo las luces de ne&oacute;n de Grand Central Market"),
   dict(k="build", tone="pink", name="Arma tu d&iacute;a", place="Tus paradas, a tu ritmo",
        facts=["Cualquier d&iacute;a", "T&uacute; eliges las horas", "Hasta 4 personas"], price=None,
        text="Una cita en pareja, el Getty en familia, Rodeo Drive, tacos: dile a Marlon qu&eacute; quieres ver y &eacute;l planea el d&iacute;a para ti.",
        q="Lo contrat&eacute; para un tour de cumplea&ntilde;os para m&iacute; y mis amigos y dio mucho m&aacute;s de lo esperado.", qby="Kara F., Google (traducido del ingl&eacute;s)",
        alt="Invitados explorando Los &Aacute;ngeles con Marlon"),
  ],
  build_price="Habla con Marlon para el precio",
  free_b="Free tour a pie por el centro de LA", free_s="Todos los d&iacute;as &middot; 9:30 AM en espa&ntilde;ol, 12:30 PM en ingl&eacute;s &middot; a propinas", free_btn="Reserva el free tour",
  ptag="Privado &middot; en auto &middot; hasta 4 personas", ph="Reserva un tour privado",
  pp="Elige un tour y m&aacute;ndanos tu fecha y tu hotel. Marlon responde en un d&iacute;a h&aacute;bil. No pagas nada ahora.",
  picked="Tu tour: ",
  pick_h="&iquest;Qu&eacute; tour?", opts=[("sunset", "Caminata al atardecer: Hollywood y Griffith", "Desde las 4 PM &middot; unas 3 horas + regreso &middot; $89 por persona"),
                              ("beach", "D&iacute;a de playa", "Desde las 12 PM &middot; unas 4 horas + regreso &middot; $89 por persona"),
                              ("build", "Arma tu d&iacute;a", "Tus paradas y horas &middot; Marlon te manda un precio")],
  steps=["Elige un tour", "Manda tu fecha y tu hotel", "Marlon te responde con el plan"],
  incl="La recogida, el regreso al hotel y todo el manejo est&aacute;n incluidos. El estacionamiento y las entradas no.",
  waq="&iquest;Una pregunta r&aacute;pida? Escr&iacute;benos por WhatsApp", wamsg="Hola Marlon, tengo una pregunta sobre un tour privado",
  gtag="Caminata en grupo &middot; centro de LA", gh="Reserva la ruta de comida",
  gp="Elige una fecha en el calendario. Marlon confirma por correo. No pagas nada ahora.",
  gprice="$30", gper="por persona", gline="Unas 3 horas, entre semana a las 11 AM. Empezamos y terminamos en Grand Central Market (317 S Broadway), con el almuerzo como &uacute;ltima parada.",
  glunch="El almuerzo no est&aacute; en el precio: cada quien elige entre m&aacute;s de 30 puestos. Las empresas reciben factura, recibos y un W-9.",
  gwa="&iquest;Una pregunta r&aacute;pida? Escr&iacute;benos por WhatsApp", gwamsg="Hola Marlon, tengo una pregunta sobre la ruta de comida",
  why_h="Por qu&eacute; ir con Marlon", why=[
   ("Sin Ubers, sin estacionamiento", "Marlon te recoge en tu hotel y maneja entre paradas, as&iacute; que ves m&aacute;s en menos tiempo."),
   ("Un gu&iacute;a que creci&oacute; aqu&iacute;", "Naci&oacute; en LA y sabe cu&aacute;ndo ir, d&oacute;nde estacionarse y d&oacute;nde comen los locales."),
   ("Juegos, risas y fotos", "Los invitados hablan de los juegos, las bromas y las fotos que Marlon les toma."),
  ],
  pol_h="Las fotos son la prueba", pol_sub="Fotos reales de tours reales.",
  pols=[("pol1", "Almuerzo en Grand Central Market", "Cuatro amigos con una pi&ntilde;ata en Grand Central Market", "Nos divertimos much&iacute;simo y disfrutamos su compa&ntilde;&iacute;a.", "Juan Manuel A., Google (traducido del ingl&eacute;s)"),
        ("pol2", "Equipo Ernesto en la calle Olvera", "Cuatro amigos posando con su foto en la calle Olvera", "Tambi&eacute;n organiz&oacute; juegos divertidos que mantuvieron a todos animados y compitiendo.", "Addison R., Google (traducido del ingl&eacute;s)"),
        ("pol3", "Ernesto se esconde por todo el centro", "Un sticker de Ernesto en el barandal frente al City Hall de Los &Aacute;ngeles", "Marlon es un gu&iacute;a divertido. Tambi&eacute;n pone juegos divertidos.", "Phil G., Google (traducido del ingl&eacute;s)")],
  faq_h="Bueno saber", faq=[
   ("&iquest;Cu&aacute;nto cuesta?", "Los tours privados cuestan $89 por persona, para hasta 4 personas en el auto. La ruta de comida cuesta $30 por persona. Si armas tu d&iacute;a, Marlon te manda un precio."),
   ("&iquest;Qu&eacute; incluye?", "Tu gu&iacute;a y, en los tours privados, la recogida, el regreso al hotel y todo el manejo. El estacionamiento, las entradas y la comida no est&aacute;n incluidos."),
   ("&iquest;A qu&eacute; hora empiezan?", "La caminata al atardecer empieza como a las 4 PM para llegar al Observatorio con la puesta de sol. El d&iacute;a de playa empieza como a mediod&iacute;a. La ruta de comida sale entre semana a las 11 AM. &iquest;Otra hora? Preg&uacute;ntale a Marlon."),
   ("&iquest;Podemos cambiar las paradas?", "S&iacute;. Cada tour es un punto de partida. Dile a Marlon qu&eacute; es importante para ti y &eacute;l lo planea."),
   ("&iquest;Es en espa&ntilde;ol?", "S&iacute;. Cada tour es todo en espa&ntilde;ol o todo en ingl&eacute;s."),
   ("&iquest;Es bueno para ni&ntilde;os y abuelos?", "S&iacute;. El ritmo lo marca tu grupo, y la b&uacute;squeda de fotos de Ernesto entretiene a los ni&ntilde;os. No tenemos sillas para el auto."),
   ("&iquest;C&oacute;mo se paga y se puede cancelar?", "En efectivo, con tarjeta, Venmo, PayPal o Revolut. Cancelaci&oacute;n gratis hasta 48 horas antes. Despu&eacute;s de eso se cobra el 50 %."),
  ],
  more_top="Volver a todos los tours", more_wa="Escr&iacute;bele a Marlon",
 ),
}

STRIPES = "repeating-linear-gradient(-45deg, #D9412B 0 16px, #FFF6E6 16px 26px, #2890B6 26px 42px, #FFF6E6 42px 52px)"

CSS = """<style>
  /* Tours page v3 (Dec 3, 2026): envelope look like Home. Built by tools/build_tours_v3.py. */
  body:has(#tours) { background: #FFF6E6; }
  body:has(#tours) .mw-bg-private, body:has(#tours) .mw-bg-team { background: #FFF6E6 !important; padding-top: 8px !important; padding-bottom: 30px !important; }
  body:has(#tours) .mw-bg-private::before, body:has(#tours) .mw-bg-team::before { display: none !important; }
  .tv { background: #FFF6E6; padding: 22px 14px 18px; font-family: "Nunito", system-ui, sans-serif; color: #27302E; scroll-margin-top: 70px; }
  .tv *, .tvh *, .tvq * { box-sizing: border-box; }
  .tv-env { max-width: 1160px; margin: 0 auto; padding: 10px; border-radius: 22px; background: __STRIPES__; }
  .tv-in { background: #FFF6E6; border-radius: 14px; padding: 30px 26px 30px; }
  .tv-hero { text-align: center; max-width: 760px; margin: 0 auto 26px; }
  .tv-tag { display: inline-block; margin: 0 0 10px; font-weight: 800; font-size: .78rem; letter-spacing: .06em; text-transform: uppercase; background: #FFE58A; border-radius: 999px; padding: 5px 14px; }
  .tv-h1 { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(2.2rem, 5.4vw, 3.6rem); line-height: 1.02; margin: 0; }
  .tv-h1 span { display: block; font-family: "Caveat", "Segoe Script", cursive; font-weight: 700; color: #D9412B; font-size: .72em; margin-top: 4px; }
  .tv-lead { font-size: 1.12rem; line-height: 1.6; margin: 14px auto 6px; }
  .tv-lead q { font-weight: 700; quotes: "\\201C" "\\201D"; }
  .tv-by { font-size: .88rem; color: #5B6663; margin: 0 0 14px; }
  .tv-chips { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; margin: 0; padding: 0; list-style: none; }
  .tv-chips li { font-family: "Fredoka", sans-serif; font-weight: 600; font-size: .9rem; background: #FFFDF7; border: 2px solid #27302E; border-radius: 999px; padding: 6px 14px; }
  .tv-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px; }
  .tv-card { display: flex; flex-direction: column; background: #FFFDF7; border: 2.5px solid #27302E; border-radius: 18px; box-shadow: 4px 4px 0 #27302E; padding: 18px 20px 20px; scroll-margin-top: 80px; }
  .tv-card[data-tone="orange"] { background: #FFE9D9; } .tv-card[data-tone="blue"] { background: #E0F1F8; } .tv-card[data-tone="green"] { background: #E8F6DF; } .tv-card[data-tone="pink"] { background: #FFE4F1; }
  .tv-top { display: grid; grid-template-columns: 1fr 132px; gap: 14px; align-items: start; }
  .tv-name { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.5rem; line-height: 1.1; margin: 0; }
  .tv-place { font-family: "Caveat", "Segoe Script", cursive; font-weight: 700; font-size: 1.3rem; line-height: 1.15; margin: 4px 0 10px; }
  .tv-card[data-tone="orange"] .tv-place { color: #B4531A; } .tv-card[data-tone="blue"] .tv-place { color: #1D6F8F; } .tv-card[data-tone="green"] .tv-place { color: #1E6B3A; } .tv-card[data-tone="pink"] .tv-place { color: #A63470; }
  .tv-facts { display: flex; flex-wrap: wrap; gap: 6px; margin: 0; padding: 0; list-style: none; }
  .tv-facts li { font-family: "Fredoka", sans-serif; font-weight: 600; font-size: .86rem; background: rgba(255,255,255,.75); border: 1.5px solid rgba(39,48,46,.35); border-radius: 999px; padding: 3px 10px; }
  .tv-ph { position: relative; margin: 4px 0 0; background: #fff; padding: 7px 7px 22px; box-shadow: 0 6px 14px rgba(0,0,0,.18); transform: rotate(var(--rot, 2deg)); }
  .tv-ph img { display: block; width: 100% !important; height: auto !important; aspect-ratio: 1; object-fit: cover; }
  .tv-ph::before { content: ""; position: absolute; top: -9px; left: 50%; width: 64px; height: 18px; transform: translateX(-50%) rotate(-3deg); background: rgba(255,212,59,.65); }
  .tv-text { font-size: 1rem; line-height: 1.5; margin: 12px 0 10px; }
  .tv-q { margin: 0 0 14px; }
  .tv-q blockquote { margin: 0; padding: 0 0 0 12px; border-left: 4px solid rgba(39,48,46,.22); font-size: .95rem; line-height: 1.5; font-style: italic; color: #3B4440; }
  .tv-q figcaption { margin-top: 4px; padding-left: 16px; font-size: .85rem; color: #5B6663; }
  .tv-q figcaption span { color: #E89B00; letter-spacing: 1px; }
  .tv-foot { margin-top: auto; display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
  .tv-price { font-family: "Lilita One", sans-serif; font-size: 1.7rem; line-height: 1; margin: 0; }
  .tv-price small { font-family: "Fredoka", sans-serif; font-weight: 600; font-size: .9rem; margin-left: 4px; }
  .tv-price.is-ask { font-family: "Fredoka", sans-serif; font-weight: 700; font-size: 1.05rem; }
  .tv-btn { display: inline-block; font-family: "Lilita One", sans-serif; font-size: 1.1rem; color: #27302E !important; text-decoration: none !important; background: #FFD43B; border: 2.5px solid #27302E; border-radius: 999px; padding: 11px 22px; min-height: 44px; box-shadow: 4px 4px 0 #27302E; transition: transform .18s ease-out, box-shadow .18s ease-out; cursor: pointer; }
  .tv-btn:hover { transform: translate(-2px,-2px); box-shadow: 6px 6px 0 #27302E; }
  .tv-btn:focus-visible, .tvp-opt:focus-within { outline: 3px solid #2890B6; outline-offset: 3px; }
  .tv-free { display: flex; align-items: center; justify-content: space-between; gap: 14px; flex-wrap: wrap; margin: 26px 0 0; padding: 14px 18px; background: #FFFDF7; border: 2px dashed #27302E; border-radius: 14px; }
  .tv-free b { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.2rem; display: block; }
  .tv-free span { font-size: .95rem; }
  .tv-free a { font-weight: 800; color: #1B6688 !important; text-decoration: none; white-space: nowrap; }
  /* booking headers (old placeholders keep their names) */
  .t2h, .tvh { scroll-margin-top: 80px; text-align: center; padding: 30px 20px 6px; font-family: "Nunito", sans-serif; color: #27302E; background: transparent !important; }
  .t2h-tag { display: inline-block; margin: 0 0 8px; font-weight: 800; font-size: .78rem; letter-spacing: .06em; text-transform: uppercase; background: #FFE58A; border: 0; border-radius: 999px; padding: 5px 14px; }
  .t2h-h { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(1.8rem, 4vw, 2.5rem); line-height: 1.1; margin: 0 0 6px; }
  .t2h-p { margin: 0 auto; max-width: 560px; line-height: 1.5; }
  .t2h-picked { display: inline-block; margin-top: 10px; font-weight: 800; background: #FFD43B; border: 2px solid #27302E; border-radius: 999px; padding: 6px 14px; }
  @media (max-width: 860px) { .tv-grid { grid-template-columns: 1fr; } }
  @media (max-width: 560px) { .tv { padding: 14px 8px; } .tv-env { padding: 7px; border-radius: 18px; } .tv-in { padding: 22px 14px; } .tv-top { grid-template-columns: 1fr 96px; gap: 10px; } .tv-name { font-size: 1.3rem; } .tv-card { padding: 16px 15px 18px; } .tv-free { flex-direction: column; align-items: flex-start; } }
  @media (prefers-reduced-motion: reduce) { .tv-btn { transition: none; } }
</style>""".replace("__STRIPES__", STRIPES)

JS_CARDS = """<script>
/* Tours v3: a card's button picks that tour in the private form (or opens the food walk calendar).
   Old links (#private-inquiry, #group-tour) and ?tour=sunset|beach|build still work. */
(function () {
  var root = document.getElementById('tours'); if (!root || root.dataset.on) return; root.dataset.on = '1';
  function ga(ev, p) { try { if (window.gtag) gtag('event', ev, Object.assign({ page_path: location.pathname }, p || {})); } catch (e) {} }
  function go(id) { var el = document.getElementById(id); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  window.mwPickTour = function (k) {
    window.mwTourPick = k;
    document.dispatchEvent(new CustomEvent('mw:pick', { detail: { tour: k } }));
  };
  root.addEventListener('click', function (e) {
    var b = e.target.closest('[data-go]'); if (!b) return;
    e.preventDefault();
    var k = b.getAttribute('data-tour');
    if (k) window.mwPickTour(k);
    go(b.getAttribute('data-go'));
    ga('tours_card_book', { tour: k || 'food' });
  });
  function fromUrl() {
    var h = location.hash, t = new URLSearchParams(location.search).get('tour');
    if (t && /^(sunset|beach|build)$/.test(t)) { window.mwPickTour(t); setTimeout(function () { go('book-private'); }, 400); }
    else if (t === 'food' || h === '#group-tour') setTimeout(function () { go('book-group'); }, 400);
    else if (h === '#private-inquiry') setTimeout(function () { go('book-private'); }, 400);
    else if (/^#tour-(sunset|beach|food|build)$/.test(h)) setTimeout(function () { go(h.slice(1)); }, 400);
  }
  if (document.readyState === 'complete') fromUrl(); else window.addEventListener('load', fromUrl);
})();
</script>"""


def card(c, L):
    facts = "".join("<li>%s</li>" % f for f in c["facts"])
    if c["price"]:
        price = '<p class="tv-price">%s<small>%s</small></p>' % (c["price"], L["per"])
    else:
        price = '<p class="tv-price is-ask">%s</p>' % L["build_price"]
    if c["k"] == "food":
        btn = '<a class="tv-btn" href="#book-group" data-go="book-group">%s</a>' % L["pick"]
    else:
        btn = '<a class="tv-btn" href="#book-private" data-go="book-private" data-tour="%s">%s</a>' % (c["k"], L["book"])
    rot = {"sunset": "2deg", "beach": "-2deg", "food": "1.5deg", "build": "-1.5deg"}[c["k"]]
    return f"""<article class="tv-card" data-tone="{c['tone']}" id="tour-{c['k']}">
  <div class="tv-top"><div><h2 class="tv-name">{c['name']}</h2><p class="tv-place">{c['place']}</p><ul class="tv-facts">{facts}</ul></div>
  <figure class="tv-ph" style="--rot:{rot}"><img src="{IMG[c['k']]}" alt="{c['alt']}" loading="lazy" decoding="async" width="300" height="300"></figure></div>
  <p class="tv-text">{c['text']}</p>
  <figure class="tv-q"><blockquote>{c['q']}</blockquote><figcaption><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span> {c['qby']}</figcaption></figure>
  <div class="tv-foot">{price}{btn}</div>
</article>"""


def top(L, note):
    chips = "".join("<li>%s</li>" % c for c in L["chips"])
    cards = "\n".join(card(c, L) for c in L["cards"])
    return f"""<!-- {note} Built by tools/build_tours_v3.py (Dec 3, 2026). Edit the builder, not this file. -->
<section class="tv" id="tours">
 <div class="tv-env"><div class="tv-in">
  <div class="tv-hero">
   <p class="tv-tag">{L['tag']}</p>
   <h1 class="tv-h1">{L['h1a']}<span>{L['h1b']}</span></h1>
   <p class="tv-lead">{L['lead']}</p>
   <p class="tv-by">{L['lead_by']}</p>
   <ul class="tv-chips">{chips}</ul>
  </div>
  <div class="tv-grid">
{cards}
  </div>
  <div class="tv-free"><div><b>{L['free_b']}</b><span>{L['free_s']}</span></div><a href="{L['free']}">{L['free_btn']} &rarr;</a></div>
 </div></div>
</section>
{CSS}
{JS_CARDS}
"""


def private_head(L):
    return f"""<!-- Tours v3: heading above the private form. Anchor #book-private. Built by tools/build_tours_v3.py. -->
<section class="t2h t2h-car" id="book-private">
  <p class="t2h-tag">{L['ptag']}</p>
  <h2 class="t2h-h">{L['ph']}</h2>
  <p class="t2h-p">{L['pp']}</p>
</section>
"""


PICK_CSS = """<style>
  .tvp { font-family: "Nunito", sans-serif; color: #27302E; }
  .tvp-h { font-family: "Lilita One", sans-serif; font-size: 1.4rem; margin: 0 0 10px; }
  .tvp-opts { display: grid; gap: 10px; margin: 0 0 16px; }
  .tvp-opt { display: grid; grid-template-columns: 22px 1fr; column-gap: 10px; align-items: start; background: #FFFDF7; border: 2px solid #27302E; border-radius: 14px; padding: 12px 14px; cursor: pointer; }
  .tvp-opt input { grid-row: span 2; width: 20px; height: 20px; margin: 2px 0 0; accent-color: #D9412B; }
  .tvp-opt:has(input:checked) { background: #FFE58A; box-shadow: 3px 3px 0 #27302E; }
  .tvp-name { font-weight: 800; line-height: 1.3; }
  .tvp-sub { font-size: .9rem; color: #4D5551; line-height: 1.35; }
  .tvp-steps { margin: 0 0 12px; padding-left: 22px; line-height: 1.7; font-weight: 700; }
  .tvp-incl { font-size: .95rem; line-height: 1.5; margin: 0 0 10px; color: #3B4440; }
  .tvp-wa a { font-weight: 800; color: #1B6688; text-decoration: none; }
</style>"""


def picker(L):
    opts = "".join(f"""<label class="tvp-opt"><input type="radio" name="tvp" value="{k}"><span class="tvp-name">{n}</span><span class="tvp-sub">{s}</span></label>""" for k, n, s in L["opts"])
    steps = "".join("<li>%s</li>" % s for s in L["steps"])
    names = {k: re.sub(r"&[a-z]+;", lambda m: {"&iacute;": "í", "&aacute;": "á", "&eacute;": "é", "&oacute;": "ó", "&uacute;": "ú", "&ntilde;": "ñ", "&iquest;": "¿"}.get(m.group(0), ""), n) for k, n, s in L["opts"]}
    import json
    return f"""<!-- Tours v3 (Dec 3, 2026): left column next to the native Webflow form "Private Tour Inquiry". Built by tools/build_tours_v3.py.
     Picking a tour fills the form's Occasion field and the hidden "Tour Plan" field. -->
<div class="tvp" id="private-build">
  <p class="tvp-h">{L['pick_h']}</p>
  <div class="tvp-opts" role="radiogroup">{opts}</div>
  <ol class="tvp-steps">{steps}</ol>
  <p class="tvp-incl">{L['incl']}</p>
  <p class="tvp-wa"><a href="{WA}?text={L['wamsg'].replace(' ', '%20')}" target="_blank" rel="noopener">{L['waq']}</a></p>
</div>
{PICK_CSS}
<script>
(function () {{
  var box = document.getElementById('private-build'); if (!box || box.dataset.on) return; box.dataset.on = '1';
  var NAMES = {json.dumps(names, ensure_ascii=False)}, LBL = {json.dumps(L['picked'], ensure_ascii=False)};
  var S = window.mwPrivPlan = {{ tour: '' }};
  function ga(ev, p) {{ try {{ if (window.gtag) gtag('event', ev, Object.assign({{ page_path: location.pathname }}, p || {{}})); }} catch (e) {{}} }}
  function sync() {{
    var f = document.getElementById('private-tour-form'); if (!f) return;
    var h = f.querySelector('input[name="Tour Plan"]');
    if (!h) {{ h = document.createElement('input'); h.type = 'hidden'; h.name = 'Tour Plan'; h.setAttribute('data-name', 'Tour Plan'); f.appendChild(h); }}
    h.value = S.tour ? 'Tour: ' + NAMES[S.tour] + (S.tour === 'build' ? ' | price: Marlon quotes' : ' | $89 per person') : 'Tour: not picked';
    var o = document.getElementById('priv-occasion'); if (o && S.tour && (!o.value || o.dataset.auto)) {{ o.value = NAMES[S.tour]; o.dataset.auto = '1'; }}
    var c = document.getElementById('t2-picked'); if (c) {{ c.hidden = !S.tour; c.textContent = S.tour ? LBL + NAMES[S.tour] : ''; }}
  }}
  function set(k, from) {{
    S.tour = k; var r = box.querySelector('input[value="' + k + '"]'); if (r) r.checked = true; sync();
    if (from) ga('private_tour_pick', {{ tour: k, from: from }});
  }}
  box.addEventListener('change', function (e) {{ if (e.target.name === 'tvp') set(e.target.value, 'form'); }});
  document.addEventListener('mw:pick', function (e) {{ set((e.detail || {{}}).tour, 'card'); }});
  var o = document.getElementById('priv-occasion'); if (o) o.addEventListener('input', function () {{ delete o.dataset.auto; }});
  var f = document.getElementById('private-tour-form'); if (f) f.addEventListener('submit', function () {{ sync(); ga('private_form_submit', {{ tour: S.tour || 'none' }}); }});
  set(window.mwTourPick || 'sunset');
}})();
</script>
"""


def group_head(L, note):
    return f"""<!-- {note} Built by tools/build_tours_v3.py. Anchor #book-group. -->
<section class="t2h t2h-walk" id="book-group">
  <p class="t2h-tag">{L['gtag']}</p>
  <h2 class="t2h-h">{L['gh']}</h2>
  <p class="t2h-p">{L['gp']}</p>
</section>
"""


def group_intro(L):
    return f"""<!-- Tours v3: left column next to the food walk calendar. Built by tools/build_tours_v3.py. -->
<div class="t2gi">
  <p class="t2gi-price">{L['gprice']}<small>{L['gper']}</small></p>
  <p class="t2gi-p">{L['gline']}</p>
  <p class="t2gi-p">{L['glunch']}</p>
  <figure class="t2gi-ph"><img src="{IMG['food']}" alt="" loading="lazy" decoding="async"></figure>
  <p class="t2gi-wa"><a href="{WA}?text={L['gwamsg'].replace(' ', '%20')}" target="_blank" rel="noopener">{L['gwa']}</a></p>
</div>
<style>
  .t2gi {{ font-family: "Nunito", sans-serif; color: #27302E; background: #E8F6DF; border: 2.5px solid #27302E; border-radius: 18px; box-shadow: 4px 4px 0 #27302E; padding: 20px 20px 18px; }}
  .t2gi-price {{ font-family: "Lilita One", sans-serif; font-size: 2.2rem; line-height: 1; margin: 0 0 10px; }}
  .t2gi-price small {{ font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1rem; margin-left: 6px; }}
  .t2gi-p {{ line-height: 1.55; margin: 0 0 10px; }}
  .t2gi-ph {{ margin: 14px auto 14px; width: 70%; background: #fff; padding: 7px 7px 20px; box-shadow: 0 6px 14px rgba(0,0,0,.18); transform: rotate(-1.5deg); }}
  .t2gi-ph img {{ display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; }}
  .t2gi-wa a {{ font-weight: 800; color: #1B6688; text-decoration: none; }}
  @media (max-width: 767px) {{ .t2gi-ph {{ display: none; }} }}
</style>
"""


def bottom(L, note):
    why = "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in L["why"])
    pols = "".join(f"""<figure class="tvq-pol" style="--rot:{r}"><img src="{IMG[k]}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption><blockquote>{q}</blockquote><p class="tvq-by"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span> {by}</p></figure>"""
                   for (k, cap, alt, q, by), r in zip(L["pols"], ["-2deg", "1.5deg", "-1deg"]))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])
    return f"""<!-- {note} Built by tools/build_tours_v3.py (Dec 3, 2026). -->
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
  .tvq {{ max-width: 1080px; margin: 0 auto; padding: 30px 18px 44px; font-family: "Nunito", sans-serif; color: #27302E; }}
  .tvq-h {{ font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(1.8rem, 4vw, 2.4rem); text-align: center; margin: 26px 0 14px; }}
  .tvq-sub {{ text-align: center; margin: -6px 0 18px; font-family: "Caveat", cursive; font-weight: 700; font-size: 1.4rem; color: #2890B6; }}
  .tvq-why {{ list-style: none; padding: 0; margin: 0 auto; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }}
  .tvq-why li {{ background: #FFFDF7; border: 2px solid #27302E; border-radius: 14px; padding: 16px; line-height: 1.5; }}
  .tvq-why b {{ display: block; font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.2rem; margin-bottom: 4px; }}
  .tvq-pols {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 26px; }}
  .tvq-pol {{ margin: 0; background: #fff; padding: 10px 10px 14px; box-shadow: 0 8px 18px rgba(0,0,0,.18); transform: rotate(var(--rot)); }}
  .tvq-pol img {{ display: block; width: 100%; aspect-ratio: 1; object-fit: cover; }}
  .tvq-pol figcaption {{ font-family: "Caveat", cursive; font-weight: 700; font-size: 1.3rem; text-align: center; margin: 8px 0 6px; }}
  .tvq-pol blockquote {{ margin: 0; font-size: .95rem; line-height: 1.5; font-style: italic; color: #3B4440; }}
  .tvq-by {{ margin: 6px 0 0; font-size: .85rem; color: #5B6663; }} .tvq-by span {{ color: #E89B00; letter-spacing: 1px; }}
  .tvq-faq {{ max-width: 760px; margin: 0 auto; }}
  .tvq details {{ background: #FFFDF7; border: 2px solid #27302E; border-radius: 12px; margin: 0 0 10px; }}
  .tvq summary {{ cursor: pointer; font-weight: 800; padding: 12px 14px; }}
  .tvq details p {{ margin: 0; padding: 0 14px 14px; line-height: 1.55; }}
  .tvq-more {{ text-align: center; font-weight: 800; margin-top: 18px; }}
  .tvq-more a {{ color: #1B6688; text-decoration: none; }}
  @media (max-width: 820px) {{ .tvq-why, .tvq-pols {{ grid-template-columns: 1fr; }} .tvq-pols {{ max-width: 340px; margin: 0 auto; }} }}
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


def main():
    en, es = T["en"], T["es"]
    MW = '<script>\n  /* Oct 17, 2026: the inquiry form is a postcard'
    w = lambda n, s: (PE / n).write_text(s)
    # EN /los-angeles-tours
    w("tours-v2.html", top(en, "LOS ANGELES TOURS v3: hero and tour cards."))
    w("tours-v2-private.html", private_head(en))
    w("private-form-intro.html", picker(en) + keep_tail("private-form-intro.html", MW))
    w("tours-v2-group.html", group_head(en, "LOS ANGELES TOURS v3: heading above the food walk calendar."))
    w("tours-v2-group-intro.html", group_intro(en))
    w("tours-v2-faq.html", bottom(en, "LOS ANGELES TOURS v3: why Marlon, photos, FAQ."))
    # ES /excursiones-los-angeles (Webflow placeholders keep the old names)
    w("tours-top-es.html", top(es, "EXCURSIONES v3: hero y tarjetas."))
    w("tours-group-head-es.html", group_head(es, "EXCURSIONES v3: encabezado de la ruta de comida."))
    w("team-form-intro-es.html", group_intro(es))
    w("team-bottom-es.html", "<!-- EXCURSIONES v3: empty on purpose (the photos and FAQ moved to private-bottom-es). -->\n")
    w("tours-private-head-es.html", private_head(es))
    w("private-form-intro-es.html", picker(es) + keep_tail("private-form-intro-es.html", MW))
    w("private-bottom-es.html", bottom(es, "EXCURSIONES v3: por qué Marlon, fotos, preguntas."))
    print("ok")


if __name__ == "__main__":
    main()
