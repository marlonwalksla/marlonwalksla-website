"""Private tour price, in ONE place. Used by build_tour_pages.py and build_tours_sunlit.py.
Marlon (Dec 31, 2026): one hourly rate for the whole group (up to 4, he drives). $60 an hour is the minimum for now and
goes up over time. To raise it: change RATE, run both builders, paste the embeds. Returning guests can pay less; he tells
them himself, it is not on the site. (The flat half day / full day prices he did not pick are in git: commit 62ef867.)"""
RATE = 60
# Every tour page uses the hourly rate (Jan 1, 2027: the beach walk too, so its page matches its card).
DAY = {"sunset": "half", "date": "half", "walk": "walk"}
W = {"en": dict(pre="From", per="an hour", max="For your whole group, up to 4 people"),
     "es": dict(pre="Desde", per="por hora", max="Para todo tu grupo, hasta 4 personas")}


def block(day, lang, cls):
    """Price lines for a card or a page hero."""
    if not day:
        return ""
    w = W[lang]
    return f'<p class="{cls}-price"><small>{w["pre"]}</small> ${RATE}<small>{w["per"]}</small></p><p class="{cls}-min">{w["max"]}</p>'


def fill(s):
    """Put the rate and the totals into a sentence: {rate}, {t2}, {t3}, {t4}, {t8}."""
    return s.replace("{rate}", str(RATE)).replace("{t2}", str(RATE * 2)).replace("{t3}", str(RATE * 3)).replace("{t4}", str(RATE * 4)).replace("{t8}", str(RATE * 8))
