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
from build_tour_pages import TOURS, ROOT, PICK as PK, MILES

CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
IMG = (ROOT / "page-embeds/place-img").as_uri() + "/"
PHOTO = {1: IMG + "santa-monica-05.webp", 2: IMG + "santa-monica-07.webp", 3: CDN + "6b1c590c28308179791bc38f_marlon-santa-monica-pier-square.webp", 4: IMG + "venice-beach-01.webp", 8: IMG + "venice-canals-04.webp"}
DRAW = {5: '<path d="M14 62q0 30 30 30h42q30 0 30-30" /><path d="M40 42h50" stroke-width="8"/><circle cx="50" cy="54" r="5"/><circle cx="80" cy="54" r="5"/>',
        6: '<path d="M16 24v76M114 24v76M16 38q49 16 98 0"/><text x="65" y="72" text-anchor="middle" stroke="none" fill="#2A6C8A" style="font:400 27px Lilita One;letter-spacing:2px">VENICE</text>',
        7: '<path d="M30 62h70" stroke-width="7"/><path d="M34 40v44M22 48v28M96 40v44M108 48v28" stroke-width="9"/>'}
WEB, PHONE, WA = "marlonwalksla.com", "+1 (269) 267-0410", "https://wa.me/12692670410"
PICK = dict(name=PK["name"], address=f"{PK['street']}, Venice, CA {PK['zip']}", plus_code="XGVC+6C Venice, Los Angeles, CA", phone=PK["phone"], order=PK["order"], lat=33.993058, lon=-118.4789696)
T = {"en": dict(title='Santa Monica and Venice Beach', sub='A 3-mile self-guided walking tour with Marlon and Ernesto.', dist="<b>About 3 miles</b> (5 km) from the Pier to the canals. All 8 places: 3.8 miles (6.1 km). Flat, and you can skip any stop.",
        h_dist="The walk", h_go="Getting there", bring="Bring comfy shoes, water and a layer for the ocean breeze.", short='<b>Walk:</b> about 3 mi / 5 km to Venice', title2="Santa Monica<br>to Venice Beach", credit="Map: © OpenStreetMap, Overture Maps", alt_e="Ernesto the piñata donkey giving a thumbs up on the Santa Monica Pier", h_metro="By Metro", metro='<b>Metro:</b> Downtown Santa Monica (E Line)', back='<b>Bus back:</b> Big Blue Bus Line 1 (Venice to Santa Monica)', h_park="Where to park",
        p2="What you're looking for", p2s="The eight places, in order", at="mi", start="Start", pick="Ernesto's Pick", pick_w='Peruvian food on the boardwalk. Try the Spicy Tuna Bowl or the Lomo Bowl (beef).', pick_s="Eat there or pick up", pick_h="Check today's hours before you go.",
        p3="Explore it with a guide", p3p="Marlon shows you the way, tells you the stories and takes your photos with an instant camera. Ernesto, his piñata donkey, comes along too.", price=f"From ${tp.RATE} an hour", price_s="For your whole group, up to 4 people", tours="Private tours",
        list=[("Santa Monica and Venice Beach", "On foot, 2 hours or more"), ("Hollywood Sign and Sunset Hike", "4 hours, Marlon drives"), ("Date Night in Beverly Hills", "3 hours, Marlon drives"), ("LA in a Day", "8 hours, Marlon drives")],
        cta="Message Marlon on WhatsApp", ctas="Send your date, how many people and what you want to see. In English or Spanish.", msg="Hi Marlon! I have your beach guide. I'd like to explore Santa Monica and Venice Beach.", foot="Private tours", wa="WhatsApp", check="Hours and prices change. Check before you go.", made="January 2027",
        alt_m="Marlon on the Santa Monica Pier", alt_g="Marlon with a group on Venice Beach at sunset"),
     "es": dict(title='Santa Monica y Venice Beach', sub='Una caminata autoguiada de 3 millas con Marlon y Ernesto.', dist="<b>Unas 3 millas</b> (5 km) del muelle a los canales. Los 8 lugares: 3.8 millas (6.1 km). Es plano, y puedes saltarte paradas.",
        h_dist="El camino", h_go="Cómo llegar", bring="Trae zapatos cómodos, agua y algo para el viento del mar.", short='<b>A pie:</b> unas 3 mi / 5 km hasta Venice', title2="De Santa Monica<br>a Venice Beach", credit="Mapa: © OpenStreetMap, Overture Maps", alt_e="Ernesto, el burrito piñata, con el pulgar arriba en el muelle de Santa Monica", h_metro="En Metro", metro='<b>Metro:</b> Downtown Santa Monica (línea E)', back='<b>Autobús de regreso:</b> Big Blue Bus línea 1 (de Venice a Santa Monica)', h_park="Dónde estacionar",
        p2="Qué buscar", p2s="Los ocho lugares, en orden", at="mi", start="Inicio", pick='El favorito de Ernesto', pick_w='Comida peruana en el malecón. Prueba el Spicy Tuna Bowl o el Lomo Bowl (res).', pick_s="Come ahí o pide para llevar", pick_h='Revisa el horario de hoy antes de ir.',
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
.hd{position:relative;margin:18px 28px 0;height:188px;padding:60px 30px 0;border-radius:20px;background:#FFFDF8 url(PAPEL) 4px 0/auto 42px repeat-x}.hd h1{font:400 59px/1.05 Lilita One}.hand{font:700 39px/1 Caveat;color:#B84E68}.sub{font:600 25px/1.3 Nunito;color:#3A4148;margin-top:8px}
.ern{position:absolute;right:34px;bottom:0;height:146px}
.tape::before{content:"";position:absolute;z-index:2;top:-11px;left:50%;width:84px;height:22px;transform:translateX(-50%) rotate(-3deg);background:rgba(244,206,100,.82)}
.c{position:relative;border-radius:18px;padding:10px 18px 7px;border:1px solid rgba(29,36,43,.08)}.c::after{content:"";position:absolute;inset:6px;border:1.5px solid rgba(92,69,45,.13);border-radius:13px;pointer-events:none}.c+.c{margin-top:10px}.sky{background:#DDF0F9}.blush{background:#FBE8EC}.wh{background:#FFF}.c h2{font:400 25px/1.1 Lilita One;padding:2px 4px 3px}
.h2{display:flex;align-items:center;justify-content:space-between;margin:18px 28px 14px;padding:42px 30px 0;height:118px;border-radius:20px;background:#FFFDF8 url(PAPEL) 4px 0/auto 42px repeat-x}.h2 h1{font:400 50px/1 Lilita One}
.ft{position:absolute;left:0;right:0;bottom:0;height:58px;display:flex;gap:10px;align-items:center;justify-content:center;background:#1D242B;color:#FFF;font:600 25px Fredoka}.ft a{color:#F4C430;font-weight:600;text-decoration:none}
.bar{background:#FDEFC8!important;font:400 23px/36px Lilita One;padding:0 14px;border-radius:10px;background:#DFF0E3}.bar.sky{background:#DDF0F9}.bar.sun{background:#FDEFC8}.bar.peach{background:#FCEADE}.two{display:grid;grid-template-columns:594px 414px;gap:16px;padding:12px 28px 0}
.row{display:grid;grid-template-columns:42px 1fr;gap:12px;padding:4px 4px 3px 6px}.row+.row{border-top:1.5px solid rgba(92,69,45,.16)}.no{width:40px;height:40px;border-radius:50%;background:#F4C430;color:#1D242B;font:400 25px/40px Lilita One;text-align:center;margin-top:2px}.row h3{font:400 22.5px/1.1 Lilita One;display:flex;justify-content:space-between;align-items:baseline}.row p{font-size:18.5px}.row small{font:600 17px/1 Fredoka;color:#4A5158}
.go{font-size:17.4px;padding:0 2px 2px 4px}.go li{display:grid;grid-template-columns:30px 1fr;gap:10px;align-items:center}.go li+li{margin-top:6px}.go span{text-wrap:balance}.pk{padding:3px 0 0}.vb{border-color:#F0B9C6!important}.vb .im{background:#FBE8EC!important}.vb svg{stroke:#9E3F5C!important}.vb text{fill:#9E3F5C}.pk .sm{background:#DDF0F9}.pk .vn{background:#FBE8EC}.pk li{display:grid;grid-template-columns:30px 1fr auto;gap:10px;align-items:center;padding:3px 8px}.pk li+li{border-top:1.5px solid rgba(92,69,45,.16)}.pk i,.pp{background:#1F4FA3;color:#FFF;border-radius:6px;font:600 20px/27px Fredoka;text-align:center}.pk a{color:#1D3F80}
.mp{position:relative;background:#FFF;padding:9px 9px 5px;border-radius:5px;margin-top:22px;box-shadow:0 1px 2px rgba(29,36,43,.1),0 6px 18px rgba(84,62,40,.14)}.map{display:block;margin:auto;border-radius:2px}.cr{font-size:17px;font-weight:700;text-align:center;padding-top:4px}.in{padding:0 28px}
.lp{margin-top:11px;background:#FFF;border:2.5px solid #F4C430;border-radius:16px;padding:9px 20px 10px}.lp h2{font:400 25px/1.1 Lilita One;padding-bottom:3px}.lp p{font-size:19px}.lp .ln{font-size:22px}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:12px}.s{background:#FFF;border:2px solid #9ECDE6;border-radius:16px;overflow:hidden}.s .im{position:relative;height:206px;background:#DDF0F9}.s img{width:100%;height:100%;object-fit:cover;display:block}.s svg{width:100%;height:100%;padding:24px 30px;fill:none;stroke:#2A6C8A;stroke-width:5;stroke-linecap:round}.s .no{position:absolute;left:8px;top:6px;border:3px solid #FFF;width:46px;height:46px;line-height:39px}.s h3{font:400 21px/1.15 Lilita One;padding:9px 12px 10px}
.pick{position:relative;margin-top:16px;background:#FFF;border:2.5px dashed #E07A5F;border-radius:20px;padding:16px 26px}.pick h3{font:400 38px/1.1 Lilita One}.tag{display:inline-block;background:#FFF;border:2px solid #E07A5F;color:#9E442C;border-radius:99px;padding:1px 15px;font:600 19px Fredoka}.pick p{font-size:22px;line-height:1.35}
.t{display:grid;grid-template-columns:350px 1fr;gap:26px;margin-top:12px}.t img{width:100%;height:322px;object-fit:cover;display:block;border-radius:16px}.t>div p{font-size:20.5px}.t>div .pr{font:400 40px/1.1 Lilita One;color:#1D242B}.tl li{display:flex;justify-content:space-between;gap:16px;padding:5px 0;font-size:20.5px}.tl li+li{border-top:1.5px solid rgba(92,69,45,.16)}.cta{display:block;margin-top:14px;background:#157A3B;border-radius:99px;color:#FFF;text-align:center;padding:11px;text-decoration:none;font:400 27px/1.2 Lilita One}""".replace("PAPEL", PAPEL).replace("TOURIST", TOURIST)
GMAP = "https://www.google.com/maps/search/?api=1&query="
from urllib.parse import quote


def km(mi, l): return f"{mi:.1f} mi / {mi*1.609:.1f} km" if mi else T[l]["start"]
def parking(l): return "".join(f'<li class="{"vn" if z == "90291" else "sm"}"><i>P</i><span>{n}</span><a href="{GMAP}{quote(s + ", " + z)}">{s}</a></li>' for n, s, z in TOURS["walk"][l]["park"])
def ways(t, n): return "".join(f'<li><svg width="{n}" height="{n}" viewBox="0 0 40 40">{d(20, 20, 40)}</svg><span>{t[k]}</span></li>' for d, k in ((m.train, "metro"), (m.walker, "short"), (m.bus, "back")))  # in the order you do it: arrive, walk, go back
SHORT = {"en": {3: "The Ferris wheel and the Route 66 sign", 5: "Concrete bowls by the ocean"}, "es": {3: "La rueda y el letrero de la Ruta 66", 5: "Rampas de concreto frente al mar", 6: "Letras grandes en Windward Ave"}}  # phone picture: two lines at most
def mapsvg(base, l, w): return m.svg(base, l, False).replace(f'width="{m.W}" height="{m.H - m.TOP}">', f'width="{w}">', 1)


def html_pages(l, base):
    """One letter sheet, front and back: places on the left, how to get there and the map on the right."""
    t, d = T[l], TOURS["walk"][l]
    ft = f'<div class="ft"><a href="https://www.marlonwalksla.com">{WEB}</a><span>&middot; WhatsApp <a href="{WA}">{PHONE}</a></span></div>'
    row = ["<div class='row'><div class='no'>%d</div><div><h3>%s<small>%s</small></h3><p>%s</p></div></div>" % (i, n, km(mi, l), x) for i, ((n, x), mi) in enumerate(zip(d["stops"], MILES), 1)]
    cards = "".join(f'<div class="s{" vb" if i > 3 else ""}"><div class="im">{f"""<img src="{PHOTO[i]}" alt="">""" if i in PHOTO else f"""<svg viewBox="0 0 130 120">{DRAW[i]}</svg>"""}<span class="no">{i}</span></div><h3>{n}</h3></div>' for i, (n, _) in enumerate(d["stops"], 1))
    tours = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["list"])
    place = f'<a href="{GMAP}{quote("Peruvian Bowl, " + PICK["address"])}">{PICK["address"].split(", CA")[0]}</a>'
    return f'''<!doctype html><html lang="{l}"><meta charset="utf-8"><title>{t["title"]} | MarlonWalksLA</title><link rel="stylesheet" href="fonts/local.css"><style>{CSS}</style>
<section class="pg"><div class="hd"><h1>{t["title"]}</h1><p class="sub">{t["sub"]}</p><img class="ern" src="{TOURIST}" alt="Ernesto"></div>
<div class="two"><div><div class="c sky"><h2>Santa Monica</h2>{"".join(row[:3])}</div><div class="c blush"><h2>Venice</h2>{"".join(row[3:])}</div><div class="c wh"><h2>{t["h_park"]}</h2><ul class="pk">{parking(l)}</ul></div></div>
<div><div class="c sky"><h2>{t["h_go"]}</h2><ul class="go">{ways(t, 30)}</ul></div><div class="mp tape">{mapsvg(base, l, 378)}<p class="cr">{t["credit"]}</p></div></div></div>
<div class="in"><div class="lp"><h2>{t["pick"]}</h2><p class="ln"><a href="{PICK["order"]}">{PICK["name"]}: food.orders.co/peruvianbowl/menu</a></p><p>{t["pick_w"]}</p><p>{place} &middot; {PICK["phone"]}. {t["pick_h"]}</p></div></div>{ft}</section>
<section class="pg"><div class="h2"><h1>{t["p2"]}</h1><p class="hand">{t["p2s"]}</p></div><div class="in"><div class="g" style="margin-top:0">{cards}</div>
<div class="lp" style="margin-top:20px"><h2>{t["pick"]}</h2><p class="ln"><a href="{PICK["order"]}">{PICK["name"]}: food.orders.co/peruvianbowl/menu</a></p><p>{t["pick_w"]}</p><p>{place} &middot; {PICK["phone"]}. {t["pick_h"]}</p></div>
<div class="bar" style="margin-top:16px">{t["p3"]}</div><div class="t"><img src="{CDN}6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp" style="object-position:22% 50%" alt="{t["alt_g"]}"><div><p>{t["p3p"]}</p><p class="pr" style="margin-top:8px">{t["price"]}</p><p>{t["price_s"]}</p><ul class="tl" style="margin-top:6px">{tours}</ul></div></div>
<a class="cta" href="{WA}?text={quote(t["msg"])}">{t["cta"]} &middot; {PHONE}</a></div>{ft}</section></html>'''


def story(l, base):
    """Phone picture (9:16): the pier sticker on top, names on the left, map on the right, parking, Metro and the local pick below."""
    t, d = T[l], TOURS["walk"][l]
    li = [f"<li><i>{i}</i><div><b>{n}</b><span>{SHORT[l].get(i) or x.split('. ')[0].rstrip('.')}</span></div></li>" for i, (n, x) in enumerate(d["stops"], 1)]
    pk = "".join(f'<li><i>P</i><b>{s}</b></li>' for _, s, _ in d["park"])
    return f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>*{{box-sizing:border-box}}body,h1,h2,p,ul{{margin:0;padding:0}}ul{{list-style:none}}.st{{width:1080px;height:1920px;background:#F6EFE4;position:relative;overflow:hidden;font:600 26px/1.2 Nunito;color:#1D242B}}
.h{{position:relative;margin:20px 24px 16px;height:282px;padding:82px 30px 0;border-radius:26px;background:#FFFDF8 url({PAPEL}) 4px 0/auto 56px repeat-x}}h1{{font:400 {62 if l == "en" else 58}px/1.1 Lilita One;margin-top:8px}}.h p{{font:600 31px/1.25 Nunito;color:#3A4148;margin-top:10px;max-width:780px;text-wrap:balance}}.ern{{position:absolute;right:22px;bottom:0;height:216px}}
.r{{display:grid;grid-template-columns:1fr 550px;margin-bottom:16px;gap:16px;padding:0 24px}}.a{{display:flex;flex-direction:column;gap:14px}}.a ul{{display:flex;flex-direction:column;flex:3;border-radius:20px;padding:8px 14px;background:#DDF0F9}}.a ul+ul{{flex:5;background:#FBE8EC}}.a li{{display:grid;grid-template-columns:44px 1fr;gap:10px;padding:7px 0;flex:1;align-items:start}}.a li+li{{border-top:1.5px solid rgba(92,69,45,.16)}}i{{font:400 26px/44px Lilita One;width:44px;height:44px;border-radius:50%;background:#F4C430;color:#1D242B;text-align:center}}.a b{{display:block;font:400 29px/1.05 Lilita One}}.a span{{display:block;text-wrap:balance;margin-top:2px}}.mp{{position:relative;background:#FFF;padding:11px 11px 4px;border-radius:6px;box-shadow:0 6px 18px rgba(84,62,40,.16)}}.mp::before{{content:"";position:absolute;top:-13px;left:50%;width:110px;height:28px;transform:translateX(-50%) rotate(-3deg);background:rgba(244,206,100,.85)}}.map{{display:block}}.cr{{font-size:25px;font-weight:700;text-align:center;padding:4px 0}}
.b{{display:grid;grid-template-columns:400px 1fr;gap:18px;padding:0 24px}}.x{{padding:12px 20px;height:262px;border-radius:20px;font-size:27px;line-height:1.24}}.x h2{{font:400 32px/1.1 Lilita One;margin:0 0 5px}}.x li{{display:flex;gap:12px;align-items:center;padding:2px 0}}.x i{{background:#1F4FA3;color:#FFF;border-radius:8px;font:600 27px/36px Fredoka;width:36px;height:36px}}.x .bl{{margin-top:8px}}.x .bl span{{text-wrap:balance}}.x .bl li{{display:grid;grid-template-columns:46px 1fr;gap:12px;padding:6px 0;font-size:26px}}
.k{{position:relative;margin:14px 24px 0;background:#FFF;border:3px solid #F4C430;border-radius:20px;height:154px;padding:8px 22px 0;font-size:25px;line-height:1.22}}.k .ln{{color:#2A6C8A;font-weight:800;text-decoration:underline}}.k h2{{font:400 34px/1.1 Lilita One}}.tag{{background:#FFF;border:2px solid #E07A5F;color:#9E442C;border-radius:99px;padding:0 15px;font:600 25px Fredoka;vertical-align:3px}}
.f{{position:absolute;left:0;right:0;bottom:0;height:78px;background:#1D242B;color:#F4C430;font:600 37px/78px Fredoka;text-align:center}}</style>
<div class="st"><div class="h"><h1>{t["title"]}</h1><p>{t["sub"]}</p><img class="ern" src="{TOURIST}"></div><div class="r"><div class="a"><ul>{"".join(li[:3])}</ul><ul>{"".join(li[3:])}</ul></div><div class="mp">{mapsvg(base, l, 528)}<p class="cr">{t["credit"]}</p></div></div>
<div class="b"><div class="x" style="background:#FFF"><h2>{t["h_park"]}</h2><ul>{pk}</ul></div><div class="x" style="background:#DDF0F9"><h2>{t["h_go"]}</h2><ul class="bl">{ways(t, 46)}</ul></div></div>
<div class="k"><h2>{t["pick"]}</h2><p><b class="ln">{PICK["name"]}: food.orders.co/peruvianbowl/menu</b><br>{t["pick_w"]}<br>{PICK["address"].split(",")[0]}, Venice &middot; {PICK["phone"]}. {t["pick_h"]}</p></div><div class="f">{WEB} &middot; WhatsApp {PHONE}</div></div>'''


def strip(s): return s.replace("<b>", "").replace("</b>", "")


WC = ["1642 Ocean Front Walk, Santa Monica, CA 90401", "2400 Ocean Front Walk, Santa Monica, CA 90405", "828 Ocean Front Walk, Venice, CA 90291", "2100 Ocean Front Walk, Venice, CA 90291"]


def data(l):
    t, d = T[l], TOURS["walk"][l]
    return {"guide": t["title"], "language": l, "updated": "2027-01-01", "by": "MarlonWalksLA", "hosts": "Marlon and Ernesto" if l == "en" else "Marlon y Ernesto", "website": "https://www.marlonwalksla.com", "whatsapp": PHONE,
        "distance": {"pier_to_canals": "about 3 mi / 5 km", "all_8_stops": "3.8 mi / 6.1 km"},
        "stops": [{"order": i, "name": n, "look_for": c, "miles_from_start": mi, "lat": s[0], "lon": s[1]} for i, ((n, c), mi, s) in enumerate(zip(d["stops"], MILES, m.STOPS), 1)],
        "transit": {"arrive": strip(t["metro"]), "walk": strip(t["short"]), "return": strip(t["back"])},
        "parking": [{"symbol": "P", "near": n, "address": f"{s}, {'Venice' if z == '90291' else 'Santa Monica'}, CA {z}"} for n, s, z in d["park"]],
        "restrooms": [{"address": a} for a in WC],
        "local_pick": {**PICK, "label": t["pick"], "try": ["Spicy Tuna Bowl", "Lomo Bowl"], "service": t["pick_s"], "hours": "[Verify before publish: current and holiday hours]", "menu_prices": "see ordering page"},
        "private_tours": {"price": t["price"], "group": t["price_s"], "tours": [{"name": a, "details": b} for a, b in t["list"]], "contact": WA},
        "map_credit": "© OpenStreetMap, Overture Maps", "note": t["check"]}


def markdown(l):
    o, t = data(l), T[l]
    L = [f"# {o['guide']}", "", f"{t['sub']} {WEB}, WhatsApp {PHONE}", "", strip(t["dist"]), "", f"## {t['p2']}", ""]
    L += [f"{s['order']}. **{s['name']}** ({s['miles_from_start']} mi): {s['look_for']}" for s in o["stops"]]
    L += ["", f"## {t['h_go']}", "", "- " + o["transit"]["arrive"], "- " + o["transit"]["walk"], "- " + o["transit"]["return"], "", f"## {t['h_park']}", ""] + [f"- P {p['near']}: {p['address']}" for p in o["parking"]]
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
