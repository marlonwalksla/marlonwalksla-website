#!/usr/bin/env python3
"""Los Angeles Tours page v4 (Dec 4, 2026): small private tours for couples, families and friends.
- Dec 9 (round 2): driving tours are one price per group: Sunset Hike $189 (about 4 h), Date Night $189 (about 3 h), both in one day $289 (on the tour pages). Santa Monica and Venice Beach Walking Tour $69 pp.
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
HREF = {"en": {"sunset": "/hollywood-sign-sunset-hike", "date": "/date-night-beverly-hills", "beach": "/santa-monica-venice-beach-walking-tour"},
        "es": {"sunset": "/caminata-letrero-hollywood-atardecer", "date": "/noche-en-beverly-hills", "beach": "/tour-a-pie-santa-monica-venice-beach"}}

T = {
 "en": dict(
  lang="en", free="/#book", tag="Private tours for couples, families and friends",
  h1a="Private Los&nbsp;Angeles tours", h1b="Just relax. I'll get you there.",
  lead="Sunset hikes, date nights in Beverly Hills and beach walks, in English or Spanish. Marlon picks you up, drives, parks and plans, so all you do is enjoy LA.",
  proof="&#9733; 4.9 from 525+ reviews &middot; hotel pickup &middot; English or Spanish",
  per="per person", book="Learn more", build_btn="Message Marlon", buildmsg="Hi Marlon, I want to build my own LA day", close="Close", perfect="Perfect for",
  cards=[
   dict(k="sunset", tone="orange", area="Hollywood", name="Hollywood Sign and Sunset Hike", place="Hollywood Sign + Walk of Fame + Griffith Observatory",
        facts="About 4 hours &middot; timed for the sunset &middot; hotel pickup", price="$189", per="for your group", fit="friends and families who like a walk",
        text="See the Hollywood Sign up close, hike the Boy Scout trail up to Griffith Observatory and watch the sun go down over the city. Want the Walk of Fame too? We park at Ovation Hollywood, where you can eat and take a break.",
        q="Marlon is a fun guide. As a lifetime resident of LA, he is very knowledgeable about the city's history and geography.", qby="Phil G., Google",
        alt="Guests at Griffith Observatory with the city behind them"),
   dict(k="date", tone="pink", area="Beverly Hills", name="Date Night in Beverly Hills", place="Rodeo Drive + Urban Light or The Grove",
        facts="From 6 PM &middot; about 3 hours &middot; hotel pickup", price="$189", per="for your group", fit="couples",
        text="Stroll Rodeo Drive and the lights of Beverly Hills, then finish at Urban Light or The Grove, your pick. Marlon drives, parks and takes the pictures.",
        q="He was so friendly and patient, my husband loved the little game.", qby="Dilek K., FreeTour.com",
        alt="A couple hugging under the lamps of Urban Light at night, on an instant photo"),
   dict(k="beach", tone="blue", area="Santa Monica + Venice", name="Santa Monica and Venice Beach Walking Tour", place="Santa Monica Pier to Venice Beach",
        facts="1 to 5 PM &middot; walking &middot; ends at sunset in Venice", price="$69", fit="friends, couples and families who like to walk",
        text="Walk from the Pier to Venice Beach with a local guide who is also your photographer, with instant photos along the way.",
        q="We went with our 8 and 10-year-old children, and it was a lot of fun.", qby="Valeria B., Google (translated from Spanish)",
        alt="Guests smiling on the pier at Santa Monica"),
   dict(k="build", tone="green", area="Anywhere in LA", name="Build your own day", place="Your stops, your pace",
        facts="Any day &middot; you pick the hours &middot; hotel pickup", price=None, fit="birthdays and big plans",
        text="The Getty with the family, tacos, a birthday: tell Marlon what you want to see and he plans the day around you.",
        q="I booked him to lead a birthday tour for me and my friends and he went above and beyond.", qby="Kara F., Google",
        alt="Guests exploring Los Angeles with Marlon"),
  ],
  build_price="Marlon sends you a price",
  form_h="Book", form_p="He replies within one business day. No payment now.",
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
        ("pol3", "Ernesto at City Hall", "An Ernesto sticker on the railing in front of Los Angeles City Hall", "Marlon is a fun guide. He also plays fun games.", "Phil G., Google")],
  faq_h="Good to know", faq=[
   ("How much does it cost?", "The Sunset Hike and Date Night in Beverly Hills are $189 each for your group (up to 4 guests in the car), or $289 for both in one day. The Santa Monica and Venice Beach Walking Tour is $69 per person. For a build-your-own day, Marlon sends you a price."),
   ("What is included?", "On the driving tours: your guide, hotel pickup, drop-off, all the driving and parking. The walking tour meets at the Third Street Promenade in Santa Monica. Tickets and food are not included."),
   ("When do the tours start?", "The Sunset Hike is timed so you reach the Observatory for the sunset. Date Night starts around 6 PM. The walking tour starts at 1 PM in winter and ends at sunset in Venice. Need another time? Ask Marlon."),
   ("Can we change the stops?", "Yes. Every tour is a starting point. Tell Marlon what matters to you and he plans around it."),
   ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish."),
   ("Is it good for kids and grandparents?", "Yes. Your group sets the pace, and Marlon plans breaks whenever the kids need them. We don't provide car seats."),
   ("How do we pay, and can we cancel?", "Cash, card, Venmo, PayPal or Revolut. Free cancellation up to 48 hours before. Later than that, 50% is charged."),
  ],
  more_top="Back to all tours", more_wa="Message Marlon", send="Send my postcard", lang_word="English",
 ),
 "es": dict(
  lang="es", free="/es#book", tag="Tours privados para parejas, familias y amigos",
  h1a="Tours privados en Los&nbsp;&Aacute;ngeles", h1b="T&uacute; rel&aacute;jate. Yo te llevo.",
  lead="Caminatas al atardecer, noches en Beverly Hills y paseos por la playa, en espa&ntilde;ol o en ingl&eacute;s. Marlon te recoge, maneja, estaciona y planea, as&iacute; que t&uacute; solo disfrutas LA.",
  proof="&#9733; 4,9 en 525+ rese&ntilde;as &middot; te recogemos en tu hotel &middot; en espa&ntilde;ol o ingl&eacute;s",
  per="por persona", book="Conoce el tour", build_btn="Escr&iacute;bele a Marlon", buildmsg="Hola Marlon, quiero armar mi propio d&iacute;a en LA", close="Cerrar", perfect="Ideal para",
  cards=[
   dict(k="sunset", tone="orange", area="Hollywood", name="Letrero de Hollywood y caminata al atardecer", place="Letrero de Hollywood + Paseo de la Fama + Observatorio Griffith",
        facts="Unas 4 horas &middot; a la hora del atardecer &middot; te recogemos", price="$189", per="por grupo", fit="amigos y familias a quienes les gusta caminar",
        text="Ve el letrero de Hollywood de cerca, sube por el sendero Boy Scout hasta el Observatorio Griffith y mira c&oacute;mo se pone el sol sobre la ciudad. &iquest;Quieres ver tambi&eacute;n el Paseo de la Fama? Estacionamos en Ovation Hollywood, donde puedes comer y descansar.",
        q="Marlon es un gu&iacute;a divertido. Como vive en LA de toda la vida, sabe mucho de la historia y la geograf&iacute;a de la ciudad.", qby="Phil G., Google (traducido del ingl&eacute;s)",
        alt="Invitados en el Observatorio Griffith con la ciudad detr&aacute;s"),
   dict(k="date", tone="pink", area="Beverly Hills", name="Noche en Beverly Hills", place="Rodeo Drive + Urban Light o The Grove",
        facts="Desde las 6 PM &middot; unas 3 horas &middot; te recogemos", price="$189", per="por grupo", fit="parejas",
        text="Pasea por Rodeo Drive y las luces de Beverly Hills, y termina en Urban Light o The Grove, tú eliges. Marlon maneja, estaciona y les toma las fotos.",
        q="Fue muy amable y paciente, a mi esposo le encant&oacute; el juego.", qby="Dilek K., FreeTour.com (traducido del ingl&eacute;s)",
        alt="Una pareja abrazada bajo las l&aacute;mparas de Urban Light de noche, en una foto instant&aacute;nea"),
   dict(k="beach", tone="blue", area="Santa Monica + Venice", name="Walking tour por Santa Monica y Venice Beach", place="Del muelle de Santa Monica a Venice Beach",
        facts="De 1 a 5 PM &middot; a pie &middot; termina al atardecer en Venice", price="$69", fit="amigos, parejas y familias a quienes les gusta caminar",
        text="Camina del muelle a Venice Beach con un gu&iacute;a local que tambi&eacute;n es tu fot&oacute;grafo, con fotos instant&aacute;neas en el camino.",
        q="Fuimos con nuestros hijos de 8 y 10 a&ntilde;os y fue muy divertido.", qby="Valeria B., Google",
        alt="Invitados sonriendo en el muelle de Santa Monica"),
   dict(k="build", tone="green", area="Cualquier lugar de LA", name="Arma tu d&iacute;a", place="Tus paradas, a tu ritmo",
        facts="Cualquier d&iacute;a &middot; t&uacute; eliges las horas &middot; te recogemos", price=None, fit="cumplea&ntilde;os y planes grandes",
        text="El Getty en familia, tacos, un cumplea&ntilde;os: dile a Marlon qu&eacute; quieres ver y &eacute;l planea el d&iacute;a para ti.",
        q="Lo contrat&eacute; para un tour de cumplea&ntilde;os para m&iacute; y mis amigos y dio mucho m&aacute;s de lo esperado.", qby="Kara F., Google (traducido del ingl&eacute;s)",
        alt="Invitados explorando Los &Aacute;ngeles con Marlon"),
  ],
  build_price="Marlon te manda un precio",
  form_h="Reserva", form_p="Responde en un d&iacute;a h&aacute;bil. No pagas nada ahora.",
  free_b="Free tour por el centro de LA", free_s="Todos los d&iacute;as &middot; 9:30 AM en espa&ntilde;ol, 12:30 PM en ingl&eacute;s &middot; a propinas", free_btn="Reserva el free tour",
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
        ("pol3", "Ernesto en el City Hall", "Un sticker de Ernesto en el barandal frente al City Hall de Los &Aacute;ngeles", "Marlon es un gu&iacute;a divertido. Tambi&eacute;n pone juegos divertidos.", "Phil G., Google (traducido del ingl&eacute;s)")],
  faq_h="Bueno saber", faq=[
   ("&iquest;Cu&aacute;nto cuesta?", "La caminata al atardecer y la Noche en Beverly Hills cuestan $189 cada una por grupo (hasta 4 personas en el auto), o $289 las dos en un día. El walking tour por Santa Monica y Venice Beach cuesta $69 por persona. Si armas tu d&iacute;a, Marlon te manda un precio."),
   ("&iquest;Qu&eacute; incluye?", "En los tours en auto: tu gu&iacute;a, la recogida, el regreso al hotel, todo el manejo y el estacionamiento. El walking tour empieza en la Third Street Promenade de Santa Monica. Las entradas y la comida no est&aacute;n incluidas."),
   ("&iquest;A qu&eacute; hora empiezan?", "La caminata al atardecer est&aacute; pensada para llegar al Observatorio con la puesta de sol. La Noche en Beverly Hills empieza como a las 6 PM. El walking tour empieza a la 1 PM en invierno y termina al atardecer en Venice. &iquest;Otra hora? Preg&uacute;ntale a Marlon."),
   ("&iquest;Podemos cambiar las paradas?", "S&iacute;. Cada tour es un punto de partida. Dile a Marlon qu&eacute; es importante para ti y &eacute;l lo planea."),
   ("&iquest;Es en espa&ntilde;ol?", "S&iacute;. Cada tour es todo en espa&ntilde;ol o todo en ingl&eacute;s."),
   ("&iquest;Es bueno para ni&ntilde;os y abuelos?", "S&iacute;. El ritmo lo marca tu grupo, y Marlon hace pausas cuando los ni&ntilde;os las necesiten. No tenemos sillas para el auto."),
   ("&iquest;C&oacute;mo se paga y se puede cancelar?", "En efectivo, con tarjeta, Venmo, PayPal o Revolut. Cancelaci&oacute;n gratis hasta 48 horas antes. Despu&eacute;s de eso se cobra el 50 %."),
  ],
  more_top="Volver a todos los tours", more_wa="Escr&iacute;bele a Marlon", send="Enviar mi postal", lang_word="Espa&ntilde;ol",
 ),
}

STRIPES = "repeating-linear-gradient(-45deg, #D9412B 0 16px, #FFF6E6 16px 26px, #2890B6 26px 42px, #FFF6E6 42px 52px)"
INK = "#27302E"

CSS = """<style>
  /* Tours page v4b (Dec 4, 2026): pick a place, pick an activity. Built by tools/build_tours_v4.py. */
  body:has(#tours) { background: #FFF6E6; }
  /* No standalone booking sections: the form opens in a pop-up from the card; the food walk calendar is gone */
  body:has(#tours) .mw-bg-private, body:has(#tours) .mw-bg-team { display: none !important; }
  .tv { background: #FFF6E6; padding: 22px 14px 18px; font-family: "Nunito", system-ui, sans-serif; color: __INK__; scroll-margin-top: 70px; }
  .tv *, .tvq *, .tv-modal * { box-sizing: border-box; }
  .tv-env { max-width: 1160px; margin: 0 auto; padding: 10px; border-radius: 22px; background: __STRIPES__; }
  .tv-in { background: #FFF6E6; border-radius: 14px; padding: 34px 28px 30px; }
  .tv-hero { text-align: center; max-width: 780px; margin: 0 auto 30px; }
  .tv-h1 { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(2.1rem, 5.4vw, 3.6rem); line-height: 1.02; margin: 0; }
  .tv-h1 span { display: block; font-family: "Caveat", "Segoe Script", cursive; font-weight: 700; color: #D2362A; font-size: .7em; margin-top: 6px; }
  .tv-lead { font-size: 1.12rem; line-height: 1.6; margin: 14px auto 8px; }
  .tv-proof { font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1rem; margin: 0; color: #3B4440; }
  .tv-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-auto-rows: 1fr; gap: 26px; }
  /* Every card has the same parts in the same order and the same height */
  .tv-card { display: flex; flex-direction: column; min-width: 0; height: 100%; overflow: hidden; background: #FFFFFF; border: 2.5px solid __INK__; border-radius: 18px; box-shadow: 5px 5px 0 __INK__; text-align: center; scroll-margin-top: 80px; }
  .tv-area { margin: 0; padding: 9px 14px; font-family: "Fredoka", sans-serif; font-weight: 700; font-size: .95rem; letter-spacing: .08em; text-transform: uppercase; border-bottom: 2.5px solid __INK__; }
  .tv-card[data-tone="orange"] .tv-area { background: #FFAE63; } .tv-card[data-tone="pink"] .tv-area { background: #FF9FD0; }
  .tv-card[data-tone="blue"] .tv-area { background: #8FD0EE; } .tv-card[data-tone="green"] .tv-area { background: #86D69E; }
  .tv-ph { position: relative; margin: 0; height: 230px; display: flex; align-items: center; justify-content: center; padding: 16px 16px 6px; }
  .tv-ph img { display: block; max-width: 100% !important; max-height: 100% !important; width: auto !important; height: auto !important; border-radius: 4px; box-shadow: 0 6px 14px rgba(0,0,0,.22); transform: rotate(var(--rot, 1.5deg)); }
  .tv-body { display: flex; flex-direction: column; flex: 1; padding: 6px 22px 22px; }
  .tv-name { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.6rem; line-height: 1.1; margin: 4px 0 2px; }
  .tv-place { font-family: "Nunito", sans-serif; font-weight: 700; font-size: .98rem; color: #3B4440; margin: 0 0 10px; }
  .tv-price { font-family: "Lilita One", sans-serif; font-size: 2.4rem; line-height: 1; margin: 0; }
  .tv-price small { font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1rem; margin-left: 6px; }
  .tv-price.is-ask { font-family: "Lilita One", sans-serif; font-size: 1.5rem; line-height: 1.2; }
  .tv-facts { font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1rem; margin: 8px 0 0; }
  .tv-fit { font-size: 1rem; margin: 4px 0 0; }
  .tv-text { font-size: 1rem; line-height: 1.55; margin: 12px 0 14px; }
  /* Review: a speech-bubble card so it reads as a quote */
  .tv-q { position: relative; margin: 0 0 18px; padding: 16px 16px 12px; background: #FFF6D6; border: 2px solid __INK__; border-radius: 14px; text-align: left; }
  .tv-q::before { content: "\\201C"; position: absolute; top: -18px; left: 12px; font-family: Georgia, serif; font-size: 3.4rem; line-height: 1; color: #D2362A; }
  .tv-q blockquote { margin: 0; padding: 0 !important; border: 0 !important; font-size: 1rem; line-height: 1.5; font-weight: 600; }
  .tv-q figcaption { margin-top: 8px; font-size: .9rem; color: #3B4440; font-weight: 700; }
  .tv-q figcaption span { color: #E08A00; letter-spacing: 1px; margin-right: 4px; }
  .tv-foot { margin-top: auto; }
  .tv-btn { display: block; width: 100%; font-family: "Lilita One", sans-serif; font-size: 1.2rem; color: __INK__ !important; text-decoration: none !important; text-align: center; background: #FFD43B; border: 2.5px solid __INK__; border-radius: 999px; padding: 12px 22px; min-height: 48px; box-shadow: 4px 4px 0 __INK__; transition: transform .18s ease-out, box-shadow .18s ease-out; cursor: pointer; }
  .tv-btn:hover { transform: translate(-2px,-2px); box-shadow: 6px 6px 0 __INK__; }
  .tv-btn:focus-visible, .tv-x:focus-visible { outline: 3px solid #2890B6; outline-offset: 3px; }
  .tv-free { display: flex; align-items: center; justify-content: space-between; gap: 14px; flex-wrap: wrap; margin: 28px 0 0; padding: 14px 18px; background: #FFFFFF; border: 2px dashed __INK__; border-radius: 14px; }
  .tv-free b { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.2rem; display: block; }
  .tv-free span { font-size: .95rem; }
  .tv-free a, .tv-big a { font-weight: 800; color: #1B6688 !important; text-decoration: none; white-space: nowrap; }
  .tv-big { text-align: center; margin: 14px 0 0; font-size: .98rem; }
  /* Booking pop-up: the native Webflow form moves in here */
  .tv-modal { width: min(560px, calc(100vw - 20px)); max-height: calc(100dvh - 24px); padding: 0; border: 2.5px solid __INK__; border-radius: 18px; background: #FFF6E6; color: __INK__; box-shadow: 6px 6px 0 __INK__; }
  .tv-modal::backdrop { background: rgba(39,48,46,.55); }
  .tv-modal-in { padding: 18px 18px 20px; font-family: "Nunito", sans-serif; }
  .tv-modal-top { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin: 0 0 12px; }
  .tv-modal-t { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.4rem; line-height: 1.15; margin: 0; }
  .tv-modal-t small { display: block; font-family: "Fredoka", sans-serif; font-weight: 600; font-size: .95rem; }
  .tv-x { flex: none; width: 44px; height: 44px; border-radius: 50%; border: 2.5px solid __INK__; background: #fff; font: 700 1.4rem/1 "Fredoka", sans-serif; color: __INK__; cursor: pointer; }
  .tv-modal .mw-form-card { margin: 0 !important; max-width: none !important; width: 100% !important; }
  @media (max-width: 860px) { .tv-grid { grid-template-columns: 1fr; } .tv-card { max-width: 520px; margin: 0 auto; width: 100%; } }
  @media (max-width: 560px) {
    .tv { padding: 14px 8px; } .tv-env { padding: 7px; border-radius: 18px; } .tv-in { padding: 24px 12px; }
    .tv-ph { height: 210px; } .tv-body { padding: 4px 16px 18px; } .tv-name { font-size: 1.45rem; }
    .tv-free { flex-direction: column; text-align: center; align-items: center; }
    .tv-modal .mw-form-card { padding: 18px 14px !important; } .tv-modal .pc-cta-ern { height: 54px; } .tv-modal .mw-form-submit { font-size: 1.05rem !important; padding: 12px 10px !important; white-space: normal; }
  }
  @media (prefers-reduced-motion: reduce) { .tv-btn { transition: none; } }
</style>""".replace("__STRIPES__", STRIPES).replace("__INK__", INK)


def plain(v):
    for a, b in (("&iacute;", "í"), ("&aacute;", "á"), ("&eacute;", "é"), ("&oacute;", "ó"), ("&uacute;", "ú"), ("&ntilde;", "ñ"), ("&iquest;", "¿"), ("&Aacute;", "Á")):
        v = v.replace(a, b)
    return v


def js_cards(L):
    names = {c["k"]: plain(c["name"]) for c in L["cards"]}
    price = {c["k"]: (c["price"] + " " + plain(c.get("per", L["per"]))) if c["price"] else "Marlon quotes" for c in L["cards"]}
    lbl = {"send": plain(L["send"]), "close": plain(L["close"])}
    return """<script>
/* Tours v4b: "Book this tour" opens a pop-up with the native Webflow form (#private-tour-form, inside .mw-form-card)
   moved into it and the tour filled in. Old links (#private-inquiry, #book-private, ?tour=sunset|date|beach|build, #tour-*) still work. */
(function () {
  var root = document.getElementById('tours'); if (!root || root.dataset.on) return; root.dataset.on = '1';
  var NAMES = __NAMES__, PRICE = __PRICE__, LBL = __LBL__, LANG = '__LANG__';
  var dlg = document.getElementById('tv-modal'), slot = document.getElementById('tv-modal-slot'), ttl = document.getElementById('tv-modal-t'), home = null, last = null;
  function ga(ev, p) { try { if (window.gtag) gtag('event', ev, Object.assign({ page_path: location.pathname }, p || {})); } catch (e) {} }
  function formCard() { var f = document.getElementById('private-tour-form'); return f ? (f.closest('.mw-form-card') || f.closest('.w-form')) : null; }
  function fill(k) {
    var f = document.getElementById('private-tour-form'); if (!f) return;
    var h = f.querySelector('input[name="Tour Plan"]');
    if (!h) { h = document.createElement('input'); h.type = 'hidden'; h.name = 'Tour Plan'; h.setAttribute('data-name', 'Tour Plan'); f.appendChild(h); }
    h.value = 'Tour: ' + NAMES[k] + ' | ' + PRICE[k];
    var o = document.getElementById('priv-occasion'); if (o && (!o.value || o.dataset.auto)) { o.value = NAMES[k]; o.dataset.auto = '1'; }
    var s = document.getElementById('priv-size'); if (s) { s.min = 1; s.max = 4; if (!s.value || s.dataset.auto) { s.value = (k === 'date' ? 2 : ''); s.dataset.auto = '1'; } }
    var l = document.getElementById('priv-lang'); if (l && !l.dataset.set) { [].forEach.call(l.options, function (op) { if (new RegExp(LANG === 'es' ? 'spa|esp' : 'eng|ingl', 'i').test(op.text)) l.value = op.value; }); l.dataset.set = '1'; }
    f.querySelectorAll('.mw-form-submit').forEach(function (b) { b.value = LBL.send; });
  }
  function open(k, from, btn) {
    var fc = formCard(); if (!dlg || !fc || !NAMES[k]) return;
    if (!home) home = { p: fc.parentNode, n: fc.nextSibling };
    if (fc.parentNode !== slot) slot.appendChild(fc);
    ttl.innerHTML = NAMES[k] + '<small>' + (PRICE[k] === 'Marlon quotes' ? '' : PRICE[k]) + '</small>';
    fill(k); last = btn || null;
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
    ga('tours_card_book', { tour: k, from: from });
  }
  window.mwPickTour = function (k) { open(k, 'link'); };
  root.addEventListener('click', function (e) {
    var b = e.target.closest('[data-book]'); if (!b) return;
    e.preventDefault(); open(b.getAttribute('data-book'), 'card', b);
  });
  if (dlg) {
    dlg.querySelector('.tv-x').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', function () { if (last) try { last.focus(); } catch (e) {} });
  }
  var f = document.getElementById('private-tour-form');
  if (f) f.addEventListener('submit', function () { ga('private_form_submit', { tour: (f.querySelector('input[name="Tour Plan"]') || {}).value || 'none' }); });
  function fromUrl() {
    var h = location.hash, t = new URLSearchParams(location.search).get('tour');
    if (t && NAMES[t]) setTimeout(function () { document.getElementById('tour-' + t).scrollIntoView({ block: 'start' }); open(t, 'url'); }, 300);
    else if (h === '#private-inquiry' || h === '#book-private') setTimeout(function () { open('build', 'url'); }, 300);
    else if (/^#tour-(sunset|date|beach|build)$/.test(h)) setTimeout(function () { document.getElementById(h.slice(1)).scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 300);
  }
  if (document.readyState === 'complete') fromUrl(); else window.addEventListener('load', fromUrl);
})();
</script>""".replace("__NAMES__", json.dumps(names, ensure_ascii=False)).replace("__PRICE__", json.dumps(price, ensure_ascii=False)) \
        .replace("__LBL__", json.dumps(lbl, ensure_ascii=False)).replace("__LANG__", L["lang"])


def card(c, L, rot):
    if c["price"]:
        price = '<p class="tv-price">%s <small>%s</small></p>' % (c["price"], c.get("per", L["per"]))
    else:
        price = '<p class="tv-price is-ask">%s</p>' % L["build_price"]
    fit = f'<p class="tv-fit"><b>{L["perfect"]}</b> {c["fit"]}</p>' if c.get("fit") else ""
    if c["k"] in HREF[L["lang"]]:
        btn = f'<a class="tv-btn" href="{HREF[L["lang"]][c["k"]]}">{L["book"]} &rarr;</a>'
    else:
        msg = L["buildmsg"].replace("&iacute;", "%C3%AD").replace(" ", "%20")
        btn = f'<a class="tv-btn" href="{WA}?text={msg}" target="_blank" rel="noopener">{L["build_btn"]} &rarr;</a>'
    return f"""<article class="tv-card" data-tone="{c['tone']}" id="tour-{c['k']}">
  <p class="tv-area">{c['area']}</p>
  <figure class="tv-ph" style="--rot:{rot}"><img src="{IMG[c['k']]}" alt="{c['alt']}" loading="lazy" decoding="async"></figure>
  <div class="tv-body">
   <h2 class="tv-name">{c['name']}</h2>
   <p class="tv-place">{c['place']}</p>
   {price}
   <p class="tv-facts">{c['facts']}</p>
   {fit}
   <p class="tv-text">{c['text']}</p>
   <figure class="tv-q"><blockquote>{c['q']}</blockquote><figcaption><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span>{c['qby']}</figcaption></figure>
   <div class="tv-foot">{btn}</div>
  </div>
</article>"""


def top(L, note):
    rots = ["1.5deg", "-2deg", "2deg", "-1.5deg"]
    cards = "\n".join(card(c, L, r) for c, r in zip(L["cards"], rots))
    big = f'<p class="tv-big">{L["big"]} <a href="{WA}?text={L["bigmsg"].replace(" ", "%20")}" target="_blank" rel="noopener">{L["big_a"]} &rarr;</a></p>'
    return f"""<!-- {note} Built by tools/build_tours_v4.py (Dec 4, 2026). Edit the builder, not this file. -->
{top_words(L)}
{CSS}
<script>
/* Tours v4c: cards link to their own tour pages. Old links (?tour=sunset|date|beach|build, #private-inquiry, #book-private) go there too. */
(function () {{
  var H = {json.dumps(HREF[L['lang']])}, t = new URLSearchParams(location.search).get('tour'), h = location.hash;
  if (t && H[t]) location.replace(H[t]);
  else if (/^#tour-(sunset|date|beach)$/.test(h) && H[h.slice(6)]) {{ /* stay: the card is on this page */ }}
}})();
</script>
"""


def top_words(L, pages_attr=False):
    rots = ["1.5deg", "-2deg", "2deg", "-1.5deg"]
    cards = "\n".join(card(c, L, r) for c, r in zip(L["cards"], rots))
    big = f'<p class="tv-big">{L["big"]} <a href="{WA}?text={L["bigmsg"].replace(" ", "%20")}" target="_blank" rel="noopener">{L["big_a"]} &rarr;</a></p>'
    attr = f" data-tour-pages='{json.dumps(HREF[L['lang']])}'" if pages_attr else ""
    return f"""<section class="tv" id="tours"{attr}>
 <div class="tv-env"><div class="tv-in">
  <div class="tv-hero">
   <h1 class="tv-h1">{L['h1a']}<span>{L['h1b']}</span></h1>
   <p class="tv-lead">{L['lead']}</p>
   <p class="tv-proof">{L['proof']}</p>
  </div>
  <div class="tv-grid">
{cards}
  </div>
  <div class="tv-free"><div><b>{L['free_b']}</b><span>{L['free_s']}</span></div><a href="{L['free']}">{L['free_btn']} &rarr;</a></div>
  {big}
 </div></div>
</section>"""


def bottom(L, note):
    why = "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in L["why"])
    pols = "".join(f"""<figure class="tvq-pol" style="--rot:{r}"><img src="{IMG[k]}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption><blockquote>{q}</blockquote><p class="tvq-by"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span> {by}</p></figure>"""
                   for (k, cap, alt, q, by), r in zip(L["pols"], ["-2deg", "1.5deg", "-1deg"]))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])
    return f"""<!-- {note} Built by tools/build_tours_v4.py (Dec 4, 2026). -->
{bottom_words(L)}
{BOTTOM_CSS}
{BOTTOM_JS}"""


def bottom_words(L):
    why = "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in L["why"])
    pols = "".join(f"""<figure class="tvq-pol" style="--rot:{r}"><img src="{IMG[k]}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption><blockquote>{q}</blockquote><p class="tvq-by"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span> {by}</p></figure>"""
                   for (k, cap, alt, q, by), r in zip(L["pols"], ["-2deg", "1.5deg", "-1deg"]))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])
    return f"""<section class="tvq t2q">
  <h2 class="tvq-h">{L['why_h']}</h2>
  <ul class="tvq-why">{why}</ul>
  <h2 class="tvq-h">{L['pol_h']}</h2>
  <p class="tvq-sub">{L['pol_sub']}</p>
  <div class="tvq-pols">{pols}</div>
  <h2 class="tvq-h">{L['faq_h']}</h2>
  <div class="tvq-faq">{faq}</div>
  <p class="tvq-more"><a href="#tours">&#8593; {L['more_top']}</a> &middot; <a href="{WA}" target="_blank" rel="noopener">{L['more_wa']}</a></p>
</section>"""


BOTTOM_CSS = """<style>
  .tvq { max-width: 1080px; margin: 0 auto; padding: 30px 18px 44px; font-family: "Nunito", sans-serif; color: __INK__; }
  .tvq-h { font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(1.8rem, 4vw, 2.4rem); text-align: center; margin: 26px 0 14px; }
  .tvq-sub { text-align: center; margin: -6px 0 18px; font-family: "Caveat", cursive; font-weight: 700; font-size: 1.4rem; color: #2890B6; }
  .tvq-why { list-style: none; padding: 0; margin: 0 auto; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; max-width: 900px; }
  .tvq-why li { background: #FFFDF7; border: 2px solid __INK__; border-radius: 14px; padding: 16px; line-height: 1.5; }
  .tvq-why b { display: block; font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.2rem; margin-bottom: 4px; }
  .tvq-pols { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 30px; }
  .tvq-pol { position: relative; margin: 0; transform: rotate(var(--rot)); }
  .tvq-pol::before { content: ""; position: absolute; z-index: 1; top: -9px; left: 50%; width: 64px; height: 18px; transform: translateX(-50%) rotate(-3deg); background: rgba(255,212,59,.7); }
  .tvq-pol img { display: block; width: 100%; height: auto; border-radius: 4px; box-shadow: 0 8px 18px rgba(0,0,0,.2); }
  .tvq-pol figcaption { font-family: "Caveat", cursive; font-weight: 700; font-size: 1.3rem; text-align: center; margin: 10px 0 6px; }
  .tvq-pol blockquote { margin: 0; padding: 0 !important; border: 0 !important; font-size: .95rem; line-height: 1.5; font-style: italic; color: #3B4440; }
  .tvq-by { margin: 6px 0 0; font-size: .85rem; color: #5B6663; } .tvq-by span { color: #E89B00; letter-spacing: 1px; }
  .tvq-faq { max-width: 760px; margin: 0 auto; }
  .tvq details { background: #FFFDF7; border: 2px solid __INK__; border-radius: 12px; margin: 0 0 10px; }
  .tvq summary { cursor: pointer; font-weight: 800; padding: 12px 14px; min-height: 44px; }
  .tvq details p { margin: 0; padding: 0 14px 14px; line-height: 1.55; }
  .tvq-more { text-align: center; font-weight: 800; margin-top: 18px; }
  .tvq-more a { color: #1B6688; text-decoration: none; }
  @media (max-width: 820px) { .tvq-why, .tvq-pols { grid-template-columns: 1fr; } .tvq-pols { max-width: 320px; margin: 0 auto; } }
</style>""".replace("__INK__", INK)
BOTTOM_JS = """<script>
(function () {
  var q = document.querySelector('.tvq'); if (!q || q.dataset.on) return; q.dataset.on = '1';
  var all = q.querySelectorAll('details');
  all.forEach(function (d) { d.addEventListener('toggle', function () {
    if (!d.open) return; all.forEach(function (o) { if (o !== d) o.open = false; });
    try { if (window.gtag) gtag('event', 'tours_faq_open', { question: d.querySelector('summary').textContent, page_path: location.pathname }); } catch (e) {}
  }); });
})();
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


# ---- New pattern (Dec 9, 2026, step 1 of claude/text-move-plan.md): words in Webflow, code in GitHub ----
# The two Webflow embeds on each tours page hold only words (top: hero + cards + free strip; bottom: why Marlon,
# photos, FAQ), so search engines and AI tools that don't run scripts read every sentence. The look and the small
# script live in page-embeds/tours-page.css and tours-page.js, loaded from jsDelivr pinned to the commit in
# tools/tours-assets-sha.txt. If the css/js change: commit, put the new hash in tours-assets-sha.txt, run again, paste.
ROOT = PE.parent
OUT = ROOT / "tools" / "tours-embeds"
SLUG = {"en": "los-angeles-tours", "es": "excursiones-los-angeles"}
TOURS_JS = """/* Los Angeles Tours / Excursiones pages (Dec 9, 2026). Words live in the two Webflow embeds; built by tools/build_tours_v4.py.
   1) Old links ?tour=sunset|date|beach go to the tour pages (map in data-tour-pages on #tours).
   2) FAQ: one answer open at a time, GA event tours_faq_open. */
(function () {
  var root = document.getElementById('tours');
  if (root) {
    try {
      var H = JSON.parse(root.getAttribute('data-tour-pages') || '{}'), t = new URLSearchParams(location.search).get('tour');
      if (t && H[t]) location.replace(H[t]);
    } catch (e) {}
  }
  function faq() {
    var q = document.querySelector('.tvq'); if (!q || q.dataset.on) return; q.dataset.on = '1';
    var all = q.querySelectorAll('details');
    all.forEach(function (d) { d.addEventListener('toggle', function () {
      if (!d.open) return; all.forEach(function (o) { if (o !== d) o.open = false; });
      try { if (window.gtag) gtag('event', 'tours_faq_open', { question: d.querySelector('summary').textContent, page_path: location.pathname }); } catch (e) {}
    }); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', faq); else faq();
})();
"""


def write_new_pattern():
    import re
    css = CSS.strip()[len("<style>"):-len("</style>")] + "\n" + BOTTOM_CSS.strip()[len("<style>"):-len("</style>")]
    css = "/* Los Angeles Tours / Excursiones pages (Dec 9, 2026): look only. Words live in the Webflow embeds.\n   Built by tools/build_tours_v4.py from CSS and BOTTOM_CSS; do not edit by hand. */" + re.sub(r"\n  /\* Tours page v4b[^\n]*\*/", "", css, count=1) + "\n"
    (PE / "tours-page.css").write_text(css)
    (PE / "tours-page.js").write_text(TOURS_JS)
    sha_file = ROOT / "tools" / "tours-assets-sha.txt"
    if not sha_file.exists():
        print("tools/tours-assets-sha.txt missing: commit tours-page.css/.js, put the hash there, run again"); return
    sha = sha_file.read_text().strip()
    gh = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{sha}/page-embeds/"
    OUT.mkdir(exist_ok=True)
    for lang in ("en", "es"):
        L = T[lang]
        top = (f"<!-- Tours page ({lang}) top: hero, tour cards, free tour strip. Words live here; look and script: page-embeds/tours-page.css/.js @ {sha[:7]}. "
               f"Built by tools/build_tours_v4.py (Dec 9, 2026). -->\n"
               f'<link rel="stylesheet" href="{gh}tours-page.css">\n{top_words(L, pages_attr=True)}\n'
               f'<script src="{gh}tours-page.js" defer></script>\n')
        bot = (f"<!-- Tours page ({lang}) bottom: why Marlon, photos, FAQ. Words live here; look: tours-page.css (loaded by the top embed). "
               f"Built by tools/build_tours_v4.py (Dec 9, 2026). -->\n{bottom_words(L)}\n")
        (OUT / f"{SLUG[lang]}.top.html").write_text(top)
        (OUT / f"{SLUG[lang]}.bottom.html").write_text(bot)
        print(SLUG[lang], "top", len(top), "bottom", len(bot), "chars")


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
    write_new_pattern()
    print("ok")


if __name__ == "__main__":
    main()
