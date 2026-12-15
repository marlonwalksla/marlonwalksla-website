#!/usr/bin/env python3
"""About (/about) and Sobre mí (/sobre-mi) on the Sunlit shell (Dec 14, 2026). Signature color: pink.
Five sections: cream hero bookend, story chapters on the linen (2-column scrapbook), Places + languages on a
Palm Green postcard, Meet Ernesto on a Soft Bougainvillea postcard, cream "Come walk with me" bookend.
Words are Marlon's (Dec 14 chat). Look = sunlit-core.css (pinned, tools/sunlit-core-sha.txt) + the small <style> below.
Writes tools/about-embeds/{en,es}.html (page embed) and {en,es}.head.html (page head code).
Run from the repo root:  python3 tools/build_about_sunlit.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "about-embeds"
SHA = (ROOT / "tools" / "sunlit-core-sha.txt").read_text().strip()
PAGE_CSS = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{SHA}/page-embeds/about-page.css"
CORE = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{SHA}/sunlit-core.css"
CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
WA = "https://wa.me/12692670410"
WA_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1s-.5-.1-.7.1-.8 1-1 1.2-.4.2-.7.1a8.2 8.2 0 0 1-2.4-1.5 9 9 0 0 1-1.7-2.1c-.2-.3 0-.5.1-.6l.5-.6.3-.5v-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1.1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.2 4.6c.7.3 1.3.5 1.7.6a4.2 4.2 0 0 0 1.9.1 3.2 3.2 0 0 0 2.1-1.5 2.6 2.6 0 0 0 .2-1.5c-.1-.1-.3-.2-.6-.3zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8zm8.4-18.2A11.8 11.8 0 0 0 1.8 17.8L.2 23.8l6.1-1.6A11.8 11.8 0 0 0 12 23.6 11.8 11.8 0 0 0 20.4 3.6z"/></svg>')
IMG = {
    "hero": (CDN + "6ad92ff02cbe8250c0b64f0d_bts-hollywood-sign-02.avif", 1440, 1440),
    "olvera": (CDN + "6ae4d7ffa01ffea16b716426_6ad93001bc01c3dd86fb3bd8_guest-olvera-street-and-avila-adobe-22.avif", 900, 675),
    "griffith": (CDN + "6b1ca03cfaaf7380cc267c74_hub-griffith-700.webp", 700, 467),
    "ernesto": (CDN + "6ae436f5cb91c1dbb4ea1298_Tour%20Guide%20541%20x%20800.avif", 541, 800),
}

STYLE = ""  # moved to page-embeds/about-page.css (loaded in the head)

T = {
 "en": dict(
  lang="en", comment="ABOUT /about (Spanish twin: /sobre-mi)",
  eyebrow="About MarlonWalksLA", h1="Hi, I'm Marlon. LA is my city.",
  lead="I was born a few minutes from where my free tour starts, grew up speaking Spanish at home, and today I lead travel agency groups, private LA tours, and free Downtown walks in English and Spanish, with my sidekick Ernesto.",
  rate="4.9 from 525+ guest reviews", stars="5 stars",
  b_free=("/#book", "Join a free tour"), b_priv=("/los-angeles-tours", "Private tours"), b_ag=("/travel-agency-group-tours", "For agencies"),
  hero_alt="Marlon with open arms above the Hollywood Sign, with Los Angeles spread out behind him", hero_cap="Above the Hollywood Sign",
  story_h="My story", story_hand="From South LA to the world, and back",
  ch=[
   ("Chapter 1", "The LA I grew up in", [
     "I'm from South LA, 15 minutes south of Downtown and about 3 miles from USC. In middle school I joined <a href=\"https://srla.org\" target=\"_blank\" rel=\"noopener\">Students Run LA</a>, a nonprofit that trains middle and high school students to run the LA Marathon. I ran it 4 times, from 6th to 9th grade.",
     "As a kid I spent 8 weeks at LACMA doing a different art project each week, and that's where I saw my first mummy. Next door at the La Brea Tar Pits I saw my first saber-toothed cat. Across the street is the Petersen Automotive Museum, and now I get to visit the Academy Museum too. Just north is The Grove, bright, shiny and fun, especially by the Farmers Market.",
     "I went to school in El Segundo, close to Manhattan Beach and Hermosa Beach. I used to work in Culver City, where the Baldwin Hills are a favorite, and I grew up going to Westfield Culver City on Slauson. I'm also a big FC Barcelona fan and a member of Penya Blaugrana Los Angeles in North Hollywood."]),
   ("Chapter 2", "How I caught the travel bug", [
     "I studied chemistry at Kalamazoo College in Michigan, and in the middle of it I spent 10 months in China: 6 months in Beijing and 4 months in Harbin (<span lang=\"zh\">大家好，我叫马龙！</span> D&agrave;ji&#257; h&#462;o, w&#466; ji&agrave;o M&#462; L&oacute;ng!). I explored more of China than I had of the US, and that started the bug. It also taught me that if I can make it in a culture that different, I can make it anywhere.",
     "I came back, graduated as a chemist, and went to Washington University in St. Louis for a second degree in chemical engineering. That's where I found entrepreneurship, and I finished a master's in engineering management.",
     "I met my fianc&eacute;e on the free tour, and she keeps the bug alive. Most recently we explored Zion, Red Rock Canyon in Las Vegas and the Grand Canyon West, and guides for those trips are coming soon."]),
   ("Chapter 3", "From startups to tour guide", [
     "I worked at Ordermark, a startup, which is how I know Alex Canter. His <a href=\"/guides/alex-canters-top-100-la-restaurants\">Top 100 LA restaurants</a> list is now one of my guides. Then I ran my own startup, DemiTool, working on personal and community wellness.",
     "When I came back to Los Angeles, I started guiding to meet people from all over the world. Guests have joined me from Spain, Argentina, Mexico, Chile, Peru, Germany, Italy, Portugal, Singapore, Canada and all over the US. They come to explore, have a good time and find the right places to go, and I work hard to get better at helping them do that."]),
   ("Chapter 4", "My mission", [
     "LA is huge, in size and in people, so there's something here for everyone. Knowing how to get around, where things are and what to do before you go makes a great time far more likely. Helping you have that great time is my mission.",
     "My goal is to make MarlonWalksLA the #1 tour agency in Los Angeles by the 2028 Olympics, and to keep building relationships with people in LA and around the world."]),
  ],
  olvera_alt="Free tour guests together in the Avila Adobe garden on Olvera Street", olvera_cap="Welcome to my city!",
  griffith_alt="Marlon and two guests smiling on the trail below Griffith Observatory", griffith_cap="On the trail to Griffith",
  places_h="Places worth seeing", places_hand="The parts I know, I'll show you",
  places=[("The ones everyone wants", "Santa Monica and Venice, Griffith Observatory, the Hollywood Sign and the Walk of Fame."),
          ("Easy and worth it", "Urban Light. Angels Point, for a beautiful picture of Downtown. Runyon Canyon, which I discovered this year: a nice hike up and down in a few hours.")],
  tag="Marlon's picks",
  places_end="There's a lot to do in this city. The parts I don't know, I'm happy to explore with you.",
  guides=("/guides", "Explore my LA Guides"),
  lang_h="Two languages, one city",
  langs=[("English", "Free tour at 12:30 PM, plus private and group tours."),
         ("Espa&ntilde;ol", "My first language at home. Free tour at 9:30 AM, and more than half my reviews are in Spanish.")],
  ern_h="Meet Ernesto", ern_hand="My pi&ntilde;ata sidekick",
  ern=["Ernesto is a pi&ntilde;ata donkey and the heart of every tour. He hides along the route as stickers, and guests compete to find the most.",
       "About a year and a half into guiding, I wanted a symbol for my tours. Every tour ended at Placita Olvera, and there I kept seeing a pi&ntilde;ata donkey. That donkey became Ernesto. At first I wanted to tell the story of the first donkey in Los Angeles, who became the elder Ernesto learns LA history from.",
       "Ernesto is the fun little guy who takes you around the city and shows you places. He's happy and colorful because that's who I am. I love that he's a pi&ntilde;ata: candy, treats, fireworks, confetti, joy and celebration. Ernesto is what LA raised in me to share with the world, and I hope every Ernesto I give away travels the world with people, starting with meeting them here in Los Angeles.",
       "It makes me smile seeing how much grown adults enjoy competing to find Ernesto, because we're all kids on the inside."],
  ern_alt="Ernesto, the pi&ntilde;ata donkey tour guide", ern_link=("/ernesto", "Play the Ernesto hunt"),
  end_h="Come walk with me", end_hand="See you in LA!",
  end_p="Free tours in English and Spanish, private tours with hotel pickup, and groups for travel agencies.",
  b_free2=("/#book", "Book a free tour"), wa="Message on WhatsApp",
 ),
 "es": dict(
  lang="es", comment="SOBRE MÍ /sobre-mi (English twin: /about)",
  eyebrow="Sobre MarlonWalksLA", h1="Hola, soy Marlon. LA es mi ciudad.",
  lead="Nac&iacute; a unos minutos de donde empieza mi free tour, crec&iacute; hablando espa&ntilde;ol en casa, y hoy gu&iacute;o grupos de agencias de viaje, tours privados por LA y caminatas gratis por el centro en espa&ntilde;ol e ingl&eacute;s, con mi compa&ntilde;ero Ernesto.",
  rate="4,9 en m&aacute;s de 525 rese&ntilde;as", stars="5 estrellas",
  b_free=("/es#book", "Reserva el free tour"), b_priv=("/excursiones-los-angeles", "Tours privados"), b_ag=("/tours-para-agencias-de-viaje", "Para agencias"),
  hero_alt="Marlon con los brazos abiertos arriba del letrero de Hollywood, con Los &Aacute;ngeles detr&aacute;s", hero_cap="Arriba del letrero de Hollywood",
  story_h="Mi historia", story_hand="Del sur de LA al mundo, y de regreso",
  ch=[
   ("Cap&iacute;tulo 1", "El LA donde crec&iacute;", [
     "Soy del sur de Los &Aacute;ngeles, a 15 minutos al sur del centro y a unas 3 millas de USC. En la secundaria me un&iacute; a <a href=\"https://srla.org\" target=\"_blank\" rel=\"noopener\">Students Run LA</a>, una organizaci&oacute;n sin fines de lucro que entrena a estudiantes de secundaria y preparatoria para correr el Marat&oacute;n de Los &Aacute;ngeles. Lo corr&iacute; 4 veces, de 6.&ordm; a 9.&ordm; grado.",
     "De ni&ntilde;o pas&eacute; 8 semanas en LACMA haciendo un proyecto de arte distinto cada semana, y ah&iacute; vi mi primera momia. Al lado, en La Brea Tar Pits, vi mi primer tigre dientes de sable. Cruzando la calle est&aacute; el Museo Automotriz Petersen, y ahora tambi&eacute;n puedo ir al Museo de la Academia. Un poco al norte est&aacute; The Grove, brillante, bonito y divertido, sobre todo junto al Farmers Market.",
     "Fui a la escuela en El Segundo, cerca de Manhattan Beach y Hermosa Beach. Trabaj&eacute; en Culver City, donde los Baldwin Hills son de mis favoritos, y crec&iacute; yendo a Westfield Culver City, en la Slauson. Tambi&eacute;n soy muy fan del FC Barcelona y miembro de la Penya Blaugrana Los Angeles en North Hollywood."]),
   ("Cap&iacute;tulo 2", "C&oacute;mo me picaron las ganas de viajar", [
     "Estudi&eacute; qu&iacute;mica en Kalamazoo College, en Michigan, y a la mitad pas&eacute; 10 meses en China: 6 meses en Beijing y 4 meses en Harbin (<span lang=\"zh\">大家好，我叫马龙！</span> D&agrave;ji&#257; h&#462;o, w&#466; ji&agrave;o M&#462; L&oacute;ng!). Explor&eacute; m&aacute;s de China que de Estados Unidos, y ah&iacute; empez&oacute; todo. Tambi&eacute;n aprend&iacute; que si puedo salir adelante en una cultura tan distinta, puedo salir adelante en cualquier lugar.",
     "Regres&eacute;, me gradu&eacute; de qu&iacute;mico y me fui a Washington University en St. Louis para una segunda carrera en ingenier&iacute;a qu&iacute;mica. Ah&iacute; descubr&iacute; el emprendimiento, y termin&eacute; una maestr&iacute;a en gesti&oacute;n de ingenier&iacute;a.",
     "A mi prometida la conoc&iacute; en el free tour, y ella mantiene vivas las ganas de viajar. Lo m&aacute;s reciente: exploramos Zion, Red Rock Canyon en Las Vegas y el Grand Canyon West, y pronto vienen gu&iacute;as de esos viajes."]),
   ("Cap&iacute;tulo 3", "De las startups a gu&iacute;a de turistas", [
     "Trabaj&eacute; en Ordermark, una startup, y as&iacute; conoc&iacute; a Alex Canter. Su lista de <a href=\"/guias/los-100-restaurantes-de-alex-canter\">los 100 mejores restaurantes de LA</a> ahora es una de mis gu&iacute;as. Despu&eacute;s tuve mi propia startup, DemiTool, enfocada en el bienestar personal y de la comunidad.",
     "Cuando regres&eacute; a Los &Aacute;ngeles, empec&eacute; a guiar para conocer gente de todo el mundo. Me han acompa&ntilde;ado viajeros de Espa&ntilde;a, Argentina, M&eacute;xico, Chile, Per&uacute;, Alemania, Italia, Portugal, Singapur, Canad&aacute; y todo Estados Unidos. Vienen a explorar, a pasarla bien y a encontrar los lugares correctos, y trabajo duro para ayudarles cada vez mejor."]),
   ("Cap&iacute;tulo 4", "Mi misi&oacute;n", [
     "LA es enorme, en tama&ntilde;o y en gente, as&iacute; que aqu&iacute; hay algo para todos. Saber c&oacute;mo moverte, d&oacute;nde est&aacute;n las cosas y qu&eacute; hacer antes de llegar hace mucho m&aacute;s probable que la pases incre&iacute;ble. Ayudarte a vivir eso es mi misi&oacute;n.",
     "Mi meta es que MarlonWalksLA sea la agencia de tours n&uacute;mero 1 de Los &Aacute;ngeles para los Juegos Ol&iacute;mpicos de 2028, y seguir construyendo relaciones con gente de LA y de todo el mundo."]),
  ],
  olvera_alt="Viajeros del free tour juntos en el jard&iacute;n del Avila Adobe, en la calle Olvera", olvera_cap="&iexcl;Bienvenidos a mi ciudad!",
  griffith_alt="Marlon y dos viajeros sonriendo en el sendero abajo del Observatorio Griffith", griffith_cap="Rumbo al Observatorio Griffith",
  places_h="Lugares que vale la pena ver", places_hand="Lo que conozco, te lo muestro",
  places=[("Los que todos quieren", "Santa M&oacute;nica y Venice, el Observatorio Griffith, el letrero de Hollywood y el Paseo de la Fama."),
          ("F&aacute;ciles y valen la pena", "Urban Light. Angels Point, para una foto preciosa del centro. Runyon Canyon, que descubr&iacute; este a&ntilde;o: una buena caminata de subida y bajada en unas horas.")],
  tag="Favoritos de Marlon",
  places_end="Hay mucho que hacer en esta ciudad. Lo que no conozco, con gusto lo exploramos juntos.",
  guides=("/guias", "Explora mis gu&iacute;as de LA"),
  lang_h="Dos idiomas, una ciudad",
  langs=[("Espa&ntilde;ol", "Mi primer idioma en casa. Free tour a las 9:30 AM, y m&aacute;s de la mitad de mis rese&ntilde;as est&aacute;n en espa&ntilde;ol."),
         ("English", "Free tour a las 12:30 PM, adem&aacute;s de tours privados y de grupo.")],
  ern_h="Conoce a Ernesto", ern_hand="Mi compa&ntilde;ero pi&ntilde;ata",
  ern=["Ernesto es un burro pi&ntilde;ata y el coraz&oacute;n de cada tour. Se esconde en el recorrido como sticker, y los viajeros compiten para encontrar m&aacute;s.",
       "M&aacute;s o menos al a&ntilde;o y medio de guiar, quise crear un s&iacute;mbolo para mis tours. Cada tour terminaba en la Placita Olvera, y ah&iacute; siempre ve&iacute;a un burro pi&ntilde;ata. Ese burro se convirti&oacute; en Ernesto. Al principio quer&iacute;a contar la historia del primer burro de Los &Aacute;ngeles, que se volvi&oacute; el sabio de quien Ernesto aprende la historia de LA.",
       "Ernesto es el personaje divertido que te lleva por la ciudad y te muestra lugares. Es alegre y colorido porque as&iacute; soy yo. Me encanta que sea una pi&ntilde;ata: dulces, sorpresas, fuegos artificiales, confeti, alegr&iacute;a y fiesta. Ernesto es lo que LA sembr&oacute; en m&iacute; para compartir con el mundo, y espero que cada Ernesto que regalo viaje por el mundo con la gente, empezando por conocerla aqu&iacute; en Los &Aacute;ngeles.",
       "Me hace sonre&iacute;r ver cu&aacute;nto disfrutan los adultos competir para encontrar a Ernesto, porque por dentro todos somos ni&ntilde;os."],
  ern_alt="Ernesto, el burro pi&ntilde;ata gu&iacute;a de turistas", ern_link=("/ernesto-es", "Juega a encontrar a Ernesto"),
  end_h="Ven a caminar conmigo", end_hand="&iexcl;Nos vemos en LA!",
  end_p="Free tours en espa&ntilde;ol e ingl&eacute;s, tours privados con recogida en tu hotel y grupos para agencias de viaje.",
  b_free2=("/es#book", "Reserva el free tour"), wa="Escr&iacute;beme por WhatsApp",
 ),
}


def img(key, alt, lazy=True, extra=""):
    u, w, h = IMG[key]
    load = 'loading="lazy" decoding="async"' if lazy else 'loading="eager" fetchpriority="high" decoding="async"'
    return f'<img width="{w}" height="{h}" src="{u}" alt="{alt}" {load}{extra}>'


def card(ch):
    lab, h, ps = ch
    body = "".join(f"<p>{p}</p>" for p in ps)
    return f'<article class="sl-card is-bar"><p class="ab-ch">{lab}</p><h3 class="sl-h3">{h}</h3>{body}</article>'


def build(k):
    t = T[k]
    ch = t["ch"]
    story = (card(ch[0])
             + f'<figure class="sl-frame" style="--rot:1.6deg">{img("olvera", t["olvera_alt"])}<figcaption>{t["olvera_cap"]}</figcaption></figure>'
             + card(ch[1]) + card(ch[2])
             + f'<figure class="sl-frame is-b">{img("griffith", t["griffith_alt"])}<figcaption>{t["griffith_cap"]}</figcaption></figure>'
             + card(ch[3]))
    places = "".join(f'<div class="sl-card"><span class="ab-tag">{t["tag"]}</span><h3 class="sl-h3">{h}</h3><p>{p}</p></div>' for h, p in t["places"])
    langs = "".join(f'<div class="sl-card"><span class="ab-tag is-blue">{"ES" if "Espa" in h else "EN"}</span><h3 class="sl-h3">{h}</h3><p>{p}</p></div>' for h, p in t["langs"])
    ern = "".join(f"<p>{p}</p>" for p in t["ern"])
    return f"""<!-- MARLONWALKSLA - {t['comment']}. Sunlit shell, signature pink. Built by tools/build_about_sunlit.py (Dec 14, 2026); sunlit-core.css @ {SHA[:7]} loads in the page head. -->
<div class="sl sl-about" data-sig="pink" lang="{t['lang']}">
 <section class="sl-surf sl-bookend ab-hero" aria-labelledby="ab-h1">
  <div class="sl-banner" aria-hidden="true"></div>
  <div class="sl-two">
   <div>
    <span class="sl-eyebrow">{t['eyebrow']}</span>
    <h1 class="sl-h1" id="ab-h1">{t['h1']}</h1>
    <p class="sl-lead">{t['lead']}</p>
    <p class="ab-rate"><span aria-label="{t['stars']}">&#9733;&#9733;&#9733;&#9733;&#9733;</span> {t['rate']}</p>
    <div class="sl-btns">
     <a class="sl-btn is-go" href="{t['b_free'][0]}">{t['b_free'][1]}</a>
     <a class="sl-btn is-soft to-private is-go" href="{t['b_priv'][0]}">{t['b_priv'][1]}</a>
     <a class="sl-btn is-soft to-agency is-go" href="{t['b_ag'][0]}">{t['b_ag'][1]}</a>
    </div>
   </div>
   <figure class="sl-frame" style="--rot:1.5deg">{img("hero", t["hero_alt"], lazy=False)}<figcaption>{t['hero_cap']}</figcaption></figure>
  </div>
 </section>

 <section class="sl-open" aria-labelledby="ab-story-h">
  <div class="ab-head"><h2 class="sl-h2" id="ab-story-h">{t['story_h']}</h2><p class="sl-hand">{t['story_hand']}</p></div>
  <div class="ab-story">{story}</div>
 </section>

 <section class="sl-surf sl-pc is-palm" aria-labelledby="ab-pl-h">
  <div class="ab-head"><h2 class="sl-h2" id="ab-pl-h">{t['places_h']}</h2><p class="sl-hand">{t['places_hand']}</p></div>
  <div class="sl-cols">{places}</div>
  <p class="sl-center ab-gap">{t['places_end']}</p>
  <div class="sl-btns" style="justify-content:center"><a class="sl-btn is-soft to-guides is-go" href="{t['guides'][0]}">{t['guides'][1]}</a></div>
  <div class="ab-head ab-gap"><h2 class="sl-h2">{t['lang_h']}</h2></div>
  <div class="sl-cols">{langs}</div>
 </section>

 <section class="sl-surf sl-pc is-blush" aria-labelledby="ab-ern-h">
  <div class="ab-ern">
   {img("ernesto", t["ern_alt"])}
   <div>
    <h2 class="sl-h2" id="ab-ern-h">{t['ern_h']}</h2>
    <p class="sl-hand" style="color:#8E4157">{t['ern_hand']}</p>
    {ern}
    <a class="sl-link" href="{t['ern_link'][0]}">{t['ern_link'][1]} &rarr;</a>
   </div>
  </div>
 </section>

 <section class="sl-surf sl-bookend ab-end" aria-labelledby="ab-end-h">
  <div class="sl-banner" aria-hidden="true"></div>
  <h2 class="sl-h2" id="ab-end-h">{t['end_h']}</h2>
  <p class="sl-hand">{t['end_hand']}</p>
  <p class="sl-lead">{t['end_p']}</p>
  <div class="sl-btns">
   <a class="sl-btn is-go" href="{t['b_free2'][0]}">{t['b_free2'][1]}</a>
   <a class="sl-btn is-wa" href="{WA}" target="_blank" rel="noopener">{WA_SVG}{t['wa']}</a>
   <a class="sl-btn is-soft to-private is-go" href="{t['b_priv'][0]}">{t['b_priv'][1]}</a>
   <a class="sl-btn is-soft to-agency is-go" href="{t['b_ag'][0]}">{t['b_ag'][1]}</a>
  </div>
 </section>
</div>
"""


def head(k):
    es = k == "es"
    return (f"<!-- Dec 14, 2026: Sunlit shell (sunlit-core.css @ {SHA[:7]}) and the EN/ES pair About <-> Sobre mi. Built by tools/build_about_sunlit.py. -->\n"
            f'<link rel="stylesheet" href="{CORE}">\n'
            f'<link rel="stylesheet" href="{PAGE_CSS}">\n'
            '<link rel="alternate" hreflang="en" href="https://www.marlonwalksla.com/about" />\n'
            '<link rel="alternate" hreflang="es" href="https://www.marlonwalksla.com/sobre-mi" />\n'
            '<link rel="alternate" hreflang="x-default" href="https://www.marlonwalksla.com/about" />\n'
            + ("<script>document.documentElement.setAttribute('lang','es');</script>\n" if es else ""))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for k in T:
        (OUT / f"{k}.html").write_text(build(k))
        (OUT / f"{k}.head.html").write_text(head(k))
        print(k, len(build(k)), "bytes")
