#!/usr/bin/env python3
"""Santa Monica and Venice Beach map (Jan 1, 2027): page-embeds/maps/santa-monica-venice-map.webp, used by the beach tour pages.
Streets: Overture Maps tiles (OpenStreetMap data), read from a pickle made by the itinerary tool
(/mnt/project-files/itineraries/2026-12-31-pareja-ecuador/source/get-map-tiles.py, zoom 14, this area).
Route: Google walking directions, one polyline per leg. Run: build_beach_map.py <tiles.pkl> <out.html>, then screenshot .map."""
import math, pickle, sys
W, H = 900, 790
L0, L1 = -118.5127, -118.4605
k = W / (L1 - L0)
my = lambda la: math.degrees(math.asinh(math.tan(math.radians(la))))
top = my(34.0192)
P = lambda la, lo: ((lo - L0) * k, (top - my(la)) * k)
# number, lat, lon, label, label side
PINS = [(1, 34.01545, -118.49590, "Third Street Promenade", "r"), (2, 34.01390, -118.49850, "Palisades Park", "l"),
        (3, 34.00883, -118.49791, "Santa Monica Pier", "b"), (4, 33.99249, -118.47858, "Venice Boardwalk", "l"),
        (5, 33.98707, -118.47555, "Venice Skate Park", "l"), (6, 33.98769, -118.47228, "Venice Sign", "r"),
        (7, 33.98517, -118.47262, "Muscle Beach", "l"), (8, 33.98460, -118.46760, "Venice Canals", "b")]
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


def svg(tiles):
    o = pickle.load(open(tiles, "rb"))
    def paths(key, test, poly):
        out = []
        for z, x, y, e, fs in o[key]:
            n = 2 ** z
            def c(p): return (((x + p[0] / e) / n * 360 - 180 - L0) * k, (top - (180 - (y + p[1] / e) / n * 360)) * k)
            for f in fs:
                if not test(f["properties"]): continue
                t, C = f["geometry"]["type"], f["geometry"]["coordinates"]
                if poly: R = [C] if t == "Polygon" else C if t == "MultiPolygon" else []
                else: R = [[C]] if t == "LineString" else [[q] for q in C] if t == "MultiLineString" else []
                for rings in R:
                    d = ""
                    for r in rings:
                        q = [c(p) for p in r]
                        if max(a for a, b in q) < -9 or min(a for a, b in q) > W + 9 or max(b for a, b in q) < -9 or min(b for a, b in q) > H + 9: continue
                        d += "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in q) + ("Z" if poly else "")
                    out.append(d)
        return "".join(out)
    cl = lambda *a: (lambda p: p.get("class") in a)
    seg = ("transportation", "segment")
    s = f'<rect width="{W}" height="{H}" fill="#F3F1EA"/>'
    s += f'<path d="{paths(("base", "land_use"), cl("park", "grass", "recreation_ground", "golf_course", "cemetery"), 1)}" fill="#CBE3B6"/>'
    s += f'<path d="{paths(("base", "water"), cl("ocean", "water", "lake", "basin", "lagoon", "pond"), 1)}" fill="#A9D3E8"/>'
    s += f'<path d="{paths(("base", "land"), cl("beach", "sand"), 1)}" fill="#F7E2A8"/>'
    small, mid, big = (paths(seg, cl(*c), 0) for c in (("residential", "unclassified"), ("tertiary", "secondary", "primary", "pedestrian"), ("motorway", "trunk")))
    canal = paths(("base", "water"), cl("canal"), 0)
    s += f'<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{small}" stroke="#FFF" stroke-width="2.6"/><path d="{canal}" stroke="#7FBBD8" stroke-width="5"/><path d="{mid}" stroke="#DAD5C9" stroke-width="7"/><path d="{mid}" stroke="#FFF" stroke-width="5"/><path d="{big}" stroke="#D9A441" stroke-width="9"/><path d="{big}" stroke="#FBD27A" stroke-width="6.5"/></g>'
    s += f'<path d="{paths(("base", "infrastructure"), cl("pier"), 1)}" fill="#C9A77A"/>'
    line = "M" + "L".join("{:.1f} {:.1f}".format(*P(*q)) for l in LEGS for q in decode(l))
    s += f'<g fill="none" stroke-linejoin="round" stroke-linecap="round"><path d="{line}" stroke="#FFF" stroke-width="13"/><path d="{line}" stroke="#2E6B3E" stroke-width="7"/></g>'
    for t, la, lo in (("Santa Monica", 34.0108, -118.4760), ("Venice", 33.9935, -118.4668)):
        x, y = P(la, lo); s += f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" style="font:400 40px Lilita One;fill:#9A9384">{t}</text>'
    x, y = P(33.9985, -118.4985); s += f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" style="font:italic 400 32px Nunito;fill:#3F7F9E">Pacific Ocean</text>'
    for n, la, lo, t, side in PINS:
        x, y = P(la, lo); dx, dy, an = {"r": (29, 10, "start"), "l": (-29, 10, "end"), "b": (-6, 58, "middle")}[side]
        s += f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{an}" style="font:600 30px Fredoka;fill:#1D242B;stroke:#FFF;stroke-width:8px;stroke-linejoin:round;paint-order:stroke">{t}</text>'
    for n, la, lo, t, side in PINS:
        x, y = P(la, lo); s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="21" fill="#2E6B3E" stroke="#FFF" stroke-width="4"/><text x="{x:.0f}" y="{y+10:.0f}" text-anchor="middle" style="font:400 28px Lilita One;fill:#FFF">{n}</text>'
    s += f'<text x="10" y="{H-10}" style="font:400 17px Nunito;fill:#444">© OpenStreetMap, Overture Maps</text>'
    return f'<svg class="map" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{s}</svg>'


if __name__ == "__main__":
    open(sys.argv[2], "w").write('<meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>body{margin:0}svg{display:block}</style>' + svg(sys.argv[1]))
