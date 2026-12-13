#!/usr/bin/env python3
"""Captures the LA Guides hub as the guides.html script draws it on the test site for a first-time visitor (no saved Ernestos).
Writes tools/guides-hub-static.json for tools/build_guides_hub.py. Needs Playwright and Chrome:
  python3 tools/capture_guides_hub.py [path-to-chrome]
"""
import asyncio
import json
import os
import sys
from pathlib import Path

from playwright.async_api import async_playwright

OUT = Path(__file__).resolve().parent / "guides-hub-static.json"
CHROME = sys.argv[1] if len(sys.argv) > 1 else "/usr/bin/google-chrome"


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        out = {}
        for lang, url in (("en", "https://marlonwalksla.webflow.io/guides"), ("es", "https://marlonwalksla.webflow.io/guias")):
            ctx = await b.new_context(viewport={"width": 1280, "height": 900})
            pg = await ctx.new_page()
            if os.environ.get('LOCAL_SCRIPT'):  # use the local script instead of the pinned one (before the embeds point at the new commit)
                js = (Path(__file__).resolve().parent.parent / 'page-embeds' / 'guides-page.js').read_text()
                await pg.route('**/page-embeds/guides-page.js*', lambda r: r.fulfill(body=js, content_type='application/javascript'))
            await pg.goto(url + "?capture=1", wait_until="networkidle")
            await pg.wait_for_function("document.querySelector('#mwg .mwg-wrap') !== null", timeout=20000)
            out[lang] = await pg.evaluate("document.getElementById('mwg').innerHTML")
            await ctx.close()
        await b.close()
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print({k: len(v) for k, v in out.items()})


asyncio.run(main())
