#!/usr/bin/env python3
"""Individual private tour pages (Dec 4, 2026). One page per tour and language, each a single section
loaded by the pinned mw.js loader (old-style embed: <script src=".../mw.js" data-s="tour-<key>-<lang>">).
Writes page-embeds/tour-<key>-<lang>.html. Run from the repo root:  python3 tools/build_tour_pages.py

Booking is the Cal.com inline calendar for that tour (event types made Dec 4: sunset-hike, date-night-beverly-hills,
beach-day, full-day-la). The second decision lives in the booking box: "Just this tour" or "Make it a full day" (switches
the calendar), plus "Want something different? Message Marlon". Deposit wording shows once Marlon connects Stripe in Cal.com
(set DEPOSIT below to the amount, then rebuild). Facts marked DEFAULT are guesses for Marlon to confirm.
"""
import json
from pathlib import Path

PE = Path(__file__).resolve().parent.parent / "page-embeds"
CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
WA = "https://wa.me/12692670410"
DEPOSIT = None  # e.g. 50 once Stripe is connected and the Cal.com event types have a price
CAL_LOADER = next((l.strip() for l in (PE / "home-book-draft.html").read_text().splitlines() if "(function (C, A, L)" in l), None)  # Cal.com embed snippet, same as the free tour
STRIPES = "repeating-linear-gradient(-45deg, #D9412B 0 16px, #FFF6E6 16px 26px, #2890B6 26px 42px, #FFF6E6 42px 52px)"
INK = "#27302E"
TONE = {"orange": "#FFAE63", "pink": "#FF9FD0", "blue": "#8FD0EE", "green": "#86D69E"}

PAGES = {
 "en": dict(menu="/los-angeles-tours", per="per person", back="All tours", book_h="Pick your date", step="Book",
   just="Just this tour", wa_q="Want something different, or a bigger group?", wa_a="Message Marlon",
   pay="Pay the rest on the day: cash, card, Venmo, PayPal or Revolut. Free cancellation up to 48 hours before.",
   pay_nodep="No payment now. Pay on the day: cash, card, Venmo, PayPal or Revolut. Free cancellation up to 48 hours before.",
   dep="Reserve with a ${d} deposit.", stops_h="What you'll do", say_h="What guests say", faq_h="Good to know", fit="Perfect for",
   faq=[("What is included?", "Your guide, hotel pickup, drop-off and all the driving. Tickets and food at stops are not included."),
        ("Is it in Spanish?", "Yes. Every tour runs fully in English or fully in Spanish. Pick the language when you book."),
        ("Is it good for kids and grandparents?", "Yes. Your group sets the pace, and the Ernesto photo hunt keeps kids busy. We don't provide car seats."),
        ("How many people fit?", "Up to 4 guests in the car. Coming with more? Message Marlon.")],
   books="Book this tour"),
 "es": dict(menu="/excursiones-los-angeles", per="por persona", back="Todos los tours", book_h="Elige tu fecha", step="Reserva",
   just="Solo este tour", wa_q="&iquest;Quieres algo distinto, o son un grupo m&aacute;s grande?", wa_a="Escr&iacute;bele a Marlon",
   pay="El resto se paga el d&iacute;a del tour: efectivo, tarjeta, Venmo, PayPal o Revolut. Cancelaci&oacute;n gratis hasta 48 horas antes.",
   pay_nodep="No pagas nada ahora. Pagas el d&iacute;a del tour: efectivo, tarjeta, Venmo, PayPal o Revolut. Cancelaci&oacute;n gratis hasta 48 horas antes.",
   dep="Reserva con un dep&oacute;sito de ${d}.", stops_h="Qu&eacute; vas a hacer", say_h="Lo que dicen los invitados", faq_h="Bueno saber", fit="Ideal para",
   faq=[("&iquest;Qu&eacute; incluye?", "Tu gu&iacute;a, la recogida, el regreso al hotel y todo el manejo. Las entradas y la comida no est&aacute;n incluidas."),
        ("&iquest;Es en espa&ntilde;ol?", "S&iacute;. Cada tour es todo en espa&ntilde;ol o todo en ingl&eacute;s. Elige el idioma al reservar."),
        ("&iquest;Es bueno para ni&ntilde;os y abuelos?", "S&iacute;. El ritmo lo marca tu grupo, y la b&uacute;squeda de fotos de Ernesto entretiene a los ni&ntilde;os. No tenemos sillas para el auto."),
        ("&iquest;Cu&aacute;ntos caben?", "Hasta 4 personas en el auto. &iquest;Son m&aacute;s? Escr&iacute;bele a Marlon.")],
   books="Reserva este tour"),
}

Q = {
 "phil": {"en": ("Marlon is a fun guide. As a lifetime resident of LA, he is very knowledgeable about the city's history and geography.", "Phil G., Google"),
          "es": ("Marlon es un gu&iacute;a divertido. Como vive en LA de toda la vida, sabe mucho de la historia y la geograf&iacute;a de la ciudad.", "Phil G., Google (traducido del ingl&eacute;s)")},
 "dilek": {"en": ("He was so friendly and patient, my husband loved the little game.", "Dilek K., FreeTour.com"),
           "es": ("Fue muy amable y paciente, a mi esposo le encant&oacute; el juego.", "Dilek K., FreeTour.com (traducido del ingl&eacute;s)")},
 "valeria": {"en": ("We went with our 8 and 10-year-old children, and it was a lot of fun.", "Valeria B., Google (translated from Spanish)"),
             "es": ("Fuimos con nuestros hijos de 8 y 10 a&ntilde;os y fue muy divertido.", "Valeria B., Google")},
 "juan": {"en": ("Had so much fun and enjoyed his company.", "Juan Manuel A., Google"),
          "es": ("Nos divertimos much&iacute;simo y disfrutamos su compa&ntilde;&iacute;a.", "Juan Manuel A., Google (traducido del ingl&eacute;s)")},
 "addison": {"en": ("He also set up fun games that kept everyone engaged and frenzied in competition.", "Addison R., Google"),
             "es": ("Tambi&eacute;n organiz&oacute; juegos divertidos que mantuvieron a todos animados y compitiendo.", "Addison R., Google (traducido del ingl&eacute;s)")},
 "kara": {"en": ("I booked him to lead a birthday tour for me and my friends and he went above and beyond.", "Kara F., Google"),
          "es": ("Lo contrat&eacute; para un tour de cumplea&ntilde;os para m&iacute; y mis amigos y dio mucho m&aacute;s de lo esperado.", "Kara F., Google (traducido del ingl&eacute;s)")},
}

FULL = {"en": dict(name="Make it a full day", line="Sunset Hike + Date Night in Beverly Hills, about 4 PM to 10 PM", price="$119", was="instead of $138"),
        "es": dict(name="Haz un d&iacute;a completo", line="Caminata al atardecer + Noche en Beverly Hills, de 4 PM a 10 PM aprox.", price="$119", was="en vez de $138")}

TOURS = {
 "sunset": dict(tone="orange", cal="marlonwalksla/sunset-hike", img="6ad92a2e8aa41f8f19ce753e_guest-griffith-park-and-observatory-04.webp", full=True, quotes=["phil", "juan"],
   en=dict(area="Hollywood", name="Hollywood Sign and Sunset Hike", price="$69", facts="From 4 PM &middot; about 3 hours + drop-off &middot; hotel pickup &middot; up to 4 guests",
     fit="friends and families who like a walk", lead="See the Hollywood Sign up close, hike up to Griffith Observatory and watch the sun go down over Los Angeles. Marlon picks you up, drives, parks and leads the way.",
     alt="Guests at Griffith Observatory with the city behind them",
     stops=[("Hotel pickup", "Marlon picks you up at your hotel or home."), ("Lake Hollywood Park", "The closest easy view of the Hollywood Sign. Pick your pose."),
            ("Boy Scout trail", "A short climb with the city opening up below you."), ("Griffith Observatory", "Sunset over LA from the terraces, then the lights come on."),
            ("Drop-off", "Back to your hotel, or stay out: add Date Night in Beverly Hills.")]),
   es=dict(area="Hollywood", name="Letrero de Hollywood y caminata al atardecer", price="$69", facts="Desde las 4 PM &middot; unas 3 horas + regreso &middot; te recogemos &middot; hasta 4 personas",
     fit="amigos y familias a quienes les gusta caminar", lead="Ve el letrero de Hollywood de cerca, sube al Observatorio Griffith y mira c&oacute;mo se pone el sol sobre Los &Aacute;ngeles. Marlon te recoge, maneja, estaciona y te gu&iacute;a.",
     alt="Invitados en el Observatorio Griffith con la ciudad detr&aacute;s",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa."), ("Lake Hollywood Park", "La vista m&aacute;s cercana y f&aacute;cil del letrero de Hollywood. Elige tu pose."),
            ("Sendero Boy Scout", "Una subida corta con la ciudad abri&eacute;ndose abajo."), ("Observatorio Griffith", "El atardecer sobre LA desde las terrazas, y luego se prenden las luces."),
            ("Regreso", "De vuelta a tu hotel, o sigue la noche: agrega la Noche en Beverly Hills.")])),
 "date": dict(tone="pink", cal="marlonwalksla/date-night-beverly-hills", img="6ae45115ea1a111698dba65e_private%20urban%20lights.avif", full=True, quotes=["dilek", "juan"],
   en=dict(area="Beverly Hills", name="Date Night in Beverly Hills", price="$69", facts="From 6 PM &middot; about 3 hours + drop-off &middot; hotel pickup &middot; up to 4 guests",
     fit="couples", lead="Rodeo Drive and the lights of Beverly Hills, a walk through The Grove, then Urban Light for the photo of the night. Marlon drives, parks and takes the pictures, so you just enjoy the date.",
     alt="A couple hugging under the lamps of Urban Light at night, on an instant photo",
     stops=[("Hotel pickup", "Marlon picks you up at your hotel or home."), ("Rodeo Drive", "Window shopping and the lights of Beverly Hills."),
            ("The Grove", "The fountain, the trolley and the Original Farmers Market next door."), ("Urban Light", "Hundreds of old street lamps lit up at night. The photo of the night."),
            ("Drop-off", "Back to your hotel, or ask Marlon for a dinner spot nearby.")]),
   es=dict(area="Beverly Hills", name="Noche en Beverly Hills", price="$69", facts="Desde las 6 PM &middot; unas 3 horas + regreso &middot; te recogemos &middot; hasta 4 personas",
     fit="parejas", lead="Rodeo Drive y las luces de Beverly Hills, un paseo por The Grove y luego Urban Light para la foto de la noche. Marlon maneja, estaciona y les toma las fotos, as&iacute; que solo disfrutan la cita.",
     alt="Una pareja abrazada bajo las l&aacute;mparas de Urban Light de noche, en una foto instant&aacute;nea",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa."), ("Rodeo Drive", "Vitrinas y las luces de Beverly Hills."),
            ("The Grove", "La fuente, el tranv&iacute;a y el Original Farmers Market al lado."), ("Urban Light", "Cientos de faroles antiguos encendidos de noche. La foto de la noche."),
            ("Regreso", "De vuelta a tu hotel, o p&iacute;dele a Marlon un lugar para cenar cerca.")])),
 "beach": dict(tone="blue", cal="marlonwalksla/beach-day", img="6ad929e61c74efa5d6a35519_guest-santa-monica-01.avif", full=False, quotes=["valeria", "addison"],
   en=dict(area="Santa Monica + Venice", name="Beach Day", price="$69", facts="From 12 PM &middot; about 4 hours + drop-off &middot; hotel pickup &middot; up to 4 guests",
     fit="families", lead="The Santa Monica Pier, the Venice boardwalk and the quiet Venice Canals, with time to walk on the sand. Marlon drives, parks and knows where to go.",
     alt="Guests smiling on the pier at Santa Monica",
     stops=[("Hotel pickup", "Marlon picks you up at your hotel or home."), ("Santa Monica Pier", "The end of Route 66, the Ferris wheel and the ocean."),
            ("Venice boardwalk", "Street performers, Muscle Beach and the skate park."), ("Venice Canals", "Quiet bridges and little houses a few blocks from the crowd."),
            ("Drop-off", "Back to your hotel, or stay for the sunset if you want.")]),
   es=dict(area="Santa Monica + Venice", name="D&iacute;a de playa", price="$69", facts="Desde las 12 PM &middot; unas 4 horas + regreso &middot; te recogemos &middot; hasta 4 personas",
     fit="familias", lead="El muelle de Santa Monica, el malec&oacute;n de Venice y los tranquilos canales de Venice, con tiempo para caminar en la arena. Marlon maneja, estaciona y sabe a d&oacute;nde ir.",
     alt="Invitados sonriendo en el muelle de Santa Monica",
     stops=[("Te recogemos", "Marlon te recoge en tu hotel o tu casa."), ("Muelle de Santa Monica", "El final de la Ruta 66, la rueda de la fortuna y el mar."),
            ("Malec&oacute;n de Venice", "Artistas callejeros, Muscle Beach y el skate park."), ("Canales de Venice", "Puentes tranquilos y casitas a unas cuadras del ruido."),
            ("Regreso", "De vuelta a tu hotel, o qu&eacute;date al atardecer si quieres.")])),
}


def section(key, lang):
    t, L = TOURS[key], PAGES[lang]
    d = t[lang]
    color = TONE[t["tone"]]
    stops = "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in d["stops"])
    quotes = "".join(f'<figure class="tq-q"><blockquote>{Q[q][lang][0]}</blockquote><figcaption><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span>{Q[q][lang][1]}</figcaption></figure>' for q in t["quotes"])
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])
    pay = (L["dep"].replace("{d}", str(DEPOSIT)) + " " + L["pay"]) if DEPOSIT else L["pay_nodep"]
    opts = {"tour": t["cal"]}
    choice = ""
    if t["full"]:
        F = FULL[lang]
        opts["full"] = "marlonwalksla/full-day-la"
        choice = f"""<div class="tq-choice" role="radiogroup" aria-label="{L['book_h']}">
     <button type="button" class="tq-opt is-on" role="radio" aria-checked="true" data-cal="tour"><b>{L['just']}</b><span>{d['name']}</span><em>{d['price']} {L['per']}</em></button>
     <button type="button" class="tq-opt" role="radio" aria-checked="false" data-cal="full"><b>{F['name']}</b><span>{F['line']}</span><em>{F['price']} {L['per']} <s>{F['was']}</s></em></button>
    </div>"""
    js_opts = json.dumps(opts)
    return f"""<!-- TOUR PAGE: {key} ({lang}). Built by tools/build_tour_pages.py (Dec 4, 2026). Edit the builder, not this file. -->
<section class="tq" id="tour" data-tone="{t['tone']}">
 <div class="tq-env"><div class="tq-in">
  <p class="tq-back"><a href="{L['menu']}">&larr; {L['back']}</a></p>
  <div class="tq-hero">
   <div class="tq-txt">
    <p class="tq-area">{d['area']}</p>
    <h1 class="tq-h1">{d['name']}</h1>
    <p class="tq-price">{d['price']} <small>{L['per']}</small></p>
    <p class="tq-facts">{d['facts']}</p>
    <p class="tq-fit"><b>{L['fit']}</b> {d['fit']}</p>
    <p class="tq-lead">{d['lead']}</p>
    <a class="tq-btn" href="#tq-book">{L['books']}</a>
   </div>
   <figure class="tq-ph"><img src="{CDN + t['img']}" alt="{d['alt']}" decoding="async"></figure>
  </div>
  <h2 class="tq-h2">{L['stops_h']}</h2>
  <ol class="tq-stops">{stops}</ol>
  <h2 class="tq-h2">{L['say_h']}</h2>
  <div class="tq-qs">{quotes}</div>
  <div class="tq-book" id="tq-book">
   <h2 class="tq-h2">{L['book_h']}</h2>
   {choice}
   <p class="tq-pay">{pay}</p>
   <div class="tq-cal" id="tq-cal"></div>
   <p class="tq-wa">{L['wa_q']} <a href="{WA}" target="_blank" rel="noopener">{L['wa_a']} &rarr;</a></p>
  </div>
  <h2 class="tq-h2">{L['faq_h']}</h2>
  <div class="tq-faq">{faq}</div>
  <p class="tq-back tq-back-end"><a href="{L['menu']}">&larr; {L['back']}</a></p>
 </div></div>
</section>
<style>
  body:has(#tour) {{ background: #FFF6E6; }}
  .tq {{ --tone: {color}; background: #FFF6E6; padding: 22px 14px 30px; font-family: "Nunito", system-ui, sans-serif; color: {INK}; }}
  .tq * {{ box-sizing: border-box; }}
  .tq-env {{ max-width: 1100px; margin: 0 auto; padding: 10px; border-radius: 22px; background: {STRIPES}; }}
  .tq-in {{ background: #FFF6E6; border-radius: 14px; padding: 22px 30px 30px; }}
  .tq-back {{ margin: 0 0 14px; font-weight: 800; }} .tq-back a {{ color: #1B6688; text-decoration: none; }} .tq-back-end {{ text-align: center; margin: 26px 0 0; }}
  .tq-hero {{ display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, .9fr); gap: 34px; align-items: center; }}
  .tq-area {{ display: inline-block; margin: 0 0 10px; padding: 6px 14px; background: var(--tone); border: 2.5px solid {INK}; border-radius: 999px; font-family: "Fredoka", sans-serif; font-weight: 700; font-size: .9rem; letter-spacing: .08em; text-transform: uppercase; }}
  .tq-h1 {{ font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(2rem, 5vw, 3.2rem); line-height: 1.04; margin: 0 0 8px; }}
  .tq-price {{ font-family: "Lilita One", sans-serif; font-size: 2.6rem; line-height: 1; margin: 6px 0 6px; }}
  .tq-price small {{ font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1.05rem; margin-left: 4px; }}
  .tq-facts {{ font-family: "Fredoka", sans-serif; font-weight: 600; font-size: 1.02rem; margin: 0; }}
  .tq-fit {{ margin: 4px 0 0; font-size: 1.02rem; }}
  .tq-lead {{ font-size: 1.1rem; line-height: 1.6; margin: 14px 0 18px; }}
  .tq-btn {{ display: inline-block; font-family: "Lilita One", sans-serif; font-size: 1.25rem; color: {INK} !important; text-decoration: none !important; background: #FFD43B; border: 2.5px solid {INK}; border-radius: 999px; padding: 12px 30px; min-height: 48px; box-shadow: 4px 4px 0 {INK}; transition: transform .18s ease-out, box-shadow .18s ease-out; }}
  .tq-btn:hover {{ transform: translate(-2px,-2px); box-shadow: 6px 6px 0 {INK}; }}
  .tq-ph {{ position: relative; margin: 0; display: flex; justify-content: center; }}
  .tq-ph::before {{ content: ""; position: absolute; z-index: 1; top: -10px; left: 50%; width: 70px; height: 20px; transform: translateX(-50%) rotate(-3deg); background: rgba(255,212,59,.75); }}
  .tq-ph img {{ display: block; max-width: 100%; max-height: 440px; width: auto; height: auto; border-radius: 4px; box-shadow: 0 8px 18px rgba(0,0,0,.22); transform: rotate(1.5deg); }}
  .tq-h2 {{ font-family: "Lilita One", sans-serif; font-weight: 400; font-size: clamp(1.7rem, 4vw, 2.2rem); text-align: center; margin: 38px 0 16px; }}
  .tq-stops {{ list-style: none; counter-reset: s; margin: 0 auto; padding: 0; max-width: 720px; }}
  .tq-stops li {{ counter-increment: s; position: relative; margin: 0 0 12px; padding: 14px 16px 14px 66px; background: #fff; border: 2.5px solid {INK}; border-radius: 14px; line-height: 1.45; }}
  .tq-stops li::before {{ content: counter(s); position: absolute; left: 14px; top: 50%; transform: translateY(-50%); width: 38px; height: 38px; border-radius: 50%; background: var(--tone); border: 2.5px solid {INK}; display: flex; align-items: center; justify-content: center; font-family: "Lilita One", sans-serif; font-size: 1.15rem; }}
  .tq-stops b {{ display: block; font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.15rem; }}
  .tq-qs {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; max-width: 900px; margin: 0 auto; }}
  .tq-q {{ position: relative; margin: 0; padding: 18px 18px 14px; background: #FFF6D6; border: 2px solid {INK}; border-radius: 14px; }}
  .tq-q::before {{ content: "\\201C"; position: absolute; top: -18px; left: 12px; font-family: Georgia, serif; font-size: 3.4rem; line-height: 1; color: #D2362A; }}
  .tq-q blockquote {{ margin: 0; padding: 0 !important; border: 0 !important; font-size: 1.02rem; line-height: 1.5; font-weight: 600; }}
  .tq-q figcaption {{ margin-top: 8px; font-size: .9rem; font-weight: 700; color: #3B4440; }} .tq-q figcaption span {{ color: #E08A00; letter-spacing: 1px; margin-right: 4px; }}
  .tq-book {{ margin: 38px auto 0; max-width: 900px; padding: 4px 22px 22px; background: #fff; border: 2.5px solid {INK}; border-radius: 18px; box-shadow: 5px 5px 0 {INK}; scroll-margin-top: 80px; }}
  .tq-book .tq-h2 {{ margin-top: 22px; }}
  .tq-choice {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin: 0 0 14px; }}
  .tq-opt {{ display: flex; flex-direction: column; gap: 4px; text-align: left; padding: 14px 16px; min-height: 44px; background: #fff; border: 2.5px solid {INK}; border-radius: 14px; font: inherit; color: {INK}; cursor: pointer; }}
  .tq-opt b {{ font-family: "Lilita One", sans-serif; font-weight: 400; font-size: 1.2rem; }}
  .tq-opt span {{ font-size: .95rem; }} .tq-opt em {{ font-style: normal; font-family: "Fredoka", sans-serif; font-weight: 700; font-size: 1.05rem; }}
  .tq-opt s {{ font-weight: 500; color: #5B6663; text-decoration: none; margin-left: 4px; }}
  .tq-opt.is-on {{ background: #FFF6D6; box-shadow: 4px 4px 0 {INK}; }}
  .tq-opt.is-on b::before {{ content: "\\2713  "; }}
  .tq-opt:focus-visible {{ outline: 3px solid #2890B6; outline-offset: 3px; }}
  .tq-pay {{ text-align: center; font-size: .98rem; margin: 0 0 12px; }}
  .tq-cal {{ min-height: 460px; }}
  .tq-wa {{ text-align: center; margin: 14px 0 0; }} .tq-wa a {{ font-weight: 800; color: #1B6688; text-decoration: none; }}
  .tq-faq {{ max-width: 760px; margin: 0 auto; }}
  .tq details {{ background: #fff; border: 2px solid {INK}; border-radius: 12px; margin: 0 0 10px; }}
  .tq summary {{ cursor: pointer; font-weight: 800; padding: 12px 14px; min-height: 44px; }}
  .tq details p {{ margin: 0; padding: 0 14px 14px; line-height: 1.55; }}
  @media (max-width: 820px) {{
    .tq-hero {{ grid-template-columns: 1fr; gap: 18px; text-align: center; }} .tq-ph {{ order: -1; }} .tq-ph img {{ max-height: 320px; }}
    .tq-qs, .tq-choice {{ grid-template-columns: 1fr; }}
  }}
  @media (max-width: 560px) {{
    .tq {{ padding: 14px 8px 24px; }} .tq-env {{ padding: 7px; border-radius: 18px; }} .tq-in {{ padding: 16px 12px 22px; }}
    .tq-btn {{ display: block; text-align: center; }} .tq-book {{ padding: 2px 12px 16px; }} .tq-stops li {{ padding-left: 62px; }}
  }}
  @media (prefers-reduced-motion: reduce) {{ .tq-btn {{ transition: none; }} }}
</style>
<script type="text/javascript">
{CAL_LOADER}
(function () {{
  var root = document.getElementById('tour'); if (!root || root.dataset.on) return; root.dataset.on = '1';
  var OPTS = {js_opts}, cur = null, started = false;
  function ga(ev, p) {{ try {{ if (window.gtag) gtag('event', ev, Object.assign({{ page_path: location.pathname }}, p || {{}})); }} catch (e) {{}} }}
  function show(k) {{
    if (cur === k || !OPTS[k] || typeof Cal !== 'function') return; cur = k;
    var box = document.getElementById('tq-cal'); box.innerHTML = '';
    var ns = 'tq-' + k;
    Cal('init', ns, {{ origin: 'https://app.cal.com' }});
    Cal.ns[ns]('inline', {{ elementOrSelector: '#tq-cal', config: {{ layout: 'month_view', theme: 'light' }}, calLink: OPTS[k] }});
    Cal.ns[ns]('ui', {{ theme: 'light', hideEventTypeDetails: true, layout: 'month_view' }});
  }}
  root.querySelectorAll('.tq-opt').forEach(function (b) {{
    b.addEventListener('click', function () {{
      root.querySelectorAll('.tq-opt').forEach(function (o) {{ var on = o === b; o.classList.toggle('is-on', on); o.setAttribute('aria-checked', on); }});
      started = true; show(b.getAttribute('data-cal')); ga('tour_page_option', {{ option: b.getAttribute('data-cal') }});
    }});
  }});
  // Start the calendar when the booking box gets close to the screen
  var box = document.getElementById('tq-book');
  if ('IntersectionObserver' in window) {{
    var io = new IntersectionObserver(function (es) {{ if (es[0].isIntersecting) {{ io.disconnect(); if (!started) show('tour'); }} }}, {{ rootMargin: '400px 0px' }});
    io.observe(box);
  }} else show('tour');
  if (location.hash === '#full' && OPTS.full) {{ var f = root.querySelector('[data-cal="full"]'); if (f) setTimeout(function () {{ f.click(); box.scrollIntoView({{ block: 'start' }}); }}, 400); }}
  root.querySelectorAll('details').forEach(function (d) {{ d.addEventListener('toggle', function () {{ if (d.open) root.querySelectorAll('details').forEach(function (o) {{ if (o !== d) o.open = false; }}); }}); }});
}})();
</script>
"""


def main():
    assert CAL_LOADER, "Cal.com loader snippet missing"
    for k in TOURS:
        for lang in ("en", "es"):
            (PE / f"tour-{k}-{lang}.html").write_text(section(k, lang))
    print("ok")


if __name__ == "__main__":
    main()
