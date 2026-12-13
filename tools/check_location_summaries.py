#!/usr/bin/env python3
"""Checks that each guide's "Location summary" (read by the guides overview page) matches the guide's real locations.
Reads the PUBLISHED test site (or pass another base URL). For every guide on /guides and /guias it compares:
  - the number of lines in the overview page's data-locs (the Location summary), and
  - the number of locations rendered on the guide's own page (hidden .mwp-pl items from Guide Places).
Run before any publish to the live site:  python3 tools/check_location_summaries.py [https://marlonwalksla.webflow.io]
Exit code 1 = a mismatch (fix the guide's Location summary, EN and ES).
"""
import html, re, sys, urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://marlonwalksla.webflow.io").rstrip("/")


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "mw-check"}), timeout=30).read().decode()


bad = 0
for lang, hub, pre in (("EN", "/guides", "/guides/"), ("ES", "/guias", "/guias/")):
    page = get(BASE + hub)
    for m in re.finditer(r'<div[^>]*class="mwg-cg"[^>]*>', page):
        tag = m.group(0)
        at = lambda k: html.unescape((re.search(r'data-%s="([^"]*)"' % k, tag) or [0, ""])[1])
        slug, gid, locs = at("slug"), at("gid"), at("locs")
        n_sum = len([r for r in locs.split("\n") if r.strip()])
        n_real = len(re.findall(r'class="mwp-pl"', get(BASE + pre + slug)))
        ok = n_sum == n_real and n_real > 0
        print(("OK  " if ok else "BAD ") + lang, gid.ljust(20), "summary", n_sum, "locations", n_real)
        bad += 0 if ok else 1
print("all match" if not bad else "%d guide(s) need their Location summary regenerated" % bad)
sys.exit(1 if bad else 0)
