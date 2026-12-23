"""RETIRED Dec 9, 2026 (text-move step 2): Home and /es no longer use a <noscript> copy. Every section is real text in its
Webflow embed (tools/build_home_text.py). Kept for reference only; do not paste its output.

Nov 25, 2026: crawler text (<noscript>) for the new Home and /es (two paths, packages, FAQ).
Run: python3 tools/build_home_crawler.py  ->  tools/crawler-text/home.html and home-es.html
Paste each into that page's footer code in Webflow, replacing the old <noscript> block (keep the scripts above it)."""
import html, io, contextlib, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
with contextlib.redirect_stdout(io.StringIO()):
    import make_home_draft as D          # also rebuilds the section files (same output)
from home_faq import FAQ, TXT

def t(x):  # section strings hold HTML entities and <mark> tags
    return html.escape(html.unescape(re.sub(r"<[^>]+>", "", x)), quote=False)

COPY = {
 "en": dict(h1="Explore Los Angeles with Marlon & Ernesto!", lead="Free walking tours and private tours in Los Angeles, for solo travelers, couples, friends, and families. 4.9 stars from 525+ reviews, 7,000+ travelers.",
   free_h="Free walking tour of Historic Downtown LA",
   free=["Come walk LA's historic downtown. Start at Bunker Hill, home of LA's arts buildings, then walk backwards in time to Placita Olvera, where the Spanish and Mexican pueblo began.",
         "For first-timers and history lovers. English tour at 12:30 PM and Spanish tour at 9:30 AM. Meet at Walt Disney Concert Hall, 111 S Grand Ave. Free to book, tip what feels right at the end. About 2.5 hours on foot.",
         "Stops: Walt Disney Concert Hall, The Broad, Angels Flight, Grand Central Market, Bradbury Building, City Hall, Placita Olvera."],
   free_links='<a href="/#book">Book the free walking tour</a> · <a href="/es#book">Free tour en español</a>',
   rev_h="Reviews", rev="525 reviews across Google, Civitatis, GuruWalk, FreeTour.com and Viator, 4.9 average, 295 in Spanish. Google: 329 reviews, 4.95.",
   map_h="Not sure what to do in LA?", map='Let Ernesto show you. Free LA guides for LA Tourist must-sees (12 must-see places), Photo Spots and local food across the city. <a href="/guides">View guides</a>',
   meet_h="Meet your local guide", meet="I was born a few minutes from where my free tour starts, and I grew up speaking Spanish at home. Today I guide walks around Los Angeles in English and Spanish, with my sidekick Ernesto.",
   meet_links='<a href="/about">About Marlon</a> · <a href="/history">LA history stories</a>',
   ig_h="Capturing moments in LA", ig='Photos from our tours and from my own adventures around the city. <a href="https://www.instagram.com/marlonwalksla/">@marlonwalksla on Instagram</a>'),
 "es": dict(h1="Explora Los Ángeles ¡con Marlon y Ernesto!", lead="Free tours y excursiones privadas en Los Ángeles, para viajeros solos, parejas, amigos y familias. Free tour en español o inglés. 4,9 estrellas en 525+ reseñas, 7,000+ viajeros.",
   free_h="Free tour a pie por el centro histórico de Los Ángeles",
   free=["Ven a caminar por el centro histórico de LA. Empezamos en Bunker Hill, donde están los edificios de las artes de LA, y retrocedemos en el tiempo hasta la Placita Olvera, donde nació el pueblo español y mexicano.",
         "Para primerizos y amantes de la historia. Tour en español a las 9:30 AM y en inglés a las 12:30 PM. Punto de encuentro: Walt Disney Concert Hall, 111 S Grand Ave. Reserva gratis y deja la propina que quieras al final. Unas 2,5 horas a pie.",
         "Paradas: Walt Disney Concert Hall, The Broad, Angels Flight, Grand Central Market, Bradbury Building, City Hall, Placita Olvera."],
   free_links='<a href="/es#book">Reserva el free tour</a> · <a href="/#book">Free tour in English</a>',
   rev_h="Reseñas", rev="525 reseñas en Google, Civitatis, GuruWalk, FreeTour.com y Viator, promedio de 4,9; 295 en español. Google: 329 reseñas, 4,95.",
   map_h="¿No sabes qué hacer en LA?", map='Deja que Ernesto te guíe. Guías gratis de Turista en LA (12 lugares imperdibles), Lugares para Fotos y comida local por toda la ciudad. <a href="/guias">Ver guías</a>',
   meet_h="Conoce a tu guía local", meet="Nací a pocos minutos de donde empieza mi free tour y crecí hablando español en casa. Hoy guío caminatas por Los Ángeles en español y en inglés, con mi compañero Ernesto.",
   meet_links='<a href="/about">Sobre Marlon</a> · <a href="/historia-de-los-angeles">Historia de LA</a>',
   ig_h="Capturando momentos en LA", ig='Fotos de nuestros tours y de mis aventuras por la ciudad. <a href="https://www.instagram.com/marlonwalksla/">@marlonwalksla en Instagram</a>'),
}

def build(lang):
    c, P = COPY[lang], D.PK[lang]
    o = ["<noscript>", "<!-- Crawler text. Built by tools/build_home_crawler.py (Nov 25, 2026 Home). Only shown when JavaScript is off. -->",
         '<div class="mw-crawler-text">', "<h1>%s</h1>" % c["h1"], "<p>%s</p>" % c["lead"], "<h2>%s</h2>" % c["free_h"]]
    o += ["<p>%s</p>" % p for p in c["free"]] + ["<p>%s</p>" % c["free_links"], "<h2>%s</h2>" % c["rev_h"], "<p>%s</p>" % c["rev"],
          "<h2>%s</h2>" % t(P["title"]), "<p>%s %s</p>" % (t(P["sub"]) + ".", t(P["line"]))]
    for card in P["cards"]:
        o += ["<h3>%s: %s</h3>" % (t(card["name"]), t(card["place"])), '<p>%s%s <a href="%s">%s</a></p>' % (t(card["line"]), (" " + t(card["price"]) + ".") if card["price"] else "", card["href"], t(card["btn"]))]
    o += ["<h2>%s</h2>" % c["map_h"], "<p>%s</p>" % c["map"], "<h2>%s</h2>" % c["meet_h"], "<p>%s</p>" % c["meet"], "<p>%s</p>" % c["meet_links"],
          "<h2>%s</h2>" % c["ig_h"], "<p>%s</p>" % c["ig"], "<h2>%s</h2>" % TXT[lang]["title"]]
    for q, a in FAQ[lang]:
        o += ["<h3>%s</h3>" % html.escape(q, quote=False), "<p>%s</p>" % html.escape(a, quote=False)]
    o += ['<p>%s <a href="https://wa.me/12692670410">%s</a></p>' % (TXT[lang]["more"], TXT[lang]["msg"]), "</div>", "</noscript>"]
    return "\n".join(o)

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "crawler-text")
    for lang, name in (("en", "home.html"), ("es", "home-es.html")):
        open(os.path.join(out, name), "w", encoding="utf-8").write(build(lang) + "\n")
        print(name, len(build(lang)))
