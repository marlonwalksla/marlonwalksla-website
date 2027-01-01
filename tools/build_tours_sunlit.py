#!/usr/bin/env python3
"""Los Angeles Tours (/los-angeles-tours) and Excursiones (/excursiones-los-angeles) on the Sunlit shell (Dec 14, 2026).
Jan 1, 2027 (Marlon): no half day / full day split and no free tour strip. Every tour is a card in one row with its price and
"Sign me up" -> photos with reviews -> request form -> WhatsApp message -> why Marlon -> questions. On desktop each section
fits one screen. Reuses words from tools/build_tours_v4.py (T, IMG, HREF). Prices: tools/tour_prices.py.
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


X = {
 "en": dict(lead="Pick a tour and sign up. One price for your whole group, up to 4 people.", hand="Just your group and Marlon",
            why_hand="Just relax. I'll get you there.", faq_h="Good to know", notes="What do you want to see?",
            form_h="Sign up for your private tour", which="Which tour?", own="My own plan", up="Sign me up", see="See the stops",
            unit="{h} hours, ${rate} an hour", unit_open="{h} hours or more, ${rate} an hour", pre="From", big="5 or more people?"),
 "es": dict(lead="Elige un tour y ap&uacute;ntate. Un solo precio para todo tu grupo, hasta 4 personas.", hand="Solo tu grupo y Marlon",
            why_hand="T&uacute; rel&aacute;jate. Yo te llevo.", faq_h="Bueno saberlo", notes="&iquest;Qu&eacute; quieres ver?",
            form_h="Ap&uacute;ntate a tu tour privado", which="&iquest;Qu&eacute; tour?", own="Mi propio plan", up="Quiero este tour", see="Mira las paradas",
            unit="{h} horas, ${rate} por hora", unit_open="{h} horas o m&aacute;s, ${rate} por hora", pre="Desde", big="&iquest;Son 5 o m&aacute;s?"),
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
# Every private tour (Jan 1, 2027). label = what Marlon reads in the request; href = the tour's own page. Hours of the day tour are Claude's guess.
TOURS = [
 dict(id="sunset", label="Sunset Hike", hours=4, img=v4.IMG["sunset"], rot="1.5deg", href="sunset",
  en=("Hollywood Sign and Sunset Hike", "Hollywood Sign + Griffith Observatory", "Before sunset &middot; hotel pickup", "Guests at Griffith Observatory with the city behind them"),
  es=("Letrero de Hollywood al atardecer", "Letrero + Observatorio Griffith", "Antes del atardecer &middot; te recogemos", "Invitados en el Observatorio Griffith con la ciudad detr&aacute;s")),
 dict(id="date", label="Date Night", hours=3, img=v4.IMG["date"], rot="-1.5deg", href="date",
  en=("Date Night in Beverly Hills", "Rodeo Drive + Urban Light or The Grove", "From 6 PM &middot; hotel pickup", "A couple hugging under the lamps of Urban Light at night, on an instant photo"),
  es=("Noche en Beverly Hills", "Rodeo Drive + Urban Light o The Grove", "Desde las 6 PM &middot; te recogemos", "Una pareja abrazada bajo las l&aacute;mparas de Urban Light de noche, en una foto instant&aacute;nea")),
 dict(id="beach", label="Beach Walk", hours=2, open=True, img=v4.CDN + btp.TOURS["walk"]["img"], rot="1.5deg", href="beach",
  en=("Santa Monica and Venice Beach", "Pier + boardwalk + canals, on foot", "Stay as long as you like", "Marlon taking a selfie with a big group on Venice Beach at sunset"),
  es=("Santa Monica y Venice Beach", "Muelle + malec&oacute;n + canales, a pie", "Qu&eacute;date lo que quieras", "Marlon tom&aacute;ndose una selfie con un grupo grande en Venice Beach al atardecer")),
 dict(id="full", label="Full day", hours=8, img=v4.IMG["beach"], rot="-1.5deg", href=None,
  en=("Best of LA in One Day", "Hollywood + Beverly Hills + Santa Monica", "Starts in the morning &middot; hotel pickup", "Guests smiling on the pier at Santa Monica"),
  es=("Lo mejor de LA en un d&iacute;a", "Hollywood + Beverly Hills + Santa Monica", "Empieza en la ma&ntilde;ana &middot; te recogemos", "Invitados sonriendo en el muelle de Santa Monica")),
]


def card(t, lang):
    x = X[lang]
    name, place, when, alt = t[lang]
    unit = x["unit_open" if t.get("open") else "unit"].replace("{h}", str(t["hours"])).replace("{rate}", str(tp.RATE))
    link = f'<a class="tv-see" href="{v4.HREF[lang][t["href"]]}">{x["see"]} &rarr;</a>' if t["href"] else ""
    return f"""<article class="tv-card" id="day-{t['id']}">
  <figure class="tv-ph" style="--rot:{t['rot']}"><img {wh(t['img'])}src="{t['img']}" alt="{alt}" loading="lazy" decoding="async"></figure>
  <h2 class="tv-name">{name}</h2>
  <p class="tv-place">{place}</p>
  <p class="tv-when">{when}</p>
  <p class="tv-price"><small>{x['pre']}</small> ${tp.RATE * t['hours']}</p>
  <p class="tv-min">{unit}</p>
  <a class="tv-btn" href="#tq-book" data-pick-tour="{t['label']}">{x['up']}</a>
  {link}
</article>"""


def photos(lang):
    L = v4.T[lang]
    pols = "".join(f'<figure class="tvq-pol" style="--rot:{r}"><img {wh(v4.IMG[k])}src="{v4.IMG[k]}" alt="{alt}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption><blockquote>{q}</blockquote><p class="tvq-by"><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span> {by}</p></figure>'
                   for (k, cap, alt, q, by), r in zip(L["pols"], ["-2deg", "1.5deg", "-1deg"]))
    return f"""<section class="tv tv-after" id="reviews">
 <div class="tv-env tvq-photos">
  <h2 class="tvq-h">{L['pol_h']}</h2>
  <p class="tvq-sub">{L['pol_sub']}</p>
  <div class="tvq-pols" role="group" aria-label="{L['pol_h']}" tabindex="0">{pols}</div>
 </div>
</section>"""


def request(lang):
    """The tour pages' request form, with the list of tours on top."""
    L, x = v4.T[lang], X[lang]
    opts = "".join(f'<option value="{t["label"]}">{t[lang][0]}</option>' for t in TOURS) + f'<option value="Own plan">{x["own"]}</option>'
    f = btp.request_form("sunset", lang).replace(btp.TOURS["sunset"][lang]["ask"], x["form_h"])
    f = f.replace(f' data-tour="{btp.TOURS["sunset"]["label"]}"', "", 1)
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
   <div class="tv-msg-g">
    <div>
     <p class="tv-msg-n"><a href="{url}" target="_blank" rel="noopener">{PHONE}</a></p>
     <p class="tv-msg-p">{m['p']}</p>
     <p class="tv-msg-p">{m['tip']}</p>
     {btp.ai_row("all", lang, SLUG[lang], head=False)}
    </div>
    <div>
     <p class="tv-msg-t" id="tv-msg-t">{"<br>".join(m['lines'])}</p>
     <div class="tv-msg-b"><a class="tv-btn is-wa" href="{url}" target="_blank" rel="noopener">{m['open']}</a><button type="button" class="tv-btn" data-copy="tv-msg-t" data-done="{m['done']}">{m['copy']}</button></div>
    </div>
   </div>
  </div>
 </div>
</section>"""


def top(lang):
    L, x = v4.T[lang], X[lang]
    cards = "\n".join(card(t, lang) for t in TOURS)
    proof = L["proof"].replace("&#9733;", "<b>&#9733;</b>", 1)
    return f"""<!-- Tours page ({lang}) top: tours with prices, photos, request form, WhatsApp. Words live here; look and script: page-embeds/tours-page.css/.js @ {SHA[:7]}. Built by tools/build_tours_sunlit.py (Dec 14, 2026, Sunlit). -->
<link rel="stylesheet" href="{btp.GH}tour-page.css">
<link rel="stylesheet" href="{GH}tours-page.css">
<section class="tv" id="tours" data-tour-pages='{json.dumps(v4.HREF[lang])}'>
 <div class="tv-env"><div class="tv-in">
  <div class="tv-hero">
   <h1 class="tv-h1">{L['h1a']}<span>{x['hand']}</span></h1>
   <p class="tv-lead">{x['lead']}</p>
   <p class="tv-proof">{proof}</p>
  </div>
  <div class="tv-grid">
{cards}
  </div>
 </div></div>
</section>
{photos(lang)}
{request(lang)}
{message(lang)}
<script src="{btp.GH}tour-page.js" defer></script>
<script src="{GH}tours-page.js" defer></script>
"""


def bottom(lang):
    L, x = v4.T[lang], X[lang]
    why = "".join(f"<li><b>{h}</b><span>{p}</span></li>" for h, p in L["why"])
    faq = tp.fill("".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"]))
    return f"""<!-- Tours page ({lang}) bottom: why Marlon, Good to know. Words live here; look: tours-page.css (loaded by the top embed). Built by tools/build_tours_sunlit.py (Dec 14, 2026, Sunlit). -->
<section class="tvq t2q">
  <div class="tv-pc tvq-whybox">
   <h2 class="tvq-h">{L['why_h']}</h2>
   <p class="tvq-sub">{x['why_hand']}</p>
   <ul class="tvq-why">{why}</ul>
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
