"""Picture Marlon texts to guests who ask for the beach map (EN, ES). Run: build_beach_share.py <tiles.pkl> <outdir>; screenshot .card."""
import sys, build_beach_map as m, build_tour_pages as b
svg = m.svg(sys.argv[1]).replace(f'width="{m.W}" height="{m.H}">', 'width="1000">', 1)
T = {"en": ("Santa Monica and Venice Beach", "Explore with Marlon and Ernesto", "Private tours"), "es": ("Santa Monica y Venice Beach", "Explora con Marlon y Ernesto", "Tours privados")}
for l, (h, s, t) in T.items():
    li = "".join(f"<li><i>{n}</i><div><b>{x}</b><span>{y}</span></div></li>" for n, (x, y) in enumerate(b.TOURS["walk"][l]["stops"], 1))
    open(f"{sys.argv[2]}/share-{l}.html", "w").write(f'''<meta charset="utf-8"><link rel="stylesheet" href="fonts/local.css"><style>body{{margin:0}}.card{{width:1080px;box-sizing:border-box;padding:40px;background:#FFFDF8;font:400 27px Nunito;color:#3A4148}}
h1{{font:400 66px Lilita One;color:#1D242B;text-align:center;margin:0}}h2{{font:700 46px Caveat;color:#A3264F;text-align:center;margin:2px 0 22px}}.map{{border-radius:22px;display:block}}
ol{{list-style:none;margin:26px 0 24px;padding:0;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(4,auto);gap:18px 30px}}li{{display:flex;gap:16px;align-items:center}}i{{flex:none;width:52px;height:52px;border-radius:50%;background:#2E6B3E;color:#fff;font:400 28px/52px Lilita One;text-align:center}}
b{{display:block;font:400 31px Lilita One;color:#1D242B}}.ft{{background:#DFF0E3;border-radius:20px;padding:18px;text-align:center;font:600 31px Fredoka;color:#2E6B3E}}</style>
<div class="card"><h1>{h}</h1><h2>{s}</h2>{svg}<ol>{li}</ol><div class="ft">{t} &middot; marlonwalksla.com &middot; WhatsApp +1 (269) 267-0410</div></div>''')
