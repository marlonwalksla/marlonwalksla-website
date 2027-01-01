#!/usr/bin/env python3
"""Santa Monica to Venice Beach guide, EN + ES, from one set of facts (Marlon's guide standard, Jan 1, 2027):
  guide-{l}.html   3 pages, 4:5 (1080 x 1350), printed to PDF by render in build_beach_guide.js (real, selectable text)
  story-{l}.html   1080 x 1920 picture for WhatsApp and Stories
  *.md, *.json     the same facts for AI tools
Names, parking and short lines come from build_tour_pages.TOURS, the map from build_beach_map.
Run: build_beach_guide.py <tiles.pkl> <workdir with fonts/> <outdir>, then node build_beach_guide.js <workdir> <outdir>.
Missing photos show a drawing, so add one in PHOTO when Marlon sends it (skate park, sign, Muscle Beach)."""
import json, sys
from pathlib import Path
import build_beach_map as m
import tour_prices as tp
from build_tour_pages import TOURS, ROOT, PICK as PK, STOP_GEO

CDN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/"
IMG = (ROOT / "page-embeds/place-img").as_uri() + "/"
PHOTO = {1: IMG + "santa-monica-05.webp", 2: IMG + "santa-monica-07.webp", 3: CDN + "6b1c590c28308179791bc38f_marlon-santa-monica-pier-square.webp", 4: IMG + "venice-beach-01.webp", 8: IMG + "venice-canals-04.webp"}
DRAW = {5: '<path d="M14 62q0 30 30 30h42q30 0 30-30" /><path d="M40 42h50" stroke-width="8"/><circle cx="50" cy="54" r="5"/><circle cx="80" cy="54" r="5"/>',
        6: '<path d="M16 24v76M114 24v76M16 38q49 16 98 0"/><text x="65" y="72" text-anchor="middle" stroke="none" fill="#155C2C" style="font:400 27px Lilita One;letter-spacing:2px">VENICE</text>',
        7: '<path d="M30 62h70" stroke-width="7"/><path d="M34 40v44M22 48v28M96 40v44M108 48v28" stroke-width="9"/>'}
MI = [0, .21, .70, 2.49, 2.96, 3.15, 3.38, 3.79]  # miles walked at each stop, Google walking route, Dec 31, 2026
WEB, PHONE, WA = "marlonwalksla.com", "+1 (269) 267-0410", "https://wa.me/12692670410"
PICK = dict(name=PK["name"], address=f"{PK['street']}, Venice, CA {PK['zip']}", plus_code="XGVC+6C Venice, Los Angeles, CA", phone=PK["phone"], order=PK["order"], lat=33.993058, lon=-118.4789696)
CUE = {"en": ["No cars, and dinosaurs made of plants", "Palm trees on a bluff, with the beach right below", "The Route 66 sign, the Ferris wheel and the neon arch", "Murals, street artists and little shops facing the sand", "Concrete bowls on the sand, with the ocean behind", "Big VENICE letters over Windward Ave, at Pacific Ave", "The outdoor gym next to the boardwalk", "White bridges, small boats and quiet gardens"],
       "es": ["Tres cuadras sin autos, y dinosaurios hechos de plantas", "Palmeras en el acantilado, con la playa justo abajo", "La Ruta 66, la rueda de la fortuna y el arco de neón", "Murales, artistas y tienditas frente a la arena", "Rampas de concreto en la arena, con el mar atrás", "Letras grandes sobre Windward Ave, en Pacific Ave", "El gimnasio al aire libre junto al malecón", "Puentes blancos, lanchitas y jardines tranquilos"]}
T = {"en": dict(title="Santa Monica to Venice Beach", sub="Explore with Marlon and Ernesto", dist="<b>About 3 miles</b> (4.8 km) from the Pier to the canals. All 8 places: 3.8 miles (6.1 km). Flat, and you can skip any stop.",
        h_dist="The walk", h_metro="By Metro", metro="<b>Metro E Line</b> to Downtown Santa Monica, the last stop.", back="<b>To go back:</b> Big Blue Bus Line 1 from Venice to Santa Monica.", h_park="Where to park",
        p2="What you're looking for", p2s="Eight places, in order", at="mi", start="Start", pick="Local pick", pick_w="Peruvian food right on the boardwalk. Marlon likes this place and has met the owners.", pick_s="Eat there or pick up", pick_h="Check today's hours and the menu before you go:",
        p3="Explore it with a guide", p3p="Marlon shows you the way, tells you the stories and takes your photos with an instant camera. Ernesto, his piñata donkey, comes along too.", price=f"From ${tp.RATE} an hour", price_s="For your whole group, up to 4 people", tours="Private tours",
        list=[("Santa Monica and Venice Beach", "On foot, 2 hours or more"), ("Hollywood Sign and Sunset Hike", "4 hours, Marlon drives"), ("Date Night in Beverly Hills", "3 hours, Marlon drives"), ("LA in a Day", "8 hours, Marlon drives")],
        cta="Message Marlon on WhatsApp", ctas="Send your date, how many people and what you want to see. In English or Spanish.", msg="Hi Marlon! I have your beach guide. I'd like to explore Santa Monica and Venice Beach.", foot="Private tours", wa="WhatsApp", check="Hours and prices change. Check before you go.", made="January 2027",
        alt_m="Marlon on the Santa Monica Pier", alt_g="Marlon with a group on Venice Beach at sunset"),
     "es": dict(title="De Santa Monica a Venice Beach", sub="Explora con Marlon y Ernesto", dist="<b>Unas 3 millas</b> (4.8 km) del muelle a los canales. Los 8 lugares: 3.8 millas (6.1 km). Es plano, y puedes saltarte paradas.",
        h_dist="El camino", h_metro="En Metro", metro="<b>Línea E del Metro</b> hasta Downtown Santa Monica, la última parada.", back="<b>Para regresar:</b> línea 1 del Big Blue Bus, de Venice a Santa Monica.", h_park="Dónde estacionar",
        p2="Qué buscar", p2s="Ocho lugares, en orden", at="mi", start="Inicio", pick="Favorito local", pick_w="Comida peruana en el malecón. A Marlon le gusta este lugar y conoce a los dueños.", pick_s="Come ahí o pide para llevar", pick_h="Revisa el horario de hoy y el menú antes de ir:",
        p3="Explora con un guía", p3p="Marlon te lleva, te cuenta las historias y te toma fotos con una cámara instantánea. Ernesto, su burrito piñata, también viene.", price=f"Desde ${tp.RATE} por hora", price_s="Para todo tu grupo, hasta 4 personas", tours="Tours privados",
        list=[("Santa Monica y Venice Beach", "A pie, 2 horas o más"), ("Letrero de Hollywood y atardecer", "4 horas, Marlon maneja"), ("Noche en Beverly Hills", "3 horas, Marlon maneja"), ("Los Ángeles en un día", "8 horas, Marlon maneja")],
        cta="Escríbele a Marlon por WhatsApp", ctas="Manda tu fecha, cuántos son y qué quieren ver. En español o en inglés.", msg="¡Hola Marlon! Tengo tu guía de la playa. Quiero explorar Santa Monica y Venice Beach.", foot="Tours privados", wa="WhatsApp", check="Los horarios y precios cambian. Revisa antes de ir.", made="Enero de 2027",
        alt_m="Marlon en el muelle de Santa Monica", alt_g="Marlon con un grupo en Venice Beach al atardecer")}
ERN = CDN + "6b1cbb3302632ba37dcc29b2_ernesto-santa-monica-204.avif"
CSS = """@page{size:1080px 1350px;margin:0}*{box-sizing:border-box}body{margin:0;font:500 27px/1.32 Nunito;color:#1D242B;background:#FBF6EA;-webkit-print-color-adjust:exact}
.pg{position:relative;width:1080px;height:1350px;padding:38px 44px 0;background:#FBF6EA;overflow:hidden;break-after:page}.pg:last-child{break-after:auto}
h1,h2,h3,p{margin:0}h1{font:400 62px/1.05 Lilita One}.hand{font:700 44px/1.1 Caveat;color:#A3264F}h3{font:400 31px/1.1 Lilita One;margin:0 0 8px}a{color:#155C2C;font-weight:700}b{font-weight:800}
.ft{position:absolute;left:0;right:0;bottom:0;height:78px;display:flex;gap:30px;align-items:center;justify-content:center;background:#155C2C;color:#FFF;font:600 27px Fredoka}.ft a{color:#FFF;font-weight:600;text-decoration:none}
.card{background:#FFF;border-radius:20px;border-top:6px solid #1F7A3D;padding:18px 20px}.p1{display:grid;grid-template-columns:618px 1fr;gap:24px;margin-top:18px}.p1 svg{display:block;width:618px;height:auto;border-radius:18px}.side{display:flex;flex-direction:column;gap:16px;font-size:24.5px}.side .card p+p{margin-top:8px}
.pk{list-style:none;margin:0;padding:0}.pk li{padding:7px 0;line-height:1.22}.pk li+li{border-top:2px solid #EFE8D6}.pk a{display:block}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:14px}.s{background:#FFF;border-radius:18px;overflow:hidden}.s .im{position:relative;height:166px;background:#DFF0E3}.s img{width:100%;height:100%;object-fit:cover;display:block}.s svg{width:100%;height:100%;padding:26px 30px;fill:none;stroke:#155C2C;stroke-width:5;stroke-linecap:round}
.n{position:absolute;left:10px;top:10px;width:48px;height:48px;border-radius:50%;background:#155C2C;color:#FFF;font:400 29px/42px Lilita One;text-align:center;border:3px solid #FFF}.s div+div{padding:12px 14px 14px;height:204px}.s h3{font-size:27px;margin:0 0 4px}.s p{font-size:22.5px;line-height:1.25}.s small{display:block;font:600 20px Fredoka;color:#1F7A3D;margin-bottom:5px}
.pick{display:grid;grid-template-columns:150px 1fr;gap:24px;align-items:center;margin-top:20px;background:#FFF;border-radius:20px;border-top:6px solid #F5B82E;padding:18px 24px}.pick>svg{width:150px}.pick h3{font-size:36px;margin:0}.tag{display:inline-block;background:#FFE7A8;color:#5B3800;border-radius:99px;padding:3px 16px;font:600 22px Fredoka}.pick p{font-size:24px;line-height:1.3}
.two{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:20px}.two img{width:100%;height:325px;object-fit:cover;border-radius:20px;display:block}.hero3{display:grid;grid-template-columns:1fr 190px;gap:24px;align-items:center}.hero3 img{height:232px;justify-self:center}
.pr{font:400 50px/1.1 Lilita One;color:#155C2C}.tl{list-style:none;margin:0;padding:0}.tl li{display:flex;justify-content:space-between;gap:20px;padding:10px 0;font-size:27px}.tl li+li{border-top:2px solid #EFE8D6}.cta{display:block;margin-top:20px;background:#157A3B;border-radius:20px;color:#FFF;text-align:center;padding:20px;text-decoration:none}.cta b{display:block;font:400 42px/1.15 Lilita One}.cta span{font:600 31px Fredoka}"""
GMAP = "https://www.google.com/maps/search/?api=1&query="
from urllib.parse import quote


def html_pages(l, base):
    t, d = T[l], TOURS["walk"][l]
    ft = f'<div class="ft"><a href="https://www.marlonwalksla.com">{WEB}</a><span>{t["wa"]} <a href="{WA}">{PHONE}</a></span></div>'
    park = "".join(f'<li><b>{n}</b><a href="{GMAP}{quote(s + ", " + z)}">{s}</a></li>' for n, s, z in d["park"])
    cards = ""
    for i, ((name, _), cue, mi) in enumerate(zip(d["stops"], CUE[l], MI), 1):
        im = f'<img src="{PHOTO[i]}" alt="">' if i in PHOTO else f'<svg viewBox="0 0 130 120">{DRAW[i]}</svg>'
        cards += f'<div class="s"><div class="im">{im}<span class="n">{i}</span></div><div><small>{t["start"] if not mi else f"{mi:.1f} mi / {mi*1.609:.1f} km"}</small><h3>{name}</h3><p>{cue}</p></div></div>'
    tours = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["list"])
    return f'''<!doctype html><html lang="{l}"><meta charset="utf-8"><title>{t["title"]} | MarlonWalksLA</title><link rel="stylesheet" href="fonts/local.css"><style>{CSS}</style>
<section class="pg"><h1>{t["title"]}</h1><p class="hand">{t["sub"]}</p><div class="p1">{m.svg(base, l)}<div class="side">
<div class="card"><h3>{t["h_dist"]}</h3><p>{t["dist"]}</p></div><div class="card"><h3>{t["h_park"]}</h3><ul class="pk">{park}</ul></div><div class="card"><h3>{t["h_metro"]}</h3><p>{t["metro"]}</p><p>{t["back"]}</p></div></div></div>{ft}</section>
<section class="pg"><h1>{t["p2"]}</h1><p class="hand">{t["p2s"]}</p><div class="g">{cards}</div>
<div class="pick"><svg viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="#F5B82E"/><g fill="#1D242B">{m.ICON["f"]}</g></svg><div><span class="tag">{t["pick"]}</span><h3>{PICK["name"]}</h3><p>{t["pick_w"]} {t["pick_s"]}.</p><p><a href="{GMAP}{quote("Peruvian Bowl, " + PICK["address"])}">{PICK["address"]}</a> &middot; {PICK["phone"]}</p><p>{t["pick_h"]} <a href="{PICK["order"]}">food.orders.co/peruvianbowl</a></p></div></div>{ft}</section>
<section class="pg"><div class="hero3"><div><h1>{t["p3"]}</h1><p class="hand">{t["sub"]}</p><p style="margin-top:8px">{t["p3p"]}</p></div><img src="{ERN}" alt="Ernesto"></div>
<div class="two"><img src="{PHOTO[3]}" style="object-position:50% 25%" alt="{t["alt_m"]}"><img src="{CDN}6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp" alt="{t["alt_g"]}"></div>
<div class="card" style="margin-top:20px"><p class="pr">{t["price"]}</p><p>{t["price_s"]}</p><h3 style="margin-top:14px">{t["tours"]}</h3><ul class="tl">{tours}</ul></div>
<a class="cta" href="{WA}?text={quote(t["msg"])}"><b>{t["cta"]}</b><span>{PHONE}</span></a><p style="text-align:center;margin-top:14px;font-size:25px">{t["ctas"]}</p>{ft}</section></html>'''


def story(l, base):
    t = T[l]
    return f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>body{{margin:0}}.st{{width:1080px;height:1920px;background:#FBF6EA;text-align:center;padding-top:20px;box-sizing:border-box;position:relative}}h1{{font:400 {66 if l == "en" else 62}px/1 Lilita One;color:#1D242B;margin:0}}p{{font:700 46px/1.05 Caveat;color:#A3264F;margin:4px 0 12px}}svg{{display:block;margin:0 auto;width:970px;height:auto;border-radius:20px}}.f{{position:absolute;left:0;right:0;bottom:0;height:84px;background:#155C2C;color:#FFF;font:600 35px/84px Fredoka}}</style>
<div class="st"><h1>{t["title"]}</h1><p>{t["sub"]}</p>{m.svg(base, l)}<div class="f">{WEB} &middot; WhatsApp {PHONE}</div></div>'''


def strip(s): return s.replace("<b>", "").replace("</b>", "")


def data(l):
    t, d = T[l], TOURS["walk"][l]
    return {"guide": t["title"], "language": l, "updated": "2027-01-01", "by": "MarlonWalksLA", "hosts": "Marlon and Ernesto" if l == "en" else "Marlon y Ernesto", "website": "https://www.marlonwalksla.com", "whatsapp": PHONE,
        "distance": {"pier_to_canals": "about 3 mi / 4.8 km", "all_8_stops": "3.8 mi / 6.1 km"},
        "stops": [{"order": i, "name": n, "look_for": c, "miles_from_start": mi, "lat": s[0], "lon": s[1]} for i, ((n, _), c, mi, s) in enumerate(zip(d["stops"], CUE[l], MI, m.STOPS), 1)],
        "transit": {"arrive": strip(t["metro"]), "return": strip(t["back"])},
        "parking": [{"near": n, "address": f"{s}, {'Venice' if z == '90291' else 'Santa Monica'}, CA {z}"} for n, s, z in d["park"]],
        "local_pick": {**PICK, "label": t["pick"], "service": t["pick_s"], "hours": "[Verify before publish]", "menu_prices": "see ordering page"},
        "private_tours": {"price": t["price"], "group": t["price_s"], "tours": [{"name": a, "details": b} for a, b in t["list"]], "contact": WA},
        "map_credit": "© OpenStreetMap, Overture Maps", "note": t["check"]}


def markdown(l):
    o, t = data(l), T[l]
    L = [f"# {o['guide']}", "", f"{t['sub']}. {WEB}, WhatsApp {PHONE}", "", strip(t["dist"]), "", f"## {t['p2']}", ""]
    L += [f"{s['order']}. **{s['name']}** ({s['miles_from_start']} mi): {s['look_for']}." for s in o["stops"]]
    L += ["", f"## {t['h_metro']}", "", o["transit"]["arrive"], "", o["transit"]["return"], "", f"## {t['h_park']}", ""] + [f"- {p['near']}: {p['address']}" for p in o["parking"]]
    L += ["", f"## {t['pick']}: {PICK['name']}", "", f"{t['pick_w']} {t['pick_s']}.", "", f"- {PICK['address']} ({PICK['plus_code']})", f"- {PICK['phone']}", f"- {t['pick_h']} {PICK['order']}", "- [Verify before publish]"]
    L += ["", f"## {t['tours']}", "", f"{t['price']}. {t['price_s']}.", ""] + [f"- {a}: {b}" for a, b in t["list"]] + ["", f"WhatsApp: {WA}", "", f"{t['check']} © OpenStreetMap, Overture Maps. {t['made']}."]
    return "\n".join(L) + "\n"


NAME = {"en": "santa-monica-venice-guide-en", "es": "guia-santa-monica-venice-es"}
if __name__ == "__main__":
    base, w, out = m.base(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    for l in T:
        (w / f"guide-{l}.html").write_text(html_pages(l, base)); (w / f"story-{l}.html").write_text(story(l, base))
        (out / f"{NAME[l]}.md").write_text(markdown(l)); (out / f"{NAME[l]}.json").write_text(json.dumps(data(l), ensure_ascii=False, indent=1))
