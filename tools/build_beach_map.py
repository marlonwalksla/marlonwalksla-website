#!/usr/bin/env python3
"""Santa Monica and Venice Beach map, park-map style (Dec 31, 2026 LA; Marlon asked for the clarity of the Zion park map):
page-embeds/maps/santa-monica-venice-map-en.webp and -es.webp, used by the beach tour pages and the picture Marlon texts.
The map is turned so the coast runs top to bottom (see the north arrow); distances stay true.
Streets: Overture Maps tiles (OpenStreetMap data), read from a pickle made by the itinerary tool
(/mnt/project-files/itineraries/2026-12-31-pareja-ecuador/source/get-map-tiles.py, zoom 14, this area).
Route: Google walking directions, one polyline per leg. Lot addresses: City of Santa Monica beach lot map, LA County Beaches and Harbors.
Run: build_beach_map.py <tiles.pkl> <outdir> [fonts dir], then screenshot .map in map-en.html and map-es.html."""
import math, pickle, sys
from PIL import ImageFont
W, TOP, H, STRIP = 960, -80, 1755, 92  # the picture runs from TOP to H: room above Santa Monica, and all the canals down to Washington Blvd
SC, ROT, C0, OX, OY = .318, math.radians(40.5), (34.0155, -118.4959), 575, 205  # px per metre, turn, anchor place and where it sits
FONTS = "/tmp/bm/fonts"
FRED = "X7nP4b87HvSqjb_WIi2yDCRwoQ_k7367_B-i2yQag0-mac3OLyXMFg.ttf"
LIL = "i7dPIFZ9Zz-WBtRtedDbUEY.ttf"
ROUTE, SUN, SUN_LINE, INK, CREAM = "#D9694C", "#F4C430", "#D9A90F", "#1D242B", "#FFFDF8"  # homepage colors: coral walk, goldenrod numbers, cream flags


def P(la, lo):
    x, y = (lo - C0[1]) * 92020 * SC, -(la - C0[0]) * 110920 * SC
    return OX + x * math.cos(ROT) - y * math.sin(ROT), OY + x * math.sin(ROT) + y * math.cos(ROT)


# number: lat, lon, flag x, flag y, {lang: lines}, icons
STOPS = [(34.01545, -118.49590, 606, -40, {"en": ["Third Street", "Promenade"], "es": ["Third Street", "Promenade"]}, "sf"),
         (34.01390, -118.49850, 108, -40, {"en": ["Palisades", "Park"], "es": ["Palisades", "Park"]}, "r"),
         (34.00883, -118.49791, 108, 436, {"en": ["Santa", "Monica", "Pier"], "es": ["Muelle", "de Santa", "Monica"]}, "fr"),
         (33.99050, -118.47722, 100, 1084, {"en": ["Venice Beach", "Boardwalk"], "es": ["Malec\u00f3n", "de Venice"]}, "sfr"),
         (33.98707, -118.47555, 100, 1252, {"en": ["Venice", "Skate Park"], "es": ["Venice", "Skate Park"]}, ""),
         (33.98769, -118.47228, 100, 1370, {"en": ["Venice", "Sign"], "es": ["Letrero", "de Venice"]}, ""),
         (33.98517, -118.47262, 100, 1488, {"en": ["Muscle", "Beach"], "es": ["Muscle", "Beach"]}, ""),
         (33.98460, -118.46760, 616, 1610, {"en": ["Venice", "Canals"], "es": ["Canales", "de Venice"]}, "")]
# parking: lat, lon, where the P sign sits (a thin line goes to the real spot), side of the text, address lines
LOTS = [(34.01531, -118.49431, 660, 262, "r", ["1440 4th St"]), (34.01126, -118.49758, 424, 268, "l", ["1550 Pacific", "Coast Hwy"]), (34.00088, -118.48658, 447, 774, "l", ["2600", "Barnard Way"]),
        (33.99433, -118.48062, 442, 1062, "l", ["300 Ocean", "Front Walk"]), (33.98386, -118.47172, 384, 1526, "l", ["2100 Ocean", "Front Walk"])]
CITY = (33.99603, -118.4812)  # Navy St at the beach: Santa Monica above, Venice below
METRO = (34.01401, -118.49138)
PICK = (33.993058, -118.4789696, 520, 1100, {"en": ["Peruvian Bowl", "Ernesto's Pick"], "es": ["Peruvian Bowl", "Favorito de Ernesto"]})  # lat, lon, badge x, y, lines. 517 Ocean Front Walk
# restrooms: lat, lon, where the icon sits. 1642 and 2400 Ocean Front Walk from Google Maps (Jan 1, 2027; 2400 also is Perry's on OpenStreetMap), the last one from OpenStreetMap; stop 4's are at 828 Ocean Front Walk
WC = [(34.0088063, -118.4946232, 494, 412), (34.0024423, -118.4884611, 484, 694), (33.98338, -118.47150, 414, 1588)]
# also on the map, no number: the slackline and rings area (Google Maps and OpenStreetMap "Old Muscle Beach") and the food street (Google Maps addresses 1009 to 1633)
EXTRA = [(34.00822, -118.49447, 508, 486, "w", {"en": ["Original Muscle Beach", "Rings and slacklines"], "es": ["Muscle Beach original", "Anillas y slackline"]}),
         (33.99120, -118.46760, 672, 1318, "f", {"en": ["Abbot Kinney", "Food and shops"], "es": ["Abbot Kinney", "Comida y tiendas"]})]
BOARDWALK = {"en": "Venice Beach Boardwalk", "es": "Malec\u00f3n de Venice Beach"}
T = {"en": dict(metro=["Downtown", "Santa Monica", "(E Line)"], mi="Miles walked", ocean="Pacific Ocean", key=["The walk", "Parking", "Metro station", "Restrooms", "Food", "Shops"]),
     "es": dict(metro=["Downtown", "Santa Monica", "(l\u00ednea E)"], mi="Millas a pie", ocean="Oc\u00e9ano Pac\u00edfico", key=["El camino", "Estacionamiento", "Metro", "Ba\u00f1os", "Comida", "Tiendas"])}
LEGS = [r'''msrnEnvfrU[^bArABJZZ`@j@@?X^CBz@hANNpAdBUZT^BELP@?''',
 r'''yirnEbfgrULATMFQJYHKR?PQBQPML}@JOP?LF\Wd@s@lAqAbAgBRW|A}ATm@?CDE|FxHX\FGnAdBvAjB''',
 r'''ujqnEpcgrU{BwCQRENMFS?c@IXsAlC{Cj@a@P_@Lm@HOt@{@n@gBnB_GZa@j@a@~@kAd@YdAa@hAiAh@}@r@_@vDwDd@]jJkJhBgAtDiDHSBWj@q@DWG[GU?[JQbAaATWVIN??m@JQd@i@S_@n@m@JUhAgAX_@vEiENKZB^KV@DYFMtAmATEj@Ff@GTQNYLw@\g@bB{A`OeMtCeC''',
 r'''adnnEbjcrUjVqSLRPGj@GLK\{@HIXATPl@v@XLPAZSh@g@''', r'''cbmnEzsbrURURc@FCO]JMM]VkAJOs@wAW[HIO[Ie@kA_C''',
 r'''}emnEfcbrUOJhAzB\h@JRJGVXTb@x@o@d@UhEoD''', r'''uwlnElcbrUtIkHa@w@MQcBeDBAOYCBcAmBWk@zAgAa@w@XSJ@b@a@IU_@u@''']


def decode(s):
    out, i, la, lo = [], 0, 0, 0
    while i < len(s):
        v = []
        for _ in (0, 1):
            sh = r = 0
            while True:
                b = ord(s[i]) - 63; i += 1; r |= (b & 31) << sh; sh += 5
                if b < 32: break
            v.append(~(r >> 1) if r & 1 else r >> 1)
        la += v[0]; lo += v[1]; out.append((la / 1e5, lo / 1e5))
    return out



def width(t, size, font=LIL):
    return ImageFont.truetype(f"{FONTS}/{font}", size).getlength(t)


ICON = {
    "w": '<path d="M6 15h4v10H6zM11 11h5v18h-5zM24 11h5v18h-5zM30 15h4v10h-4zM16 18h8v4h-8z"/>',
      # drawn in a 40 x 40 box
    "r": '<circle cx="12" cy="9" r="3.6"/><path d="M8 14h8v10h-2v9h-4v-9H8z"/><circle cx="28" cy="9" r="3.6"/><path d="M25.5 14h5l3.5 11h-3.5v8h-5v-8H22z"/><path d="M19.4 7h1.4v27h-1.4z"/>',
    "f": '<path d="M10 7h2v8h1.6V7h2v8h1.6V7h2v10q0 3-2.8 3.6V34h-3.4V20.600q-3-.6-3-3.600z"/><path d="M25 34V7q6 2 6 15h-2.600v12z"/>',
    "s": '<path d="M9 15h22l2 19H7z"/><path d="M14 18v-5a6 6 0 0 1 12 0v5" fill="none" stroke="{s}" stroke-width="2.600"/>'}


def icon(k, x, y, size, bg, fg, line):
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({size/40})"><rect width="40" height="40" rx="8" fill="{bg}" stroke="{line}" stroke-width="2"/><g fill="{fg}">{ICON[k].replace("{s}", fg)}</g></g>'


def text(x, y, t, size, fill=INK, font="Fredoka", weight=600, an="start", halo=0):
    h = f";stroke:#FFF;stroke-width:{halo}px;stroke-linejoin:round;paint-order:stroke" if halo else ""
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{an}" style="font:{weight} {size}px {font};fill:{fill}{h}">{t}</text>'


def flag(n, la, lo, x, y, lines, icons):
    size = 43 if n < 4 else 38
    w = 80 + max([width(l, size) for l in lines] + [len(icons) * 50]) + 16
    h = (22 + 44 * len(lines) if len(lines) > 1 else 66) + (50 if icons else 0)
    px, py = P(la, lo)
    right = x > px
    ex = x if right else x + w
    my = min(max(py, y + 24), y + h - 24)
    tip = f"M{px:.0f} {py:.0f}L{ex + (3 if right else -3):.0f} {my-16:.0f}V{my+16:.0f}Z"
    s = f'<path d="{tip}" fill="{SUN}" stroke="#FFF" stroke-width="6" stroke-linejoin="round" paint-order="stroke"/>'
    s += f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="14" fill="#FFF" stroke="{SUN_LINE}" stroke-width="4"/><path d="M{x+14} {y}h52v{h}h-52a14 14 0 0 1-14-14v-{h-28}a14 14 0 0 1 14-14z" fill="{SUN}"/>'
    s += text(x + 33, y + h / 2 + 17, n, 48, INK, "Lilita One", 400, "middle")
    for i, l in enumerate(lines): s += text(x + 78, y + (47 + i * 44 if len(lines) > 1 else 46), l, size, INK, "Lilita One", 400)
    for i, k in enumerate(icons): s += icon(k, x + 78 + i * 50, y + h - 52, 41, "#FFF", INK, "#C9CED3")
    return s + f'<circle cx="{px:.0f}" cy="{py:.0f}" r="12" fill="{INK}" stroke="#FFF" stroke-width="4"/>'


def park(x, y, s=46):
    return f'<rect x="{x-s/2:.0f}" y="{y-s/2:.0f}" width="{s}" height="{s}" rx="8" fill="#1F4FA3" stroke="#FFF" stroke-width="4"/>' + text(x, y + s * .3, "P", s * .82, "#FFF", "Fredoka", 600, "middle")


def lot(x, y, n, h=54):
    return f'<rect x="{x-38:.0f}" y="{y-h/2:.0f}" width="76" height="{h}" rx="10" fill="#1F4FA3" stroke="#FFF" stroke-width="4"/>' + text(x, y + 14, f"P{n}", 40, "#FFF", an="middle")


def train(x, y, s=46):
    return f'<g transform="translate({x-s/2:.0f} {y-s/2:.0f}) scale({s/40})"><rect width="40" height="40" rx="8" fill="{INK}" stroke="#FFF" stroke-width="3"/><path d="M13 6h14q4 0 4 4v15q0 4-4 4H13q-4 0-4-4V10q0-4 4-4z" fill="#FFF"/><path d="M12 11h16v8H12z" fill="{INK}"/><circle cx="14.500" cy="24" r="2" fill="{INK}"/><circle cx="25.500" cy="24" r="2" fill="{INK}"/><path d="M14 30l-4 5M26 30l4 5" stroke="#FFF" stroke-width="2.600"/></g>'


def walker(x, y, s=46):
    return f'<g transform="translate({x-s/2:.0f} {y-s/2:.0f}) scale({s/40})"><rect width="40" height="40" rx="8" fill="#D9694C"/><circle cx="21.500" cy="8.500" r="3.600" fill="#FFF"/><path d="M20 15l-2 10 6 4 2 7M18 25l-3 5-4 5M20 15l-6 3-2 6M20 15l4 5 5 2" fill="none" stroke="#FFF" stroke-width="3.400" stroke-linecap="round" stroke-linejoin="round"/></g>'


def bus(x, y, s=46):
    return f'<g transform="translate({x-s/2:.0f} {y-s/2:.0f}) scale({s/40})"><rect width="40" height="40" rx="8" fill="#2A6C8A"/><path d="M11 7h18q3 0 3 3v20H8V10q0-3 3-3z" fill="#FFF"/><path d="M11 12h18v9H11z" fill="#2A6C8A"/><circle cx="13" cy="25.500" r="1.800" fill="#2A6C8A"/><circle cx="27" cy="25.500" r="1.800" fill="#2A6C8A"/><path d="M11 29h5v5h-5zM24 29h5v5h-5z" fill="#FFF"/></g>'


def base(tiles):
    """Streets, sand, water, route: the same for both languages."""
    o = pickle.load(open(tiles, "rb"))
    def paths(key, test, poly):
        out = []
        for z, x, y, e, fs in o[key]:
            n = 2 ** z
            def c(p): return P(math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + p[1] / e) / n)))), (x + p[0] / e) / n * 360 - 180)
            for f in fs:
                if not test(f["properties"]): continue
                t, C = f["geometry"]["type"], f["geometry"]["coordinates"]
                if poly: R = [C] if t == "Polygon" else C if t == "MultiPolygon" else []
                else: R = [[C]] if t == "LineString" else [[q] for q in C] if t == "MultiLineString" else []
                for rings in R:
                    d = ""
                    for r in rings:
                        q = [c(p) for p in r]
                        if max(a for a, b in q) < -9 or min(a for a, b in q) > W + 9 or max(b for a, b in q) < TOP - 9 or min(b for a, b in q) > H + 9: continue
                        d += "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in q) + ("Z" if poly else "")
                    out.append(d)
        return "".join(out)
    cl = lambda *a: (lambda p: p.get("class") in a)
    seg = ("transportation", "segment")
    s = f'<rect y="{TOP}" width="{W}" height="{H - TOP}" fill="#F3F1EA"/>'
    s += f'<path d="{paths(("base", "land_use"), cl("park", "grass", "recreation_ground", "golf_course", "cemetery"), 1)}" fill="#CBE3B6"/>'
    s += f'<path d="{paths(("base", "water"), cl("ocean", "water", "lake", "basin", "lagoon", "pond"), 1)}" fill="#A9D3E8"/>'
    s += f'<path d="{paths(("base", "land"), cl("beach", "sand"), 1)}" fill="#F7E2A8"/>'
    small, mid, big = (paths(seg, cl(*c), 0) for c in (("residential", "unclassified"), ("tertiary", "secondary", "primary", "pedestrian"), ("motorway", "trunk")))
    canal = paths(("base", "water"), cl("canal"), 0)
    s += f'<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{small}" stroke="#FFF" stroke-width="2.6"/><path d="{canal}" stroke="#7FBBD8" stroke-width="5"/><path d="{mid}" stroke="#DAD5C9" stroke-width="7"/><path d="{mid}" stroke="#FFF" stroke-width="5"/><path d="{big}" stroke="#D9A441" stroke-width="9"/><path d="{big}" stroke="#FBD27A" stroke-width="6.5"/></g>'
    s += f'<path d="{paths(("base", "infrastructure"), cl("pier"), 1)}" fill="#C9A77A"/>'
    ak = paths(seg, lambda p: "Abbot Kinney Boulevard" in str(p), 0)
    s += f'<clipPath id="ak"><rect x="540" y="1250" width="240" height="280"/></clipPath><path clip-path="url(#ak)" d="{ak}" fill="none" stroke="#E58AA4" stroke-width="10" stroke-linecap="round"/>'
    rail = paths(seg, cl("light_rail"), 0)
    s += f'<path d="{rail}" fill="none" stroke="{INK}" stroke-width="5"/><path d="{rail}" fill="none" stroke="#FFF" stroke-width="2.600" stroke-dasharray="9 9"/>'
    line = "M" + "L".join("{:.1f} {:.1f}".format(*P(*q)) for l in LEGS for q in decode(l))
    s += f'<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{line}" stroke="#FFF" stroke-width="17"/><path d="{line}" stroke="{ROUTE}" stroke-width="10"/></g>'
    return s


def miles():
    """(mile, y on the map) for each whole mile along the walk, and the total."""
    pts = [q for l in LEGS for q in decode(l)]
    out, d, last = [(0, P(*pts[0])[1])], 0, pts[0]
    for q in pts[1:]:
        d += math.hypot((q[0] - last[0]) * 110920, (q[1] - last[1]) * 92020) / 1609.34
        if d >= len(out): out.append((len(out), P(*q)[1]))
        last = q
    return out, d


def key(lang, n):
    """The key as small pictures with words, printed under the map. North is in it because the map is turned."""
    w = lambda g: f'<svg width="{n}" height="{n}" viewBox="0 0 40 40">{g}</svg>'
    north = f'<g transform="translate(20 20) rotate({math.degrees(ROT):.1f}) scale(.55)"><path d="M0 -36L20 28L0 14L-20 28Z" fill="{INK}"/></g>'
    pics = [f'<path d="M4 20h32" stroke="{ROUTE}" stroke-width="9" stroke-linecap="round"/>', park(20, 20, 38), train(20, 20, 40)] + [icon(k, 1, 1, 38, INK, "#FFF", "#FFF") for k in "rfs"] + [north]
    return "".join(f"<span>{w(g)}{x}</span>" for g, x in zip(pics, T[lang]["key"] + [{"en": "North", "es": "Norte"}[lang]]))


def svg(base_svg, lang, credit=True):
    """credit=False when the page prints the map credit under the map, larger."""
    t, s = T[lang], base_svg
    s += f'<g transform="translate(246 905)">' + text(0, 0, t["ocean"], 38, "#2F6E8F", "Nunito", 700, "middle") + "</g>"
    # miles along the left edge, like the park map
    s += f'<rect y="{TOP}" width="{STRIP}" height="{H - TOP}" fill="#FFF"/><path d="M{STRIP} {TOP}V{H}" stroke="#9ECDE6" stroke-width="4"/>'
    ms, total = miles()
    for m, y in ms:
        s += f'<path d="M0 {y:.0f}H{STRIP}" stroke="{SUN}" stroke-width="7"/>' + text(STRIP / 2, y + 40, f"{m} mi", 30, INK, an="middle") + text(STRIP / 2, y + 70, f"{m*1.609:.1f} km" if m else "0 km", 24, "#4A5158", an="middle", weight=500)
    for i, (la, lo, sx, sy, side, addr) in enumerate(LOTS, 1):
        x, y = P(la, lo)
        if math.hypot(sx - x, sy - y) > 12: s += f'<path d="M{x:.0f} {y:.0f}L{sx} {sy}" stroke="#1F4FA3" stroke-width="5"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#1F4FA3" stroke="#FFF" stroke-width="3"/>'
        s += lot(sx, sy, i)
    x, y = P(*METRO)
    w = 74 + max(width(l, 31, FRED) for l in t["metro"]) * 1.04  # symbol and name together in one bubble
    s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{INK}" stroke="#FFF" stroke-width="3"/><rect x="{x-34:.0f}" y="{y-34:.0f}" width="{w+14:.0f}" height="124" rx="20" fill="#FFF" stroke="{INK}" stroke-width="3.5"/>'
    s += train(x, y + 28, 54) + "".join(text(x + 36, y + 2 + i * 36, l, 31, INK) for i, l in enumerate(t["metro"]))
    x, y = P(*CITY)
    s += f'<path d="M{STRIP + 8} {y:.0f}H{W}" stroke="#2A6C8A" stroke-width="4" stroke-dasharray="14 10"/>' + text(STRIP + 16, y - 14, "Santa Monica", 30, "#2A6C8A", halo=8) + text(STRIP + 16, y + 36, "Venice", 30, "#9E3F5C", halo=8)
    la, lo, bx, by, lines = PICK
    x, y = P(la, lo)
    s += f'<path d="M{x:.0f} {y:.0f}L{bx} {by}" stroke="{INK}" stroke-width="4"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#F3B6C6" stroke="{INK}" stroke-width="3"/>' + icon("f", bx - 26, by - 26, 52, "#F3B6C6", INK, INK)
    s += text(bx + 36, by - 2, lines[lang][0], 36, INK, an="start", halo=8) + text(bx + 36, by + 30, lines[lang][1], 29, "#9E442C", an="start", halo=8)
    for la, lo, bx, by, k, lines in EXTRA:
        x, y = P(la, lo)
        s += f'<path d="M{x:.0f} {y:.0f}L{bx} {by}" stroke="{INK}" stroke-width="4"/><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#F3B6C6" stroke="{INK}" stroke-width="3"/>' + icon(k, bx - 26, by - 26, 52, "#F3B6C6", INK, INK)
        s += text(bx + 36, by - 2, lines[lang][0], 32, INK, halo=8) + text(bx + 36, by + 30, lines[lang][1], 28, "#9E442C", halo=8)
    for la, lo, sx, sy in WC: s += icon("r", sx - 21, sy - 21, 42, INK, "#FFF", "#FFF")
    s += text(492, 1050, BOARDWALK[lang], 31, "#9E3F5C", halo=8) + f'<path d="M{522 + width(BOARDWALK[lang], 31, FRED) * 1.04:.0f} 1028v20m-9-9l9 10l9-10" fill="none" stroke="#9E3F5C" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    for i, (la, lo, fx, fy, lines, icons) in enumerate(STOPS, 1): s += flag(i, la, lo, fx, fy, lines[lang], icons)
    if credit: s += text(STRIP + 12, H - 14, "\u00a9 OpenStreetMap, Overture Maps", 26, INK, "Nunito", 700, "start", 7)
    return f'<svg class="map" xmlns="http://www.w3.org/2000/svg" viewBox="0 {TOP} {W} {H - TOP}" width="{W}" height="{H - TOP}">{s}</svg>'


if __name__ == "__main__":
    b = base(sys.argv[1])
    for l in T: open(f"{sys.argv[2]}/map-{l}.html", "w").write('<meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>body{margin:0}svg{display:block}</style>' + svg(b, l))
    print("walk, miles:", round(miles()[1], 2))
