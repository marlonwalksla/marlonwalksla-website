"""Private tour prices, in ONE place (Dec 30, 2026). Used by build_tour_pages.py and build_tours_sunlit.py.
Marlon (Dec 30): prices come back as a price per person with a minimum number of people.
SUGGESTED = True prints a red "suggested price" note next to every price. The numbers are Claude's suggestions
until Marlon sets them; then put his numbers here, set SUGGESTED = False and run both builders."""
SUGGESTED = True
PRICES = {"sunset": dict(pp=99, min=2), "date": dict(pp=99, min=2), "walk": dict(pp=79, min=2), "build": dict(pp=99, min=2, frm=True)}
W = {"en": dict(per="per person", frm="From ", min="Minimum {n} people", todo="Suggested price. Marlon to confirm."),
     "es": dict(per="por persona", frm="Desde ", min="M&iacute;nimo {n} personas", todo="Precio sugerido. Falta que Marlon lo confirme.")}


def block(key, lang, cls):
    """Price lines for a card or a page hero."""
    p, w = PRICES[key], W[lang]
    todo = f'<p class="{cls}-todo">{w["todo"]}</p>' if SUGGESTED else ""
    return (f'<p class="{cls}-price">{w["frm"] if p.get("frm") else ""}${p["pp"]}<small>{w["per"]}</small></p>'
            f'<p class="{cls}-min">{w["min"].format(n=p["min"])}</p>{todo}')


def data(key):
    p = PRICES[key]
    return f' data-price="{p["pp"]}" data-min="{p["min"]}"' + (' data-from="1"' if p.get("frm") else "")


# Total line under the guests field (filled by tour-page.js). {g} guests, {p} price, {m} minimum, {t} total.
TOTAL = {"en": dict(many="{g} guests x ${p} = ${t}", few="1 guest. The minimum is {m} people, so the total is ${t}.", frm="{g} guests: from ${t}. Marlon confirms the price with your plan.",
                    frm1="1 guest. The minimum is {m} people, so from ${t}. Marlon confirms the price with your plan."),
         "es": dict(many="{g} personas x ${p} = ${t}", few="1 persona. El m&iacute;nimo es de {m} personas, as&iacute; que el total es ${t}.", frm="{g} personas: desde ${t}. Marlon confirma el precio con tu plan.",
                    frm1="1 persona. El m&iacute;nimo es de {m} personas, as&iacute; que es desde ${t}. Marlon confirma el precio con tu plan.")}


def total_attrs(lang):
    t = TOTAL[lang]
    return "".join(f' data-t-{k}="{v}"' for k, v in t.items())
