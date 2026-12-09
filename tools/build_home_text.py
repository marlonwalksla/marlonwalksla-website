#!/usr/bin/env python3
"""Home and /es below the hero, new pattern (Dec 9, 2026, step 2 of claude/text-move-plan.md): words in Webflow, code in GitHub.

Reads the section files that tools/make_home_draft.py builds (page-embeds/home-*-draft.html and home-reviews-strip*.html)
and splits each one into:
  - words (markup, links, alt text, the small slider stylesheet link and script): pasted into the Webflow embeds,
    so search engines and AI tools that don't run scripts read every sentence;
  - look: every <style> block -> page-embeds/home-sections-<lang>.css
  - behaviour: every inline <script> -> page-embeds/home-sections-<lang>.js (each in its own try block, page order)
The .css/.js are loaded from jsDelivr pinned to the commit in tools/home-assets-sha.txt.

The free tour card (home-book-draft) is one file for both languages; its script swaps the words on /es at run time.
For the /es embed those words are baked in here (same strings, from the script's own T table), so the Spanish page
has Spanish text in its HTML.

Writes tools/home-embeds/<lang>-<n>-<name>.html, one file per Webflow embed (ids in EMBEDS below).
Workflow: edit copy in tools/make_home_draft.py (or the section sources) -> run make_home_draft.py -> run this.
If the css/js output changed: commit, put the new hash in tools/home-assets-sha.txt, run again, paste the embeds.

Run from the repo root:  python3 tools/build_home_text.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PE = ROOT / "page-embeds"
OUT = ROOT / "tools" / "home-embeds"
SHA_FILE = ROOT / "tools" / "home-assets-sha.txt"

# Webflow embed element id -> sections it holds, in page order (Home page 6a050f2bc558b4d909196ace, /es 6ad1d1117c476de431f6a301)
EMBEDS = {
 "en": [("6cd423ec-8fea-fac1-c803-c74e55d93d64", ["home-book-draft"]),
        ("4cfee3e5-143c-5185-3851-226ca405b253", ["home-reviews-strip"]),
        ("58217d5a-ced5-fee1-734c-21530d5ff09e", ["home-packages-draft"]),
        ("48906d05-b82d-8615-1893-70ff9206bf30", ["home-routebreak-draft"]),
        ("949fabfc-ee51-3076-1c49-ca4d16682326", ["home-meet-draft"]),
        ("754980d4-c34f-c5a0-ac89-1d8149e55fe5", ["home-ig-draft", "home-faq-draft"])],
 "es": [("6cd423ec-8fea-fac1-c803-c74e55d93d64", ["home-book-draft"]),
        ("4cfee3e5-143c-5185-3851-226ca405b253", ["home-reviews-strip-es"]),
        ("3ec4414c-9f11-83b5-d9e2-c73899f9fbef", ["home-packages-es-draft"]),
        ("ba55dbdd-8d2f-f001-ac51-49b23d15e359", ["home-routebreak-es-draft"]),
        ("dea24ab3-68f9-9433-33b3-0c5518d29e1a", ["home-meet-es-draft"]),
        ("fba131a9-a4df-7d6d-ac4d-0ecefdcdca09", ["home-ig-es-draft", "home-faq-es-draft"])],
}

# Spanish photo descriptions for the free tour card slider (Dec 9, 2026, Marlon: fix the English alt on /es)
ALT_ES = {"Marlon taking a selfie with a large group in the Avila Adobe courtyard":
          "Marlon tomándose una selfie con un grupo grande en el patio del Avila Adobe"}

STYLE = re.compile(r"<style[^>]*>([\s\S]*?)</style>\s*", re.I)
INLINE = re.compile(r"<script(?![^>]*\bsrc=)(?![^>]*ld\+json)[^>]*>([\s\S]*?)</script>\s*", re.I)
SRC = re.compile(r"<script([^>]*\bsrc=[^>]*)></script>", re.I)


def es_book(m):
    """Bake the Spanish words of the free tour card into its markup (what its script does on /es at run time)."""
    src = (PE / "home-book-draft.html").read_text()
    T = json.loads(re.search(r"const T = (\{.*?\});\n", src).group(1))["es"]

    def put(attr, as_html):
        # <tag ... attr="key">old</tag>  ->  new words (HTML for "line", plain text otherwise, like the script)
        def rep(mm):
            k = mm.group(3)
            if k not in T:
                return mm.group(0)
            return mm.group(1) + (T[k] if k in as_html else html.escape(T[k], quote=False))
        return re.sub(r'(<(\w+)[^>]*\b%s="([a-z0-9]+)"[^>]*>)([\s\S]*?)(?=</\2>)' % attr, rep, m)
    m = put("data-pi", ("line",))
    m = put("data-i18n", ())
    # data-es text (outside the photo slider, like the script) and the slider's aria-label
    m = re.sub(r'(<(\w+)[^>]*\bdata-es="([^"]*)"[^>]*>)([^<]*)(</\2>)',
               lambda mm: mm.group(0) if mm.group(2).lower() == "img" else mm.group(1) + mm.group(3) + mm.group(5), m)
    m = re.sub(r'aria-label="[^"]*"( data-aria-label-es="([^"]*)")', r'aria-label="\2"\1', m)
    # photo descriptions in the slider (its script leaves .mws alone, so they stayed English on /es)
    for en_alt, es_alt in ALT_ES.items():
        m = m.replace('alt="%s"' % en_alt, 'alt="%s"' % es_alt)
    assert not any('alt="%s"' % a in m for a in ALT_ES), "slider alt"
    # calendar card starts on Spanish (apply('es') on /es)
    m = m.replace('class="mwla-lang-opt" id="mwla-lang-es" onclick="mwlaBookSet(\'es\')" aria-pressed="false"',
                  'class="mwla-lang-opt is-active" id="mwla-lang-es" onclick="mwlaBookSet(\'es\')" aria-pressed="true"')
    m = m.replace('class="mwla-lang-opt is-active" id="mwla-lang-en" onclick="mwlaBookSet(\'en\')" aria-pressed="true"',
                  'class="mwla-lang-opt" id="mwla-lang-en" onclick="mwlaBookSet(\'en\')" aria-pressed="false"')
    m = m.replace('<div class="mwla-book-cal" id="mwla-cal-en"></div>', '<div class="mwla-book-cal" id="mwla-cal-en" style="display:none"></div>')
    m = m.replace('<div class="mwla-book-cal" id="mwla-cal-es" style="display:none"></div>', '<div class="mwla-book-cal" id="mwla-cal-es"></div>')
    assert 'id="mwla-cal-es"></div>' in m and 'is-active" id="mwla-lang-es"' in m, "ES calendar state"
    return m


def split(name, lang):
    s = re.sub(r"<!--[\s\S]*?-->\s*", "", (PE / (name + ".html")).read_text())
    css = [x.strip() for x in STYLE.findall(s)]
    js = [x.strip() for x in INLINE.findall(s)]
    m = INLINE.sub("", STYLE.sub("", s))
    m = SRC.sub(lambda mm: "<script%s defer></script>" % mm.group(1) if "defer" not in mm.group(1) else mm.group(0), m)
    if lang == "es" and name == "home-book-draft":
        m = es_book(m)
    m = re.sub(r"\n\s*\n+", "\n", m).strip()
    return m, css, js


def main():
    OUT.mkdir(exist_ok=True)
    sha = SHA_FILE.read_text().strip() if SHA_FILE.exists() else None
    for lang, embeds in EMBEDS.items():
        all_css, all_js, parts = [], [], []
        for eid, names in embeds:
            ms = []
            for n in names:
                m, c, j = split(n, lang)
                ms.append(m)
                all_css += ["/* " + n + " */\n" + x for x in c]
                all_js += ["/* " + n + " */\ntry {\n" + x + "\n} catch (e) { console.error('[home-sections] " + n + "', e); }" for x in j]
            parts.append((eid, names, "\n".join(ms)))
        (PE / f"home-sections-{lang}.css").write_text(
            f"/* Home ({lang}) sections below the hero: look only. Words live in the Webflow embeds. Built by tools/build_home_text.py from the section files; do not edit by hand. */\n"
            + "\n".join(all_css) + "\n")
        (PE / f"home-sections-{lang}.js").write_text(
            f"/* Home ({lang}) sections below the hero: behaviour (calendar, slider text, counters, GA). Built by tools/build_home_text.py; do not edit by hand. */\n"
            + "\n;\n".join(all_js) + "\n")
        if not sha:
            print(f"{lang}: css/js written; commit them, put the hash in tools/home-assets-sha.txt, run again"); continue
        gh = f"https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@{sha}/page-embeds/"
        for i, (eid, names, m) in enumerate(parts):
            head = f"<!-- Home ({lang}) {', '.join(names)}. Words live here; look and behaviour: page-embeds/home-sections-{lang}.css/.js @ {sha[:7]}. Built by tools/build_home_text.py (Dec 9, 2026). -->\n"
            if i == 0:
                # After the section's own stylesheet links (mw-slider.css), like its <style> blocks were, so the cascade order is unchanged
                lines = m.split("\n")
                k = 0
                while k < len(lines) and lines[k].lstrip().startswith(("<link", "<script")):
                    k += 1
                lines.insert(k, f'<link rel="stylesheet" href="{gh}home-sections-{lang}.css">')
                m = "\n".join(lines)
            tail = f'\n<script src="{gh}home-sections-{lang}.js" defer></script>' if i == len(parts) - 1 else ""
            out = head + m + tail + "\n"
            assert len(out) < 50000, (lang, names, len(out))
            (OUT / f"{lang}-{i + 1}-{names[0]}.html").write_text(out)
            print(lang, i + 1, eid[:8], names, len(out), "chars")


if __name__ == "__main__":
    main()
