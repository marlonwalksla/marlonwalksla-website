#!/usr/bin/env python3
"""One-page print guide of the free tour route, Downtown LA. Same look as build_beach_print.py and built on its parts (Marlon, Jan 1, 2027).
The map is turned so the downtown streets run straight; the walk starts at the bottom (Disney Hall) and ends at the top (Olvera Street).
Checked Jan 1, 2027: walking distances (Google Maps, leg by leg), Metro A Line schedule data, angelsflight.org, grandcentralmarket.com, grandparkla.org, elpueblo.lacity.gov.
Run: build_dtla_print.py <tiles.pkl, with the Overture buildings theme beside it as bld.pkl> <workdir with fonts/>, then node build_beach_print.js <workdir> <outdir> dtla."""
import math, pickle, sys
from pathlib import Path
from urllib.parse import quote
import segno
from shapely.geometry import Polygon
from shapely.ops import unary_union
import build_beach_map as m
import build_beach_print as b
from build_beach_guide import PAPEL, WEB, PHONE, WA, CDN
from build_beach_map import P, text, icon, INK, ROSE

ORANGE = "#B5452B"
m.SC, m.ROT, m.C0, m.OX, m.OY = 1.1, math.radians(-37.5), (34.0508, -118.2488), 545, 1555
W, TOP, H = 1183, -76, 1768
b.W, b.TOP, b.H, b.SC = W, TOP, H, m.SC
ALINE = "#0072BC"
ERNESTO = CDN + "6b1ca03c87c2404e1b9a2f15_ernesto-camera-184.webp"
PHOTO = "https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@test/page-embeds/place-img/dis21.webp"

STOPS = [(34.05535, -118.24975), (34.05445, -118.25055), (34.05131, -118.25005), (34.05080, -118.24895), (34.05058, -118.24795), (34.05206, -118.24742), (34.05370, -118.24290), (34.05562, -118.24290), (34.05745, -118.23800)]
# metres from the start, walking, plus the 90 m ride on Angels Flight
WALK = [0, 162, 630, 770, 967, 1146, 1649, 1827, 2467]
MI = 1609.34
def dist(i): return f"{WALK[i]/MI:.1f} mi / {round(WALK[i]/MI, 1)*MI/1000:.1f} km" if i else "Start"
# Each stop is drawn as its real building, with the number on it and the name beside it (Marlon, Jan 1, 2027). Overture building ids; Angels Flight is its track and Olvera Street its street.
BLD = {1: ["82281e34"], 2: ["b7a81df2"], 4: ["11a2582b", "1af42a0b"], 5: ["781f10f1"], 6: ["aa95798d"], 7: ["99869fd6"], 8: ["1d1cd3b4"], "A": ["276bb2bd"], "B": ["0b4cd310"]}
OLVERA = [(922, 170), (923, 322)]
NUM = {1: (122, 1172), 3: (346, 1606), 7: (813, 908), 9: (922, 246), "B": (1135, 262)}  # where the number sits, if not the middle of the building
NAME = {1: (182, 1150, "start"), 2: (182, 1306, "start"), 3: (318, 1668, "middle"), 4: (445, 1630, "start"), 5: (684, 1500, "start"), 6: (728, 1356, "start"), 7: (872, 890, "start"), 8: (700, 700, "start"), 9: (890, 236, "end"), "A": (342, 660, "start"), "B": (1168, 424, "end")}
CARD = {1: "c", 2: "c", 3: "c", 4: "fr", 5: "c", 6: "", 7: "c", 8: "", 9: "fsc", "A": "", "B": "c"}
TEAL = "#0F6E74"
NEAR = {"A": ((34.05795, -118.24530), "Cathedral of Our Lady of the Angels", 8, 352), "B": ((34.05618, -118.23665), "Union Station, 800 N Alameda St", 9, 260)}  # sights off the route: point, map search, closest stop, metres from it
GARDEN = (34.05562, -118.25028)
m.ICON["l"] = '<g fill="none" stroke="{s}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 24v12M20 34q-8 0-9-6M20 34q8 0 9-6"/><path d="M11 9q5 1 9 6 4-5 9-6 2 15-9 15T11 9z" fill="{s}"/></g>'
LOTS = [("111 S Grand Ave", 34.05560, -118.25030), ("135 N Grand Ave", 34.05732, -118.24772), ("221 S Grand Ave", 34.05480, -118.25130), ("308 S Hill St", 34.05128, -118.24905), ("145 N Broadway", 34.05485, -118.24523), ("419 N Main St", 34.05651, -118.24029)]
LOT_AT = {1: (115, 1068), 4: (489, 1508)}
WC = [(34.05752, -118.23757)]  # El Pueblo (OpenStreetMap); the market's restrooms are inside it, so they go in its symbols
METRO = [(34.05519, -118.25111), (34.05203, -118.24656), (34.05490, -118.24610)]  # Grand Av Arts/Bunker Hill, Historic Broadway, Civic Center/Grand Park

T = {"en": dict(title="Historic Downtown LA", sub="Explore nine stops from Walt Disney Concert Hall to Olvera Street, on your own or on Marlon&rsquo;s free tour.", date="January 2027",
        park="Parking", ptag=["Disney Hall, start", "Music Center", "The Broad", "Grand Central Market", "Grand Park", "Olvera Street, end"], loc="The walk", locs="1.5 mi / 2.4 km from start to end", start="Start",
        names=[["Walt Disney", "Concert Hall"], ["The Broad"], ["Angels Flight"], ["Grand Central", "Market"], ["Bradbury", "Building"], ["Evolution", "of LA"], ["LA City", "Hall"], ["Hall of", "Justice"], ["Olvera", "Street"]],
        subs=["Frank Gehry&rsquo;s concert hall of steel waves", "Free museum of contemporary art", "Little railway up the hill since 1901", "Food hall since 1917", "1893 building with a famous atrium", "Public art on a parking garage", "LA landmark since 1928", "1925 courthouse", "Where LA began in 1781"],
        likes="Ernesto likes:", food={4: "Teddy&rsquo;s Tiny Bites, Villa&rsquo;s Tacos, The Oyster Gourmet, Rita&rsquo;s Jewelry", 9: "taquitos at Cielito Lindo"}, nh="Also nearby", frm="from stop", near={"A": (["Cathedral"], "Cathedral of Our Lady", "Modern cathedral, opened in 2002"), "B": (["Union", "Station"], "Union Station", "Historic train station from 1939")},
        cta="Walk it with Marlon, free", hi="Free 2.5-hour tour in English or Spanish. You tip what you feel it was worth.", scan="Scan to pick your day and save your spot", wa="WhatsApp:", msg="Hi Marlon! I have your Downtown LA guide.",
        key="Map key", k=["Parking", "Metro station", "Angels Flight", "Also nearby", "Restrooms", "Food", "Shops", "Photo spot"], north="North",
        tr="Getting back to the start", cols=["Metro A Line", "Angels Flight"], rows=[("From", "Union Station, by Olvera Street", "Hill St, by the market"), ("To", "Grand Av Arts / Bunker Hill", "Top of Bunker Hill"), ("First", "3:53 AM", "6:45 AM"), ("Last", "12:36 AM", "10:00 PM"), ("Every", "10 min by day,<br>20 at night", "Open all day"), ("Fare", "$1.75 tap", "$1.50, or $0.75<br>with a TAP card")],
        ver="The A Line takes 5 minutes, 3 stops. January 2027 times: verify live at metro.net and angelsflight.org."),
     "es": dict(title="Centro Histórico de Los Ángeles", sub="Explora nueve paradas, de Walt Disney Concert Hall a la Calle Olvera, a tu ritmo o en el free tour de Marlon.", date="Enero de 2027",
        park="Estacionar", ptag=["Disney Hall, inicio", "Music Center", "The Broad", "Grand Central Market", "Grand Park", "Calle Olvera, final"], loc="La caminata", locs="1.5 mi / 2.4 km de inicio a fin", start="Inicio",
        names=[["Walt Disney", "Concert Hall"], ["The Broad"], ["Angels Flight"], ["Grand Central", "Market"], ["Edificio", "Bradbury"], ["Evolution", "of LA"], ["City", "Hall"], ["Hall of", "Justice"], ["Calle", "Olvera"]],
        subs=["La sala de conciertos de Frank Gehry", "Museo gratis de arte contemporáneo", "Pequeño funicular desde 1901", "Mercado de comida desde 1917", "Edificio de 1893 con un atrio famoso", "Arte público en un estacionamiento", "El ayuntamiento, desde 1928", "Palacio de justicia de 1925", "Donde nació Los Ángeles en 1781"],
        likes="A Ernesto le gustan:", food={4: "Teddy&rsquo;s Tiny Bites, Villa&rsquo;s Tacos, The Oyster Gourmet, Rita&rsquo;s Jewelry", 9: "taquitos de Cielito Lindo"}, nh="También cerca", frm="de la parada", near={"A": (["Catedral"], "La Catedral", "Nuestra Señora de los Ángeles, desde 2002"), "B": (["Union", "Station"], "Union Station", "Estación histórica de trenes, de 1939")},
        cta="Camina con Marlon: free tour", hi="Free tour de 2.5 horas en español o inglés. Al final dejas la propina que quieras.", scan="Escanea, elige tu día y aparta tu lugar", wa="WhatsApp:", msg="¡Hola Marlon! Tengo tu guía del centro.",
        key="Símbolos", k=["Estacionar", "Estación de Metro", "Angels Flight", "También cerca", "Baños", "Comida", "Tiendas", "Para la foto"], north="Norte",
        tr="Cómo volver al inicio", cols=["Metro línea A", "Angels Flight"], rows=[("Desde", "Union Station, junto a la Calle Olvera", "Hill St, junto al mercado"), ("Hasta", "Grand Av Arts / Bunker Hill", "Arriba, en Bunker Hill"), ("Primero", "3:53 AM", "6:45 AM"), ("Último", "12:36 AM", "10:00 PM"), ("Cada", "10 min de día,<br>20 de noche", "Abierto todo el día"), ("Tarifa", "$1.75 con tarjeta", "$1.50, o $0.75<br>con tarjeta TAP")],
        ver="La línea A tarda 5 minutos, 3 paradas. Horarios de enero 2027: revisa en vivo en metro.net y angelsflight.org.")}


def streets(tiles):
    o = pickle.load(open(tiles, "rb"))
    def lines(key, test, poly=False):
        for z, x, y, e, fs in o[key]:
            n = 2 ** z
            def c(p): return P(math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + p[1] / e) / n)))), (x + p[0] / e) / n * 360 - 180)
            for f in fs:
                if not test(f["properties"]): continue
                t, C = f["geometry"]["type"], f["geometry"]["coordinates"]
                R = ([C] if t == "Polygon" else C if t == "MultiPolygon" else []) if poly else ([[C]] if t == "LineString" else [[q] for q in C] if t == "MultiLineString" else [])
                for rings in R:
                    q = [[c(p) for p in r] for r in rings]
                    if all(a < -9 for a, _ in q[0]) or all(a > W + 9 for a, _ in q[0]) or all(v < TOP - 9 for _, v in q[0]) or all(v > H + 9 for _, v in q[0]): continue
                    yield q
    def d(*k, **kw): return "".join("M" + "L".join(f"{a:.1f} {v:.1f}" for a, v in r) + ("Z" if kw.get("poly") else "") for q in lines(*k, **kw) for r in q)
    cl = lambda *a: (lambda p: p.get("class") in a)
    seg = ("transportation", "segment")
    s = f'<rect y="{TOP}" width="{W}" height="{H-TOP}" fill="#F3F1EA"/><path d="{d(("base", "land_use"), cl("park", "garden", "grass"), poly=True)}" fill="#CBE3B6"/>'
    small, mid, big = (d(seg, cl(*c)) for c in (("residential", "unclassified"), ("tertiary", "secondary", "primary"), ("motorway", "trunk")))
    return s + f'<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{small}" stroke="#FFF" stroke-width="9"/><path d="{big}" stroke="#B9B4A8" stroke-width="15"/><path d="{big}" stroke="#DDD8CC" stroke-width="11"/><path d="{mid}" stroke="#DAD5C9" stroke-width="19"/><path d="{mid}" stroke="#FFF" stroke-width="16"/></g>'


def buildings(tiles):
    """Every building in pale gray, and the exact outline of each stop."""
    gray, mine = [], {n: [] for n in BLD}
    for z, x, y, e, fs in pickle.load(open(Path(tiles).with_name("bld.pkl"), "rb"))[("buildings", "building")]:
        n = 2 ** z
        def c(p): return P(math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + p[1] / e) / n)))), (x + p[0] / e) / n * 360 - 180)
        for f in fs:
            g = f["geometry"]
            for C in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
                q = Polygon([c(p) for p in C[0]], [[c(p) for p in h] for h in C[1:]]).buffer(0)
                a, v, a2, v2 = q.bounds if not q.is_empty else (9e9,) * 4
                if a > W or a2 < 0 or v > H or v2 < TOP or q.area < 60: continue
                k = next((k for k, ids in BLD.items() if f["properties"]["id"][:8] in ids), None)
                (mine[k] if k else gray).append(q)
    def d(g): return "".join("M" + "L".join(f"{a:.0f} {v:.0f}" for a, v in r.coords) + "Z" for q in getattr(g, "geoms", [g]) for r in [q.exterior, *q.interiors])
    return f'<path d="{"".join(d(q.simplify(1)) for q in gray)}" fill="#E4E0D5"/>', {k: unary_union([Polygon(h.exterior) for q in v for h in getattr(q.buffer(1), "geoms", [q.buffer(1)])]).simplify(.6) for k, v in mine.items()}, d


def place(n, lines, mine, d):
    """A stop: its building in color, the number on it, its name and symbols beside it."""
    C, fs = TEAL if n in NEAR else b.BERRY, 36
    if n in mine:
        s, q = f'<path d="{d(mine[n])}" fill="{C}" fill-rule="evenodd" stroke="#FFF" stroke-width="4" paint-order="stroke"/>', mine[n].representative_point()
        nx, ny = NUM.get(n) or ((mine[n].bounds[0] + mine[n].bounds[2]) / 2, (mine[n].bounds[1] + mine[n].bounds[3]) / 2)
    else:
        nx, ny = NUM[n]
        s = (f'<path d="M{OLVERA[0][0]} {OLVERA[0][1]}L{OLVERA[1][0]} {OLVERA[1][1]}" stroke="#FFF" stroke-width="30"/><path d="M{OLVERA[0][0]} {OLVERA[0][1]}L{OLVERA[1][0]} {OLVERA[1][1]}" stroke="{C}" stroke-width="22"/>' if n == 9 else "")
        s += f'<circle cx="{nx}" cy="{ny}" r="25" fill="{C}" stroke="#FFF" stroke-width="4"/>'
    s += text(nx, ny + 14, n, 42, "#FFF", "Lilita One", 400, "middle")
    x, y, an = NAME[n]
    for i, l in enumerate(lines): s += text(x, y + i * 37, l, fs, INK, "Lilita One", 400, an, halo=8)
    k = CARD[n] + ("M" if n == "B" else ""); w = 46 * len(k) - 6
    x0, y0 = x - {"start": 0, "middle": w / 2, "end": w}[an], y + 37 * len(lines) - 25
    for i, c in enumerate(k):
        s += b.train(x0 + i * 46 + 20, y0 + 20, 40) if c == "M" else icon("r", x0 + i * 46, y0, 40, INK, "#FFF", "#FFF") if c == "r" else b.sym(c, x0 + i * 46, y0, 40)
    return s


def svg(base, l):
    base, gray, mine, d = base
    t = T[l]; s = base + gray
    # street names, along the streets
    for nm, x, y, turn in NAMES:
        s += f'<g transform="translate({x:.0f} {y:.0f}) rotate({turn})">' + text(0, 8, nm, 23, "#5B636A", "Nunito", 800, "middle", halo=7) + "</g>"
    (x1, y1), (x2, y2) = P(34.05137, -118.25042), P(34.05116, -118.24972)
    s += f'<path d="M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}" stroke="#FFF" stroke-width="25"/><path d="M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}" stroke="{b.GOLD}" stroke-width="18"/><path d="M{x1:.0f} {y1:.0f}L{x2:.0f} {y2:.0f}" stroke="{INK}" stroke-width="18" stroke-dasharray="4 7"/>'
    s += "<!--places-->"
    for i, (_, la, lo) in enumerate(LOTS, 1):
        x, y = P(la, lo); sx, sy = LOT_AT.get(i, (x, y))
        s += m.lot(sx, sy, i)
    for q in METRO: s += b.train(*P(*q), 54)
    for (la, lo), (sx, sy) in zip(WC, WC_AT):
        x, y = P(la, lo); s += f'<path d="M{x:.0f} {y:.0f}L{sx} {sy}" stroke="{INK}" stroke-width="4"/><circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{INK}" stroke="#FFF" stroke-width="3"/>' + icon("r", sx - 22, sy - 22, 44, INK, "#FFF", "#FFF")
    for sx, sy in WC_PARK: s += icon("r", sx - 22, sy - 22, 44, INK, "#FFF", "#FFF")
    s = s.replace('<!--places-->', "".join(place(n, t["names"][n-1] if n in range(1, 10) else t["near"][n][0], mine, d) for n in [*range(1, 10), *NEAR]))
    (gx, gy) = P(*GARDEN); s += b.sym("l", gx - 21, gy - 21, 42)
    s += b.compass(*COMPASS, t) + scale() + text(32, 78, "© OpenStreetMap, Overture Maps", 21, INK, "Nunito", 800, halo=6)
    return f'<svg class="map" xmlns="http://www.w3.org/2000/svg" viewBox="0 {TOP} {W} {H-TOP}">{s}</svg>'


NAMES = [('Grand Ave', 176, 1010, -90), ('Hill St', 461, 835, -90), ('Broadway', 597, 863, -90), ('Spring St', 733, 1165, -90), ('Main St', 874, 1165, -90), ('1st St', 665, 1080, 0), ('2nd St', 802, 1272, 0), ('3rd St', 330, 1488, 0), ('Temple St', 238, 706, 7)]
WC_AT, WC_PARK, COMPASS = [(1010, 160)], [], (1100, 660)


def scale():
    x, y, mi, km = 50, 0, .1 * MI * m.SC, 100 * m.SC
    return (f'<rect x="{x-20}" y="{y-44}" width="300" height="98" rx="10" fill="#FFF" opacity=".85"/><path d="M{x} {y-6}h{km*2:.0f}v12h-{km*2:.0f}z" fill="#FFF" stroke="{INK}" stroke-width="3"/><path d="M{x} {y-6}h{km:.0f}v12h-{km:.0f}z" fill="{INK}"/><path d="M{x} {y+8}h{mi:.0f}v12h-{mi:.0f}z" fill="#FFF" stroke="{INK}" stroke-width="3"/><path d="M{x} {y+8}h{mi/2:.0f}v12h-{mi/2:.0f}z" fill="{INK}"/>'
            + text(x + km * 2, y - 14, "200 m", 24, INK, an="middle") + text(x + mi, y + 46, "0.1 mi", 24, INK, an="middle") + text(x, y - 14, "0", 24, INK, an="middle"))


CSS = b.CSS.replace("td:nth-child(2){background:#FFF1CC}td:nth-child(3){background:#DFEDF3}", "td:nth-child(2){background:#DDEDF8}td:nth-child(3){background:#FFF1CC}").replace(".hd .er{position:absolute;right:12px;bottom:0;height:80px}", ".hd .er{position:absolute;right:20px;bottom:0;height:82px}") + ".me .q img{object-view-box:inset(14% 22% 40% 20%)}.lk{font-size:10.6px;line-height:1.2;color:#1D242B}.lk b{color:#B5452B}.gd{display:flex;align-items:center;gap:5px;font:600 11.5px/1 Fredoka;margin-top:2px}.l h2.nh{background:#0F6E74;margin-top:8px}.l .lo{flex:none;gap:0}.l .nr .a{background:#DDF0EF}.nr .no{background:#0F6E74}.l .a{padding:2px 4px}.me .w{display:flex;justify-content:space-between;font-size:11.2px}.me .w span{margin-left:auto;margin-right:4px}"
PLACES = ["Walt Disney Concert Hall", "The Broad", "Angels Flight Railway", "Grand Central Market", "Bradbury Building", "213 S Broadway", "Los Angeles City Hall", "Hall of Justice, 211 W Temple St", "Olvera Street"]


def page(base, l):
    t, a, g = T[l], b.a, lambda q: b.gmap(q + ", Los Angeles, CA")
    wa = f"{WA}?text={quote(t['msg'])}"
    book = f"https://www.{WEB}/{'es' if l == 'es' else ''}?utm_source=dtla-guide&utm_medium=print#book"
    bk = book.replace("&", "&amp;")
    pk = "".join(f"<li><i>P{i+1}</i><span><b>{a(g(x[0]), x[0])}</b>{w}</span></li>" for i, (x, w) in enumerate(zip(LOTS, t["ptag"])))
    more = {n: f'<p class="lk"><b>{t["likes"]}</b> {w}</p>' for n, w in t["food"].items()}
    more[1] = f'<p class="gd">{b.pic(b.sym("l", 1, 1, 38), 17)}{a(g("Blue Ribbon Garden"), "Blue Ribbon Garden")}</p>'
    lo = "".join(f'<div class="a"><div class="no">{i+1}</div><div><h3>{a(g(PLACES[i]), " ".join(n))}<span class="di">{dist(i) if i else t["start"]}</span></h3><p class="sb">{t["subs"][i]}</p>{more.get(i+1, "")}</div></div>' for i, n in enumerate(t["names"]))
    nr = "".join(f'<div class="a"><div class="no">{k}</div><div><h3>{a(g(NEAR[k][1]), v[1])}<span class="di">{NEAR[k][3]/MI:.1f} mi {t["frm"]} {NEAR[k][2]}</span></h3><p class="sb">{v[2]}</p></div></div>' for k, v in t["near"].items())
    qr = segno.make(book, error="m").svg_inline(border=3, dark=INK, light="#FFF", omitsize=True)
    me = f'<div class="me"><h2>{t["cta"]}</h2><p>{t["hi"]}</p><div class="q"><img src="{PHOTO}" alt="Marlon">{a(bk, qr)}<p>{a(bk, t["scan"])}</p></div><p class="w">{a(bk, WEB)}<span>{t["wa"]}</span> {a(wa, PHONE)}</p></div>'
    s = lambda k: b.pic(b.sym(k, 1, 1, 38, b.BERRY))
    kp = ['<i style="width:30px;font-size:9.5px;line-height:15px">P1-P6</i>', b.pic(b.train(20, 20, 40)), f'<svg width="17" height="9"><rect width="17" height="9" fill="{b.GOLD}"/><path d="M0 4.500h17" stroke="{INK}" stroke-width="9" stroke-dasharray="2 3"/></svg>', f'<i style="width:30px;font-size:9.5px;line-height:15px;background:{TEAL}">A-B</i>', b.pic(icon("r", 1, 1, 38, INK, "#FFF", "#FFF")), s("f"), s("s"), s("c")]
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in t["rows"])
    ver = t["ver"].replace("metro.net", a("https://www.metro.net", "metro.net")).replace("angelsflight.org", a("https://angelsflight.org", "angelsflight.org"))
    return f'''<!doctype html><html lang="{l}"><meta charset="utf-8"><title>{t["title"]} | MarlonWalksLA</title><link rel="stylesheet" href="fonts/local.css"><style>{CSS.replace("PAPEL", PAPEL)}</style>
<section class="pg"><div class="fr"><div class="hd"><h1>{t["title"]}</h1><p class="su">{t["sub"]}</p><p class="ct">{t["date"]}</p><img class="er" src="{ERNESTO}" alt="Ernesto"></div>
<div class="bd"><div class="l"><h2 class="hp">{t["park"]}</h2><ul class="pk">{pk}</ul><h2 class="hl">{t["loc"]}<small>{t["locs"]}</small></h2><div class="lo">{lo}</div><h2 class="nh">{t["nh"]}</h2><div class="lo nr">{nr}</div>{me}</div>
<div class="r">{svg(base, l)}<div class="in"><div class="k"><h4>{t["key"]}</h4><ul>{"".join(f"<li>{x}<span>{w}</span></li>" for x, w in zip(kp, t["k"]))}</ul></div><div><h4>{t["tr"]}</h4><table><tr><th></th><th style="background:{ALINE}">{t["cols"][0]}</th><th style="background:{b.GOLD};color:{INK}">{t["cols"][1]}</th></tr>{rows}</table><p class="ve">{ver}</p></div></div></div></div></div></section></html>'''


if __name__ == "__main__":
    base = (streets(sys.argv[1]), *buildings(sys.argv[1]))
    for l in T: (Path(sys.argv[2]) / f"print-{l}.html").write_text(page(base, l))
    if "-v" in sys.argv:
        for i, q in enumerate(STOPS, 1): print(i, [round(v) for v in P(*q)])
        for n, q in (("lots", [x[1:] for x in LOTS]), ("metro", METRO), ("wc", WC)): print(n, [[round(v) for v in P(*c)] for c in q])
