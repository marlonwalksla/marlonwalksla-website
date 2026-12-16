/* MarlonWalksLA section loader (loader-v3)
 *
 * Each Webflow HTML embed holds ONE line:
 *   <script src="https://cdn.jsdelivr.net/gh/marlonwalksla/marlonwalksla-website@50683478626ed739694449b34e582d1456ebe644/mw.js" data-s="home-hero"></script>
 * This script fetches page-embeds/<data-s>.html from this repo and puts it
 * exactly where the script tag sits, so the page looks the same as if the
 * code were pasted into the embed.
 *
 * Which branch it reads (v2: test site reads GitHub first, live site reads jsDelivr first):
 *   marlonwalksla.com / www.marlonwalksla.com  -> "live" (changes only when Marlon approves)
 *   everything else (webflow.io, Designer)     -> "test"
 *   Add ?mw=live or ?mw=test to a non-live address to preview the other branch.
 *
 * Dec 16, 2026 (loader-v3, PageSpeed): the request is now asynchronous (fetch). The old synchronous
 * XMLHttpRequest froze the page while the 280 KB section downloaded. The section still lands exactly
 * where the script tag sits. To stop the page below it (the footer) from jumping when it arrives, the
 * embed line can carry data-minh="<css length>" (for example data-minh="max(115vh,700px)"): an empty
 * placeholder of that height holds the place until the section replaces it in the same task.
 * Webflow pins this file to one commit (see CLAUDE.md), so it never changes by accident.
 */
(function () {
  'use strict';
  var s = document.currentScript;
  if (!s) return;
  var name = s.getAttribute('data-s') || '';
  if (!/^[a-z0-9][a-z0-9-]*$/.test(name)) {
    console.error('[mw] bad section name:', name);
    return;
  }
  var prod = /^(www\.)?marlonwalksla\.com$/i.test(location.hostname);
  var ref = prod ? 'live' : 'test';
  if (!prod) {
    var m = /[?&]mw=(live|test)(&|$)/.exec(location.search);
    if (m) ref = m[1];
  }
  // Short cache-busting window: 1 min on test, 10 min on the live domain.
  var bucket = Math.floor(Date.now() / (prod ? 600000 : 60000));
  var path = 'page-embeds/' + name + '.html?v=' + bucket;
  var repo = 'marlonwalksla/marlonwalksla-website';
  var cdn = 'https://cdn.jsdelivr.net/gh/' + repo + '@' + ref + '/' + path;
  var raw = 'https://raw.githubusercontent.com/' + repo + '/' + ref + '/' + path;
  // marlonwalksla.com: jsDelivr first (fast, cached). Test site: GitHub first, because jsDelivr can keep
  // serving an older copy of a branch for hours, and the test site must show the latest push within a minute.
  var urls = prod ? [cdn, raw] : [raw, cdn];

  // Placeholder that keeps the room while the section downloads (optional, see header).
  var slot = null, mh = s.getAttribute('data-minh');
  if (mh && /^[0-9a-z.%(),+*\/\s-]{1,60}$/i.test(mh) && s.parentNode) {
    slot = document.createElement('div');
    slot.className = 'mw-slot';
    slot.setAttribute('aria-hidden', 'true');
    slot.style.minHeight = mh;
    s.parentNode.insertBefore(slot, s);
  }
  function dropSlot() { if (slot && slot.parentNode) slot.parentNode.removeChild(slot); slot = null; }

  function put(html) {
    var p = s.parentNode;
    if (!p) return dropSlot();
    var r = document.createRange();
    r.setStartBefore(s);
    p.insertBefore(r.createContextualFragment(html), s);
    p.removeChild(s);
    dropSlot();
  }

  function fail(why) {
    console.error('[mw] could not load section "' + name + '" (' + ref + '):', why);
    s.setAttribute('data-mw-failed', '1');
    dropSlot();
  }

  function viaFetch(i) {
    if (i >= urls.length) return fail('all sources failed');
    fetch(urls[i], { cache: 'no-cache' })
      .then(function (res) { if (!res.ok) throw new Error(res.status); return res.text(); })
      .then(put)
      .catch(function () { viaFetch(i + 1); });
  }

  viaFetch(0);
})();
