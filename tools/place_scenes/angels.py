"""Angels Flight scene for the place guide (Dec 26, 2026).

Ernesto sticker style: dark ink outlines and saturated color on scene art only (DESIGN-SYSTEM.md, "Layered outline rule").
Coordinates: the phone view is x 0 to 390, y 0 to 660. Wider screens also show x -220 to 860.
The only lettering is the railway's own name on its arch, the same in both languages. No other signs or logos.
"""
import random

X0, X1, H = -220, 860, 660
SLOPE = .62  # the track climbs to the right
track = lambda x: 566 - (x - 60) * SLOPE  # height of the track at x


def build():
    rnd = random.Random(11)
    R = rnd.uniform
    s = []
    n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    box = lambda x, y, w, h: f"M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}z"

    def p(d, fill, k="k"):
        s.append(f'<path class="{k}" d="{d}" fill="{fill}"/>')

    s.append('<defs><linearGradient id="pgsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="g1"/><stop offset=".55" class="g2"/><stop offset="1" class="g3"/></linearGradient></defs>')
    s.append(f'<path d="{box(X0, 0, X1 - X0, 545)}" fill="url(#pgsky)"/>')
    s.append('<g class="sun"><circle cx="66" r="56" class="glow"/><circle cx="66" r="36" class="k"/></g>')
    p("M-200 214q34-16 70 0q30-10 56 6h-140zM470 120q40-20 84-2q36-10 60 10h-160zM690 190q30-14 62 0q26-8 44 8h-118z", "#FFB08A", "n")

    # skyline of Bunker Hill: glass, brick and stone towers
    towers = [(-206, 290, 54, "#8C4FA8"), (-140, 236, 46, "#5B63B8"), (-84, 312, 60, "#C75C86"), (-14, 286, 40, "#8C4FA8"), (34, 322, 48, "#5B63B8"),
              (150, 226, 50, "#2F7FA8"), (206, 172, 56, "#5B63B8"), (268, 236, 40, "#C2505E"), (314, 150, 58, "#2F7FA8"), (378, 220, 44, "#8C4FA8"),
              (430, 176, 56, "#C2505E"), (496, 128, 62, "#2F7FA8"), (568, 214, 50, "#5B63B8"), (628, 168, 58, "#8C4FA8"), (696, 236, 50, "#C75C86"), (756, 190, 60, "#2F7FA8"), (822, 250, 44, "#5B63B8")]
    for x, y, w, c in towers:
        p(box(x, y, w, 545 - y), c)
        p(box(x + w * .68, y + 1.5, w * .32 - 1.5, 543 - y), "rgba(74,20,70,.26)", "n")
        lit = "".join(box(x + 7 + i * 10, y + 12 + j * 14, 5, 7) for i in range(int((w - 10) / 10)) for j in range(int((500 - y) / 14)) if rnd.random() < .6)
        s.append(f'<path class="lit" d="{lit}"/>')
    # crown on the tallest tower
    p("M314 150q29-30 58 0z", "#BFE6F5")

    # hill, rising to the plaza at the top
    p(f"M-224 520Q-60 500 40 540L372 340H864V664H-224Z", "#6F9A3A")
    p(f"M372 340H864V364H372Z", "#FFE7B8")
    p("".join(box(x, 352, 3, 12) for x in range(384, 860, 14)), "rgba(74,20,70,.26)", "n")
    s.append('<path class="l" d="M430 400q16 14 14 40M520 390q18 16 16 44M610 410q16 14 14 38M700 396q18 16 16 44M790 412q14 14 12 34M470 470q16 14 12 38M650 480q16 14 12 38"/>')

    def tree(x, y, r, c="#2F7A3E"):
        p(box(x - 4, y, 8, r * 1.5), "#7A3524")
        p(f"M{n(x - r * 1.3)} {n(y + r * .5)}q{n(-r * .3)} {n(-r * .9)} {n(r * .6)} {n(-r)}q{n(r * .2)} {n(-r)} {n(r)} {n(-r * .7)}q{n(r * .8)} {n(-r * .1)} {n(r * .7)} {n(r * .8)}q{n(r * .7)} {n(r * .2)} {n(r * .3)} {n(r * .9)}z", c)

    def palm(x, y, h):
        p(f"M{x - 4} {y}Q{x + 2} {n(y - h * .5)} {x + 5} {y - h}h6Q{x + 9} {n(y - h * .5)} {x + 5} {y}Z", "#A8663A")
        for a, b in [(-34, 10), (-28, -14), (-6, -28), (22, -22), (36, 0), (28, 18)]:
            p(f"M{x + 8} {y - h}q{n(a * .5)} {n(b - 12)} {a} {b}q{n(-a * .4)} {n(-4)} {n(-a)} {n(-b)}z", "#2F7A3E", "t")
    for a in [(452, 316, 18), (540, 312, 22), (720, 314, 20), (806, 316, 18), (-180, 482, 22), (-120, 474, 26), (-40, 488, 20)]:
        tree(*a)
    palm(618, 342, 96)
    palm(-86, 520, 120)

    # stairs beside the track, then the track itself on its concrete posts
    p("M96 594L392 410V436L96 620Z", "#E8D6BE")
    s.append('<path class="l" d="' + "".join(f"M{x} {n(594 - (x - 96) * .6216)}v26" for x in range(108, 392, 12)) + '"/>')
    for x in (150, 214, 278, 342):
        p(box(x - 6, track(x) + 6, 12, 60), "#D9C6AE")
    x1, x2 = 64, 384
    p(f"M{x1} {n(track(x1))}L{x2} {n(track(x2))}v13L{x1} {n(track(x1) + 13)}Z", "#C9B49A")
    p("".join(f"M{x} {n(track(x) - 4)}l12 {n(-12 * SLOPE)}v7l-12 {n(12 * SLOPE)}z" for x in range(72, 376, 22)), "#7A3524", "t")

    # top station, small house with a pagoda roof
    p("M346 350V292H416V350Z", "#F47A2A")
    p("M356 350V306h14v44zM378 330V306h28v24z", "#7A3524", "t")
    p("M378 330V306h28v24z", "#FFE066", "t")
    p("M336 296L352 270H410L426 296Z", "#1D242B")
    p("M356 270L366 254H396L406 270Z", "#F47A2A")
    p("M381 254V236", "none")
    p("M381 236h18l-5 6l5 6h-18z", "#FF3FA4", "t")

    # the two cars: vertical walls, windows that step up the hill
    def car(x, w, c):
        t = lambda v: track(v) - 6
        a, b, h = x, x + w, 62
        p(f"M{a} {n(t(a))}L{b} {n(t(b))}v{-h}L{a} {n(t(a) - h)}Z", c)
        p(f"M{a} {n(t(a))}L{b} {n(t(b))}v-12L{a} {n(t(a) - 12)}Z", "#1D242B", "t")
        k = 6
        step = (w - 14) / k
        for i in range(k):
            wx = a + 8 + i * step
            p(box(wx, t(wx + step / 2) - 51, step - 5, 26), "#BFE6F5" if i % 2 else "#FFE9A8", "t")
        p(f"M{a - 7} {n(t(a - 7) - h + 2)}L{b + 7} {n(t(b + 7) - h + 2)}v-9L{a - 7} {n(t(a - 7) - h - 7)}Z", "#1D242B")
        s.append(f'<path d="M{a} {n(t(a) - 21)}L{b} {n(t(b) - 21)}" fill="none" stroke="#1D242B" stroke-width="2"/>')
    car(258, 76, "#F47A2A")
    car(146, 94, "#F47A2A")

    # Hill Street: planter wall, sidewalk, street
    p("M-224 604H864V664H-224Z", "#E9C9A6")
    p("M-224 640H864V664H-224Z", "#7B5A78")
    s.append('<path class="l" d="M-160 604l-14 36M-80 604l-10 36M0 604l-6 36M190 604l4 36M270 604l10 36M430 604l16 36M520 604l20 36M610 604l24 36M700 604l28 36M790 604l30 36"/>')
    p("M400 560H864V606H400Z", "#D9C6AE")
    for a in [(450, 540, 16, "#3F8F46"), (540, 536, 18, "#3F8F46"), (640, 538, 17, "#3F8F46"), (740, 536, 18, "#3F8F46"), (830, 540, 16, "#3F8F46")]:
        tree(*a)

    # the orange arch on Hill Street
    s.append('<g transform="translate(17 0)">')
    p("M6 480H28V612H6ZM102 480H124V612H102Z", "#F47A2A")
    p("M0 604H34V616H0ZM96 604H130V616H96Z", "#1D242B")
    p("M6 520h22v7h-22zM102 520h22v7h-22z", "#1D242B", "t")
    p("M28 486Q65 436 102 486V500Q65 456 28 500Z", "#FFC873")
    s.append("".join(f'<circle class="t" fill="#FFF3B0" cx="{x}" cy="{y}" r="3.2"/>' for x, y in [(35, 487), (45, 478), (55, 472.5), (65, 471), (75, 472.5), (85, 478), (95, 487)]))
    p("M-4 446H134V482H-4Z", "#F47A2A")
    p("M-14 434H144L136 450H-6Z", "#1D242B")
    p("M22 434V416H108V434Z", "#F47A2A")
    p("M14 416H116L108 404H22Z", "#1D242B")
    p("M46 404V392H84V404Z", "#F47A2A")
    p("M40 392H90L82 382H48Z", "#1D242B")
    s.append('<path class="k" d="M65 382V360" fill="none"/>')
    p("M65 360h20l-5 6l5 6h-20z", "#FF3FA4", "t")
    s.append('<text x="65" y="472" text-anchor="middle" font-family="Lilita One, sans-serif" font-size="16.5" letter-spacing=".6" fill="#1D242B">ANGELS FLIGHT</text></g>')
    return f'<svg class="pg-art" viewBox="{X0} 0 {X1 - X0} {H}" aria-hidden="true">' + "".join(s) + "</svg>"
