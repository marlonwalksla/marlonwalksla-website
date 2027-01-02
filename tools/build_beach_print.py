#!/usr/bin/env python3
"""Page 1 of the Santa Monica and Venice Beach guide for paper, in the Zion park sheet style (Marlon's brief, Jan 1, 2027).
Letter, 0.4 in margins, nothing printed outside the frame. The phone and PDF guide (build_beach_guide.py) is separate.
The rail is an even ruler in a straight line from the Pier; the list gives walking distance (Google Maps, Jan 1, 2027).
Transit: Metro rail and Big Blue Bus schedule data. CHECKED below says which schedule; re-check both before every print run.
Run: build_beach_print.py <tiles.pkl> <workdir with fonts/>, then node build_beach_print.js <workdir> <outdir>."""
import math, sys
from urllib.parse import quote
import segno  # pip install segno, draws the QR code
from pathlib import Path
import build_beach_map as m
from build_beach_guide import MARLON, TOURIST, PAPEL, WEB, PHONE, WA, PICK
from build_beach_map import P, text, icon, INK, PINK, ROSE, SC

m.W, m.TOP, m.H = 1183, -76, 1768
SHIFT = 120  # the map sits this much further right, so the signs have room over the ocean (Marlon, Jan 1, 2027)
W, TOP, H, RAIL = m.W - SHIFT, m.TOP, m.H, 112
ZERO = (34.00955, -118.49717)  # the Route 66 sign on the Pier
FOOD = "#B5452B"
BERRY, GOLD = "#A83A63", "#FDB913"  # white symbols on a darker pink (Marlon, Jan 1, 2027); GOLD is Metro's own E Line color (its schedule data)
MI = 1609.34
# walking metres from ZERO: Google Maps walking routes, Jan 1, 2027. Abbot Kinney = 1120 Abbot Kinney Blvd
WALK = {1: 920, 2: 703, 3: 0, 4: 3102, 5: 4446, 6: 3683, "bowl": 2725}
# km comes from the rounded miles, so each pair matches
def dist(k, sep=" / "): return f"{WALK[k]/MI:.1f} mi{sep}{round(WALK[k]/MI, 1)*MI/1000:.1f} km" if WALK[k] else f"0 mi{sep}0 km"

T = {"en": dict(title="Santa Monica and Venice Beach", sub="Explore six places by the ocean at your own pace, or walk them with Marlon, your local guide.", date="January 2027",
        cta="Explore it with Marlon", hi="<b>Private tours for up to 4 people</b>, at your pace, in English or Spanish. I take the photos.", scan="Scan to plan your day with me on WhatsApp", free="Free Downtown LA tours:", msg="Hi Marlon! I have your beach guide.",
        park="Parking", ptag=["Promenade shops", "Pier rides", "Halfway point", "Boardwalk north", "Canals access"],
        loc="Locations", locs="Walking distance from the Pier", rec="Ernesto&rsquo;s Recommendations", bowl="<b>Ernesto likes:</b> Spicy Tuna Bowl and Lomo Bowl", price="$20&ndash;30 per person",
        rail=["Straight", "line from", "the Pier"], north="North", ocean="Pacific Ocean", key="Map key", k=["Parking", "Metro E Line", "Big Blue Bus Route 1", "Restrooms", "Food", "Shops", "Performers", "Photo spot", "Area to explore"],
        tr="Public Transit", cols=["Metro E Line", "Bus Route 1"], rows=[("From", "Downtown Santa Monica", "Venice, Grand Blvd at Riviera Ave"), ("First", "4:37 AM", "6:00 AM<br>Sat, Sun 6:30 AM"), ("Last", "11:56 PM", "11:05 PM<br>Sat, Sun 10:50 PM"), ("Every", "8 to 10 min by day,<br>20 at night", "10 to 20 min by day,<br>20 to 30 at night"), ("Fare", "$1.75 tap", "$1.25 tap, $1.50 cash")],
        ver="Tap a TAP card or bank card. Winter 2027 times: verify live at metro.net and bigbluebus.com.",
        names=[["Third Street", "Promenade"], ["Palisades", "Park"], ["Santa", "Monica", "Pier"], ["Venice", "Beach"], ["Venice", "Canals"], ["Abbot", "Kinney"]],
        subs=["Santa Monica&rsquo;s outdoor shopping mall", "Cliffside park along the ocean", "LA&rsquo;s iconic pier", "Art, music and sports all day long", "Neighborhood of man-made canals", "Venice&rsquo;s main street for food and shopping"],
        things=[[], [], [("p", "Pacific Park"), ("t", "Route 66 Sign")],
                [("b", "Boardwalk"), ("k", "Skate Park"), ("v", "Venice Sign"), ("w", "Muscle Beach")], [("g", "Bridges")], []]),
     "es": dict(title="Santa Monica y Venice Beach", sub="Explora seis lugares junto al mar a tu ritmo, o recórrelos con Marlon, tu guía local.", date="Enero de 2027",
        cta="Explora con Marlon", hi="<b>Tours privados para hasta 4 personas</b>, a tu ritmo, en español o inglés. Yo tomo las fotos.", scan="Escanea y planeamos tu día por WhatsApp", free="Tours gratis del centro:", msg="¡Hola Marlon! Tengo tu guía de la playa.",
        park="Estacionar", ptag=["Tiendas Promenade", "Juegos, muelle", "Medio camino", "Malecón norte", "Canales cerca"],
        loc="Lugares", locs="Distancia a pie desde el muelle", rec="Recomendaciones de Ernesto", bowl="<b>A Ernesto le gustan:</b> Spicy Tuna y Lomo Bowl", price="$20&ndash;30 por persona",
        rail=["En línea", "recta al", "muelle"], north="Norte", ocean="Océano Pacífico", key="Símbolos", k=["Estacionar", "Metro línea E", "Big Blue Bus Ruta 1", "Baños", "Comida", "Tiendas", "Artistas", "Para la foto", "Zona para explorar"],
        tr="Transporte público", cols=["Metro línea E", "Autobús Ruta 1"], rows=[("Desde", "Downtown Santa Monica", "Venice, Grand Blvd y Riviera Ave"), ("Primero", "4:37 AM", "6:00 AM<br>Sáb, dom 6:30 AM"), ("Último", "11:56 PM", "11:05 PM<br>Sáb, dom 10:50 PM"), ("Cada", "8 a 10 min de día,<br>20 de noche", "10 a 20 min de día,<br>20 a 30 de noche"), ("Tarifa", "$1.75 con tarjeta", "$1.25, efectivo $1.50")],
        ver="Paga con TAP o tarjeta de banco. Horario de invierno 2027: revisa en vivo en metro.net y bigbluebus.com.",
        names=[["Third Street", "Promenade"], ["Palisades", "Park"], ["Muelle", "de Santa", "Monica"], ["Venice", "Beach"], ["Canales", "de Venice"], ["Abbot", "Kinney"]],
        subs=["Centro comercial al aire libre", "Parque en el acantilado, junto al mar", "El muelle icónico de Los Ángeles", "Arte, música y deporte todo el día", "Barrio de canales artificiales", "La calle principal para comer y comprar"],
        things=[[], [], [("p", "Pacific Park"), ("t", "Letrero Ruta 66")],
                [("b", "Malecón"), ("k", "Skate Park"), ("v", "Letrero de Venice"), ("w", "Muscle Beach")], [("g", "Puentes")], []])}
ADDR = ["1440 4th St", "1550 Pacific Coast Hwy", "2600 Barnard Way", "300 Ocean Front Walk", "2100 Ocean Front Walk"]
# where each sign sits (x, y) and the point of its area it points to
SIGN = {1: (652, -48, (592, 62)), 2: (40, -48, (456, 70)), 3: (40, 420, (326, 372)), 4: (40, 1090, (440, 1160)), 5: (668, 1558, (601, 1606)), 6: (740, 1262, (634, 1346))}
# exact spots: lat, lon, where the symbol sits, symbol
STAMPS = [(34.00855, -118.49760, 318, 262, "p"), (34.00955, -118.49717, 400, 468, "t"), (33.98707, -118.47555, 300, 1340, "k"), (33.98769, -118.47228, 556, 1386, "v"), (33.98517, -118.47262, 300, 1448, "w")]
CARD = {1: "sm", 2: "c", 3: "mcf", 4: "bcf", 5: "gc", 6: "fs"}  # general things go inside the name card, like the Zion signs; only exact spots get a symbol on the map (Marlon, Jan 1, 2027)
# public restrooms: lat, lon (the dot), where the symbol sits
WC = [(34.01699, -118.50416, 376, -40), (34.01535, -118.50123, 384, 140),  # 1100 and 1200 Palisades Beach Rd
      (34.01755, -118.50241, 524, -34), (34.01266, -118.49686, 534, 306),  # Palisades Park: California Incline, Camera Obscura (downtownsm.com list, OpenStreetMap)
      (34.00759, -118.49949, 236, 352), (34.00834, -118.49817, 336, 430),  # on the Pier: the end and the middle (OpenStreetMap)
      (34.00881, -118.49461, 500, 446), (34.01081, -118.49333, 574, 404),  # base of the Pier, 1642 Ocean Front Walk; Tongva Park, 1615 Ocean Ave
      (34.0046, -118.49096, 364, 591), (34.00228, -118.48833, 364, 703), (33.99934, -118.48613, 358, 830), (33.9977, -118.48459, 354, 905),  # 2000, 2400, 2600, 2800 Ocean Front Walk, Santa Monica
      (33.99464, -118.48146, 354, 1044), (33.99048, -118.47709, 350, 1244),  # Venice: Rose Ave, Brooks Ave
      (33.98729, -118.47327, 488, 1312), (33.98338, -118.4715, 326, 1560)]  # Windward Ave (business listing only, check), Venice Blvd
# Santa Monica list: Coastal Commission report F5a, June 2010; the exact spot is the matching building on the sand (Overture Maps). Brooks: CEQA 2025030473
LOT_AT = {1: (682, 262), 4: (446, 1082), 5: (446, 1500)}  # moved off the restroom dots
# Route 1 after 4th and Colorado: up 4th St, then Santa Monica Blvd (Big Blue Bus schedule data, Dec 13, 2026 to Apr 3, 2027)
BUS_EXT = [(34.01402, -118.49238), (34.01428, -118.49268), (34.01457, -118.49301), (34.01477, -118.49325), (34.01509, -118.49363), (34.01575, -118.4944), (34.01614, -118.49485), (34.01643, -118.49519), (34.01719, -118.49422), (34.01796, -118.49331), (34.01833, -118.49285), (34.01874, -118.49235), (34.0191, -118.49192), (34.01954, -118.49141), (34.01985, -118.49101), (34.02025, -118.49049), (34.02044, -118.49024), (34.02064, -118.48999), (34.02101, -118.48951), (34.02179, -118.48854), (34.02256, -118.48759), (34.02332, -118.48665), (34.02387, -118.48595), (34.02407, -118.4857), (34.0243, -118.48543), (34.02485, -118.48476), (34.02539, -118.4841), (34.02562, -118.48381), (34.02637, -118.48287), (34.02716, -118.48191)]
BUS_AT = (548, 1462)


def food(x, y, size):
    """Peruvian Bowl: the same square as the other food symbols, in its own orange (Marlon, Jan 1, 2027)."""
    return icon("f", x, y, size, FOOD, "#FFF", "#FFF")


def sym(k, x, y, size, line="#FFF"): return icon(k, x, y, size, BERRY, "#FFF", line).replace("#F3B6C6", BERRY)


def train(x, y, s):
    """The Metro symbol in the E Line yellow, black train (Marlon, Jan 1, 2027)."""
    return m.train(x, y, s).replace(INK, "@").replace("#FFF", INK).replace("@", GOLD).replace(f'stroke="{INK}" stroke-width="3"/><path d="M13', 'stroke="#FFF" stroke-width="3"/><path d="M13')


def badge(x, y, t, fill, r=24, fg="#FFF"): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{fill}" stroke="#FFF" stroke-width="4"/>' + text(x, y + r * .46, t, r * 1.35, fg, an="middle")


def sign(n, lines):
    x, y, (px, py) = SIGN[n]
    w, h = max(80 + max(m.width(l, 44) for l in lines) + 16, 86 + 58 * len(CARD[n])), 82 + 44 * len(lines)
    right = x > px
    ex, my = x if right else x + w, min(max(py, y + 24), y + h - 24)
    s = f'<path d="M{px:.0f} {py:.0f}L{ex + (3 if right else -3):.0f} {my-16:.0f}V{my+16:.0f}Z" fill="{BERRY}" stroke="#FFF" stroke-width="6" stroke-linejoin="round" paint-order="stroke"/>'
    s += f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="12" fill="#FFF" stroke="{BERRY}" stroke-width="4"/><path d="M{x+14} {y}h52v{h}h-52a12 12 0 0 1-12-12v-{h-24}a12 12 0 0 1 12-12z" fill="{BERRY}"/>' + text(x + 34, y + h / 2 + 17, n, 48, "#FFF", "Lilita One", 400, "middle")
    for i, l in enumerate(lines): s += text(x + 78, y + 46 + i * 44, l, 44, INK, "Lilita One", 400)
    return s + "".join(sym(k, x + 78 + i * 58, y + h - 62, 50) for i, k in enumerate(CARD[n]))


def rail(t):
    y0 = P(*ZERO)[1]
    s = f'<rect y="{TOP}" width="{RAIL}" height="{H-TOP}" fill="#FFF"/><path d="M{RAIL} {TOP}V{H}" stroke="{INK}" stroke-width="3"/>'
    for i, l in enumerate(t["rail"]): s += text(RAIL / 2, TOP + 34 + i * 26, l, 23, INK, an="middle")
    k = -5
    while (y := y0 + k * .1 * MI * SC) < H:
        big = k % 5 == 0
        s += f'<path d="M{0 if big else RAIL-14} {y:.1f}H{RAIL}" stroke="{ROSE if k else INK}" stroke-width="{7 if big else 3}"/>'
        if big: s += text(RAIL / 2 - 7, y + 32, f"{abs(k)/10:.1f} mi {'N' if k < 0 else 'S'}" if k else "0 mi", 25 if k else 28, INK, an="middle") + text(RAIL / 2 - 7, y + 60, f"{abs(k)*MI/10000:.1f} km" if k else "0 km", 26, INK, an="middle", weight=500)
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
    d = "M" + "L".join("{:.1f} {:.1f}".format(*P(*q)) for q in BUS_EXT)
    base += f'<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{d}" stroke="#FFF" stroke-width="13"/><path d="{d}" stroke="{m.BUS}" stroke-width="7"/></g>'
    s = f'<rect x="{-SHIFT}" y="{TOP}" width="{SHIFT + 2}" height="{H-TOP}" fill="#A9D3E8"/>' + base + f'<g transform="translate(190 778)">' + text(0, 0, t["ocean"], 38, "#1F5F80", "Nunito", 800, "middle") + "</g>" + f'<g transform="translate({-SHIFT} 0)">{rail(t)}</g>'
    y = P(*m.CITY)[1]
    s += f'<path d="M{RAIL-SHIFT+8} {y:.0f}H{W}" stroke="{INK}" stroke-width="4" stroke-dasharray="14 10"/>'
    for x, an in ((RAIL - SHIFT + 20, "start"), (W - 16, "end")): s += text(x, y - 14, "Santa Monica", 32, INK, halo=8, an=an) + text(x, y + 38, "Venice", 32, INK, halo=8, an=an)
    for i, (la, lo, sx, sy, *_r) in enumerate(m.LOTS, 1):
        x, yy = P(la, lo); sx, sy = LOT_AT.get(i, (sx, sy))
        if math.hypot(sx - x, sy - yy) > 12: s += f'<path d="M{x:.0f} {yy:.0f}L{sx} {sy}" stroke="#1F4FA3" stroke-width="5"/><circle cx="{x:.0f}" cy="{yy:.0f}" r="7" fill="#1F4FA3" stroke="#FFF" stroke-width="3"/>'
        s += m.lot(sx, sy, i)
    s += badge(860, 322, "E", GOLD, fg=INK) + badge(900, 175, "1", m.BUS) + badge(549, 640, "1", m.BUS) + badge(545, 920, "1", m.BUS) + train(*P(*m.METRO), 62) + m.bus(*BUS_AT, 54)
    for la, lo, bx, by, k in STAMPS:
        x, yy = P(la, lo)
        s += f'<path d="M{x:.0f} {yy:.0f}L{bx} {by}" stroke="{INK}" stroke-width="4"/><circle cx="{x:.0f}" cy="{yy:.0f}" r="8" fill="{BERRY}" stroke="#FFF" stroke-width="3"/>' + sym(k, bx - 28, by - 28, 56)
    for la, lo, x, yy in WC:
        a, b = P(la, lo)
        s += f'<path d="M{a:.0f} {b:.0f}L{x} {yy}" stroke="{INK}" stroke-width="4"/><circle cx="{a:.0f}" cy="{b:.0f}" r="8" fill="{INK}" stroke="#FFF" stroke-width="3"/>' + icon("r", x - 21, yy - 21, 42, INK, "#FFF", "#FFF")
    x, yy = P(*m.PICK[:2])
    s += f'<path d="M{x:.0f} {yy:.0f}L608 1112" stroke="{FOOD}" stroke-width="5"/><circle cx="{x:.0f}" cy="{yy:.0f}" r="8" fill="{FOOD}" stroke="#FFF" stroke-width="3"/>' + food(580, 1084, 56) + text(648, 1125, "Peruvian Bowl", 36, FOOD, halo=9)
    for n in SIGN: s += sign(n, t["names"][n - 1])
    s += compass(880, 590, t) + scalebar(752, 760, l) + text(RAIL - SHIFT + 20, H - 108, "© OpenStreetMap,", 25, INK, "Nunito", 800) + text(RAIL - SHIFT + 20, H - 80, "Overture Maps", 25, INK, "Nunito", 800)
    return f'<svg class="map" xmlns="http://www.w3.org/2000/svg" viewBox="{-SHIFT} {TOP} {m.W} {H-TOP}">{s}</svg>'


def pic(g, n=16): return f'<svg width="{n}" height="{n}" viewBox="0 0 40 40">{g}</svg>'


CSS = """@page{size:8.5in 11in;margin:0}*{box-sizing:border-box}body{margin:0;background:#FFF;color:#1D242B;font:600 11px/1.25 Nunito;-webkit-print-color-adjust:exact}h1,h2,h3,p,ul{margin:0;padding:0}ul{list-style:none}a{color:inherit;text-decoration:none}b{font-weight:800}
.pg{position:relative;width:816px;height:1056px;padding:.4in;overflow:hidden}.fr{height:100%;border:4px solid #E58AA4;display:flex;flex-direction:column}
/* sunny yellow with papel picado, no black and no photo (Marlon, Jan 1, 2027) */.hd{position:relative;height:85px;background:url(PAPEL) 0 0/auto 24px repeat-x,linear-gradient(#FFFBF0 26px,#FBE8B8 26px);padding:28px 14px 0;flex:none}.hd h1{font:400 31px/1.15 Lilita One;white-space:nowrap}.hd .su{font:600 12.5px/1.3 Fredoka;white-space:nowrap}
.hd .ct{position:absolute;right:92px;top:38px;font:600 12px/1.2 Fredoka;color:#8E2C52}.hd .er{position:absolute;right:12px;bottom:0;height:80px}
.bd{flex:1;min-height:0;display:grid;grid-template-columns:278px 1fr;gap:9px;padding:8px 9px}.l{display:flex;flex-direction:column;min-height:0}
h2{font:400 15px/22px Lilita One;background:#1D242B;color:#FFF;padding:0 8px}h2 small{float:right;font:600 10px/22px Fredoka}
.pk li{display:grid;grid-template-columns:28px 1fr;gap:8px;align-items:center;padding:2.5px 4px;border-bottom:1px solid #8A8F94}.pk i,.k i{background:#1F4FA3;color:#FFF;border-radius:5px;font:600 13px/20px Fredoka;text-align:center}.pk span{display:flex;justify-content:space-between;align-items:baseline;white-space:nowrap}.pk b{font:600 12.5px/1.2 Fredoka}.pk{margin-bottom:8px}
.lo{flex:1;display:flex;flex-direction:column}/* what a place has in general (food, shops, performers, photos) is in the map key; the list only names exact things (Marlon, Jan 1, 2027) */.a{flex:none;align-items:center;display:grid;grid-template-columns:28px 1fr;gap:8px;padding:3px 4px;border-bottom:1px solid #8A8F94}.no{align-self:start;width:27px;height:27px;border-radius:50%;background:#A83A63;color:#FFF;font:400 16px/27px Lilita One;text-align:center}.a h3{display:flex;justify-content:space-between;align-items:baseline;white-space:nowrap;font:400 14.5px/1.15 Lilita One}.sb{white-space:nowrap}.a .di{font:600 10.8px/1.2 Fredoka}.a ul{display:grid;grid-template-columns:126px 1fr}.a li{display:flex;gap:6px;align-items:center;margin-top:3px;white-space:nowrap}.a li svg{flex:none}.a li b{font:600 11.5px/1.2 Fredoka}/* each list: a banner in its symbol color over a light tint of it (Marlon, Jan 1, 2027) */.hp{background:#1F4FA3}.pk li{background:#E0E9F7}.hl{background:#A83A63}.a{background:#FBE6ED}.rec{background:#B5452B;margin-top:8px}.a.fd{align-items:center;background:#FBE0D2;border-bottom:1px solid #B5452B;padding:4px 4px}.fd .sb{font-size:10.6px}.fd p b{font-family:Fredoka;font-weight:600}.a:nth-last-child(1 of .a:not(.fd)){border-bottom:0}
.r{border:5px solid #E58AA4;display:flex;flex-direction:column;min-height:0}.map{display:block;width:100%;flex:none}.in{flex:1;border-top:3px solid #E58AA4;display:grid;grid-template-columns:132px 1fr;background:#FFF;padding:5px 7px 4px;gap:9px}.in h4{margin:0 0 2px;font:400 13.5px/1.2 Lilita One}.k li{display:flex;gap:6px;align-items:center;font:600 10.3px/1.1 Fredoka;margin-bottom:2.5px}.k svg{flex:none}
td:nth-child(2){background:#FFF1CC}td:nth-child(3){background:#DFEDF3}/* the ask: Marlon as the guide, bottom left, pinned to the foot of the column (Marlon, Jan 1, 2027) */.me{margin-top:auto;border:2px solid #157A3B;background:#E3F3E8}.me h2{background:#157A3B}.me>p{padding:5px 8px 0;line-height:1.22}.me .q{display:grid;grid-template-columns:84px 84px 1fr;gap:8px;align-items:center;padding:5px 8px}.me .q img{width:84px;height:84px;object-fit:cover;border-radius:6px;display:block}.me .q svg{width:84px;height:84px;display:block;background:#FFF}.me .q p{font:600 11.5px/1.2 Fredoka}.me .w{font:600 12.5px/1.25 Fredoka;color:#0F5C2C;padding:0 8px 5px;display:block}.me .w span{color:#1D242B;font-size:11px}table{border-collapse:collapse;width:100%;font-size:9.8px;line-height:1.16}th{font:600 10.5px/1.2 Fredoka;text-align:left;color:#FFF;padding:2px 5px}td{padding:1.5px 5px;border-bottom:1px solid #8A8F94;vertical-align:top;font-weight:700}td:first-child{font:600 9.8px/1.16 Fredoka;padding-left:0}.ve{font-size:9.6px;line-height:1.2;padding-top:3px;font-weight:700}"""


# links for people who open the PDF on a phone; they look the same as the text, so the print does not change (Marlon, Jan 1, 2027)
def a(u, x): return f'<a href="{u}">{x}</a>'
def gmap(q): return "https://www.google.com/maps/search/?api=1&amp;query=" + quote(q)
PLACES = ["Third Street Promenade, Santa Monica, CA", "Palisades Park, Santa Monica, CA", "Santa Monica Pier", "Venice Beach Boardwalk, Venice, CA", "Venice Canals, Venice, CA", "1120 Abbot Kinney Blvd, Venice, CA"]
LOT_CITY = ["Santa Monica", "Santa Monica", "Santa Monica", "Venice", "Venice"]


def page(base, l):
    wa = f"{WA}?text={quote(T[l]['msg'])}"
    site = f"https://www.{WEB}/{'es' if l == 'es' else ''}?utm_source=beach-guide&amp;utm_medium=pdf"
    t = T[l]
    pk = "".join(f'<li><i>P{i+1}</i><span><b>{a(gmap(f"{ad}, {LOT_CITY[i]}, CA"), ad)}</b>{g}</span></li>' for i, (ad, g) in enumerate(zip(ADDR, t["ptag"])))
    lo = "".join(f'<div class="a"><div class="no">{n}</div><div><h3>{a(gmap(PLACES[n-1]), " ".join(t["names"][n-1]))}<span class="di">{dist(n)}</span></h3><p class="sb">{t["subs"][n-1]}</p><ul>' + "".join(f'<li>{pic(sym(k, 1, 1, 38, BERRY), 19)}<b>{th}</b></li>' for k, th in t["things"][n-1]) + "</ul></div></div>" for n in range(1, 7))
    bw = f'<p class="sb">{t["bowl"]}</p>'
    qr = segno.make(wa, error="m").svg_inline(border=3, dark=INK, light="#FFF", omitsize=True)
    me = f'<div class="me"><h2>{t["cta"]}</h2><p>{t["hi"]}</p><div class="q"><img src="{MARLON}" alt="Marlon">{a(wa, qr)}<p>{a(wa, t["scan"])}</p></div><p class="w">{a(wa, PHONE)}<br><span>{t["free"]}</span> {a(site, WEB)}</p></div>'
    fp = pic(food(1, 1, 38), 28)
    kp = [f'<i style="width:30px;font-size:9.5px;line-height:15px">P1-P5</i>', pic(train(20, 20, 40)), pic(m.bus(20, 20, 40)), pic(icon("r", 1, 1, 38, INK, "#FFF", "#FFF")), *(pic(sym(k, 1, 1, 38, BERRY)) for k in "fsmc"), '<svg width="17" height="15"><rect x="1.500" y="1.500" width="14" height="12" rx="3" fill="#FBE3EA" stroke="#E58AA4" stroke-width="2" stroke-dasharray="4 2"/></svg>']
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in t["rows"])
    return f'''<!doctype html><html lang="{l}"><meta charset="utf-8"><title>{t["title"]} | MarlonWalksLA</title><link rel="stylesheet" href="fonts/local.css"><style>{CSS.replace("PAPEL", PAPEL)}</style>
<section class="pg"><div class="fr"><div class="hd"><h1>{t["title"]}</h1><p class="su">{t["sub"]}</p><p class="ct">{t["date"]}</p><img class="er" src="{TOURIST}" alt="Ernesto"></div>
<div class="bd"><div class="l"><h2 class="hp">{t["park"]}</h2><ul class="pk">{pk}</ul><h2 class="hl">{t["loc"]}<small>{t["locs"]}</small></h2><div class="lo">{lo}<h2 class="rec">{t["rec"]}</h2><div class="a fd">{fp}<div><h3>{a(PICK["order"], "Peruvian Bowl")}<span class="di">{t["price"]}</span></h3>{bw}</div></div></div>{me}</div>
<div class="r">{svg(base, l)}<div class="in"><div class="k"><h4>{t["key"]}</h4><ul>{"".join(f"<li>{g}<span>{b}</span></li>" for g, b in zip(kp, t["k"]))}</ul></div><div><h4>{t["tr"]}</h4><table><tr><th></th><th style="background:{GOLD};color:{INK}">{t["cols"][0]}</th><th style="background:{m.BUS}">{t["cols"][1]}</th></tr>{rows}</table><p class="ve">{t["ver"].replace("metro.net", a("https://www.metro.net", "metro.net")).replace("bigbluebus.com", a("https://www.bigbluebus.com", "bigbluebus.com"))}</p></div></div></div></div></div></section></html>'''


if __name__ == "__main__":
    b = m.base(sys.argv[1], False).replace("#D9A441", "#B9B4A8").replace("#FBD27A", "#DDD8CC")
    old = f'stroke="{INK}" stroke-width="11"/>'
    assert b.count(old) == 1 and b.count('stroke="#FFF" stroke-width="5" stroke-dasharray="11 11"') == 1
    b = b.replace(old, f'stroke="{INK}" stroke-width="15"/>').replace('stroke="#FFF" stroke-width="5" stroke-dasharray="11 11"', f'stroke="{GOLD}" stroke-width="9"')
    for l in T: (Path(sys.argv[2]) / f"print-{l}.html").write_text(page(b, l))
