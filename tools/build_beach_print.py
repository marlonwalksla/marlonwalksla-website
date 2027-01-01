#!/usr/bin/env python3
"""Page 1 of the Santa Monica and Venice Beach guide for paper, in the Zion park sheet style (Marlon's brief, Jan 1, 2027).
Letter, 0.4 in margins, nothing printed outside the frame. The phone and PDF guide (build_beach_guide.py) is separate.
The rail is an even ruler in a straight line from the Pier; the signs and the list give walking distance (Google Maps, Jan 1, 2027).
Transit: Metro rail and Big Blue Bus schedule data. CHECKED below says which schedule; re-check both before every print run.
Run: build_beach_print.py <tiles.pkl> <workdir with fonts/>, then node build_beach_print.js <workdir> <outdir>."""
import math, sys
from pathlib import Path
import build_beach_map as m
from build_beach_guide import MARLON, TOURIST, WEB, PHONE
from build_beach_map import P, text, icon, INK, PINK, ROSE, SC

m.W, m.TOP, m.H = 1183, -76, 1700
W, TOP, H, RAIL = m.W, m.TOP, m.H, 112
ZERO = (34.00955, -118.49717)  # the Route 66 sign on the Pier
FOOD = "#B5452B"
MI = 1609.34
# walking metres from ZERO: Google Maps walking routes, Jan 1, 2027. Abbot Kinney = 1120 Abbot Kinney Blvd
WALK = {1: 920, 2: 703, 3: 0, 4: 3102, 5: 4446, 6: 3683, "bowl": 2725}
def dist(k, sep=" / "): return f"{WALK[k]/MI:.1f} mi{sep}{WALK[k]/1000:.1f} km" if WALK[k] else f"0 mi{sep}0 km"

T = {"en": dict(title="Santa Monica and Venice Beach", sub="Distances from Santa Monica Pier &middot; Print Guide", alt_m="Marlon on the Santa Monica Pier",
        last="Last rides", s1="<b>Metro E Line</b> leaves Santa Monica <b>11:56 PM</b>", s2="<b>Bus Route 1</b> leaves Venice <b>11:05 PM</b>, Sat and Sun <b>10:50 PM</b>", s3="Check live times",
        park="Parking", ptag=["Promenade shops", "Pier rides", "Halfway point", "Boardwalk north", "Canals access"], oneway="<b>Walking one way?</b> Park at P1 or P2, walk to Venice, then ride Route 1 back to Santa Monica.",
        loc="Locations", locs="Walking distance from the Pier", food="Food stop", bowl="Peruvian food on the boardwalk",
        rail=["Distance", "from Pier"], north="North", ocean="Pacific Ocean", key="Map key", k=["Parking", "Metro E Line", "Big Blue Bus Route 1", "Restrooms", "Peruvian Bowl (food)", "Area to explore"],
        tr="Public Transit", cols=["Metro E Line", "Bus Route 1"], rows=[("From", "Downtown Santa Monica", "Venice, Grand Blvd at Riviera Ave"), ("First", "4:37 AM", "6:00 AM<br>Sat, Sun 6:30 AM"), ("Last", "11:56 PM", "11:05 PM<br>Sat, Sun 10:50 PM"), ("Every", "8 to 10 min by day,<br>20 at night", "10 to 20 min by day,<br>20 to 30 at night"), ("Fare", "$1.75 tap", "$1.25 tap, $1.50 cash")],
        ver="Tap a TAP card or bank card. Winter 2027 times: verify live at metro.net and bigbluebus.com.", foot="Rail on the map: straight line from the Pier. Signs and list: walking distance.", made="Published January 2027",
        names=[["Third Street", "Promenade"], ["Palisades", "Park"], ["Santa", "Monica", "Pier"], ["Venice", "Beach"], ["Venice", "Canals"], ["Abbot", "Kinney"]],
        things=[[("s", "Shops", "A street with no cars"), ("m", "Performers", "Music and dance")], [("c", "Photo Spot", "Palms and sunset")], [("p", "Pacific Park", "Ferris wheel and rides"), ("m", "Live Music", "Out on the Pier"), ("t", "Route 66 Sign", "End of the Trail")],
                [("b", "Boardwalk", "Murals and artists"), ("k", "Skate Park", "Bowls by the ocean"), ("v", "Venice Sign", "Big street letters"), ("w", "Muscle Beach", "Outdoor gym")], [("g", "Bridges", "Over quiet canals")], [("f", "Food", "Restaurants and cafes"), ("s", "Shops", "Small stores")]]),
     "es": dict(title="Santa Monica y Venice Beach", sub="Distancias desde el muelle de Santa Monica &middot; Guía impresa", alt_m="Marlon en el muelle de Santa Monica",
        last="Últimas salidas", s1="<b>Metro línea E</b> sale de Santa Monica <b>11:56 PM</b>", s2="<b>Ruta 1</b> sale de Venice <b>11:05 PM</b>, sáb y dom <b>10:50 PM</b>", s3="Revisa en vivo",
        park="Estacionar", ptag=["Tiendas Promenade", "Juegos, muelle", "Medio camino", "Malecón norte", "Canales cerca"], oneway="<b>¿Solo de ida?</b> Estaciona en P1 o P2, camina a Venice y regresa a Santa Monica en la Ruta 1.",
        loc="Lugares", locs="Distancia a pie desde el muelle", food="Para comer", bowl="Comida peruana en el malecón",
        rail=["Distancia", "al muelle"], north="Norte", ocean="Océano Pacífico", key="Símbolos", k=["Estacionar", "Metro línea E", "Big Blue Bus Ruta 1", "Baños", "Peruvian Bowl (comida)", "Zona para explorar"],
        tr="Transporte público", cols=["Metro línea E", "Autobús Ruta 1"], rows=[("Desde", "Downtown Santa Monica", "Venice, Grand Blvd y Riviera Ave"), ("Primero", "4:37 AM", "6:00 AM<br>Sáb, dom 6:30 AM"), ("Último", "11:56 PM", "11:05 PM<br>Sáb, dom 10:50 PM"), ("Cada", "8 a 10 min de día,<br>20 de noche", "10 a 20 min de día,<br>20 a 30 de noche"), ("Tarifa", "$1.75 con tarjeta", "$1.25, efectivo $1.50")],
        ver="Paga con TAP o tarjeta de banco. Horario de invierno 2027: revisa en vivo en metro.net y bigbluebus.com.", foot="Regla del mapa: línea recta desde el muelle. Letreros y lista: distancia a pie.", made="Publicado en enero de 2027",
        names=[["Third Street", "Promenade"], ["Palisades", "Park"], ["Muelle", "de Santa", "Monica"], ["Venice", "Beach"], ["Canales", "de Venice"], ["Abbot", "Kinney"]],
        things=[[("s", "Tiendas", "Una calle sin autos"), ("m", "Artistas", "Música y baile")], [("c", "Para la foto", "Palmeras y atardecer")], [("p", "Pacific Park", "La rueda y juegos"), ("m", "Música en vivo", "En el muelle"), ("t", "Letrero Ruta 66", "End of the Trail")],
                [("b", "Malecón", "Murales y artistas"), ("k", "Skate Park", "Rampas frente al mar"), ("v", "Letrero de Venice", "Letras gigantes"), ("w", "Muscle Beach", "Gimnasio al aire libre")], [("g", "Puentes", "Sobre los canales")], [("f", "Comida", "Restaurantes y cafés"), ("s", "Tiendas", "Tiendas pequeñas")]])}
ADDR = ["1440 4th St", "1550 Pacific Coast Hwy", "2600 Barnard Way", "300 Ocean Front Walk", "2100 Ocean Front Walk"]
# where each sign sits (x, y) and the point of its area it points to
SIGN = {1: (652, -52, (592, 62)), 2: (126, -52, (448, 24)), 3: (126, 430, (326, 372)), 4: (126, 1064, (440, 1150)), 5: (664, 1534, (601, 1606)), 6: (740, 1290, (634, 1346))}
# spread out around the Pier and lower Venice: lat, lon, where the symbol sits, symbol
STAMPS = [(34.00855, -118.49760, 330, 262, "p"), (34.00800, -118.49895, 246, 262, "m"), (34.00955, -118.49717, 446, 446, "t"), (33.99050, -118.47722, 486, 1216, "b"), (33.98707, -118.47555, 300, 1340, "k"), (33.98769, -118.47228, 556, 1386, "v"), (33.98517, -118.47262, 300, 1448, "w")]
ON = [(574, 128, "s"), (579, 200, "m"), (475, 138, "c"), (526, 1606, "g"), (636, 1412, "s"), (692, 1496, "f")]
WC = [(528, 430), (486, 694), (418, 1596), (534, 306), (236, 352), (374, 1266)]
BUS_AT = (548, 1462)


def food(x, y, s=1):
    """Round food pin: not a number, not a pink symbol."""
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})"><path d="M0 0C-9 -16 -33 -28 -33 -54A33 33 0 1 1 33 -54C33 -28 9 -16 0 0Z" fill="{FOOD}" stroke="#FFF" stroke-width="4"/><g transform="translate(-23 -77) scale(1.15)" fill="#FFF">{m.ICON["f"]}</g></g>'


def badge(x, y, t, fill, r=24): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{fill}" stroke="#FFF" stroke-width="4"/>' + text(x, y + r * .46, t, r * 1.35, "#FFF", an="middle")


def sign(n, lines, d):
    x, y, (px, py) = SIGN[n]
    w, h = 80 + max([m.width(l, 44) for l in lines] + [m.width(d, 30, m.FRED)]) + 16, 64 + 44 * len(lines)
    right = x > px
    ex, my = x if right else x + w, min(max(py, y + 24), y + h - 24)
    s = f'<path d="M{px:.0f} {py:.0f}L{ex + (3 if right else -3):.0f} {my-16:.0f}V{my+16:.0f}Z" fill="{PINK}" stroke="#FFF" stroke-width="6" stroke-linejoin="round" paint-order="stroke"/>'
    s += f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="12" fill="#FFF" stroke="{ROSE}" stroke-width="4"/><path d="M{x+14} {y}h52v{h}h-52a12 12 0 0 1-12-12v-{h-24}a12 12 0 0 1 12-12z" fill="{PINK}"/>' + text(x + 34, y + h / 2 + 17, n, 48, INK, "Lilita One", 400, "middle")
    for i, l in enumerate(lines): s += text(x + 78, y + 46 + i * 44, l, 44, INK, "Lilita One", 400)
    return s + text(x + 78, y + h - 17, d, 30, INK)


def rail(t):
    y0 = P(*ZERO)[1]
    s = f'<rect y="{TOP}" width="{RAIL}" height="{H-TOP}" fill="#FFF"/><path d="M{RAIL} {TOP}V{H}" stroke="{INK}" stroke-width="3"/>'
    for i, l in enumerate(t["rail"]): s += text(RAIL / 2, TOP + 34 + i * 26, l, 23, INK, an="middle")
    k = -5
    while (y := y0 + k * .1 * MI * SC) < H:
        big = k % 5 == 0
        s += f'<path d="M{0 if big else RAIL-14} {y:.1f}H{RAIL}" stroke="{ROSE if k else INK}" stroke-width="{7 if big else 3}"/>'
        if big: s += text(RAIL / 2 - 7, y + 32, f"{abs(k)/10:.1f} mi" if k else "0 mi", 28, INK, an="middle") + text(RAIL / 2 - 7, y + 60, f"{abs(k)*MI/10000:.1f} km" if k else "0 km", 26, INK, an="middle", weight=500)
        k += 1
    return s


def compass(x, y, t):
    a = math.degrees(m.ROT)  # the map is turned, so true north leans right
    return text(x, y - 66, t["north"], 32, INK, an="middle", halo=8) + f'<circle cx="{x}" cy="{y}" r="50" fill="#FFF" stroke="{INK}" stroke-width="5"/><g transform="translate({x} {y}) rotate({a:.1f})"><path d="M0 -42L15 14L0 5Z" fill="{INK}"/><path d="M0 -42L-15 14L0 5Z" fill="#FFF" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M0 5V36" stroke="{INK}" stroke-width="5"/></g>'


def scalebar(x, y, lang):
    s, km, mi = "", 500 * SC, .5 * MI * SC
    for ln, yy, lab, up in ((km, y, "0.5 km", 1), (mi, y + 16, "0.5 mi", 0)):
        s += f'<rect x="{x}" y="{yy}" width="{ln:.1f}" height="12" fill="#FFF" stroke="{INK}" stroke-width="3"/><rect x="{x}" y="{yy}" width="{ln/2:.1f}" height="12" fill="{INK}"/>'
        ty = yy - 10 if up else yy + 40
        s += text(x, ty, "0", 27, INK, an="middle", halo=7) + text(x + ln, ty, lab, 27, INK, an="middle", halo=7)
    return s


def svg(base, l):
    t = T[l]
    s = base + f'<g transform="translate(262 900)">' + text(0, 0, t["ocean"], 38, "#1F5F80", "Nunito", 800, "middle") + "</g>" + rail(t)
    y = P(*m.CITY)[1]
    s += f'<path d="M{RAIL+8} {y:.0f}H{W}" stroke="{INK}" stroke-width="4" stroke-dasharray="14 10"/>'
    for x, an in ((RAIL + 16, "start"), (W - 16, "end")): s += text(x, y - 14, "Santa Monica", 32, INK, halo=8, an=an) + text(x, y + 38, "Venice", 32, INK, halo=8, an=an)
    for i, (la, lo, sx, sy, *_r) in enumerate(m.LOTS, 1):
        x, yy = P(la, lo)
        if math.hypot(sx - x, sy - yy) > 12: s += f'<path d="M{x:.0f} {yy:.0f}L{sx} {sy}" stroke="#1F4FA3" stroke-width="5"/><circle cx="{x:.0f}" cy="{yy:.0f}" r="7" fill="#1F4FA3" stroke="#FFF" stroke-width="3"/>'
        s += m.lot(sx, sy, i)
    s += badge(860, 322, "E", INK) + badge(549, 640, "1", m.BUS) + badge(545, 920, "1", m.BUS) + m.train(*P(*m.METRO), 62) + m.bus(*BUS_AT, 54)
    for la, lo, bx, by, k in STAMPS:
        x, yy = P(la, lo)
        s += f'<path d="M{x:.0f} {yy:.0f}L{bx} {by}" stroke="{INK}" stroke-width="4"/><circle cx="{x:.0f}" cy="{yy:.0f}" r="8" fill="{PINK}" stroke="{INK}" stroke-width="3"/>' + icon(k, bx - 27, by - 27, 54, PINK, INK, INK)
    for x, yy, k in ON: s += icon(k, x - 27, yy - 27, 54, PINK, INK, INK)
    for x, yy in WC: s += icon("r", x - 21, yy - 21, 42, INK, "#FFF", "#FFF")
    x, yy = P(*m.PICK[:2])
    s += f'<path d="M{x:.0f} {yy:.0f}L608 1124" stroke="{FOOD}" stroke-width="5"/><circle cx="{x:.0f}" cy="{yy:.0f}" r="8" fill="{FOOD}" stroke="#FFF" stroke-width="3"/>' + food(608, 1128) + text(652, 1072, "Peruvian Bowl", 36, FOOD, halo=9) + text(652, 1108, dist("bowl"), 30, INK, halo=9)
    for n in SIGN: s += sign(n, t["names"][n - 1], dist(n))
    s += compass(850, 590, t) + scalebar(820, 760, l) + text(RAIL + 12, H - 42, "© OpenStreetMap,", 25, INK, "Nunito", 800) + text(RAIL + 12, H - 14, "Overture Maps", 25, INK, "Nunito", 800)
    return f'<svg class="map" xmlns="http://www.w3.org/2000/svg" viewBox="0 {TOP} {W} {H-TOP}">{s}</svg>'


def pic(g, n=17): return f'<svg width="{n}" height="{n}" viewBox="0 0 40 40">{g}</svg>'


CSS = """@page{size:8.5in 11in;margin:0}*{box-sizing:border-box}body{margin:0;background:#FFF;color:#1D242B;font:600 11px/1.25 Nunito;-webkit-print-color-adjust:exact}h1,h2,h3,p,ul{margin:0;padding:0}ul{list-style:none}b{font-weight:800}
.pg{position:relative;width:816px;height:1056px;padding:.4in;overflow:hidden}.fr{height:100%;border:4px solid #E58AA4;display:flex;flex-direction:column}
.hd{position:relative;height:88px;background:#1D242B;color:#FFF;padding:10px 14px;flex:none}.hd .br{font:600 15px/1.1 Fredoka;color:#F3B6C6}.hd h1{font:400 29px/1.2 Lilita One;white-space:nowrap}.hd .su{font:600 13px/1.3 Fredoka}
.hd .ct{position:absolute;right:176px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;text-align:right;font:600 13px/1.4 Fredoka;white-space:nowrap}.hd .ct b{color:#F3B6C6;font-weight:600}.hd .ph{position:absolute;right:66px;top:9px;width:100px;height:70px;object-fit:cover;object-position:50% 30%;border:3px solid #F3B6C6}.hd .er{position:absolute;right:8px;bottom:2px;height:82px}
.st{flex:none;display:flex;justify-content:space-between;align-items:center;height:27px;padding:0 12px;background:#FBE3EA;border-bottom:2px solid #E58AA4;font-size:11.3px;white-space:nowrap}.st i{font:400 14px Lilita One}.st b{font:600 11.3px Fredoka}.st em{font-style:normal;font-weight:800;text-decoration:underline}
.bd{flex:1;min-height:0;display:grid;grid-template-columns:278px 1fr;gap:9px;padding:9px}.l{display:flex;flex-direction:column;min-height:0}
h2{font:400 15px/22px Lilita One;background:#1D242B;color:#FFF;padding:0 8px}h2 small{float:right;font:600 10px/22px Fredoka}
.pk li{display:grid;grid-template-columns:28px 1fr;gap:8px;align-items:center;padding:4px 4px;border-bottom:1px solid #8A8F94}.pk i,.k i{background:#1F4FA3;color:#FFF;border-radius:5px;font:600 13px/20px Fredoka;text-align:center}.pk b{display:block;font:600 12.5px/1.2 Fredoka}.nt{padding:5px 4px 8px;font-size:11px}
.lo{flex:1;display:flex;flex-direction:column}.a{flex:auto;display:grid;grid-template-columns:28px 1fr;gap:8px;padding:6px 4px 4px;border-bottom:1px solid #8A8F94}.no{width:27px;height:27px;border-radius:50%;background:#F3B6C6;font:400 16px/27px Lilita One;text-align:center}.a h3{display:flex;justify-content:space-between;align-items:baseline;white-space:nowrap;font:400 14.5px/1.15 Lilita One}.a .di{font:600 10.8px/1.2 Fredoka}.a li{display:flex;gap:6px;align-items:center;margin-top:3px;white-space:nowrap}.a li svg{flex:none}.a li b{font:600 11.5px/1.2 Fredoka}.a.fd{flex:none;border:2px solid #B5452B;border-radius:6px;margin-top:6px;padding:5px 6px}.fd .tg{color:#B5452B;font:600 11px/1.2 Fredoka}
.ft{font-size:9.6px;line-height:1.25;padding-top:5px}
.r{border:5px solid #E58AA4;display:flex;flex-direction:column;min-height:0}.map{display:block;width:100%;flex:none}.in{flex:1;border-top:3px solid #E58AA4;display:grid;grid-template-columns:132px 1fr;background:#FFF;padding:5px 7px 4px;gap:9px}.in h4{margin:0 0 2px;font:400 13.5px/1.2 Lilita One}.k li{display:flex;gap:6px;align-items:center;font:600 10.3px/1.1 Fredoka;margin-bottom:4px}.k svg{flex:none}
table{border-collapse:collapse;width:100%;font-size:9.8px;line-height:1.16}th{font:600 10.5px/1.2 Fredoka;text-align:left;color:#FFF;padding:2px 5px}td{padding:1.5px 5px;border-bottom:1px solid #8A8F94;vertical-align:top;font-weight:700}td:first-child{font:600 9.8px/1.16 Fredoka;padding-left:0}.ve{font-size:9.6px;line-height:1.2;padding-top:3px;font-weight:700}"""


def page(base, l):
    t = T[l]
    pk = "".join(f'<li><i>P{i+1}</i><span><b>{a}</b>{g}</span></li>' for i, (a, g) in enumerate(zip(ADDR, t["ptag"])))
    lo = "".join(f'<div class="a"><div class="no">{n}</div><div><h3>{" ".join(t["names"][n-1])}<span class="di">{dist(n)}</span></h3><ul>' + "".join(f'<li>{pic(icon(k, 1, 1, 38, PINK, INK, INK), 18)}<span><b>{a}</b> &middot; {b}</span></li>' for k, a, b in t["things"][n-1]) + "</ul></div></div>" for n in range(1, 7))
    fp = f'<svg width="26" height="30" viewBox="-36 -90 72 92">{food(0, 0)}</svg>'
    kp = [f'<i style="width:30px;font-size:9.5px;line-height:15px">P1-P5</i>', pic(m.train(20, 20, 40)), pic(m.bus(20, 20, 40)), pic(icon("r", 1, 1, 38, INK, "#FFF", "#FFF")), f'<svg width="17" height="20" viewBox="-36 -90 72 92">{food(0, 0)}</svg>', '<svg width="17" height="15"><rect x="1.500" y="1.500" width="14" height="12" rx="3" fill="#FBE3EA" stroke="#E58AA4" stroke-width="2" stroke-dasharray="4 2"/></svg>']
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in t["rows"])
    return f'''<!doctype html><html lang="{l}"><meta charset="utf-8"><title>{t["title"]} | MarlonWalksLA</title><link rel="stylesheet" href="fonts/local.css"><style>{CSS}</style>
<section class="pg"><div class="fr"><div class="hd"><p class="br">MarlonWalksLA</p><h1>{t["title"]}</h1><p class="su">{t["sub"]}</p><p class="ct"><b>{WEB}</b><span>WhatsApp</span><b>{PHONE}</b></p><img class="ph" src="{MARLON}" alt="{t["alt_m"]}"><img class="er" src="{TOURIST}" alt="Ernesto"></div>
<div class="st"><i>{t["last"]}</i><span>{t["s1"]}</span><span>{t["s2"]}</span><em>{t["s3"]}</em></div>
<div class="bd"><div class="l"><h2>{t["park"]}</h2><ul class="pk">{pk}</ul><p class="nt">{t["oneway"]}</p><h2>{t["loc"]}<small>{t["locs"]}</small></h2><div class="lo">{lo}<div class="a fd">{fp}<div><p class="tg">{t["food"]}</p><h3>Peruvian Bowl<span class="di">{dist("bowl")}</span></h3>{t["bowl"]}</div></div></div><p class="ft">{t["foot"]} {t["made"]}.</p></div>
<div class="r">{svg(base, l)}<div class="in"><div class="k"><h4>{t["key"]}</h4><ul>{"".join(f"<li>{a}<span>{b}</span></li>" for a, b in zip(kp, t["k"]))}</ul></div><div><h4>{t["tr"]}</h4><table><tr><th></th><th style="background:{INK}">{t["cols"][0]}</th><th style="background:{m.BUS}">{t["cols"][1]}</th></tr>{rows}</table><p class="ve">{t["ver"]}</p></div></div></div></div></div></section></html>'''


if __name__ == "__main__":
    b = m.base(sys.argv[1], False)
    for l in T: (Path(sys.argv[2]) / f"print-{l}.html").write_text(page(b, l))
