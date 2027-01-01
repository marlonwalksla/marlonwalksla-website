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
ROUTE, SUN, SUN_LINE, INK, CREAM = "#D9694C", "#F3B6C6", "#E58AA4", "#1D242B", "#FFFDF8"  # homepage colors: coral walk, pink numbers and symbols (Marlon, Jan 1, 2027: pink works better than yellow)


def P(la, lo):
    x, y = (lo - C0[1]) * 92020 * SC, -(la - C0[0]) * 110920 * SC
    return OX + x * math.cos(ROT) - y * math.sin(ROT), OY + x * math.sin(ROT) + y * math.cos(ROT)


# number: lat, lon, flag x, flag y, {lang: lines}, icons
STOPS = [(34.01545, -118.49590, 606, -34, {"en": ["Third Street", "Promenade"], "es": ["Third Street", "Promenade"]}),
         (34.01390, -118.49850, 108, -34, {"en": ["Palisades", "Park"], "es": ["Palisades", "Park"]}),
         (34.00883, -118.49791, 108, 436, {"en": ["Santa", "Monica", "Pier"], "es": ["Muelle", "de Santa", "Monica"]}),
         (33.99050, -118.47722, 108, 1172, {"en": ["Venice", "Beach"], "es": ["Venice", "Beach"]}),  # boardwalk, skate park, sign and Muscle Beach together; listed beside the map
         (33.98460, -118.46760, 646, 1572, {"en": ["Venice", "Canals"], "es": ["Canales", "de Venice"]})]
# parking: lat, lon, where the P sign sits (a thin line goes to the real spot), side of the text, address lines
LOTS = [(34.01531, -118.49431, 660, 262, "r", ["1440 4th St"]), (34.01126, -118.49758, 424, 268, "l", ["1550 Pacific", "Coast Hwy"]), (34.00088, -118.48658, 447, 774, "l", ["2600", "Barnard Way"]),
        (33.99433, -118.48062, 442, 1062, "l", ["300 Ocean", "Front Walk"]), (33.98386, -118.47172, 384, 1526, "l", ["2100 Ocean", "Front Walk"])]
CITY = (33.99603, -118.4812)  # Navy St at the beach: Santa Monica above, Venice below
METRO = (34.01353, -118.49158)
PICK = (33.993058, -118.4789696, 512, 1108, {"en": ["Peruvian Bowl", "Ernesto's Pick"], "es": ["Peruvian Bowl", "Favorito de Ernesto"]})  # lat, lon, badge x, y, lines. 517 Ocean Front Walk
# restrooms: lat, lon, where the icon sits. 1642 and 2400 Ocean Front Walk from Google Maps (Jan 1, 2027; 2400 also is Perry's on OpenStreetMap), the last one from OpenStreetMap; stop 4's are at 828 Ocean Front Walk
WC = [(34.0088063, -118.4946232, 494, 412), (34.0024423, -118.4884611, 484, 694), (33.98338, -118.47150, 414, 1588)]
# also on the map, no number: the slackline and rings area (Google Maps and OpenStreetMap "Old Muscle Beach") and the food street (Google Maps addresses 1009 to 1633)
EXTRA = [(34.00822, -118.49447, 506, 488, "w", {"en": ["Original", "Muscle Beach"], "es": ["Muscle Beach", "original"]}),
         (33.99120, -118.46760, 690, 1316, "f", {"en": ["Abbot", "Kinney Blvd"], "es": ["Abbot", "Kinney Blvd"]})]
# stamps for the four places inside stop 4: lat, lon, where the stamp sits, symbol (the same symbols are in the side list)
STAMPS = [(33.99050, -118.47722, 482, 1231, "b"), (33.98707, -118.47555, 328, 1354, "k"), (33.98769, -118.47228, 530, 1368, "v"), (33.98517, -118.47262, 336, 1461, "w")]
CANALS = "M466 1536Q458 1536 457 1545L446 1652Q445 1664 457 1665L582 1674Q594 1675 595 1664L606 1558Q607 1547 596 1546Z"  # line around the whole canal neighborhood (Carroll to Sherman, Grand to Eastern)
# the same line around Palisades Park (runs off the top), the Promenade and Abbot Kinney: areas, not points (Marlon, Jan 1, 2027)
PARK = "M443 -206L452 -80L443 -51L460 120L469 285L477 337L491 345L506 341L511 330L481 -191L473 -211L451 -213Z"
PROM = "M542 61L553 261L564 279L582 283L596 275L603 258L591 66L583 48L567 41L549 47Z"
KINNEY = "M524 1251L578 1331L679 1489L693 1541L705 1550L720 1547L729 1530L718 1478L612 1309L555 1233L541 1230L528 1238Z"
EDGE = {1: (592, 62), 2: (448, 24), 5: (601, 1606)}  # where the signs of areas point
PINK, ROSE = "#F3B6C6", "#E58AA4"
BUS_STOP = (33.988215, -118.469639)  # Big Blue Bus Line 1, Grand and Riviera. Only the symbol: Marlon tried the full line and did not need it (commit 448dbd6 has the path)
T = {"en": dict(metro=["Downtown", "Santa Monica", "(E Line)"], mi="Miles walked", ocean="Pacific Ocean", key=["The walk", "Parking", "Metro", "Restrooms", "Food", "Shops"]),
     "es": dict(metro=["Downtown", "Santa Monica", "(l\u00ednea E)"], mi="Millas a pie", ocean="Oc\u00e9ano Pac\u00edfico", key=["El camino", "Estacionar", "Metro", "Ba\u00f1os", "Comida", "Tiendas"])}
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
    "b": '<path d="M20 17q3 9-1 18" fill="none" stroke="{s}" stroke-width="4" stroke-linecap="round"/><path d="M20 16q-7-5-13 2M20 16q-5-9-12-8M20 16q7-5 13 2M20 16q5-9 12-8" fill="none" stroke="{s}" stroke-width="3.400" stroke-linecap="round"/>',
    "k": '<path d="M5 15q3 5 8 5h14q5 0 8-5" fill="none" stroke="{s}" stroke-width="4" stroke-linecap="round"/><circle cx="13" cy="27" r="3.600"/><circle cx="27" cy="27" r="3.600"/>',
    "v": '<path d="M7 7v28M33 7v28M7 11q13 5 26 0M7 24q13 5 26 0" fill="none" stroke="{s}" stroke-width="3" stroke-linecap="round"/><path d="M14 15l6 8 6-8" fill="none" stroke="{s}" stroke-width="3.400" stroke-linejoin="round"/>',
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


def flag(n, la, lo, x, y, lines, edge=None):
    """edge: point at the line around an area instead of a dot."""
    size = 45
    w, h = 80 + max(width(l, size) for l in lines) + 18, 24 + 46 * len(lines)
    px, py = edge or P(la, lo)
    right = x > px
    ex, my = x if right else x + w, min(max(py, y + 24), y + h - 24)
    s = f'<path d="M{px:.0f} {py:.0f}L{ex + (3 if right else -3):.0f} {my-16:.0f}V{my+16:.0f}Z" fill="{SUN}" stroke="#FFF" stroke-width="6" stroke-linejoin="round" paint-order="stroke"/>'
    s += f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="14" fill="#FFF" stroke="{SUN_LINE}" stroke-width="4"/><path d="M{x+14} {y}h52v{h}h-52a14 14 0 0 1-14-14v-{h-28}a14 14 0 0 1 14-14z" fill="{SUN}"/>'
    s += text(x + 33, y + h / 2 + 17, n, 48, INK, "Lilita One", 400, "middle")
    for i, l in enumerate(lines): s += text(x + 78, y + 49 + i * 46, l, size, INK, "Lilita One", 400)
    return s if edge else s + f'<circle cx="{px:.0f}" cy="{py:.0f}" r="12" fill="{INK}" stroke="#FFF" stroke-width="4"/>'


def spot(la, lo, x, y, k, lines, last=INK):
    """A place with no number: a pink symbol and its name."""
    px, py = P(la, lo)
    s = f'<path d="M{px:.0f} {py:.0f}L{x} {y}" stroke="{INK}" stroke-width="4"/><circle cx="{px:.0f}" cy="{py:.0f}" r="9" fill="{PINK}" stroke="{INK}" stroke-width="3"/>' + icon(k, x - 27, y - 27, 54, PINK, INK, INK)
    return s + text(x + 37, y - 3, lines[0], 35, INK, halo=9) + text(x + 37, y + 32, lines[1], 35 if last == INK else 30, last, halo=9)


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
    for d, c in ((PARK, "#E3F3D8"), (PROM, "#FBE3EA"), (KINNEY, "#FBE3EA")): s += f'<path d="{d}" fill="{c}" stroke="{ROSE}" stroke-width="6" stroke-dasharray="14 9" stroke-linecap="round" stroke-linejoin="round"/>'
    ak = paths(seg, lambda p: "Abbot Kinney Boulevard" in str(p), 0)
    s += f'<clipPath id="ak"><rect x="540" y="1250" width="240" height="280"/></clipPath><path clip-path="url(#ak)" d="{ak}" fill="none" stroke="{ROSE}" stroke-width="13" stroke-linecap="round"/>'
    s += f'<path d="{paths(seg, lambda p: "3rd Street Promenade" in str(p) and p.get("class") == "pedestrian", 0)}" fill="none" stroke="{ROSE}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="{paths(("base", "land_use"), lambda p: "Palisades Park" in str(p) and p.get("class") == "park", 1)}" fill="#8FCB7E" stroke="#4E8A55" stroke-width="4" stroke-linejoin="round"/>'
    s += f'<path d="{CANALS}" fill="#DDF0F9" stroke="{ROSE}" stroke-width="6" stroke-dasharray="14 9" stroke-linecap="round"/><path d="{canal}" fill="none" stroke="#4FA3CC" stroke-width="7"/>'
    rail = paths(seg, cl("light_rail"), 0)
    s += f'<path d="{rail}" fill="none" stroke="#FFF" stroke-width="17"/><path d="{rail}" fill="none" stroke="{INK}" stroke-width="11"/><path d="{rail}" fill="none" stroke="#FFF" stroke-width="5" stroke-dasharray="11 11"/>'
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
    """The key: parking, Metro and restrooms mark spots on the map; restrooms, food and shops also sit beside the places in the list."""
    pics = [park(20, 20, 38), train(20, 20, 40)] + [icon(k, 1, 1, 38, INK, "#FFF", "#FFF") for k in "rfs"]
    return "".join(f'<span><svg width="{n}" height="{n}" viewBox="0 0 40 40">{g}</svg>{x}</span>' for g, x in zip(pics, T[lang]["key"][1:]))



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
    s += train(x, y, 62) + bus(*P(*BUS_STOP), 54)  # the stop is only the symbol; its name is in "Getting there"
    x, y = P(*CITY)
    s += f'<path d="M{STRIP + 8} {y:.0f}H{W}" stroke="#4A5158" stroke-width="4" stroke-dasharray="14 10"/>' + text(STRIP + 16, y - 14, "Santa Monica", 30, "#4A5158", halo=8) + text(STRIP + 16, y + 36, "Venice", 30, "#4A5158", halo=8)
    la, lo, bx, by, lines = PICK
    s += spot(la, lo, bx, by, "f", lines[lang], "#9E442C")
    for la, lo, bx, by, k, lines in EXTRA: s += spot(la, lo, bx, by, k, lines[lang])
    for la, lo, bx, by, k in STAMPS:
        x, y = P(la, lo)
        s += f'<path d="M{x:.0f} {y:.0f}L{bx} {by}" stroke="{INK}" stroke-width="4"/><circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{SUN}" stroke="{INK}" stroke-width="3"/>' + icon(k, bx - 27, by - 27, 54, SUN, INK, INK)
    for la, lo, sx, sy in WC: s += icon("r", sx - 21, sy - 21, 42, INK, "#FFF", "#FFF")
    for i, (la, lo, fx, fy, lines) in enumerate(STOPS, 1): s += flag(i, la, lo, fx, fy, lines[lang], EDGE.get(i))
    if credit: s += text(STRIP + 12, H - 14, "\u00a9 OpenStreetMap, Overture Maps", 26, INK, "Nunito", 700, "start", 7)
    return f'<svg class="map" xmlns="http://www.w3.org/2000/svg" viewBox="0 {TOP} {W} {H - TOP}" width="{W}" height="{H - TOP}">{s}</svg>'


if __name__ == "__main__":
    b = base(sys.argv[1])
    for l in T: open(f"{sys.argv[2]}/map-{l}.html", "w").write('<meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>body{margin:0}svg{display:block}</style>' + svg(b, l))
    print("walk, miles:", round(miles()[1], 2))
