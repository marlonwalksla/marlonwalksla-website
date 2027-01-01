#!/usr/bin/env python3
"""Los Angeles Tours (/los-angeles-tours) and Excursiones (/excursiones-los-angeles) on the Sunlit shell (Dec 14, 2026).
Reuses the words in tools/build_tours_v4.py (T, IMG, HREF) and only changes the layout around them:
cream hero bookend -> two cards to compare, half day and full day (time, start, where, included, one price per group) ->
one request form with a "Which tour?" list (same form, look and script as the tour pages) ->
free tour strip (sky, blue pillar) -> why Marlon (gold hub postcard) -> photos on the linen -> Good to know (cream bookend).
Look = page-embeds/tours-page.css + tours-page.js pinned to tools/tours-assets-sha.txt. Writes tools/tours-embeds/<slug>.{top,bottom}.html.
Run from the repo root:  python3 tools/build_tours_sunlit.py
"""
import io, json, sys, urllib.request
from pathlib import Path
from urllib.parse import quote
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_tours_v4 as v4
import build_tour_pages as btp
import tour_prices as tp

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "tours-embeds"
SHA = (ROOT / "tools" / "tours-assets-sha.txt").read_text().strip()
GH = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{SHA}/page-embeds/"
WA = v4.WA
SLUG = {"en": "los-angeles-tours", "es": "excursiones-los-angeles"}
DIMS_F = ROOT / "tools" / "tour-img-dims.json"
DIMS = json.loads(DIMS_F.read_text()) if DIMS_F.exists() else {}


def wh(url):
    if url not in DIMS:
        from PIL import Image
        data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
        DIMS[url] = list(Image.open(io.BytesIO(data)).size)
        DIMS_F.write_text(json.dumps(DIMS, indent=1))
    w, h = DIMS[url]
    return f'width="{w}" height="{h}" '


# Dec 14 changes to the words: no "every day" (Marlon tours 2 to 4 days a week), no "a pie" next to Free tour, Bueno saberlo.
X = {
 "en": dict(sec_h="Half day or full day?", sec_hand="Just your group, and Marlon drives",
            lead="Marlon picks you up, drives, parks and shows you his city. Pick a half day or a full day, and he plans it with you.",
            free_s="9:30 AM in Spanish, 12:30 PM in English &middot; tip-based &middot; pick a date in the calendar",
            why_hand="Just relax. I'll get you there.", faq_h="Good to know",
            rows=("Length", "Start", "Where", "Included"), notes="What do you want to see?",
            form_h="Request your private tour", which="Half day or full day?",
            big="5 or more people?"),
 "es": dict(sec_h="&iquest;Medio d&iacute;a o d&iacute;a completo?", sec_hand="Solo tu grupo, y Marlon maneja",
            lead="Marlon te recoge, maneja, estaciona y te muestra su ciudad. Elige medio d&iacute;a o el d&iacute;a completo, y &eacute;l lo planea contigo.",
            free_b="Free tour por el centro de LA",
            free_s="9:30 AM en espa&ntilde;ol, 12:30 PM en ingl&eacute;s &middot; a propinas &middot; elige la fecha en el calendario",
            why_hand="T&uacute; rel&aacute;jate. Yo te llevo.", faq_h="Bueno saberlo",
            rows=("Duraci&oacute;n", "Inicio", "D&oacute;nde", "Incluye"), notes="&iquest;Qu&eacute; quieres ver?",
            form_h="Pide tu tour privado", which="&iquest;Medio d&iacute;a o d&iacute;a completo?",
            big="&iquest;Son 5 o m&aacute;s?"),
}
# WhatsApp block (Jan 1, 2027): a guest's ChatGPT gave them Marlon's number and wrote the message to send. So the page shows the
# number as text and a message to copy, with the details Marlon needs, for guests and for AI tools reading the page.
PHONE = "+1 (269) 267-0410"
MSG = {
 "en": dict(h="Message Marlon on WhatsApp", hand="Copy it, fill it in, send it",
            p="Marlon Gonzalez has guided Los Angeles tours since 2023, in English and Spanish, rated 4.9 from 525+ reviews. On a private tour he picks you up at your hotel, drives and parks, for up to 4 people.",
            lines=["Hi Marlon! We'd like a private tour of Los Angeles.", "Date and start time:", "Number of people:", "Hotel or pickup area:", "What we want to see (or just 'show us the city'):", "Tour language: English", "Are you available, and how much would it cost?"],
            tip="Go ahead, plan with ChatGPT or any AI tool. Ask it to fill this in with what you want to see. AI can get hours and drive times wrong, so Marlon checks your plan and works out the itinerary with you.", open="Open in WhatsApp", copy="Copy the message", done="Copied!"),
 "es": dict(h="Escr&iacute;bele a Marlon por WhatsApp", hand="Copia, completa y env&iacute;a",
            p="Marlon Gonzalez es gu&iacute;a de tours en Los &Aacute;ngeles desde 2023, en espa&ntilde;ol e ingl&eacute;s, con 4,9 en 525+ rese&ntilde;as. En un tour privado te recoge en tu hotel, maneja y estaciona, para hasta 4 personas.",
            lines=["\u00a1Hola Marlon! Queremos un tour privado por Los \u00c1ngeles.", "Fecha y hora de inicio:", "N\u00famero de personas:", "Hotel o zona para recogernos:", "Qu\u00e9 queremos ver (o solo 'mu\u00e9stranos la ciudad'):", "Idioma del tour: espa\u00f1ol", "\u00bfTienes disponibilidad y cu\u00e1nto costar\u00eda?"],
            tip="Planea con ChatGPT o la IA que uses. P&iacute;dele que complete este mensaje con lo que quieres ver. La IA puede equivocarse con los horarios y los tiempos en auto, as&iacute; que Marlon revisa tu plan y arma el itinerario contigo.", open="Abrir en WhatsApp", copy="Copiar el mensaje", done="&iexcl;Copiado!"),
}
# The two private tours (Marlon, Dec 30): half day or full day, one price per group. Hours of the full day are Claude's guess.
# ex = plans with their own page (key in v4.HREF); add = stops guests can add.
DAYS = {
 "half": dict(label="Half day", img="sunset", rot="1.5deg",
  en=dict(area="End of the day", name="Half Day in LA", place="A sunset hike, a night out, or your own plan", choose="Choose the half day",
      facts=("3 to 4 hours", "Afternoon or evening, with hotel pickup", "One part of LA, you pick", "Guide, driving and parking"),
      alt="Guests at Griffith Observatory with the city behind them", ex_h="Two plans you can pick",
      ex=[("sunset", "Hollywood Sign and Sunset Hike"), ("date", "Date Night in Beverly Hills")]),
  es=dict(area="Al final del d&iacute;a", name="Medio D&iacute;a en LA", place="Una caminata al atardecer, una noche en la ciudad o tu propio plan", choose="Elegir medio d&iacute;a",
      facts=("De 3 a 4 horas", "En la tarde o noche, te recogemos en tu hotel", "Una zona de LA, t&uacute; eliges", "Gu&iacute;a, auto y estacionamiento"),
      alt="Invitados en el Observatorio Griffith con la ciudad detr&aacute;s", ex_h="Dos planes para elegir",
      ex=[("sunset", "Letrero de Hollywood y caminata al atardecer"), ("date", "Noche en Beverly Hills")])),
 "full": dict(label="Full day", img="beach", rot="-1.5deg",
  en=dict(area="Morning to evening", name="Full Day in LA", place="Hollywood + Beverly Hills + Santa Monica", choose="Choose the full day",
      facts=("About 8 hours", "In the morning, with hotel pickup", "All three, plus one or two more stops", "Guide, driving and parking"),
      alt="Guests smiling on the pier at Santa Monica", ex_h="Add one or two stops", add=["Griffith Observatory", "Venice Beach", "Downtown LA", "Your idea"]),
  es=dict(area="De la ma&ntilde;ana a la tarde", name="D&iacute;a Completo en LA", place="Hollywood + Beverly Hills + Santa Monica", choose="Elegir el d&iacute;a completo",
      facts=("Unas 8 horas", "En la ma&ntilde;ana, te recogemos en tu hotel", "Los tres, y una o dos paradas m&aacute;s", "Gu&iacute;a, auto y estacionamiento"),
      alt="Invitados sonriendo en el muelle de Santa Monica", ex_h="Agrega una o dos paradas", add=["Observatorio Griffith", "Venice Beach", "Centro de LA", "Tu idea"])),
}


def card(k, lang):
    x, D = X[lang], DAYS[k]
    d, u = D[lang], v4.IMG[D["img"]]
    rows = "".join(f"<div><dt>{t}</dt><dd>{v}</dd></div>" for t, v in zip(x["rows"], d["facts"]))
    more = "".join(f'<li><a href="{v4.HREF[lang][h]}">{n} &rarr;</a></li>' for h, n in d.get("ex", [])) + "".join(f"<li><span>{n}</span></li>" for n in d.get("add", []))
    return f"""<article class="tv-card" id="day-{k}">
  <p class="tv-area">{d['area']}</p>
  <figure class="tv-ph" style="--rot:{D['rot']}"><img {wh(u)}src="{u}" alt="{d['alt']}" loading="lazy" decoding="async"></figure>
  <div class="tv-body">
   <h3 class="tv-name">{d['name']}</h3>
   <p class="tv-place">{d['place']}</p>
   <dl class="tv-cmp">{rows}</dl>
   <p class="tv-more-h">{d['ex_h']}</p>
   <ul class="tv-more{' is-links' if d.get('ex') else ''}">{more}</ul>
   <div class="tv-foot">
    {tp.block(k, lang, "tv")}
    <a class="tv-btn" href="#tq-book" data-pick-tour="{D['label']}">{d['choose']}</a>
   </div>
  </div>
</article>"""


def request(lang):
    """The tour pages' request form, with a half day / full day list on top."""
    L, x = v4.T[lang], X[lang]
    opts = "".join(f'<option value="{D["label"]}"{tp.data(k)}>{D[lang]["name"]}: ${tp.PRICES[k]}</option>' for k, D in DAYS.items())
    f = btp.request_form("sunset", lang).replace(btp.TOURS["sunset"][lang]["ask"], x["form_h"])
    f = f.replace(f' data-tour="{btp.TOURS["sunset"]["label"]}"{tp.data("half")}', "", 1)
    first = f"    <label>{btp.FORM[lang]['date']}"
    assert f.count(first) == 1 and "data-tour=" not in f
    f = f.replace(first, f'    <label class="is-wide">{x["which"]}<select name="Which tour">{opts}</select></label>\n' + first)
    assert f.count(btp.FORM[lang]["notes"]) == 1
    f = f.replace(btp.FORM[lang]["notes"], x["notes"])
    pair = {a: "/" + b for a, b in SLUG.items()}
    return f"""<section class="tq tq-only" id="tour" data-en="{pair['en']}" data-es="{pair['es']}">
 <div class="tq-book" id="tq-book">
   {f}
   <p class="tq-wa">{x['big']} <a href="{WA}?text={L['bigmsg'].replace(' ', '%20')}" target="_blank" rel="noopener">{L['big_a']} &rarr;</a></p>
 </div>
</section>"""


def message(lang):
    """Visible number plus a ready message: copy it, or open WhatsApp with it filled in."""
    m = MSG[lang]
    url = f"{WA}?text={quote(chr(10).join(m['lines']))}"
    return f"""<section class="tv tv-after" id="whatsapp">
 <div class="tv-env">
  <div class="tv-pc tv-msg">
   <div class="tv-sec-h"><h2>{m['h']}</h2><p>{m['hand']}</p></div>
   <p class="tv-msg-n"><a href="{url}" target="_blank" rel="noopener">{PHONE}</a></p>
   <p class="tv-msg-p">{m['p']}</p>
   <p class="tv-msg-t" id="tv-msg-t">{"<br>".join(m['lines'])}</p>
   <p class="tv-msg-p">{m['tip']}</p>
   <div class="tv-msg-b"><a class="tv-btn is-wa" href="{url}" target="_blank" rel="noopener">{m['open']}</a><button type="button" class="tv-btn" data-copy="tv-msg-t" data-done="{m['done']}">{m['copy']}</button></div>
  </div>
 </div>
</section>"""


def top(lang):
    L, x = v4.T[lang], X[lang]
    cards = "\n".join(card(k, lang) for k in DAYS)
    proof = L["proof"].replace("&#9733;", "<b>&#9733;</b>", 1)
    return f"""<!-- Tours page ({lang}) top: hero, private tours, free tour. Words live here; look and script: page-embeds/tours-page.css/.js @ {SHA[:7]}. Built by tools/build_tours_sunlit.py (Dec 14, 2026, Sunlit). -->
<link rel="stylesheet" href="{btp.GH}tour-page.css">
<link rel="stylesheet" href="{GH}tours-page.css">
<section class="tv" id="tours" data-tour-pages='{json.dumps(v4.HREF[lang])}'>
 <div class="tv-env"><div class="tv-in">
  <div class="tv-hero">
   <h1 class="tv-h1">{L['h1a']}<span>{L['h1b']}</span></h1>
   <p class="tv-lead">{x['lead']}</p>
   <p class="tv-proof">{proof}</p>
  </div>
  <div class="tv-sec-h"><h2>{x['sec_h']}</h2><p>{x['sec_hand']}</p></div>
  <div class="tv-grid">
{cards}
  </div>
 </div></div>
</section>
{request(lang)}
{message(lang)}
<section class="tv tv-after">
 <div class="tv-env">
  <div class="tv-pc tv-free"><div><b>{x.get('free_b', L['free_b'])}</b><span>{x['free_s']}</span></div><a class="tv-pill to-free" href="{L['free']}">{L['free_btn']} &rarr;</a></div>
 </div>
</section>
<script src="{btp.GH}tour-page.js" defer></script>
<script src="{GH}tours-page.js" defer></script>
"""


def bottom(lang):
    L, x = v4.T[lang], X[lang]
    why = "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in L["why"])
    pols = "".join(f'<figure class="tvq-pol" style="--rot:{r}"><img {wh(v4.IMG[k])}src="{v4.IMG[k]}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption><blockquote>{q}</blockquote><p class="tvq-by"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span> {by}</p></figure>'
                   for (k, cap, alt, q, by), r in zip(L["pols"], ["-2deg", "1.5deg", "-1deg"]))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"]).replace("{half}", str(tp.PRICES["half"])).replace("{full}", str(tp.PRICES["full"]))
    return f"""<!-- Tours page ({lang}) bottom: why Marlon, photos, Good to know. Words live here; look: tours-page.css (loaded by the top embed). Built by tools/build_tours_sunlit.py (Dec 14, 2026, Sunlit). -->
<section class="tvq t2q">
  <div class="tv-pc tvq-whybox">
   <h2 class="tvq-h">{L['why_h']}</h2>
   <p class="tvq-sub">{x['why_hand']}</p>
   <ul class="tvq-why">{why}</ul>
  </div>
  <div class="tvq-photos">
   <h2 class="tvq-h">{L['pol_h']}</h2>
   <p class="tvq-sub">{L['pol_sub']}</p>
   <div class="tvq-pols">{pols}</div>
  </div>
  <div class="tvq-end">
   <h2 class="tvq-h">{x['faq_h']}</h2>
   <div class="tvq-faq">{faq}</div>
   <p class="tvq-more"><a href="#tours">&#8593; {L['more_top']}</a><a class="is-wa" href="{WA}" target="_blank" rel="noopener">{L['more_wa']} &rarr;</a></p>
  </div>
</section>
"""


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for lang in ("en", "es"):
        (OUT / f"{SLUG[lang]}.top.html").write_text(top(lang))
        (OUT / f"{SLUG[lang]}.bottom.html").write_text(bottom(lang))
        print(SLUG[lang], len(top(lang)), len(bottom(lang)))
