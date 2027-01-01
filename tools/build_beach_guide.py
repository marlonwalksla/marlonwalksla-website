#!/usr/bin/env python3
"""Santa Monica to Venice Beach guide, EN + ES, from one set of facts (Marlon's guide standard, Jan 1, 2027):
  guide-{l}.html   one letter sheet, front and back (text beside the map, like the Zion park guide Marlon sent), printed to PDF by render in build_beach_guide.js (real, selectable text)
  story-{l}.html   1080 x 1920 picture for WhatsApp and Stories
  *.md, *.json     the same facts for AI tools
Names, parking and short lines come from build_tour_pages.TOURS, the map from build_beach_map.
Run: build_beach_guide.py <tiles.pkl> <workdir with fonts/> <outdir>, then node build_beach_guide.js <workdir> <outdir>.
Places with no photo show their symbol, so add one in CARDS when Marlon sends it (skate park, sign, Muscle Beach, Abbot Kinney)."""
import json, sys
from pathlib import Path
import build_beach_map as m
import tour_prices as tp
from build_tour_pages import TOURS, ROOT, PICK as PK, MILES, STOP_GEO as tp_geo

CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
IMG = (ROOT / "page-embeds/place-img").as_uri() + "/"
PHOTO = {1: IMG + "santa-monica-05.webp", 2: IMG + "santa-monica-07.webp", 3: CDN + "6b1c590c28308179791bc38f_marlon-santa-monica-pier-square.webp", 4: IMG + "venice-beach-01.webp", 8: IMG + "venice-canals-04.webp"}
WEB, PHONE, WA = "marlonwalksla.com", "+1 (269) 267-0410", "https://wa.me/12692670410"
PICK = dict(name=PK["name"], address=f"{PK['street']}, Venice, CA {PK['zip']}", plus_code="XGVC+6C Venice, Los Angeles, CA", phone=PK["phone"], order=PK["order"], lat=33.993058, lon=-118.4789696)
T = {"en": dict(title='Santa Monica and Venice Beach', sub='A 3-mile self-guided walking tour with Marlon and Ernesto.', dist="<b>About 3 miles</b> (5 km) from the Pier to the canals. From Third Street Promenade: 3.8 miles (6.1 km). Flat, and you can skip any area.",
        h_dist="The walk", h_go="Public transport", bring="Bring comfy shoes, water and a layer for the ocean breeze.", short='<b>Walk:</b> about 3 mi / 5 km to Venice', title2="Santa Monica<br>and Venice Beach", credit="Map: © OpenStreetMap, Overture Maps", alt_e="Ernesto the piñata donkey giving a thumbs up on the Santa Monica Pier", h_metro="By Metro", metro='<b>Downtown Santa Monica</b><small>Metro E Line</small>', back='<b>Line 1</b><small>Big Blue Bus, Venice to Santa Monica</small>', h_park="Where to park",
        p2="What you're looking for", p2s="The six areas, in order", at="mi", start="Start", pick="Ernesto's Pick", pick_w='Peruvian food on the boardwalk. Try the Spicy Tuna Bowl or the Lomo Bowl (beef).', pick_s="Eat there or pick up", pick_h="Check today's hours first.",
        p3="Explore it with a guide", p3p="Marlon shows you the way, tells you the stories and takes your photos with an instant camera. Ernesto, his piñata donkey, comes along too.", price=f"From ${tp.RATE} an hour", price_s="For your whole group, up to 4 people", tours="Private tours",
        list=[("Santa Monica and Venice Beach", "On foot, 2 hours or more"), ("Hollywood Sign and Sunset Hike", "4 hours, Marlon drives"), ("Date Night in Beverly Hills", "3 hours, Marlon drives"), ("LA in a Day", "8 hours, Marlon drives")],
        cta="Message Marlon on WhatsApp", ctas="Send your date, how many people and what you want to see. In English or Spanish.", msg="Hi Marlon! I have your beach guide. I'd like to explore Santa Monica and Venice Beach.", foot="Private tours", wa="WhatsApp", check="Hours and prices change. Check before you go.", made="January 2027",
        alt_m="Marlon on the Santa Monica Pier", alt_g="Marlon with a group on Venice Beach at sunset"),
     "es": dict(title='Santa Monica y Venice Beach', sub='Una caminata autoguiada de 3 millas con Marlon y Ernesto.', dist="<b>Unas 3 millas</b> (5 km) del muelle a los canales. Desde Third Street Promenade: 3.8 millas (6.1 km). Es plano, y puedes saltarte zonas.",
        h_dist="El camino", h_go="Transporte público", bring="Trae zapatos cómodos, agua y algo para el viento del mar.", short='<b>A pie:</b> unas 3 mi / 5 km hasta Venice', title2="Santa Monica<br>y Venice Beach", credit="Mapa: © OpenStreetMap, Overture Maps", alt_e="Ernesto, el burrito piñata, con el pulgar arriba en el muelle de Santa Monica", h_metro="En Metro", metro='<b>Downtown Santa Monica</b><small>Metro, línea E</small>', back='<b>Línea 1</b><small>Big Blue Bus, de Venice a Santa Monica</small>', h_park="Dónde estacionar",
        p2="Qué buscar", p2s="Las seis zonas, en orden", at="mi", start="Inicio", pick='El favorito de Ernesto', pick_w='Comida peruana en el malecón. Prueba el Spicy Tuna Bowl o el Lomo Bowl (res).', pick_s="Come ahí o pide para llevar", pick_h='Revisa antes el horario de hoy.',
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
.hd{position:relative;margin:18px 28px 0;height:178px;padding:76px 30px 0;border-radius:20px;background:#FFFDF8 url(PAPEL) 4px 0/auto 42px repeat-x}.hd h1{font:400 52px/1.15 Lilita One;white-space:nowrap}.facts{display:flex;gap:12px;margin-top:13px}.facts li{background:#F3B6C6;border-radius:99px;padding:3px 17px;font:600 20px/1.35 Fredoka}.ph{position:absolute;right:104px;top:48px;width:148px;padding:7px 7px 16px;background:#F3B6C6;border-radius:4px;transform:rotate(-2deg);box-shadow:0 5px 14px rgba(84,62,40,.2)}.ph img{display:block;width:134px;height:96px;object-fit:cover;object-position:50% 30%}.hand{font:700 39px/1 Caveat;color:#B84E68}.sub{font:600 25px/1.3 Nunito;color:#3A4148;margin-top:8px}
.ern{position:absolute;right:22px;bottom:0;height:134px}
.tape::before{content:"";position:absolute;z-index:2;top:-11px;left:50%;width:84px;height:22px;transform:translateX(-50%) rotate(-3deg);background:rgba(244,206,100,.82)}
.c{position:relative;border-radius:18px;padding:10px 18px 7px;border:1px solid rgba(29,36,43,.08)}.c::after{content:"";position:absolute;inset:6px;border:1.5px solid rgba(92,69,45,.13);border-radius:13px;pointer-events:none}.c+.c{margin-top:10px}.c{background:#FFF;border:2px solid #E6DCCB}.c::after{display:none}.c h2{font:400 25px/1.1 Lilita One;padding:2px 4px 3px}
.h2{display:flex;align-items:center;justify-content:space-between;margin:18px 28px 14px;padding:42px 30px 0;height:118px;border-radius:20px;background:#FFFDF8 url(PAPEL) 4px 0/auto 42px repeat-x}.h2 h1{font:400 50px/1 Lilita One}
.ft{position:absolute;left:0;right:0;bottom:0;height:58px;display:flex;gap:10px;align-items:center;justify-content:center;background:#1D242B;color:#FFF;font:600 25px Fredoka}.ft a{color:#F3B6C6;font-weight:600;text-decoration:none}
.bar{background:#FBE3EA!important;font:400 23px/36px Lilita One;padding:0 14px;border-radius:10px;background:#DFF0E3}.bar.sky{background:#DDF0F9}.bar.sun{background:#FBE3EA}.bar.peach{background:#FCEADE}.two{display:grid;grid-template-columns:564px 446px;gap:14px;padding:12px 28px 0}
.col{display:flex;flex-direction:column;height:1106px}.col .c:not(.pkc){display:flex;flex-direction:column}.col:first-child .c:not(.pkc){flex:auto}.col:first-child .row{flex:auto;align-content:start}.row{display:grid;grid-template-columns:42px 1fr;gap:12px;padding:8px 4px 5px 6px}.in1{display:flex;gap:22px;padding-top:5px;font:600 20px/1.2 Fredoka}.in1 span{display:flex;gap:10px;align-items:center}.in1 .stp{margin:0}.big{padding:0!important;stroke:none!important}.s .big{width:110px;height:110px;position:absolute;left:50%;top:54%;transform:translate(-50%,-50%)}.s img.pr2{object-fit:contain;padding:8px 0 6px;transform:rotate(-2deg);filter:drop-shadow(0 3px 6px rgba(84,62,40,.3))}.sg{display:inline-flex;gap:5px;margin-left:4px;vertical-align:-3px}.ring{width:20px;height:20px;border:5px solid #1D242B;border-radius:50%;background:#FFF;margin:3px 0 0 10px}.stp{width:34px;height:34px;margin:2px 0 0 3px}.sub4{display:grid;grid-template-columns:34px 1fr;gap:10px;padding-top:6px}.sub4 .stp{margin:3px 0 0}.sub4 h4{margin:0;word-spacing:2px;font:600 20px/1.15 Fredoka;display:flex;justify-content:space-between;align-items:baseline}.row+.row{border-top:1.5px solid rgba(92,69,45,.16)}.no{width:40px;height:40px;border-radius:50%;background:#F3B6C6;color:#1D242B;font:400 25px/40px Lilita One;text-align:center;margin-top:2px}.row h3{font:400 24px/1.1 Lilita One;display:flex;justify-content:space-between;align-items:baseline}.row p{font-size:18.3px}.row small{font:600 17px/1 Fredoka;color:#4A5158}
.go{font-size:19px;padding:0 2px 2px 4px}.go li{display:grid;grid-template-columns:48px 1fr;gap:14px;align-items:center}.go b{display:block;font:600 23px/1.15 Fredoka}.go small{display:block;font:600 18.5px/1.3 Nunito;color:#3A4148}.go li+li{margin-top:6px}.go span{text-wrap:balance}.col:last-child>.c{min-height:227px}.col:last-child .go{flex:auto;align-content:center}.go li+li{margin-top:20px!important}.pk{padding:3px 0 0}.pk li{display:grid;grid-template-columns:42px 1fr auto;gap:10px;align-items:center;padding:3px 8px}.pk li+li{border-top:1.5px solid rgba(92,69,45,.16)}.pk i,.pp{background:#1F4FA3;color:#FFF;border-radius:6px;font:600 20px/27px Fredoka;text-align:center}.pk a{color:#1D3F80}
.mp{position:relative;background:#FFF;padding:9px 9px 5px;border-radius:5px;margin-top:10px;box-shadow:0 1px 2px rgba(29,36,43,.1),0 6px 18px rgba(84,62,40,.14)}.map{display:block;margin:auto;border-radius:2px}.key{display:flex;justify-content:space-between;padding:1px 3px 7px;font:500 14.6px/1.2 Fredoka;white-space:nowrap}.key span{display:flex;gap:5px;align-items:center}.also svg{margin:3px 0 0 2px}.cr{font-size:16px;font-weight:700;text-align:center;padding-top:5px}.in{padding:0 28px}
.lp{margin-top:11px;background:#FFF;border:2.5px solid #F3B6C6;border-radius:16px;padding:9px 20px 10px}.lp h2{font:400 25px/1.1 Lilita One;padding-bottom:3px}.lp p{font-size:18.3px}.lp .ln{font-size:22px}
.g{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:12px}.s{background:#FFF;border:2px solid #E6DCCB;border-radius:16px;overflow:hidden}.s .im{position:relative;height:206px;background:#FFFDF8}.s img{width:100%;height:100%;object-fit:cover;display:block}.s svg{width:100%;height:100%;padding:24px 30px;fill:none;stroke:#3A4148;stroke-width:5;stroke-linecap:round}.s .no{position:absolute;left:8px;top:6px;border:3px solid #FFF;width:46px;height:46px;line-height:39px}.s h3{font:400 19px/1.15 Lilita One;padding:9px 11px 10px}
.pick{position:relative;margin-top:16px;background:#FFF;border:2.5px dashed #E07A5F;border-radius:20px;padding:16px 26px}.pick h3{font:400 38px/1.1 Lilita One}.tag{display:inline-block;background:#FFF;border:2px solid #E07A5F;color:#9E442C;border-radius:99px;padding:1px 15px;font:600 19px Fredoka}.pick p{font-size:22px;line-height:1.35}
.t{display:grid;grid-template-columns:350px 1fr;gap:26px;margin-top:12px}.t img{width:100%;height:322px;object-fit:cover;display:block;border-radius:16px}.t>div p{font-size:20.5px}.t>div .pr{font:400 40px/1.1 Lilita One;color:#1D242B}.tl li{display:flex;justify-content:space-between;gap:16px;padding:5px 0;font-size:20.5px}.tl li+li{border-top:1.5px solid rgba(92,69,45,.16)}.cta{display:block;margin-top:14px;background:#157A3B;border-radius:99px;color:#FFF;text-align:center;padding:11px;text-decoration:none;font:400 27px/1.2 Lilita One}""".replace("PAPEL", PAPEL).replace("TOURIST", TOURIST)
GMAP = "https://www.google.com/maps/search/?api=1&query="
from urllib.parse import quote


def parking(l): return "".join(f'<li><i>P{i}</i><span>{n}</span><a href="{GMAP}{quote(s + ", " + z)}">{s}</a></li>' for i, (n, s, z) in enumerate(TOURS["walk"][l]["park"], 1))
def ways(t, n): return "".join(f'<li><svg width="{n}" height="{n}" viewBox="0 0 40 40">{d(20, 20, 40)}</svg><span>{t[k]}</span></li>' for d, k in ((m.train, "metro"), (m.bus, "back")))  # in the order you do it: arrive, walk, go back
# Marlon, Jan 1, 2027: a number is an area, a pink symbol is something to do there. Each thing: symbol, name, line (None = name only), place in MILES / STOP_GEO (None = no distance), short line for the phone picture
AREAS = {"en": [("Third Street Promenade", 0, [("s", "Shops", None, None), ("m", "Performers", None, None)]),
                ("Palisades Park", 1, [("u", "Palm trees and sunset views", None, None, "Palms and sunsets")]),
                ("Santa Monica Pier", 2, [("p", "Pacific Park", "Ferris wheel, rides and games.", None, "Ferris wheel and rides"), ("m", "Performers", "Music and shows on the pier.", None, "Music and shows"), ("t", "Route 66 Sign", "The famous \u201cEnd of the Trail\u201d sign.", None, "End of the Trail")]),
                ("Venice Beach", None, [("b", "Boardwalk", "Murals, street artists and little shops.", 3, "Murals and artists"), ("k", "Skate Park", "Concrete bowls by the ocean. Free to watch.", 4, "Bowls by the ocean"), ("v", "Venice Sign", "Big VENICE letters over Windward Ave.", 5, "Big street letters"), ("w", "Muscle Beach", "The famous outdoor gym.", 6, "Famous outdoor gym"), ("f", "Peruvian Bowl", "Peruvian food on the boardwalk.", "pick", "Ernesto's Pick")]),
                ("Venice Canals", 7, [("g", "Bridges and gardens", None, None)]),
                ("Abbot Kinney", "opt", [("f", "Food", None, None), ("s", "Shops", None, None)])],
         "es": [("Third Street Promenade", 0, [("s", "Tiendas", None, None), ("m", "Artistas", None, None)]),
                ("Palisades Park", 1, [("u", "Palmeras y atardecer", None, None)]),
                ("Muelle de Santa Monica", 2, [("p", "Pacific Park", "La rueda de la fortuna y m\u00e1s juegos.", None, "La rueda y juegos"), ("m", "Artistas", "M\u00fasica y shows en el muelle.", None, "M\u00fasica y shows"), ("t", "Letrero Ruta 66", "El famoso \u201cEnd of the Trail\u201d.", None, "End of the Trail")]),
                ("Venice Beach", None, [("b", "Malec\u00f3n", "Murales, artistas y tienditas.", 3, "Murales y artistas"), ("k", "Skate Park", "Rampas de concreto frente al mar.", 4, "Rampas frente al mar"), ("v", "Letrero de Venice", "Letras grandes sobre Windward Ave.", 5, "Letras gigantes"), ("w", "Muscle Beach", "El famoso gimnasio al aire libre.", 6, "El gimnasio famoso"), ("f", "Peruvian Bowl", "Comida peruana en el malec\u00f3n.", "pick", "Favorito de Ernesto")]),
                ("Canales de Venice", 7, [("g", "Puentes y jardines", None, None)]),
                ("Abbot Kinney", "opt", [("f", "Comida", None, None), ("s", "Tiendas", None, None)])]}
OPT = {"en": "Optional", "es": "Opcional"}
def stamp(k): return f'<svg class="stp" viewBox="0 0 40 40">{m.icon(k, 1, 1, 38, m.PINK, m.INK, m.INK)}</svg>'
def places(l, short=False):
    """The side list: six areas, and the things to do in each. short: the phone picture."""
    def dist(i):
        if i is None or short and i != "opt": return ""
        if isinstance(i, int): return ""  # no distances in the list (Marlon, Jan 1, 2027); the AI files keep them
        return f'<small>{OPT[l] if i == "opt" else T[l]["pick"].replace("El favorito", "Favorito")}</small>'
    o = ""
    for num, (name, i, things) in enumerate(AREAS[l], 1):
        if things[0][2]: sub = "".join(f'<div class="sub4">{stamp(x[0])}<div><h4>{x[1]}{dist(x[3])}</h4><p>{x[4] if short else x[2]}</p></div></div>' for x in things)
        else: sub = '<div class="in1">' + "".join(f"<span>{stamp(x[0])}{x[4] if short and len(x) > 4 else x[1]}</span>" for x in things) + "</div>"
        o += f'<div class="row"><div class="no">{num}</div><div><h3><span>{name}</span>{dist(i)}</h3>{sub}</div></div>'
    return f'<div class="c ls">{o}</div>'
# page 2: number, name, photo (or symbol while there is no photo), "print" = an instant photo shown whole
PRINT = {"park": CDN + "6b19185d1d645c57e28cedfd_print-santa-monica-pier-railing.webp", "66": CDN + "6b19185d0ce585a3032b74e9_print-santa-monica-route-66-family.webp"}  # guest prints already on the site
CARDS = [(1, 0, None, PHOTO[1]), (2, 1, None, PHOTO[2]), (3, 2, 0, "park"), (3, 2, 2, "66"), (4, 3, 0, PHOTO[4]), (4, 3, 1, None), (4, 3, 2, None), (4, 3, 3, None), (5, 4, None, PHOTO[8]), (6, 5, None, None)]
def cards(l):
    o = ""
    for num, a, k, ph in CARDS:
        name = AREAS[l][a][2][k][1] if k is not None else AREAS[l][a][0]
        im = f'<img class="pr2" src="{PRINT[ph]}" alt="">' if ph in PRINT else f'<img src="{ph}" alt="">' if ph else stamp(AREAS[l][a][2][k or 0][0]).replace("stp", "big")
        o += f'<div class="s"><div class="im">{im}<span class="no">{num}</span></div><h3>{name}</h3></div>'
    return o
def mapsvg(base, l, w): return m.svg(base, l, False).replace(f'width="{m.W}" height="{m.H - m.TOP}">', f'width="{w}">', 1)


def html_pages(l, base):
    """One letter sheet, front and back: places on the left, how to get there and the map on the right."""
    t, d = T[l], TOURS["walk"][l]
    ft = f'<div class="ft"><a href="https://www.marlonwalksla.com">{WEB}</a><span>&middot; WhatsApp <a href="{WA}">{PHONE}</a></span></div>'
    tours = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["list"])
    place = f'<a href="{GMAP}{quote("Peruvian Bowl, " + PICK["address"])}">{PICK["address"].split(", CA")[0]}</a>'
    return f'''<!doctype html><html lang="{l}"><meta charset="utf-8"><title>{t["title"]} | MarlonWalksLA</title><link rel="stylesheet" href="fonts/local.css"><style>{CSS}</style>
<section class="pg"><div class="hd"><h1>{t["title"]}</h1><div class="ph"><img src="{MARLON}" alt="{t["alt_m"]}"></div><img class="ern" src="{TOURIST}" alt="Ernesto"></div>
<div class="two"><div class="col"><div class="c pkc"><h2>{t["h_park"]}</h2><ul class="pk">{parking(l)}</ul></div>{places(l)}</div>
<div class="col"><div class="c"><h2>{t["h_go"]}</h2><ul class="go">{ways(t, 48)}</ul></div><div class="mp"><p class="key">{m.key(l, 21)}</p>{mapsvg(base, l, 424)}<p class="cr">{t["credit"]}</p></div></div></div>{ft}</section>
<section class="pg"><div class="h2"><h1>{t["p2"]}</h1><p class="hand">{t["p2s"]}</p></div><div class="in"><div class="g" style="margin-top:0">{cards(l)}</div>
<div class="lp" style="margin-top:20px"><h2>{t["pick"]}</h2><p class="ln"><a href="{PICK["order"]}">{PICK["name"]}: food.orders.co/peruvianbowl/menu</a></p><p>{t["pick_w"]} {t["pick_h"]}</p><p>{place} &middot; {PICK["phone"]}</p></div>
<div class="bar" style="margin-top:16px">{t["p3"]}</div><div class="t"><img src="{CDN}6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp" style="object-position:22% 50%" alt="{t["alt_g"]}"><div><p>{t["p3p"]}</p><p class="pr" style="margin-top:8px">{t["price"]}</p><p>{t["price_s"]}</p><ul class="tl" style="margin-top:6px">{tours}</ul></div></div>
<a class="cta" href="{WA}?text={quote(t["msg"])}">{t["cta"]} &middot; {PHONE}</a></div>{ft}</section></html>'''


def story(l, base):
    """Phone picture (9:16): the pier sticker on top, names on the left, map on the right, parking, Metro and the local pick below."""
    t, d = T[l], TOURS["walk"][l]
    pk = "".join(f'<li><i>P{i}</i><b>{s}</b></li>' for i, (_, s, _) in enumerate(d["park"], 1))
    return f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>*{{box-sizing:border-box}}body,h1,h2,p,ul{{margin:0;padding:0}}ul{{list-style:none}}.st{{width:1080px;height:1920px;background:#F6EFE4;position:relative;overflow:hidden;font:600 26px/1.2 Nunito;color:#1D242B}}
.h{{position:relative;margin:20px 24px 16px;height:292px;padding:94px 30px 0;border-radius:26px;background:#FFFDF8 url({PAPEL}) 4px 0/auto 56px repeat-x}}h1{{font:400 72px/1.02 Lilita One}}.h p{{font:600 28px/1.2 Nunito;color:#3A4148;margin-top:9px;max-width:600px;text-wrap:balance}}.ph{{position:absolute;right:150px;top:76px;width:226px;padding:10px 10px 26px;background:#F3B6C6;border-radius:5px;transform:rotate(-2deg);box-shadow:0 6px 16px rgba(84,62,40,.2)}}.ph img{{display:block;width:206px;height:152px;object-fit:cover;object-position:50% 30%}}.ern{{position:absolute;right:22px;bottom:0;height:212px}}
.r{{display:grid;grid-template-columns:418px 600px;gap:14px;padding:0 24px}}.col{{display:flex;flex-direction:column;gap:12px;height:1484px}}.col:last-child>.c{{min-height:277px}}.go li+li{{margin-top:16px}}.c{{background:#FFF;border:3px solid #E6DCCB;border-radius:20px;padding:12px 16px 10px}}.col:first-child .c:not(.pkc){{flex:auto;display:flex;flex-direction:column}}.col:first-child .row{{flex:auto;align-content:start}}.c h2{{font:400 33px/1.1 Lilita One;margin-bottom:3px}}
.row{{display:grid;grid-template-columns:44px 1fr;gap:11px;padding:7px 0}}.row+.row{{border-top:1.5px solid rgba(92,69,45,.16)}}.no{{font:400 26px/44px Lilita One;width:44px;height:44px;border-radius:50%;background:#F3B6C6;text-align:center}}.row h3{{margin:0;font:400 28px/1.1 Lilita One}}.row p{{font-size:24px;line-height:1.2}}.sg{{display:inline-flex;gap:6px;vertical-align:-4px}}.ring{{width:24px;height:24px;border:6px solid #1D242B;border-radius:50%;margin:3px 0 0 10px}}.stp{{width:40px;height:40px;flex:none}}.in1{{display:flex;gap:16px;padding-top:7px;font:600 25px/1.1 Fredoka}}.in1 span{{display:flex;gap:9px;align-items:center}}.row h3{{display:flex;justify-content:space-between;align-items:baseline;gap:6px}}.row small{{font:600 21px/1 Fredoka;color:#4A5158}}.sub4{{display:grid;grid-template-columns:40px 1fr;gap:10px;padding-top:9px}}.sub4 h4{{margin:0;word-spacing:2px;font:600 26px/1.1 Fredoka}}
.pkc li,.go li{{display:flex;gap:12px;align-items:center;padding:3px 0;font-size:26px}}.pkc b{{white-space:nowrap}}.pkc i{{background:#1F4FA3;color:#FFF;border-radius:8px;font:600 25px/36px Fredoka;width:50px;text-align:center}}.go li{{padding:5px 0;line-height:1.15}}.go svg{{flex:none}}.go b{{display:block;font:600 30px/1.15 Fredoka}}.go small{{display:block;font:600 25px/1.25 Nunito;color:#3A4148}}.go li{{gap:16px}}.col:last-child>.c{{display:flex;flex-direction:column}}.go{{flex:auto;display:flex;flex-direction:column;justify-content:center}}.go span{{text-wrap:balance}}.mp{{background:#FFF;padding:9px 12px 10px;border-radius:6px;box-shadow:0 6px 18px rgba(84,62,40,.16)}}.map{{display:block;margin:auto}}.cr{{font-size:23px;font-weight:700;text-align:center;padding-top:6px}}.key{{display:flex;justify-content:space-between;white-space:nowrap;padding-bottom:9px;font:500 {21 if l == "en" else 19.5}px/1.2 Fredoka}}.key span{{display:flex;gap:6px;align-items:center}}
.f{{position:absolute;left:0;right:0;bottom:0;height:78px;background:#1D242B;color:#F3B6C6;font:600 37px/78px Fredoka;text-align:center}}</style>
<div class="st"><div class="h"><h1>{t["title2"]}</h1><div class="ph"><img src="{MARLON}"></div><img class="ern" src="{TOURIST}"></div><div class="r"><div class="col"><div class="c pkc"><h2>{t["h_park"]}</h2><ul>{pk}</ul></div>{places(l, True)}</div>
<div class="col"><div class="c"><h2>{t["h_go"]}</h2><ul class="go">{ways(t, 58)}</ul></div><div class="mp"><p class="key">{m.key(l, 27)}</p>{mapsvg(base, l, 574)}<p class="cr">{t["credit"]}</p></div></div></div><div class="f">{WEB} &middot; WhatsApp {PHONE}</div></div>'''


def strip(s): return s.replace("</b><small>", ": ").replace("<b>", "").replace("</b>", "").replace("</small>", "")


WC = ["Palisades Park, Santa Monica, CA 90401", "Santa Monica Pier, Santa Monica, CA 90401", "1642 Ocean Front Walk, Santa Monica, CA 90401", "2400 Ocean Front Walk, Santa Monica, CA 90405", "828 Ocean Front Walk, Venice, CA 90291", "2100 Ocean Front Walk, Venice, CA 90291"]


def data(l):
    t, d = T[l], TOURS["walk"][l]
    return {"guide": t["title"], "language": l, "updated": "2027-01-01", "by": "MarlonWalksLA", "hosts": "Marlon and Ernesto" if l == "en" else "Marlon y Ernesto", "website": "https://www.marlonwalksla.com", "whatsapp": PHONE,
        "distance": {"pier_to_canals": "about 3 mi / 5 km", "all_from_third_street_promenade": "3.8 mi / 6.1 km"},
        "areas": [{"order": n, "name": name, **({"optional": True} if i == "opt" else {}), **({"miles_from_start": MILES[i]} if isinstance(i, int) else {}), "lat": m.STOPS[n - 1][0], "lon": m.STOPS[n - 1][1],
            "things_to_do": [{"name": x[1], **({"about": x[2]} if x[2] else {}), **({"miles_from_start": MILES[x[3]], "lat": tp_geo[x[3]][0], "lon": tp_geo[x[3]][1]} if isinstance(x[3], int) else {})} for x in th]} for n, (name, i, th) in enumerate(AREAS[l], 1)],
        "transit": {"arrive": strip(t["metro"]), "return": strip(t["back"])},
        "parking": [{"symbol": f"P{i}", "near": n, "address": f"{s}, {'Venice' if z == '90291' else 'Santa Monica'}, CA {z}"} for i, (n, s, z) in enumerate(d["park"], 1)],
        "restrooms": [{"address": a} for a in WC],
        "local_pick": {**PICK, "label": t["pick"], "try": ["Spicy Tuna Bowl", "Lomo Bowl"], "service": t["pick_s"], "hours": "[Verify before publish: current and holiday hours]", "menu_prices": "see ordering page"},
        "private_tours": {"price": t["price"], "group": t["price_s"], "tours": [{"name": a, "details": b} for a, b in t["list"]], "contact": WA},
        "map_credit": "© OpenStreetMap, Overture Maps", "note": t["check"]}


def markdown(l):
    o, t = data(l), T[l]
    L = [f"# {o['guide']}", "", f"{WEB}, WhatsApp {PHONE}", "", strip(t["dist"]), "", f"## {t['p2']}", ""]
    for a in o["areas"]:
        L.append(f"{a['order']}. **{a['name']}**" + (f" ({OPT[l]})" if a.get("optional") else f" ({a['miles_from_start']} mi)" if "miles_from_start" in a else ""))
        L += [f"   - **{x['name']}**" + (f" ({x['miles_from_start']} mi)" if "miles_from_start" in x else "") + (f": {x['about']}" if "about" in x else "") for x in a["things_to_do"]]
    L += ["", f"## {t['h_go']}", "", "- " + o["transit"]["arrive"], "- " + o["transit"]["return"], "", f"## {t['h_park']}", ""] + [f"- {p['symbol']} {p['near']}: {p['address']}" for p in o["parking"]]
    L += ["", f"## {'Restrooms' if l == 'en' else 'Baños'}", ""] + [f"- {a}" for a in WC]
    L += ["", f"## {t['pick']}", "", f"[{PICK['name']}]({PICK['order']})", "", t["pick_w"], "", f"- {PICK['address']} ({PICK['plus_code']})", f"- {PICK['phone']}", f"- {t['pick_h']}", "- [Verify before publish: current and holiday hours]"]
    L += ["", f"## {t['tours']}", "", f"{t['price']}. {t['price_s']}.", ""] + [f"- {a}: {b}" for a, b in t["list"]] + ["", f"WhatsApp: {WA}", "", f"{t['check']} © OpenStreetMap, Overture Maps. {t['made']}."]
    return "\n".join(L) + "\n"


NAME = {"en": "santa-monica-venice-guide-en", "es": "guia-santa-monica-venice-es"}
if __name__ == "__main__":
    w, out = Path(sys.argv[2]), Path(sys.argv[3])
    for tag, base in (("", m.base(sys.argv[1], False)), ("-path", m.base(sys.argv[1], True))):  # without and with the walking path, to compare
        for l in T: (w / f"guide-{l}{tag}.html").write_text(html_pages(l, base)); (w / f"story-{l}{tag}.html").write_text(story(l, base))
    for l in T:
        (out / f"{NAME[l]}.md").write_text(markdown(l)); (out / f"{NAME[l]}.json").write_text(json.dumps(data(l), ensure_ascii=False, indent=1))
