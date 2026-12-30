#!/usr/bin/env python3
"""Los Angeles Tours (/los-angeles-tours) and Excursiones (/excursiones-los-angeles) on the Sunlit shell (Dec 14, 2026).
Reuses the words in tools/build_tours_v4.py (T, IMG, HREF) and only changes the layout around them:
cream hero bookend -> private tour cards to compare (time, pickup, good for, included, price per person) ->
one request form with a "Which tour?" list (same form, look and script as the tour pages) ->
free tour strip (sky, blue pillar) -> why Marlon (gold hub postcard) -> photos on the linen -> Good to know (cream bookend).
Look = page-embeds/tours-page.css + tours-page.js pinned to tools/tours-assets-sha.txt. Writes tools/tours-embeds/<slug>.{top,bottom}.html.
Run from the repo root:  python3 tools/build_tours_sunlit.py
"""
import io, json, sys, urllib.request
from pathlib import Path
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
 "en": dict(sec_h="Compare and pick your tour", sec_hand="Every tour is private, just your group",
            lead="Pick a tour, tell Marlon your day, and he writes back to confirm it. No payment now.",
            free_s="9:30 AM in Spanish, 12:30 PM in English &middot; tip-based &middot; pick a date in the calendar",
            why_hand="Just relax. I'll get you there.", faq_h="Good to know",
            rows=("Length", "Start", "Good for", "Included"), choose="Choose this tour", plan="See the full plan",
            form_h="Request your private tour", which="Which tour?",
            big="5 or more people?"),
 "es": dict(sec_h="Compara y elige tu tour", sec_hand="Cada tour es privado, solo para tu grupo",
            lead="Elige un tour, dile a Marlon qu&eacute; d&iacute;a vienes y te escribe para confirmarlo. No pagas nada ahora.",
            free_b="Free tour por el centro de LA",
            free_s="9:30 AM en espa&ntilde;ol, 12:30 PM en ingl&eacute;s &middot; a propinas &middot; elige la fecha en el calendario",
            why_hand="T&uacute; rel&aacute;jate. Yo te llevo.", faq_h="Bueno saberlo",
            rows=("Duraci&oacute;n", "Inicio", "Ideal para", "Incluye"), choose="Elegir este tour", plan="Ver el plan completo",
            form_h="Pide tu tour privado", which="&iquest;Qu&eacute; tour?",
            big="&iquest;Son 5 o m&aacute;s?"),
}
# The same four facts for every tour, in the same order, so guests can compare (Dec 30). Order = X rows.
FACTS = {
 "sunset": {"en": ("About 4 hours", "Hotel pickup, timed for the sunset", "Friends and families who like a walk", "Guide, driving and parking"),
            "es": ("Unas 4 horas", "Te recogemos en tu hotel, a la hora del atardecer", "Amigos y familias a quienes les gusta caminar", "Gu&iacute;a, auto y estacionamiento")},
 "date": {"en": ("About 3 hours", "Hotel pickup, from 6 PM", "Couples and double dates", "Guide, driving, parking and photos"),
          "es": ("Unas 3 horas", "Te recogemos en tu hotel, desde las 6 PM", "Parejas y citas dobles", "Gu&iacute;a, auto, estacionamiento y fotos")},
 "walk": {"en": ("About 4 hours", "Meet in Santa Monica, 1 PM in winter", "Beach lovers, easy flat walk", "Guide and instant photos"),
          "es": ("Unas 4 horas", "Nos vemos en Santa Monica, 1 PM en invierno", "Quienes aman la playa, camino plano", "Gu&iacute;a y fotos instant&aacute;neas")},
 "build": {"en": ("You pick the hours", "Hotel pickup", "Birthdays, families and big plans", "Guide, driving and parking"),
           "es": ("T&uacute; eliges las horas", "Te recogemos en tu hotel", "Cumplea&ntilde;os, familias y planes grandes", "Gu&iacute;a, auto y estacionamiento")},
}
PKEY = {"sunset": "sunset", "date": "date", "beach": "walk", "build": "build"}
LABEL = {"sunset": "Sunset Hike", "date": "Date Night", "walk": "Beach Walk", "build": "Build your own day"}  # what Marlon sees in the request


def card(c, L, rot):
    lang, x, k = L["lang"], X[L["lang"]], PKEY[c["k"]]
    u = v4.IMG[c["k"]]
    rows = "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in zip(x["rows"], FACTS[k][lang]))
    plan = f'<a class="tv-plan" href="{v4.HREF[lang][c["k"]]}" aria-label="{x["plan"]}: {c["name"]}">{x["plan"]} &rarr;</a>' if c["k"] in v4.HREF[lang] else ""
    return f"""<article class="tv-card" id="tour-{c['k']}">
  <p class="tv-area">{c['area']}</p>
  <figure class="tv-ph" style="--rot:{rot}"><img {wh(u)}src="{u}" alt="{c['alt']}" loading="lazy" decoding="async"></figure>
  <div class="tv-body">
   <h3 class="tv-name">{c['name']}</h3>
   <p class="tv-place">{c['place']}</p>
   <dl class="tv-cmp">{rows}</dl>
   <div class="tv-foot">
    {tp.block(k, lang, "tv")}
    <a class="tv-btn" href="#tq-book" data-pick-tour="{LABEL[k]}" aria-label="{x['choose']}: {c['name']}">{x['choose']}</a>
    {plan}
   </div>
  </div>
</article>"""


def request(lang):
    """The tour pages' request form, with a list of the four tours on top."""
    L, x = v4.T[lang], X[lang]
    opts = "".join(f'<option value="{LABEL[PKEY[c["k"]]]}"{tp.data(PKEY[c["k"]])}>{c["name"]}</option>' for c in L["cards"])
    f = btp.request_form("sunset", lang).replace(btp.TOURS["sunset"][lang]["ask"], x["form_h"])
    f = f.replace(f' data-tour="Sunset Hike"{tp.data("sunset")}', "", 1)
    first = f"    <label>{btp.FORM[lang]['date']}"
    assert f.count(first) == 1 and "data-tour=" not in f
    f = f.replace(first, f'    <label class="is-wide">{x["which"]}<select name="Which tour">{opts}</select></label>\n' + first)
    pair = {a: "/" + b for a, b in SLUG.items()}
    return f"""<section class="tq tq-only" id="tour" data-en="{pair['en']}" data-es="{pair['es']}">
 <div class="tq-book" id="tq-book">
   {f}
   <p class="tq-wa">{x['big']} <a href="{WA}?text={L['bigmsg'].replace(' ', '%20')}" target="_blank" rel="noopener">{L['big_a']} &rarr;</a></p>
 </div>
</section>"""


def top(lang):
    L, x = v4.T[lang], X[lang]
    cards = "\n".join(card(c, L, r) for c, r in zip(L["cards"], ["1.5deg", "-2deg", "2deg", "-1.5deg"]))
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
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in L["faq"])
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
