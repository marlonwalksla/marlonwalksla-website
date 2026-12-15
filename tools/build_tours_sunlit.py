#!/usr/bin/env python3
"""Los Angeles Tours (/los-angeles-tours) and Excursiones (/excursiones-los-angeles) on the Sunlit shell (Dec 14, 2026).
Reuses the words in tools/build_tours_v4.py (T, IMG, HREF) and only changes the layout around them:
cream hero bookend -> agencies strip (peach, orange pillar) -> private tour cards on the linen (green pillar) ->
free tour strip (sky, blue pillar) -> why Marlon (gold hub postcard) -> photos on the linen -> Good to know (cream bookend).
Look = page-embeds/tours-page.css + tours-page.js pinned to tools/tours-assets-sha.txt. Writes tools/tours-embeds/<slug>.{top,bottom}.html.
Run from the repo root:  python3 tools/build_tours_sunlit.py
"""
import io, json, sys, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_tours_v4 as v4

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
 "en": dict(ag_b="Travel agency or tour operator?", ag_s="I guide your groups in English or Spanish, from airport pickup to hotel drop-off.",
            ag_href="/travel-agency-group-tours", ag_btn="For agencies",
            sec_h="Pick your private tour", sec_hand="I pick you up at your hotel",
            free_s="9:30 AM in Spanish, 12:30 PM in English &middot; tip-based &middot; pick a date in the calendar",
            why_hand="Just relax. I'll get you there.", faq_h="Good to know"),
 "es": dict(ag_b="&iquest;Agencia de viajes u operador?", ag_s="Gu&iacute;o a tus grupos en espa&ntilde;ol o ingl&eacute;s, de la recogida en el aeropuerto a la llegada al hotel.",
            ag_href="/tours-para-agencias-de-viaje", ag_btn="Para agencias",
            sec_h="Elige tu tour privado", sec_hand="Te recojo en tu hotel",
            free_b="Free tour por el centro de LA",
            free_s="9:30 AM en espa&ntilde;ol, 12:30 PM en ingl&eacute;s &middot; a propinas &middot; elige la fecha en el calendario",
            why_hand="T&uacute; rel&aacute;jate. Yo te llevo.", faq_h="Bueno saberlo"),
}


def card(c, L, rot):
    lang = L["lang"]
    price = (f'<p class="tv-price">{c["price"]} <small>{c.get("per", L["per"])}</small></p>' if c["price"]
             else f'<p class="tv-price is-ask">{L["build_price"]}</p>')
    fit = f'<p class="tv-fit"><b>{L["perfect"]}</b> {c["fit"]}</p>' if c.get("fit") else ""
    if c["k"] in v4.HREF[lang]:
        btn = f'<a class="tv-btn" href="{v4.HREF[lang][c["k"]]}">{L["book"]} &rarr;</a>'
    else:
        msg = L["buildmsg"].replace("&iacute;", "%C3%AD").replace(" ", "%20")
        btn = f'<a class="tv-btn is-wa" href="{WA}?text={msg}" target="_blank" rel="noopener">{L["build_btn"]} &rarr;</a>'
    u = v4.IMG[c["k"]]
    return f"""<article class="tv-card" id="tour-{c['k']}">
  <p class="tv-area">{c['area']}</p>
  <figure class="tv-ph" style="--rot:{rot}"><img {wh(u)}src="{u}" alt="{c['alt']}" loading="lazy" decoding="async"></figure>
  <div class="tv-body">
   <h3 class="tv-name">{c['name']}</h3>
   <p class="tv-place">{c['place']}</p>
   {price}
   <p class="tv-facts">{c['facts']}</p>
   {fit}
   <p class="tv-text">{c['text']}</p>
   <figure class="tv-q"><blockquote>{c['q']}</blockquote><figcaption><span>&#9733;&#9733;&#9733;&#9733;&#9733;</span>{c['qby']}</figcaption></figure>
   <div class="tv-foot">{btn}</div>
  </div>
</article>"""


def top(lang):
    L, x = v4.T[lang], X[lang]
    cards = "\n".join(card(c, L, r) for c, r in zip(L["cards"], ["1.5deg", "-2deg", "2deg", "-1.5deg"]))
    proof = L["proof"].replace("&#9733;", "<b>&#9733;</b>", 1)
    big = f'<p class="tv-big">{L["big"]} <a href="{WA}?text={L["bigmsg"].replace(" ", "%20")}" target="_blank" rel="noopener">{L["big_a"]} &rarr;</a></p>'
    return f"""<!-- Tours page ({lang}) top: hero, agencies, private tours, free tour. Words live here; look and script: page-embeds/tours-page.css/.js @ {SHA[:7]}. Built by tools/build_tours_sunlit.py (Dec 14, 2026, Sunlit). -->
<link rel="stylesheet" href="{GH}tours-page.css">
<section class="tv" id="tours" data-tour-pages='{json.dumps(v4.HREF[lang])}'>
 <div class="tv-env"><div class="tv-in">
  <div class="tv-hero">
   <h1 class="tv-h1">{L['h1a']}<span>{L['h1b']}</span></h1>
   <p class="tv-lead">{L['lead']}</p>
   <p class="tv-proof">{proof}</p>
  </div>
  <div class="tv-pc tv-ag"><div><b>{x['ag_b']}</b><span>{x['ag_s']}</span></div><a class="tv-pill to-agency" href="{x['ag_href']}">{x['ag_btn']} &rarr;</a></div>
  <div class="tv-sec-h"><h2>{x['sec_h']}</h2><p>{x['sec_hand']}</p></div>
  <div class="tv-grid">
{cards}
  </div>
  <div class="tv-pc tv-free"><div><b>{x.get('free_b', L['free_b'])}</b><span>{x['free_s']}</span></div><a class="tv-pill to-free" href="{L['free']}">{L['free_btn']} &rarr;</a></div>
  {big}
 </div></div>
</section>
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
