"""Griffith Observatory scene for the place guide (Dec 23, 2026).

Ernesto sticker style: dark ink outlines and saturated color on scene art only (DESIGN-SYSTEM.md, "Layered outline rule").
Fills are CSS variables, so Day / Sunset / Night is only a palette change (palettes in page-embeds/place-guide.css).
Coordinates: the phone view is x 0 to 390, y 0 to 660. Wider screens also show x -220 to 860.
No Hollywood Sign and no logos in the drawing, on purpose.
"""
import random

X0, X1, H = -220, 860, 660


def build(label):
    rnd = random.Random(4)
    R = rnd.uniform
    s = []
    n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")

    def p(d, v, k="k", extra=""):
        s.append(f'<path class="{k}" d="{d}" style="fill:var(--{v})"{extra}/>')

    def box(x, y, w, h):
        return f"M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z"

    def dot(x, y, r):
        return f"M{n(x)} {n(y)}h{n(r)}v{n(r)}h{n(-r)}z"

    s.append('<defs><linearGradient id="pgsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="g1"/><stop offset=".55" class="g2"/><stop offset="1" class="g3"/></linearGradient></defs>')
    s.append(f'<path d="{box(X0, 0, X1 - X0, 330)}" fill="url(#pgsky)"/>')
    s.append('<path class="star" d="' + "".join(dot(R(X0, X1), R(6, 200), rnd.choice([1.4, 1.8, 2.8])) for _ in range(110)) + '"/>')
    s.append('<g class="sun"><circle cx="318" r="54" class="glow"/><circle cx="318" r="34" class="k"/></g>')
    # soft cloud streaks
    p("M-190 196q34-16 70 0q30-10 56 6h-140zM420 150q40-20 84-2q36-10 60 10h-160zM640 96q30-14 62 0q26-8 44 8h-118z", "cloud", "n")
    # city basin
    p(box(X0 - 4, 248, 672, 230), "basin")
    towers = [(-96, 12, 20), (-70, 10, 26), (-20, 11, 24), (4, 10, 22), (18, 12, 32), (30, 12, 52), (42, 14, 42), (56, 13, 78), (69, 13, 60), (82, 11, 70), (93, 14, 46), (107, 12, 34), (120, 11, 22), (-118, 9, 14)]
    p("".join(box(x, 256 - h, w, h + 3) for x, w, h in towers), "tower")
    p("".join(box(x + w * .62, 257 - h, w * .3, h) for x, w, h in towers), "shade", "n")
    wins = "".join(dot(x + 2.4 + i * 3.4, 262 - h + j * 6, 1.8) for x, w, h in towers for i in range(int((w - 3) / 3.4)) for j in range(int((h - 6) / 6)) if rnd.random() < .62)
    s.append(f'<path class="lit" d="{wins}"/>')
    blocks = []
    for _ in range(95):
        y = R(262, 352)
        blocks.append(box(R(X0, 400), y, R(6, 13), 4 + (y - 255) / 20))
    p("".join(blocks), "block", "t")
    s.append('<path class="l" d="M-220 292Q-60 276 118 300M-220 330Q-80 306 100 336M20 262L-60 372M84 262L60 366"/>')
    s.append('<path class="lit" d="' + "".join(dot(R(X0, 400), R(260, 366), R(1.4, 3)) for _ in range(190)) + '"/>')
    # far hills to the west, with a radio mast
    p("M384 380Q398 272 446 240Q482 212 520 214Q590 168 668 196Q750 176 864 226V460H384Z", "far")
    s.append('<path class="l" d="M668 196V150M662 196L668 166L674 196M520 214q18 20 20 44M590 184q-6 26 10 48M760 188q-6 24 12 46"/>')
    # hill the building stands on
    p("M-224 440Q-120 420 -40 408Q50 372 116 360H376Q470 366 560 400T864 430V664H-224Z", "hill2")
    s.append('<path class="l" d="M420 384q16 18 14 40M470 392q18 16 20 40M540 410q14 14 14 34M20 402q-10 16-2 32M-60 420q-14 14-8 30M700 424q12 14 10 34"/>')
    # building: wings, small domes, big dome
    p(box(118, 322, 254, 42), "wall")
    p(box(118, 353, 254, 11), "shade", "n")
    p("".join(f"M{x} 352v-13a3.5 3.5 0 0 1 7 0v13z" for x in list(range(160, 194, 12)) + list(range(292, 330, 12))), "win", "t")
    p(box(112, 317, 266, 8), "trim")
    p(box(106, 360, 278, 9), "trim")

    def drum(cx, top, r, h, cols, ribs):
        p(box(cx - r, top, 2 * r, h), "wall")
        step = 2 * r / cols
        p("".join(box(cx - r + step * (i + .3), top + 9, step * .4, h - 17) for i in range(cols)), "win", "t")
        p(box(cx + r * .62, top + 1, r * .38, h - 1), "shade", "n")
        d = r * .94
        p(f"M{n(cx - r)} {top - 3}A{r} {n(d)} 0 0 1 {n(cx + r)} {top - 3}Z", "dome")
        p(f"M{n(cx + r * .2)} {n(top - 3 - d * .97)}A{r} {n(d)} 0 0 1 {n(cx + r)} {top - 3}H{n(cx + r * .62)}Q{n(cx + r * .6)} {n(top - 3 - d * .6)} {n(cx + r * .2)} {n(top - 3 - d * .97)}Z", "shade", "n")
        s.append('<path class="l" d="' + "".join(f"M{n(cx + k * r * .94)} {top - 3}Q{n(cx + k * r * .8)} {n(top - 3 - d * .74)} {cx} {n(top - 3 - d)}" for k in ribs) + '"/>')
        p(box(cx - r - 4, top - 5, 2 * r + 8, 7), "trim")

    drum(134, 304, 21, 55, 4, (-.5, .5))
    drum(356, 304, 21, 55, 4, (-.5, .5))
    drum(245, 280, 52, 83, 8, (-.72, -.36, 0, .36, .72))
    s.append('<path class="tel" d="M124 284l-13-12"/>')
    # entrance
    p("M216 366V330L245 318L274 330V366Z", "trim")
    p("M234 366V342a11 11 0 0 1 22 0V366Z", "door")
    # lawn, path, monument
    p("M96 369H394Q450 402 468 446Q420 494 250 496Q90 492 30 446Q56 396 96 369Z", "lawn")
    p("M234 369H256L282 495Q246 498 210 494Z", "walk")
    s.append(f'<ellipse class="k" cx="245" cy="426" rx="38" ry="13" style="fill:var(--walk)"/>')
    s.append('<path class="k" fill="#FFFDF8" d="M236 427L241 388H249L254 427Z"/><circle class="k" fill="#FFFDF8" cx="245" cy="383" r="5.5"/>')
    s.append('<path class="l" d="M120 404q6-9 12 0M150 390q6-9 12 0M118 448q6-9 12 0M320 400q6-9 12 0M350 430q6-9 12 0M304 452q6-9 12 0M392 412q6-9 12 0"/>')
    # visitors on the lawn
    for x, y, c in [(192, 384, "#2890B6"), (203, 386, "#FF6600"), (300, 388, "#FF3FA4"), (336, 420, "#FFD400"), (288, 440, "#2890B6"), (299, 441, "#19B45A")]:
        s.append(f'<path class="t" fill="{c}" d="M{x - 4} {y + 14}v-9q0-5 4-5t4 5v9z"/><circle class="t" fill="#C98A5E" cx="{x}" cy="{y - 3}" r="3.4"/>')
    # road
    p("M-224 470Q-60 432 30 446Q90 494 250 498Q420 496 468 446Q640 436 864 480V516Q640 470 480 480Q400 530 250 532Q80 530 16 480Q-80 466 -224 506Z", "road")
    s.append('<path class="dash" d="M-220 488Q-60 450 22 463Q84 512 250 515Q410 512 474 463Q640 454 860 498"/>')
    # DASH-style city bus, no logo
    s.append('<g transform="translate(92 462) rotate(13)"><path class="k" fill="#FF3FA4" d="M4 0H58q5 0 5 5V25H0V5q0-5 4-5z"/><path class="t" fill="#C9F0FF" d="M6 5h11v8H6zM20 5h11v8H20zM34 5h11v8H34zM48 5h12v11H48z"/><path fill="#FFD400" d="M1.3 17h60.4v3H1.3z"/><circle class="k" fill="#FFFDF8" cx="14" cy="26" r="5"/><circle class="k" fill="#FFFDF8" cx="48" cy="26" r="5"/></g>')
    # front hill and trail
    p("M-224 520Q-110 482 -20 496Q100 548 250 548Q410 546 500 494Q640 482 864 530V664H-224Z", "hill1")
    p("M36 503Q124 520 84 548Q24 574 128 594Q212 612 150 664H214Q268 606 164 580Q92 562 122 542Q142 520 62 506Z", "trail")
    s.append('<path class="l" d="M-160 520q-12 20-2 44M-90 510q-10 26 6 54M-30 560q14 16 12 40M250 574q16 12 18 34M400 552q14 18 10 44M470 532q18 18 16 50M560 520q14 22 8 52M680 530q18 18 14 48M780 540q12 20 6 48"/>')

    def bush(x, y, r):
        d = f"M{n(x - r * 1.5)} {n(y + r)}q{n(-r * .3)} {n(-r * .9)} {n(r * .7)} {n(-r)}q{n(r * .2)} {n(-r)} {n(r)} {n(-r * .7)}q{n(r * .9)} {n(-r * .1)} {n(r * .8)} {n(r * .8)}q{n(r * .9)} {n(r * .1)} {n(r * .5)} {n(r * .9)}z"
        p(d, "bush")
    for a in [(10, 532, 12), (178, 562, 11), (30, 608, 16), (92, 636, 14), (238, 622, 12), (10, 654, 20), (-60, 540, 15), (-140, 560, 17), (-110, 630, 20), (-190, 610, 16), (-40, 620, 13), (424, 580, 16), (392, 640, 17), (520, 560, 17), (600, 600, 20), (700, 570, 17), (480, 632, 18), (790, 610, 20), (640, 650, 18)]:
        bush(*a)

    def cyp(x, y, h):
        p(f"M{x} {y}Q{n(x - h * .24)} {n(y - h * .3)} {x} {y - h}Q{n(x + h * .24)} {n(y - h * .3)} {x} {y}Z", "bush")
    for a in [(100, 378, 46), (86, 388, 36), (392, 378, 48), (408, 386, 36), (-24, 428, 34), (-44, 432, 28), (500, 404, 34), (620, 420, 38), (636, 424, 28)]:
        cyp(*a)
    return (f'<svg class="pg-art" viewBox="{X0} 0 {X1 - X0} {H}" role="img" aria-label="{label}">' + "".join(s) + "</svg>")
