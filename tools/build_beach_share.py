"""Picture Marlon texts to guests who ask for the beach map (EN, ES). Run: build_beach_share.py <tiles.pkl> <outdir>; screenshot .card in share-en.html and share-es.html.
The map itself carries the names, parking addresses and Metro, so the picture is just a title, the map and how to reach Marlon."""
import sys, build_beach_map as m
T = {"en": ("Santa Monica and Venice Beach", "Explore with Marlon and Ernesto", "Private tours"), "es": ("Santa Monica y Venice Beach", "Explora con Marlon y Ernesto", "Tours privados")}
base = m.base(sys.argv[1])
for l, (h, s, t) in T.items():
    svg = m.svg(base, l).replace(f'width="{m.W}" height="{m.H}">', 'width="1020">', 1)
    open(f"{sys.argv[2]}/share-{l}.html", "w").write(f'''<meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>body{{margin:0}}.card{{width:1080px;box-sizing:border-box;padding:30px;background:#FFFDF8}}
h1{{font:400 66px Lilita One;color:#1D242B;text-align:center;margin:0}}h2{{font:700 46px Caveat;color:#A3264F;text-align:center;margin:0 0 18px}}.map{{border-radius:20px;display:block}}
.ft{{margin-top:22px;background:#DFF0E3;border-radius:20px;padding:18px;text-align:center;font:600 31px Fredoka;color:#155C2C}}</style>
<div class="card"><h1>{h}</h1><h2>{s}</h2>{svg}<div class="ft">{t} &middot; marlonwalksla.com &middot; WhatsApp +1 (269) 267-0410</div></div>''')
