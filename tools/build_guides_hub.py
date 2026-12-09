#!/usr/bin/env python3
"""LA Guides hub (/guides, /guias), new pattern (Dec 9, 2026, step 3 of claude/text-move-plan.md): words in Webflow, code in GitHub.

The hub used to be one mw.js line (data-s="guides") that fetched page-embeds/guides.html, whose script then drew the whole
hub from guides.json, so bots that don't run scripts saw only "Loading...".

Now each hub embed holds the hub as a first-time visitor sees it (headline, intro, every guide name, tagline, link and the
"All places" box), with the stamp and map pictures left out (they are drawings, not words). The same guides.html script
still runs and redraws the hub with the pictures and the visitor's own progress, so the finished page looks as before.

Steps:
  1. python3 tools/build_guides_hub.py split   -> page-embeds/guides-page.css and guides-page.js, copied from
     page-embeds/guides.html (look and script only). Commit, put the hash in tools/guides-assets-sha.txt.
  2. python3 tools/capture_guides_hub.py         -> tools/guides-hub-static.json (needs Playwright + Chrome): the hub HTML
     the script draws on the test site for a first-time visitor.
  3. python3 tools/build_guides_hub.py           -> tools/guides-embeds/guides.html and guias.html, paste into the embeds
     (/guides page 6b0a439df10249f44f3ca0d3 embed 3609ed40-9b22-9534-15be-ca3a65ba6eff,
      /guias page 6b0a439ef10249f44f3ca112 embed 0ba09360-b970-dbb5-50c5-9ea2bd2299fb).
Redo 1 when guides.html changes (guide pages keep loading guides.html itself), redo 2-3 when guides.json changes the hub.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PE = ROOT / "page-embeds"
OUT = ROOT / "tools" / "guides-embeds"
SHA_FILE = ROOT / "tools" / "guides-assets-sha.txt"
STATIC = ROOT / "tools" / "guides-hub-static.json"


def split():
    s = (PE / "guides.html").read_text()
    css = re.findall(r"<style>([\s\S]*?)</style>", s)
    js = re.findall(r"<script>([\s\S]*?)</script>", s)
    assert len(css) == 1 and len(js) == 1, "guides.html layout changed"
    (PE / "guides-page.css").write_text("/* LA Guides hub: look. Copied from page-embeds/guides.html by tools/build_guides_hub.py; do not edit by hand. */\n" + css[0].strip() + "\n")
    (PE / "guides-page.js").write_text("/* LA Guides hub: script. Copied from page-embeds/guides.html by tools/build_guides_hub.py; do not edit by hand. */\n" + js[0].strip() + "\n")
    print("guides-page.css", len(css[0]), "guides-page.js", len(js[0]))


def drop_svgs(h):
    """Remove every outermost <svg>...</svg> (stamps nest svgs inside svgs)."""
    out, i, depth, start = [], 0, 0, 0
    for m in re.finditer(r"<svg\b|</svg>", h):
        if m.group(0) == "</svg>":
            depth -= 1
            if depth == 0:
                start = m.end()
        else:
            if depth == 0:
                out.append(h[start:m.start()])
            depth += 1
    out.append(h[start:])
    return "".join(out)


def build():
    sha = SHA_FILE.read_text().strip()
    gh = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{sha}/page-embeds/"
    data = json.loads(STATIC.read_text())
    OUT.mkdir(exist_ok=True)
    for lang, name in (("en", "guides"), ("es", "guias")):
        h = data[lang]
        h = drop_svgs(h)                                   # stamp and map drawings: the script draws them
        assert "<svg" not in h and "</svg>" not in h, lang
        out = (f"<!-- LA Guides hub ({lang}). Words live here (the hub as a first-time visitor sees it, drawings left out); the script "
               f"redraws it with the drawings and the visitor's progress. Look and script: page-embeds/guides-page.css/.js @ {sha[:7]}. "
               f"Built by tools/build_guides_hub.py (Dec 9, 2026). -->\n"
               f'<link rel="stylesheet" href="{gh}guides-page.css">\n'
               f'<div id="mwg" class="mwg" aria-live="polite">{h}</div>\n'
               f'<script src="{gh}guides-page.js" defer></script>\n')
        assert len(out) < 50000
        (OUT / f"{name}.html").write_text(out)
        print(name, len(out), "chars")


if __name__ == "__main__":
    split() if sys.argv[1:] == ["split"] else build()
