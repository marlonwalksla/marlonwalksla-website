#!/usr/bin/env python3
"""Ernesto Challenge (/ernesto, /ernesto-es) on the Sunlit shell (Dec 15, 2026, Wave 3).
The embed holds only the words (static HTML, no emoji, no inline script). Look: page-embeds/ernesto-game.css,
scoring: page-embeds/ernesto-game.js, both pinned in the page head to tools/sunlit-core-sha.txt.
Same game as before (find Ernesto, 5 trivia questions, missions, secret IG mission, 3 prizes at 5/15/50 pts).
Changes: "Polaroid" is now "instant photo"; the 5-point prize opens the LA Guides (the LA Map is retired).
Writes tools/ernesto-embeds/{en,es}.html and {en,es}.head.html.  Run: python3 tools/build_ernesto_sunlit.py"""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "ernesto-embeds"
SHA = (ROOT / "tools" / "sunlit-core-sha.txt").read_text().strip()
GH = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{SHA}/"
BADGE = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6ae4300b0f4f05b22191d298_Circle%20Full.avif"
WA = "https://wa.me/12692670410?text=Hola%20MarlonWalksLA!"
IG = "https://www.instagram.com/marlonwalksla"
Q = [("1781", ["1781", "1821", "1850"]), ("1818", ["1795", "1818", "1842"]), ("1893", ["1865", "1880", "1893"]),
     ("1901", ["1888", "1895", "1901"]), ("1928", ["1928", "1935", "1945"])]
T = {
 "en": dict(h1="Ernesto Challenge", hand="Play along on the free tour", alt="Ernesto the piñata donkey", pts="PTS",
   find="Find Ernesto", spotted="Ernestos spotted", minus="One less", plus="One more",
   trivia="History trivia", qs=["What year was LA founded?", "What year was the Avila Adobe built?", "What year did the Bradbury Building open?",
                                "What year did Angels Flight open?", "What year was LA City Hall dedicated?"],
   missions="Tour missions", wa="Send a WhatsApp", open_app="Open app", local="Support any local business", selfie="Selfie with Marlon",
   rita="Buy from <strong>Rita's Jewelry</strong>", ig="Follow on IG", secret="Secret mission found!", tag="Tag us in an Instagram story",
   prizes="Tour unlocks and prizes", prizes_hand="Points add up as you go", guides="LA Guides", guides_href="/guides",
   sticker="Win a free Ernesto sticker!", photo="Win a free instant photo!", locked="Locked", total="Total points"),
 "es": dict(h1="Desafío Ernesto", hand="Juega durante el free tour", alt="Ernesto, el burrito piñata", pts="PTS",
   find="Encuentra a Ernesto", spotted="Ernestos encontrados", minus="Uno menos", plus="Uno más",
   trivia="Trivia histórica", qs=["¿En qué año se fundó Los Ángeles?", "¿En qué año se construyó el Ávila Adobe?", "¿En qué año abrió el Edificio Bradbury?",
                                  "¿En qué año comenzó a operar Angels Flight?", "¿En qué año se inauguró el Ayuntamiento de LA?"],
   missions="Misiones del tour", wa="Envía un WhatsApp", open_app="Abrir app", local="Apoya un negocio local", selfie="Selfie con Marlon",
   rita="Compra en <strong>Rita's Jewelry</strong>", ig="Sígueme en IG", secret="¡Misión secreta descubierta!", tag="¡Etiquétame en una historia de Instagram!",
   prizes="Premios del tour", prizes_hand="Los puntos se suman en el camino", guides="Guías de LA", guides_href="/guias",
   sticker="¡Sticker gratis de Ernesto!", photo="¡Foto instantánea gratis!", locked="Bloqueado", total="Puntos en total"),
}


def task(text, p, extra=""):
    return (f'<label class="eg-task"><input type="checkbox" data-points="{p}"{extra}><span class="eg-box" aria-hidden="true"></span>'
            f'<span class="eg-task-t">{text}</span><span class="eg-pts">{p} {"pt" if p == 1 else "pts"}</span></label>')


def sec(cls, sid, title, tally_id, body):
    return (f'<section class="eg-sec {cls}" id="{sid}"><h2 class="eg-h2"><button type="button" class="eg-head" aria-expanded="true" aria-controls="{sid}-b">'
            f'<span class="eg-ht">{title}</span><span class="eg-tally" id="{tally_id}">0 pts</span><span class="eg-chev" aria-hidden="true"></span></button></h2>'
            f'<div class="eg-body" id="{sid}-b">{body}</div></section>')


def build(k):
    t = T[k]
    find = (f'<div class="eg-count"><label for="eg-count">{t["spotted"]}</label><div class="eg-ctrl">'
            f'<button type="button" data-step="-1" aria-label="{t["minus"]}">&minus;</button>'
            f'<input type="number" id="eg-count" value="0" min="0" inputmode="numeric">'
            f'<button type="button" data-step="1" aria-label="{t["plus"]}">+</button></div></div>')
    trivia = "".join(
        f'<div class="eg-q" data-answer="{a}" data-points="2"><div class="eg-q-top"><h3>{q}</h3><span class="eg-pts">2 pts</span></div>'
        f'<div class="eg-opts">{"".join(f"<button type=\"button\">{o}</button>" for o in opts)}</div>'
        f'<p class="eg-status" aria-live="polite">{t["locked"]}</p></div>'
        for q, (a, opts) in zip(t["qs"], Q))
    miss = (task(f'{t["wa"]} <a href="{WA}" target="_blank" rel="noopener">{t["open_app"]}</a>', 1)
            + task(t["local"], 2) + task(t["selfie"], 2) + task(t["rita"], 3)
            + task(f'{t["ig"]} <a href="{IG}" target="_blank" rel="noopener">@MarlonWalksLA</a>', 3, ' id="eg-ig"')
            + f'<div class="eg-secret" id="eg-secret" hidden><p>{t["secret"]}</p>{task(t["tag"], 3)}</div>')
    prize = lambda goal, title, claim, big="": (
        f'<div class="eg-prize{big}" data-goal="{goal}"><div class="eg-goal"><b>{goal}</b><span>{t["pts"]}</span></div>'
        f'<h3>{title}</h3>{claim}</div>')
    prizes = (prize(5, t["guides"], f'<a class="eg-claim is-locked" href="{t["guides_href"]}" aria-disabled="true" tabindex="-1">{t["locked"]}</a>')
              + prize(15, t["sticker"], f'<span class="eg-claim">{t["locked"]}</span>')
              + prize(50, t["photo"], f'<span class="eg-claim">{t["locked"]}</span>', " is-big"))
    return f"""<!-- Ernesto Challenge ({k}). Static Sunlit page. Built by tools/build_ernesto_sunlit.py (Dec 15, 2026). Look: ernesto-game.css, scoring: ernesto-game.js (page head). -->
<div class="eg" lang="{k}">
 <div class="eg-top"><img src="{BADGE}" alt="{t['alt']}" width="84" height="84" fetchpriority="high">
  <div class="eg-title"><h1>{t['h1']}</h1><p>{t['hand']}</p></div>
  <div class="eg-score" aria-live="polite"><b id="eg-total">0</b><span>{t['pts']}</span><span class="sl-sr" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">{t['total']}</span></div></div>
 {sec("is-find", "eg-find", t["find"], "eg-t-find", find)}
 {sec("is-trivia", "eg-trivia", t["trivia"], "eg-t-trivia", trivia)}
 {sec("is-missions", "eg-missions", t["missions"], "eg-t-missions", miss)}
 <div class="eg-divider"><h2>{t['prizes']}</h2><p>{t['prizes_hand']}</p></div>
 {prizes}
</div>
"""


def head(k):
    return (f"<!-- Dec 8, 2026: Ernesto EN + ES pair. Dec 15, 2026 (Sunlit Wave 3): look and scoring from the repo, pinned (tools/build_ernesto_sunlit.py). -->\n"
            '<link rel="alternate" hreflang="en" href="https://www.marlonwalksla.com/ernesto" />\n'
            '<link rel="alternate" hreflang="es" href="https://www.marlonwalksla.com/ernesto-es" />\n'
            '<link rel="alternate" hreflang="x-default" href="https://www.marlonwalksla.com/ernesto" />\n'
            f'<link rel="stylesheet" href="{GH}sunlit-core.css" />\n<link rel="stylesheet" href="{GH}page-embeds/ernesto-game.css" />\n'
            f'<script src="{GH}page-embeds/ernesto-game.js" defer></script>\n')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for k in T:
        (OUT / f"{k}.html").write_text(build(k)); (OUT / f"{k}.head.html").write_text(head(k)); print(k, len(build(k)))
