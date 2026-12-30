"""Private tour prices, in ONE place (Dec 30, 2026). Used by build_tour_pages.py and build_tours_sunlit.py.
Marlon (Dec 30, evening): two private tours, a half day and a full day, ONE price each for the whole group; he drives.
SUGGESTED = True prints a red "suggested" note next to every price. The numbers are Claude's suggestions
until Marlon sets them; then put his numbers here, set SUGGESTED = False and run both builders.
(The per-person version from earlier that day is in git: commit 6384b41.)"""
SUGGESTED = True
PRICES = {"half": 399, "full": 699}
# Tour pages: which price each one uses. The beach walk is on foot, so it has no set price.
DAY = {"sunset": "half", "date": "half", "walk": None}
W = {"en": dict(per="for your group", max="Up to 4 people, same price", todo="Suggested price. Marlon to confirm.", total="Total for your group: ${t}"),
     "es": dict(per="para tu grupo", max="Hasta 4 personas, mismo precio", todo="Precio sugerido. Falta que Marlon lo confirme.", total="Total para tu grupo: ${t}")}


def block(day, lang, cls):
    """Price lines for a card or a page hero."""
    if not day:
        return ""
    w = W[lang]
    todo = f'<p class="{cls}-todo">{w["todo"]}</p>' if SUGGESTED else ""
    return f'<p class="{cls}-price">${PRICES[day]}<small>{w["per"]}</small></p><p class="{cls}-min">{w["max"]}</p>{todo}'


def data(day):
    return f' data-price="{PRICES[day]}"' if day else ""


def total_attrs(lang):
    """Total line under the guests field (filled by tour-page.js)."""
    return f' data-total="{W[lang]["total"]}"'
