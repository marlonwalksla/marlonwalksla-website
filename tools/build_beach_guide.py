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
        6: '<path d="M16 24v76M114 24v76M16 38q49 16 98 0"/><text x="65" y="72" text-anchor="middle" stroke="none" fill="#155C2C" style="font:400 27px Lilita One;letter-spacing:2px">VENICE</text>',
        7: '<path d="M30 62h70" stroke-width="7"/><path d="M34 40v44M22 48v28M96 40v44M108 48v28" stroke-width="9"/>'}
WEB, PHONE, WA = "marlonwalksla.com", "+1 (269) 267-0410", "https://wa.me/12692670410"
PICK = dict(name=PK["name"], address=f"{PK['street']}, Venice, CA {PK['zip']}", plus_code="XGVC+6C Venice, Los Angeles, CA", phone=PK["phone"], order=PK["order"], lat=33.993058, lon=-118.4789696)
T = {"en": dict(title="Santa Monica to Venice Beach", sub="Explore with Marlon and Ernesto", dist="<b>About 3 miles</b> (4.8 km) from the Pier to the canals. All 8 places: 3.8 miles (6.1 km). Flat, and you can skip any stop.",
        h_dist="The walk", h_go="Getting there", bring="Bring comfy shoes, water and a layer for the ocean breeze.", short="<b>About 3 miles</b> from the Pier to the canals. Flat and easy.", h_metro="By Metro", metro="<b>Metro E Line</b> to Downtown Santa Monica, the last stop.", back="<b>To go back:</b> Big Blue Bus Line 1 from Venice to Santa Monica.", h_park="Where to park",
        p2="What you're looking for", p2s="The eight places, in order", at="mi", start="Start", pick="Local pick", pick_w="Peruvian food right on the boardwalk. Marlon likes this place and has met the owners.", pick_s="Eat there or pick up", pick_h="Check today's hours and the menu before you go:",
        p3="Explore it with a guide", p3p="Marlon shows you the way, tells you the stories and takes your photos with an instant camera. Ernesto, his piñata donkey, comes along too.", price=f"From ${tp.RATE} an hour", price_s="For your whole group, up to 4 people", tours="Private tours",
        list=[("Santa Monica and Venice Beach", "On foot, 2 hours or more"), ("Hollywood Sign and Sunset Hike", "4 hours, Marlon drives"), ("Date Night in Beverly Hills", "3 hours, Marlon drives"), ("LA in a Day", "8 hours, Marlon drives")],
        cta="Message Marlon on WhatsApp", ctas="Send your date, how many people and what you want to see. In English or Spanish.", msg="Hi Marlon! I have your beach guide. I'd like to explore Santa Monica and Venice Beach.", foot="Private tours", wa="WhatsApp", check="Hours and prices change. Check before you go.", made="January 2027",
        alt_m="Marlon on the Santa Monica Pier", alt_g="Marlon with a group on Venice Beach at sunset"),
     "es": dict(title="De Santa Monica a Venice Beach", sub="Explora con Marlon y Ernesto", dist="<b>Unas 3 millas</b> (4.8 km) del muelle a los canales. Los 8 lugares: 3.8 millas (6.1 km). Es plano, y puedes saltarte paradas.",
        h_dist="El camino", h_go="Cómo llegar", bring="Trae zapatos cómodos, agua y algo para el viento del mar.", short="<b>Unas 3 millas</b> del muelle a los canales. Plano y fácil.", h_metro="En Metro", metro="<b>Línea E del Metro</b> hasta Downtown Santa Monica, la última parada.", back="<b>Para regresar:</b> línea 1 del Big Blue Bus, de Venice a Santa Monica.", h_park="Dónde estacionar",
        p2="Qué buscar", p2s="Los ocho lugares, en orden", at="mi", start="Inicio", pick="Favorito local", pick_w="Comida peruana en el malecón. A Marlon le gusta este lugar y conoce a los dueños.", pick_s="Come ahí o pide para llevar", pick_h="Revisa el horario de hoy y el menú antes de ir:",
        p3="Explora con un guía", p3p="Marlon te lleva, te cuenta las historias y te toma fotos con una cámara instantánea. Ernesto, su burrito piñata, también viene.", price=f"Desde ${tp.RATE} por hora", price_s="Para todo tu grupo, hasta 4 personas", tours="Tours privados",
        list=[("Santa Monica y Venice Beach", "A pie, 2 horas o más"), ("Letrero de Hollywood y atardecer", "4 horas, Marlon maneja"), ("Noche en Beverly Hills", "3 horas, Marlon maneja"), ("Los Ángeles en un día", "8 horas, Marlon maneja")],
        cta="Escríbele a Marlon por WhatsApp", ctas="Manda tu fecha, cuántos son y qué quieren ver. En español o en inglés.", msg="¡Hola Marlon! Tengo tu guía de la playa. Quiero explorar Santa Monica y Venice Beach.", foot="Tours privados", wa="WhatsApp", check="Los horarios y precios cambian. Revisa antes de ir.", made="Enero de 2027",
        alt_m="Marlon en el muelle de Santa Monica", alt_g="Marlon con un grupo en Venice Beach al atardecer")}
ERN = CDN + "6b1cbb3302632ba37dcc29b2_ernesto-santa-monica-204.avif"
CSS = """@page{margin:0}*{box-sizing:border-box}body{margin:0;font:500 20px/1.3 Nunito;color:#1D242B;background:#FFF;-webkit-print-color-adjust:exact}
.pg{position:relative;width:1080px;height:1396px;overflow:hidden;break-after:page;background:#FFFDF8}.pg:last-child{break-after:auto}h1,h2,h3,p,ul{margin:0;padding:0}ul{list-style:none}a{color:#155C2C;font-weight:700}b{font-weight:800}
.hd{display:flex;align-items:center;justify-content:space-between;height:112px;padding:0 36px;background:#155C2C;color:#FFF}.hd h1{font:400 47px/1 Lilita One;white-space:nowrap}html[lang=es] .hd h1{font-size:44px}.hd p{font:700 34px/1 Caveat;color:#FFE7A8;white-space:nowrap}
.ft{position:absolute;left:0;right:0;bottom:0;height:62px;display:flex;gap:34px;align-items:center;justify-content:center;background:#155C2C;color:#FFF;font:600 23px Fredoka}.ft a{color:#FFF;font-weight:600;text-decoration:none}
.bar{background:#1D242B;color:#FFF;font:400 24px/40px Lilita One;padding:0 14px}.two{display:grid;grid-template-columns:524px 460px;gap:24px;padding:20px 36px 0}
.row{display:grid;grid-template-columns:44px 176px 1fr;gap:12px;align-items:start;padding:12px 4px 12px 6px;min-height:98px}.row+.row{border-top:2px solid #E4DFD2}.no{width:42px;height:42px;border-radius:50%;background:#1F7A3D;color:#FFF;font:400 25px/42px Lilita One;text-align:center}.row h3{font:400 23px/1.1 Lilita One}.row small{display:block;font:600 17px/1.3 Fredoka;color:#1F7A3D;margin-top:3px}.row p{font-size:19.5px;line-height:1.28}
.know h3,.lab{font:400 23px/1.2 Lilita One}.know p{margin-top:4px}
.go{background:#DFF0E3;padding:10px 14px}.go+.go{border-top:2px solid #FFF}.pk{background:#DDE7F7;padding:4px 14px 6px}.pk li{display:grid;grid-template-columns:34px 1fr auto;gap:10px;align-items:center;padding:4px 0}.pk li+li{border-top:2px solid #FFF}.pk i{background:#1F4FA3;color:#FFF;border-radius:6px;font:600 20px/30px Fredoka;text-align:center}.pk a{color:#1D3F80}.blue{background:#1F4FA3}.green{background:#1F7A3D}
.map{display:block;border:5px solid #1F7A3D;margin-top:12px}.in{padding:20px 36px 0}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:14px}.s{background:#FFF;border:2px solid #E4DFD2;border-radius:14px;overflow:hidden}.s .im{position:relative;height:146px;background:#DFF0E3}.s img{width:100%;height:100%;object-fit:cover;display:block}.s svg{width:100%;height:100%;padding:24px 30px;fill:none;stroke:#155C2C;stroke-width:5;stroke-linecap:round}.s .no{position:absolute;left:8px;top:8px;border:3px solid #FFF;width:46px;height:46px;line-height:39px;background:#155C2C}.s h3{font:400 21px/1.15 Lilita One;padding:9px 12px 10px}
.pick{display:grid;grid-template-columns:132px 1fr;gap:24px;align-items:center;margin-top:18px;background:#FFF6DA;border:5px solid #F5B82E;padding:16px 22px}.pick>svg{width:132px}.pick h3{font:400 36px/1.1 Lilita One}.tag{display:inline-block;background:#F5B82E;color:#3A2500;border-radius:99px;padding:2px 16px;font:600 20px Fredoka}.pick p{font-size:22px;line-height:1.35}
.t{display:grid;grid-template-columns:330px 1fr;gap:24px;margin-top:14px}.t img{width:100%;height:296px;object-fit:cover;display:block}.pr{font:400 40px/1.1 Lilita One;color:#155C2C}.tl li{display:flex;justify-content:space-between;gap:16px;padding:5px 0;font-size:21px}.tl li+li{border-top:2px solid #E4DFD2}.cta{display:block;margin-top:12px;background:#157A3B;border-radius:14px;color:#FFF;text-align:center;padding:11px;text-decoration:none;font:400 27px/1.2 Lilita One}"""
GMAP = "https://www.google.com/maps/search/?api=1&query="
from urllib.parse import quote


def km(mi, l): return f"{mi:.1f} mi / {mi*1.609:.1f} km" if mi else T[l]["start"]
def parking(l): return "".join(f'<li><i>{"ABCDE"[i]}</i><span>{n}</span><a href="{GMAP}{quote(s + ", " + z)}">{s}</a></li>' for i, (n, s, z) in enumerate(TOURS["walk"][l]["park"]))


def html_pages(l, base):
    """One sheet, front and back, laid out like the Zion park guide: places on the left, how to get there and the map on the right."""
    t, d = T[l], TOURS["walk"][l]
    hd = lambda h: f'<div class="hd"><h1>{h}</h1><p>{t["sub"]}</p></div>'
    ft = f'<div class="ft"><a href="https://www.marlonwalksla.com">{WEB}</a><span>{t["wa"]} <a href="{WA}">{PHONE}</a></span></div>'
    row = ["<div class='row'><div class='no'>%d</div><div><h3>%s</h3><small>%s</small></div><p>%s</p></div>" % (i, n, km(mi, l), x) for i, ((n, x), mi) in enumerate(zip(d["stops"], MILES), 1)]
    cards = "".join(f'<div class="s"><div class="im">{f"""<img src="{PHOTO[i]}" alt="">""" if i in PHOTO else f"""<svg viewBox="0 0 130 120">{DRAW[i]}</svg>"""}<span class="no">{i}</span></div><h3>{n}</h3></div>' for i, (n, _) in enumerate(d["stops"], 1))
    tours = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in t["list"])
    return f'''<!doctype html><html lang="{l}"><meta charset="utf-8"><title>{t["title"]} | MarlonWalksLA</title><link rel="stylesheet" href="fonts/local.css"><style>{CSS}</style>
<section class="pg">{hd(t["title"])}<div class="two"><div><div class="bar">Santa Monica</div>{"".join(row[:3])}<div class="bar">Venice</div>{"".join(row[3:])}<div class="bar blue">{t["h_park"]}</div><ul class="pk">{parking(l)}</ul></div>
<div><div class="bar green">{t["h_go"]}</div><p class="go">{t["metro"]}</p><p class="go">{t["back"]}</p><div class="go know"><h3>{t["h_dist"]}</h3><p>{t["dist"]}</p><p>{t["bring"]}</p></div>{m.svg(base, l, True).replace(f'width="{m.W}" height="{m.H}">', 'width="460">', 1)}</div></div>{ft}</section>
<section class="pg">{hd(t["p2"])}<div class="in"><div class="bar">{t["p2s"]}</div><div class="g">{cards}</div>
<div class="pick"><svg viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="#F5B82E"/><g fill="#1D242B">{m.ICON["f"]}</g></svg><div><span class="tag">{t["pick"]}</span><h3>{PICK["name"]}</h3><p>{t["pick_w"]} {t["pick_s"]}.</p><p><a href="{GMAP}{quote("Peruvian Bowl, " + PICK["address"])}">{PICK["address"]}</a> &middot; {PICK["phone"]}</p><p>{t["pick_h"]} <a href="{PICK["order"]}">food.orders.co/peruvianbowl</a></p></div></div>
<div class="bar" style="margin-top:18px">{t["p3"]}</div><div class="t"><img src="{CDN}6b19185d81f4fa6a55e01ee0_guest-santa-monica-venice-sunset-group.webp" style="object-position:22% 50%" alt="{t["alt_g"]}"><div><div style="display:grid;grid-template-columns:1fr 92px;gap:12px"><div><p>{t["p3p"]}</p><p class="pr" style="margin-top:6px">{t["price"]}</p><p>{t["price_s"]}</p></div><img src="{ERN}" alt="Ernesto" style="height:160px;width:auto;justify-self:end"></div><ul class="tl">{tours}</ul></div></div>
<a class="cta" href="{WA}?text={quote(t["msg"])}">{t["cta"]} &middot; {PHONE}</a></div>{ft}</section></html>'''


def story(l, base):
    """Phone picture: names and short notes on the left, map on the right, parking and Metro below."""
    t, d = T[l], TOURS["walk"][l]
    li = "".join(f"<li><i>{i}</i><div><b>{n}</b><span>{x.split('. ')[0].rstrip('.')}</span></div></li>" for i, (n, x) in enumerate(d["stops"], 1))
    pk = "".join(f'<li><i>{"ABCDE"[i]}</i><b>{s}</b></li>' for i, (_, s, _) in enumerate(d["park"]))
    return f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>*{{box-sizing:border-box}}body,h1,p,ul{{margin:0;padding:0}}ul{{list-style:none}}.st{{width:1080px;height:1920px;background:#FFFDF8;position:relative;overflow:hidden;font:600 27px/1.22 Nunito;color:#1D242B}}
.h{{background:#155C2C;color:#FFF;height:172px;padding-top:26px;text-align:center}}h1{{font:400 {70 if l == "en" else 64}px/1 Lilita One}}.h p{{font:700 46px/1.1 Caveat;color:#FFE7A8;margin-top:8px}}
.r{{display:grid;grid-template-columns:1fr 590px;gap:20px;padding:20px 24px 0}}.a{{display:flex;flex-direction:column;justify-content:space-between}}.a li{{display:grid;grid-template-columns:46px 1fr;gap:10px;padding:8px 0;flex:1;align-items:start}}.a li+li{{border-top:2px solid #E4DFD2}}i{{font:400 27px/46px Lilita One;width:46px;height:46px;border-radius:50%;background:#1F7A3D;color:#FFF;text-align:center}}.a b{{display:block;font:400 30px/1.05 Lilita One}}.a span{{display:block;margin-top:3px}}.map{{display:block;border:5px solid #1F7A3D}}
.b{{display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:18px 24px 0}}.x{{padding:16px 22px;height:382px;font-size:30px;line-height:1.28}}.x h2{{font:400 38px/1.1 Lilita One;margin:0 0 8px}}.x li{{display:flex;gap:14px;align-items:center;padding:5px 0}}.x i{{background:#1F4FA3;border-radius:8px;font-family:Fredoka}}.x p+p{{margin-top:8px}}.x{{height:374px!important}}.w{{margin:16px 24px 0;text-align:center;font-size:32px;line-height:1.25}}.k{{background:#FFF6DA;border:5px solid #F5B82E;padding:10px}}
.f{{position:absolute;left:0;right:0;bottom:0;height:92px;background:#155C2C;color:#FFF;font:600 37px/92px Fredoka;text-align:center}}</style>
<div class="st"><div class="h"><h1>{t["title"]}</h1><p>{t["sub"]}</p></div><div class="r"><ul class="a">{li}</ul>{m.svg(base, l, True).replace(f'width="{m.W}" height="{m.H}">', 'width="590">', 1)}</div>
<div class="b"><div class="x" style="background:#DDE7F7"><h2>{t["h_park"]}</h2><ul>{pk}</ul></div><div class="x" style="background:#DFF0E3"><h2>{t["h_metro"]}</h2><p>{t["metro"]}</p><p>{t["back"]}</p></div></div><p class="w">{t["short"]}</p><p class="w k"><b>{t["pick"]}: {PICK["name"]}</b><br>{PICK["address"].split(",")[0]}, Venice</p><div class="f">{WEB} &middot; WhatsApp {PHONE}</div></div>'''


def strip(s): return s.replace("<b>", "").replace("</b>", "")


def data(l):
    t, d = T[l], TOURS["walk"][l]
    return {"guide": t["title"], "language": l, "updated": "2027-01-01", "by": "MarlonWalksLA", "hosts": "Marlon and Ernesto" if l == "en" else "Marlon y Ernesto", "website": "https://www.marlonwalksla.com", "whatsapp": PHONE,
        "distance": {"pier_to_canals": "about 3 mi / 4.8 km", "all_8_stops": "3.8 mi / 6.1 km"},
        "stops": [{"order": i, "name": n, "look_for": c, "miles_from_start": mi, "lat": s[0], "lon": s[1]} for i, ((n, c), mi, s) in enumerate(zip(d["stops"], MILES, m.STOPS), 1)],
        "transit": {"arrive": strip(t["metro"]), "return": strip(t["back"])},
        "parking": [{"near": n, "address": f"{s}, {'Venice' if z == '90291' else 'Santa Monica'}, CA {z}"} for n, s, z in d["park"]],
        "local_pick": {**PICK, "label": t["pick"], "service": t["pick_s"], "hours": "[Verify before publish]", "menu_prices": "see ordering page"},
        "private_tours": {"price": t["price"], "group": t["price_s"], "tours": [{"name": a, "details": b} for a, b in t["list"]], "contact": WA},
        "map_credit": "© OpenStreetMap, Overture Maps", "note": t["check"]}


def markdown(l):
    o, t = data(l), T[l]
    L = [f"# {o['guide']}", "", f"{t['sub']}. {WEB}, WhatsApp {PHONE}", "", strip(t["dist"]), "", f"## {t['p2']}", ""]
    L += [f"{s['order']}. **{s['name']}** ({s['miles_from_start']} mi): {s['look_for']}" for s in o["stops"]]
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
