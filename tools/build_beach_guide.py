#!/usr/bin/env python3
"""Santa Monica to Venice Beach guide, EN + ES, from one set of facts (Marlon's guide standard, Jan 1, 2027):
  guide-{l}.html   one letter sheet, front and back (text beside the map, like the Zion park guide Marlon sent), printed to PDF by render in build_beach_guide.js (real, selectable text)
  story-{l}.html   1080 x 1920 picture for WhatsApp and Stories
  *.md, *.json     the same facts for AI tools
Names, parking and short lines come from build_tour_pages.TOURS, the map from build_beach_map.
Run: build_beach_guide.py <tiles.pkl> <workdir with fonts/> <outdir>, then node build_beach_guide.js <workdir> <outdir>.
Missing photos show a drawing, so add one in PHOTO when Marlon sends it (skate park, sign, Muscle Beach)."""
import json, sys
from pathlib import Path
import build_beach_map as m
import tour_prices as tp
from build_tour_pages import TOURS, ROOT, PICK as PK, MILES, STOP_GEO as tp_geo

CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
IMG = (ROOT / "page-embeds/place-img").as_uri() + "/"
PHOTO = {1: IMG + "santa-monica-05.webp", 2: IMG + "santa-monica-07.webp", 3: CDN + "6b1c590c28308179791bc38f_marlon-santa-monica-pier-square.webp", 4: IMG + "venice-beach-01.webp", 8: IMG + "venice-canals-04.webp"}
DRAW = {5: '<path d="M14 62q0 30 30 30h42q30 0 30-30" /><path d="M40 42h50" stroke-width="8"/><circle cx="50" cy="54" r="5"/><circle cx="80" cy="54" r="5"/>',
        6: '<path d="M16 24v76M114 24v76M16 38q49 16 98 0"/><text x="65" y="72" text-anchor="middle" stroke="none" fill="#3A4148" style="font:400 27px Lilita One;letter-spacing:2px">VENICE</text>',
        7: '<path d="M30 62h70" stroke-width="7"/><path d="M34 40v44M22 48v28M96 40v44M108 48v28" stroke-width="9"/>'}
WEB, PHONE, WA = "marlonwalksla.com", "+1 (269) 267-0410", "https://wa.me/12692670410"
PICK = dict(name=PK["name"], address=f"{PK['street']}, Venice, CA {PK['zip']}", plus_code="XGVC+6C Venice, Los Angeles, CA", phone=PK["phone"], order=PK["order"], lat=33.993058, lon=-118.4789696)
T = {"en": dict(title='Santa Monica and Venice Beach', sub='A 3-mile self-guided walking tour with Marlon and Ernesto.', dist="<b>About 3 miles</b> (5 km) from the Pier to the canals. All 8 places: 3.8 miles (6.1 km). Flat, and you can skip any stop.",
        h_dist="The walk", h_go="Getting there", bring="Bring comfy shoes, water and a layer for the ocean breeze.", short='<b>Walk:</b> about 3 mi / 5 km to Venice', title2="Santa Monica<br>and Venice Beach", credit="Map: © OpenStreetMap, Overture Maps", alt_e="Ernesto the piñata donkey giving a thumbs up on the Santa Monica Pier", h_metro="By Metro", metro='<b>Metro:</b> Downtown Santa Monica (E Line)', back='<b>Bus back:</b> Big Blue Bus Line 1 (Venice to Santa Monica)', h_park="Where to park",
        p2="What you're looking for", p2s="The eight places, in order", at="mi", start="Start", pick="Ernesto's Pick", pick_w='Peruvian food on the boardwalk. Try the Spicy Tuna Bowl or the Lomo Bowl (beef).', pick_s="Eat there or pick up", pick_h="Check today's hours first.",
        p3="Explore it with a guide", p3p="Marlon shows you the way, tells you the stories and takes your photos with an instant camera. Ernesto, his piñata donkey, comes along too.", price=f"From ${tp.RATE} an hour", price_s="For your whole group, up to 4 people", tours="Private tours",
        list=[("Santa Monica and Venice Beach", "On foot, 2 hours or more"), ("Hollywood Sign and Sunset Hike", "4 hours, Marlon drives"), ("Date Night in Beverly Hills", "3 hours, Marlon drives"), ("LA in a Day", "8 hours, Marlon drives")],
        cta="Message Marlon on WhatsApp", ctas="Send your date, how many people and what you want to see. In English or Spanish.", msg="Hi Marlon! I have your beach guide. I'd like to explore Santa Monica and Venice Beach.", foot="Private tours", wa="WhatsApp", check="Hours and prices change. Check before you go.", made="January 2027",
        alt_m="Marlon on the Santa Monica Pier", alt_g="Marlon with a group on Venice Beach at sunset"),
     "es": dict(title='Santa Monica y Venice Beach', sub='Una caminata autoguiada de 3 millas con Marlon y Ernesto.', dist="<b>Unas 3 millas</b> (5 km) del muelle a los canales. Los 8 lugares: 3.8 millas (6.1 km). Es plano, y puedes saltarte paradas.",
        h_dist="El camino", h_go="Cómo llegar", bring="Trae zapatos cómodos, agua y algo para el viento del mar.", short='<b>A pie:</b> unas 3 mi / 5 km hasta Venice', title2="Santa Monica<br>y Venice Beach", credit="Mapa: © OpenStreetMap, Overture Maps", alt_e="Ernesto, el burrito piñata, con el pulgar arriba en el muelle de Santa Monica", h_metro="En Metro", metro='<b>Metro:</b> Downtown Santa Monica (línea E)', back='<b>Autobús de regreso:</b> Big Blue Bus línea 1 (de Venice a Santa Monica)', h_park="Dónde estacionar",
        p2="Qué buscar", p2s="Los ocho lugares, en orden", at="mi", start="Inicio", pick='El favorito de Ernesto', pick_w='Comida peruana en el malecón. Prueba el Spicy Tuna Bowl o el Lomo Bowl (res).', pick_s="Come ahí o pide para llevar", pick_h='Revisa antes el horario de hoy.',
        p3="Explora con un guía", p3p="Marlon te lleva, te cuenta las historias y te toma fotos con una cámara instantánea. Ernesto, su burrito piñata, también viene.", price=f"Desde ${tp.RATE} por hora", price_s="Para todo tu grupo, hasta 4 personas", tours="Tours privados",
        list=[("Santa Monica y Venice Beach", "A pie, 2 horas o más"), ("Letrero de Hollywood y atardecer", "4 horas, Marlon maneja"), ("Noche en Beverly Hills", "3 horas, Marlon maneja"), ("Los Ángeles en un día", "8 horas, Marlon maneja")],
        cta="Escríbele a Marlon por WhatsApp", ctas="Manda tu fecha, cuántos son y qué quieren ver. En español o en inglés.", msg="¡Hola Marlon! Tengo tu guía de la playa. Quiero explorar Santa Monica y Venice Beach.", foot="Tours privados", wa="WhatsApp", check="Los horarios y precios cambian. Revisa antes de ir.", made="Enero de 2027",
        alt_m="Marlon en el muelle de Santa Monica", alt_g="Marlon con un grupo en Venice Beach al atardecer")}
ERN = CDN + "6b1cbb3302632ba37dcc29b2_ernesto-santa-monica-204.avif"
ART = (ROOT / "tools/guide-art").as_uri() + "/"  # the two Ernesto stickers Marlon sent, Jan 1, 2027
SCENE, TOURIST, PAPEL = ART + "ernesto-scene-santa-monica-pier.webp", ART + "ernesto-tourist.webp", ART + "papel-picado-110.webp"
MARLON = CDN + "6b1c590c28308179791bc38f_marlon-santa-monica-pier-square.webp"
# Homepage look (Marlon, Jan 1, 2027): linen page, cream header card with papel picado, sky and blush cards with the thin inner line, goldenrod accents, one tape, charcoal footer
CSS = """@page{margin:0}*{box-sizing:border-box}body{margin:0;font:500 19px/1.26 Nunito;color:#1D242B;background:#F6EFE4;-webkit-print-color-adjust:exact}
.pg{position:relative;width:1080px;height:1396px;overflow:hidden;break-after:page;background:#F6EFE4}.pg:last-child{break-after:auto}h1,h2,h3,p,ul{margin:0;padding:0}ul{list-style:none}a{color:#2A6C8A;font-weight:700}b{font-weight:800}
.hd{position:relative;margin:18px 28px 0;height:214px;padding:58px 30px 0;border-radius:20px;background:#FFFDF8 url(PAPEL) 4px 0/auto 42px repeat-x}.hd h1{font:400 50px/1.05 Lilita One}.facts{display:flex;gap:12px;margin-top:13px}.facts li{background:#F4C430;border-radius:99px;padding:3px 17px;font:600 20px/1.35 Fredoka}.ph{position:absolute;right:110px;top:50px;width:172px;padding:8px 8px 20px;background:#F3B6C6;border-radius:4px;transform:rotate(-2deg);box-shadow:0 5px 14px rgba(84,62,40,.2)}.ph img{display:block;width:156px;height:118px;object-fit:cover;object-position:50% 30%}.hand{font:700 39px/1 Caveat;color:#B84E68}.sub{font:600 25px/1.3 Nunito;color:#3A4148;margin-top:8px}
.ern{position:absolute;right:22px;bottom:0;height:160px}
.tape::before{content:"";position:absolute;z-index:2;top:-11px;left:50%;width:84px;height:22px;transform:translateX(-50%) rotate(-3deg);background:rgba(244,206,100,.82)}
.c{position:relative;border-radius:18px;padding:10px 18px 7px;border:1px solid rgba(29,36,43,.08)}.c::after{content:"";position:absolute;inset:6px;border:1.5px solid rgba(92,69,45,.13);border-radius:13px;pointer-events:none}.c+.c{margin-top:10px}.c{background:#FFF;border:2px solid #E6DCCB}.c::after{display:none}.c h2{font:400 25px/1.1 Lilita One;padding:2px 4px 3px}
.h2{display:flex;align-items:center;justify-content:space-between;margin:18px 28px 14px;padding:42px 30px 0;height:118px;border-radius:20px;background:#FFFDF8 url(PAPEL) 4px 0/auto 42px repeat-x}.h2 h1{font:400 50px/1 Lilita One}
.ft{position:absolute;left:0;right:0;bottom:0;height:58px;display:flex;gap:10px;align-items:center;justify-content:center;background:#1D242B;color:#FFF;font:600 25px Fredoka}.ft a{color:#F4C430;font-weight:600;text-decoration:none}
.bar{background:#FDEFC8!important;font:400 23px/36px Lilita One;padding:0 14px;border-radius:10px;background:#DFF0E3}.bar.sky{background:#DDF0F9}.bar.sun{background:#FDEFC8}.bar.peach{background:#FCEADE}.two{display:grid;grid-template-columns:564px 446px;gap:14px;padding:12px 28px 0}
.col{display:flex;flex-direction:column;height:1072px}.col .c:not(.pkc){display:flex;flex-direction:column}.col:first-child .c:not(.pkc){flex:auto}.col:first-child .row{flex:auto;align-content:start}.row{display:grid;grid-template-columns:42px 1fr;gap:12px;padding:6px 4px 5px 6px}.sg{display:inline-flex;gap:5px;margin-left:4px;vertical-align:-3px}.ring{width:20px;height:20px;border:5px solid #1D242B;border-radius:50%;background:#FFF;margin:3px 0 0 10px}.stp{width:34px;height:34px;margin:2px 0 0 3px}.sub4{display:grid;grid-template-columns:34px 1fr;gap:10px;padding-top:6px}.sub4 .stp{margin:3px 0 0}.sub4 h4{margin:0;word-spacing:2px;font:600 20px/1.15 Fredoka;display:flex;justify-content:space-between;align-items:baseline}.row+.row{border-top:1.5px solid rgba(92,69,45,.16)}.no{width:40px;height:40px;border-radius:50%;background:#F4C430;color:#1D242B;font:400 25px/40px Lilita One;text-align:center;margin-top:2px}.row h3{font:400 24px/1.1 Lilita One;display:flex;justify-content:space-between;align-items:baseline}.row p{font-size:18.3px}.row small{font:600 17px/1 Fredoka;color:#4A5158}
.go{font-size:19px;padding:0 2px 2px 4px}.go li{display:grid;grid-template-columns:32px 1fr;gap:10px;align-items:center}.go li+li{margin-top:6px}.go span{text-wrap:balance}.pk{padding:3px 0 0}.pk li{display:grid;grid-template-columns:42px 1fr auto;gap:10px;align-items:center;padding:3px 8px}.pk li+li{border-top:1.5px solid rgba(92,69,45,.16)}.pk i,.pp{background:#1F4FA3;color:#FFF;border-radius:6px;font:600 20px/27px Fredoka;text-align:center}.pk a{color:#1D3F80}
.mp{position:relative;background:#FFF;padding:9px 9px 5px;border-radius:5px;margin-top:10px;box-shadow:0 1px 2px rgba(29,36,43,.1),0 6px 18px rgba(84,62,40,.14)}.map{display:block;margin:auto;border-radius:2px}.key{display:flex;justify-content:space-between;padding:1px 3px 7px;font:500 14.6px/1.2 Fredoka;white-space:nowrap}.key span{display:flex;gap:5px;align-items:center}.also svg{margin:3px 0 0 2px}.cr{font-size:16px;font-weight:700;text-align:center;padding-top:5px}.in{padding:0 28px}
.lp{margin-top:11px;background:#FFF;border:2.5px solid #F4C430;border-radius:16px;padding:9px 20px 10px}.lp h2{font:400 25px/1.1 Lilita One;padding-bottom:3px}.lp p{font-size:18.3px}.lp .ln{font-size:22px}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:12px}.s{background:#FFF;border:2px solid #E6DCCB;border-radius:16px;overflow:hidden}.s .im{position:relative;height:206px;background:#FFFDF8}.s img{width:100%;height:100%;object-fit:cover;display:block}.s svg{width:100%;height:100%;padding:24px 30px;fill:none;stroke:#3A4148;stroke-width:5;stroke-linecap:round}.s .no{position:absolute;left:8px;top:6px;border:3px solid #FFF;width:46px;height:46px;line-height:39px}.s h3{font:400 21px/1.15 Lilita One;padding:9px 12px 10px}
.pick{position:relative;margin-top:16px;background:#FFF;border:2.5px dashed #E07A5F;border-radius:20px;padding:16px 26px}.pick h3{font:400 38px/1.1 Lilita One}.tag{display:inline-block;background:#FFF;border:2px solid #E07A5F;color:#9E442C;border-radius:99px;padding:1px 15px;font:600 19px Fredoka}.pick p{font-size:22px;line-height:1.35}
.t{display:grid;grid-template-columns:350px 1fr;gap:26px;margin-top:12px}.t img{width:100%;height:322px;object-fit:cover;display:block;border-radius:16px}.t>div p{font-size:20.5px}.t>div .pr{font:400 40px/1.1 Lilita One;color:#1D242B}.tl li{display:flex;justify-content:space-between;gap:16px;padding:5px 0;font-size:20.5px}.tl li+li{border-top:1.5px solid rgba(92,69,45,.16)}.cta{display:block;margin-top:14px;background:#157A3B;border-radius:99px;color:#FFF;text-align:center;padding:11px;text-decoration:none;font:400 27px/1.2 Lilita One}""".replace("PAPEL", PAPEL).replace("TOURIST", TOURIST)
GMAP = "https://www.google.com/maps/search/?api=1&query="
from urllib.parse import quote


def km(mi, l): return f"{mi:.1f} mi / {mi*1.609:.1f} km" if mi else T[l]["start"]
def parking(l): return "".join(f'<li><i>P{i}</i><span>{n}</span><a href="{GMAP}{quote(s + ", " + z)}">{s}</a></li>' for i, (n, s, z) in enumerate(TOURS["walk"][l]["park"], 1))
def ways(t, n): return "".join(f'<li><svg width="{n}" height="{n}" viewBox="0 0 40 40">{d(20, 20, 40)}</svg><span>{t[k]}</span></li>' for d, k in ((m.train, "metro"), (m.walker, "short"), (m.bus, "back")))  # in the order you do it: arrive, walk, go back
FACTS = {"en": ["5 stops", "Flat and easy", "Go at your own pace"], "es": ["5 paradas", "Plano y fácil", "A tu ritmo"]}
ALSO = {"en": [("w", "Original Muscle Beach", "Rings, bars and slacklines, just south of the pier."), ("f", "Abbot Kinney Blvd", "Food and shops, a few blocks from the beach.")],
        "es": [("w", "Muscle Beach original", "Anillas, barras y slackline, al sur del muelle."), ("f", "Abbot Kinney Blvd", "Comida y tiendas, a pocas cuadras de la playa.")]}
LINES = {"en": ["Shops, street performers and dinosaurs made of plants.", "Palm trees on a bluff above the beach. Great at sunset.", "The Ferris wheel, the Route 66 sign and the neon arch.", "Murals, street artists and little shops by the sand.", "Concrete bowls by the ocean. Free to watch.", "Big VENICE letters over Windward Ave.", "The famous outdoor gym by the boardwalk.", "White bridges and gardens in a quiet neighborhood."],
         "es": ["Tiendas, artistas y dinosaurios hechos de plantas.", "Palmeras sobre la playa. Hermoso al atardecer.", "La rueda de la fortuna, la Ruta 66 y el arco de neón.", "Murales, artistas y tienditas frente a la arena.", "Rampas de concreto frente al mar. Mirar es gratis.", "Letras grandes sobre Windward Ave.", "El famoso gimnasio al aire libre, junto al malecón.", "Puentes blancos y jardines. Vive gente: habla bajito."]}
VB = {"en": ["Boardwalk", "Skate Park", "Venice Sign", "Muscle Beach"], "es": ["Malecón", "Skate Park", "Letrero de Venice", "Muscle Beach"]}  # the four places inside stop 4
SIGNS = ["sf", "r", "fr", "sfr", ""]  # shops, food, restrooms at each stop
NUM = [1, 2, 3, 4, 4, 4, 4, 5]
def stops(l): return [(n, x) for (n, _), x in zip(TOURS["walk"][l]["stops"], LINES[l])]
def signs(k, n): return '<span class="sg">' + "".join(f'<svg width="{n}" height="{n}" viewBox="0 0 40 40">{m.icon(c, 1, 1, 38, m.INK, "#FFF", "#FFF")}</svg>' for c in k) + "</span>"
def stamp(k, c): return f'<svg class="stp" viewBox="0 0 40 40">{m.icon(k, 1, 1, 38, c, m.INK, m.INK)}</svg>'
def places(l, n, short=False):
    """The side list: Santa Monica (1 to 3), then Venice (4 with its four places, then 5). n: size of the symbols. short: the phone picture."""
    a = [(x, SHORT[l][i] if short else y) for i, (x, y) in enumerate(stops(l), 1)]
    dist = lambda i: "" if short else f"<small>{km(MILES[i], l)}</small>"
    row = lambda num, name, x, k, i: f'<div class="row"><div class="no">{num}</div><div><h3><span>{name} {signs(k, n)}</span>{dist(i)}</h3>' + (f"<p>{x}</p>" if x else "") + "</div></div>"
    extra = lambda e, k: f'<div class="row">{stamp(m.EXTRA[e][4], m.PINK)}<div><h3><span>{ALSO[l][e][1]} {signs(k, n)}</span></h3><p>{(ALSOS if short else ALSO)[l][e][-1]}</p></div></div>'
    sub = "".join(f'<div class="sub4">{stamp(m.STAMPS[i - 3][4], m.SUN)}<div><h4>{v}{dist(i)}</h4><p>{a[i][1]}</p></div></div>' for i, v in enumerate(VB[l], 3))
    return ('<div class="c"><h2>Santa Monica</h2>' + "".join(row(i + 1, *a[i], SIGNS[i], i) for i in range(3)) + extra(0, "") + "</div>",
            '<div class="c"><h2>Venice</h2><div class="row"><div class="no">4</div><div><h3><span>Venice Beach ' + signs(SIGNS[3], n) + "</span></h3>" + sub + "</div></div>" + row(5, *a[7], SIGNS[4], 7) + extra(1, "fs") + "</div>")
def facts(l): return '<ul class="facts">' + "".join(f"<li>{x}</li>" for x in FACTS[l]) + "</ul>"
ALSOS = {"en": [["Rings and slacklines"], ["Food and shops"]], "es": [["Anillas y slackline"], ["Comida y tiendas"]]}
SHORT = {"en": {1: "A street with no cars", 2: "Palm trees above the beach", 3: "Ferris wheel and Route 66", 4: "Murals and street artists", 5: "Bowls by the ocean", 6: "Big street letters", 7: "Famous outdoor gym", 8: "White bridges and gardens"},
         "es": {1: "Una calle sin autos", 2: "Palmeras sobre la playa", 3: "La rueda y la Ruta 66", 4: "Murales y artistas", 5: "Rampas frente al mar", 6: "Letras gigantes", 7: "El gimnasio al aire libre", 8: "Puentes blancos y jardines"}}  # phone picture
def mapsvg(base, l, w): return m.svg(base, l, False).replace(f'width="{m.W}" height="{m.H - m.TOP}">', f'width="{w}">', 1)


def html_pages(l, base):
    """One letter sheet, front and back: places on the left, how to get there and the map on the right."""
    t, d = T[l], TOURS["walk"][l]
    ft = f'<div class="ft"><a href="https://www.marlonwalksla.com">{WEB}</a><span>&middot; WhatsApp <a href="{WA}">{PHONE}</a></span></div>'
    sm, ve = places(l, 21)
    cards = "".join(f'<div class="s"><div class="im">{f"""<img src="{PHOTO[i]}" alt="">""" if i in PHOTO else f"""<svg viewBox="0 0 130 120">{DRAW[i]}</svg>"""}<span class="no">{NUM[i - 1]}</span></div><h3>{n}</h3></div>' for i, (n, _) in enumerate(d["stops"], 1))
    tours = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["list"])
    place = f'<a href="{GMAP}{quote("Peruvian Bowl, " + PICK["address"])}">{PICK["address"].split(", CA")[0]}</a>'
    return f'''<!doctype html><html lang="{l}"><meta charset="utf-8"><title>{t["title"]} | MarlonWalksLA</title><link rel="stylesheet" href="fonts/local.css"><style>{CSS}</style>
<section class="pg"><div class="hd"><h1>{t["title"]}</h1><p class="sub">{t["sub"]}</p>{facts(l)}<div class="ph"><img src="{MARLON}" alt="{t["alt_m"]}"></div><img class="ern" src="{TOURIST}" alt="Ernesto"></div>
<div class="two"><div class="col">{sm}{ve}<div class="c pkc"><h2>{t["h_park"]}</h2><ul class="pk">{parking(l)}</ul></div></div>
<div class="col"><div class="c"><h2>{t["h_go"]}</h2><ul class="go">{ways(t, 32)}</ul></div><div class="mp"><p class="key">{m.key(l, 21)}</p>{mapsvg(base, l, 424)}<p class="cr">{t["credit"]}</p></div></div></div>{ft}</section>
<section class="pg"><div class="h2"><h1>{t["p2"]}</h1><p class="hand">{t["p2s"]}</p></div><div class="in"><div class="g" style="margin-top:0">{cards}</div>
<div class="lp" style="margin-top:20px"><h2>{t["pick"]}</h2><p class="ln"><a href="{PICK["order"]}">{PICK["name"]}: food.orders.co/peruvianbowl/menu</a></p><p>{t["pick_w"]} {t["pick_h"]}</p><p>{place} &middot; {PICK["phone"]}</p></div>
<div class="bar" style="margin-top:16px">{t["p3"]}</div><div class="t"><img src="{CDN}6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp" style="object-position:22% 50%" alt="{t["alt_g"]}"><div><p>{t["p3p"]}</p><p class="pr" style="margin-top:8px">{t["price"]}</p><p>{t["price_s"]}</p><ul class="tl" style="margin-top:6px">{tours}</ul></div></div>
<a class="cta" href="{WA}?text={quote(t["msg"])}">{t["cta"]} &middot; {PHONE}</a></div>{ft}</section></html>'''


def story(l, base):
    """Phone picture (9:16): the pier sticker on top, names on the left, map on the right, parking, Metro and the local pick below."""
    t, d = T[l], TOURS["walk"][l]
    sm, ve = places(l, 27, True)
    pk = "".join(f'<li><i>P{i}</i><b>{s}</b></li>' for i, (_, s, _) in enumerate(d["park"], 1))
    return f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>*{{box-sizing:border-box}}body,h1,h2,p,ul{{margin:0;padding:0}}ul{{list-style:none}}.st{{width:1080px;height:1920px;background:#F6EFE4;position:relative;overflow:hidden;font:600 26px/1.2 Nunito;color:#1D242B}}
.h{{position:relative;margin:20px 24px 16px;height:296px;padding:72px 30px 0;border-radius:26px;background:#FFFDF8 url({PAPEL}) 4px 0/auto 56px repeat-x}}h1{{font:400 68px/1.02 Lilita One}}.h p{{font:600 28px/1.2 Nunito;color:#3A4148;margin-top:9px;max-width:600px;text-wrap:balance}}.ph{{position:absolute;right:150px;top:74px;width:232px;padding:10px 10px 26px;background:#F3B6C6;border-radius:5px;transform:rotate(-2deg);box-shadow:0 6px 16px rgba(84,62,40,.2)}}.ph img{{display:block;width:212px;height:160px;object-fit:cover;object-position:50% 30%}}.ern{{position:absolute;right:22px;bottom:0;height:216px}}
.r{{display:grid;grid-template-columns:418px 600px;gap:14px;padding:0 24px}}.col{{display:flex;flex-direction:column;gap:12px;height:1494px}}.c{{background:#FFF;border:3px solid #E6DCCB;border-radius:20px;padding:12px 16px 10px}}.col:first-child .c:not(.pkc){{flex:auto;display:flex;flex-direction:column}}.col:first-child .row{{flex:auto;align-content:start}}.c h2{{font:400 33px/1.1 Lilita One;margin-bottom:3px}}
.row{{display:grid;grid-template-columns:44px 1fr;gap:11px;padding:7px 0}}.row+.row{{border-top:1.5px solid rgba(92,69,45,.16)}}.no{{font:400 26px/44px Lilita One;width:44px;height:44px;border-radius:50%;background:#F4C430;text-align:center}}.row h3{{margin:0;font:400 28px/1.1 Lilita One}}.row p{{font-size:24px;line-height:1.2}}.sg{{display:inline-flex;gap:6px;vertical-align:-4px}}.ring{{width:24px;height:24px;border:6px solid #1D242B;border-radius:50%;margin:3px 0 0 10px}}.stp{{width:40px;height:40px;margin:1px 0 0 2px}}.sub4{{display:grid;grid-template-columns:40px 1fr;gap:10px;padding-top:9px}}.sub4 h4{{margin:0;word-spacing:2px;font:600 26px/1.1 Fredoka}}
.pkc li,.go li{{display:flex;gap:12px;align-items:center;padding:3px 0;font-size:26px}}.pkc b{{white-space:nowrap}}.pkc i{{background:#1F4FA3;color:#FFF;border-radius:8px;font:600 25px/36px Fredoka;width:50px;text-align:center}}.go li{{padding:5px 0;line-height:1.15}}.go svg{{flex:none}}.go span{{text-wrap:balance}}.mp{{background:#FFF;padding:9px 12px 10px;border-radius:6px;box-shadow:0 6px 18px rgba(84,62,40,.16)}}.map{{display:block;margin:auto}}.cr{{font-size:23px;font-weight:700;text-align:center;padding-top:6px}}.key{{display:flex;justify-content:space-between;white-space:nowrap;padding-bottom:9px;font:500 {21 if l == "en" else 19.5}px/1.2 Fredoka}}.key span{{display:flex;gap:6px;align-items:center}}
.f{{position:absolute;left:0;right:0;bottom:0;height:78px;background:#1D242B;color:#F4C430;font:600 37px/78px Fredoka;text-align:center}}</style>
<div class="st"><div class="h"><h1>{t["title2"]}</h1><p>{t["sub"]}</p><div class="ph"><img src="{MARLON}"></div><img class="ern" src="{TOURIST}"></div><div class="r"><div class="col">{sm}{ve}<div class="c pkc"><h2>{t["h_park"]}</h2><ul>{pk}</ul></div></div>
<div class="col"><div class="c"><h2>{t["h_go"]}</h2><ul class="go">{ways(t, 44)}</ul></div><div class="mp"><p class="key">{m.key(l, 27)}</p>{mapsvg(base, l, 574)}<p class="cr">{t["credit"]}</p></div></div></div><div class="f">{WEB} &middot; WhatsApp {PHONE}</div></div>'''


def strip(s): return s.replace("<b>", "").replace("</b>", "")


WC = ["1642 Ocean Front Walk, Santa Monica, CA 90401", "2400 Ocean Front Walk, Santa Monica, CA 90405", "828 Ocean Front Walk, Venice, CA 90291", "2100 Ocean Front Walk, Venice, CA 90291"]


def data(l):
    t, d = T[l], TOURS["walk"][l]
    return {"guide": t["title"], "language": l, "updated": "2027-01-01", "by": "MarlonWalksLA", "hosts": "Marlon and Ernesto" if l == "en" else "Marlon y Ernesto", "website": "https://www.marlonwalksla.com", "whatsapp": PHONE,
        "distance": {"pier_to_canals": "about 3 mi / 5 km", "all_8_stops": "3.8 mi / 6.1 km"},
        "stops": [{"order": NUM[i], "name": n, **({"part_of": "Venice Beach"} if NUM[i] == 4 else {}), "look_for": x, "miles_from_start": MILES[i], "lat": tp_geo[i][0], "lon": tp_geo[i][1]} for i, (n, x) in enumerate(stops(l))],
        "also_nearby": [{"name": n, "look_for": x, "lat": e[0], "lon": e[1]} for (_, n, x), e in zip(ALSO[l], m.EXTRA)],
        "transit": {"arrive": strip(t["metro"]), "walk": strip(t["short"]), "return": strip(t["back"])},
        "parking": [{"symbol": f"P{i}", "near": n, "address": f"{s}, {'Venice' if z == '90291' else 'Santa Monica'}, CA {z}"} for i, (n, s, z) in enumerate(d["park"], 1)],
        "restrooms": [{"address": a} for a in WC],
        "local_pick": {**PICK, "label": t["pick"], "try": ["Spicy Tuna Bowl", "Lomo Bowl"], "service": t["pick_s"], "hours": "[Verify before publish: current and holiday hours]", "menu_prices": "see ordering page"},
        "private_tours": {"price": t["price"], "group": t["price_s"], "tours": [{"name": a, "details": b} for a, b in t["list"]], "contact": WA},
        "map_credit": "© OpenStreetMap, Overture Maps", "note": t["check"]}


def markdown(l):
    o, t = data(l), T[l]
    L = [f"# {o['guide']}", "", f"{t['sub']} {WEB}, WhatsApp {PHONE}", "", strip(t["dist"]), "", f"## {t['p2']}", ""]
    for i, s in enumerate(o["stops"]):
        if i == 3: L.append("4. **Venice Beach**")
        L.append(("   - " if s["order"] == 4 else f"{s['order']}. ") + f"**{s['name']}** ({s['miles_from_start']} mi): {s['look_for']}")
    L += ["", f"## {t['h_go']}", "", "- " + o["transit"]["arrive"], "- " + o["transit"]["walk"], "- " + o["transit"]["return"], "", f"## {t['h_park']}", ""] + [f"- {p['symbol']} {p['near']}: {p['address']}" for p in o["parking"]]
    L += ["", "## " + ("Also nearby" if l == "en" else "También cerca"), ""] + [f"- **{e['name']}**: {e['look_for']}" for e in o["also_nearby"]]
    L += ["", f"## {'Restrooms' if l == 'en' else 'Baños'}", ""] + [f"- {a}" for a in WC]
    L += ["", f"## {t['pick']}", "", f"[{PICK['name']}]({PICK['order']})", "", t["pick_w"], "", f"- {PICK['address']} ({PICK['plus_code']})", f"- {PICK['phone']}", f"- {t['pick_h']}", "- [Verify before publish: current and holiday hours]"]
    L += ["", f"## {t['tours']}", "", f"{t['price']}. {t['price_s']}.", ""] + [f"- {a}: {b}" for a, b in t["list"]] + ["", f"WhatsApp: {WA}", "", f"{t['check']} © OpenStreetMap, Overture Maps. {t['made']}."]
    return "\n".join(L) + "\n"


NAME = {"en": "santa-monica-venice-guide-en", "es": "guia-santa-monica-venice-es"}
if __name__ == "__main__":
    base, w, out = m.base(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    for l in T:
        (w / f"guide-{l}.html").write_text(html_pages(l, base)); (w / f"story-{l}.html").write_text(story(l, base))
        (out / f"{NAME[l]}.md").write_text(markdown(l)); (out / f"{NAME[l]}.json").write_text(json.dumps(data(l), ensure_ascii=False, indent=1))
