/* Los Angeles Tours / Excursiones pages (Dec 9, 2026). Words live in the two Webflow embeds; built by tools/build_tours_v4.py.
   1) Old links ?tour=sunset|date|beach go to the tour pages (map in data-tour-pages on #tours).
   2) FAQ: one answer open at a time, GA event tours_faq_open.
   3) "Copy the message" button (data-copy = id of the text), GA event message_copy. */
(function () {
  var root = document.getElementById('tours');
  if (root) {
    try {
      var H = JSON.parse(root.getAttribute('data-tour-pages') || '{}'), t = new URLSearchParams(location.search).get('tour');
      if (t && H[t]) location.replace(H[t]);
    } catch (e) {}
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-copy]'); if (!b || b.dataset.busy) return;
    var box = document.getElementById(b.getAttribute('data-copy')); if (!box) return;
    function pick() { var r = document.createRange(), s = getSelection(); r.selectNodeContents(box); s.removeAllRanges(); s.addRange(r); }
    function ok() {
      var old = b.textContent; b.dataset.busy = '1'; b.textContent = b.getAttribute('data-done');
      setTimeout(function () { b.textContent = old; delete b.dataset.busy; }, 2000);
      try { if (window.gtag) gtag('event', 'message_copy', { page_path: location.pathname }); } catch (x) {}
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(box.innerText).then(ok, pick); else pick();
  });
  function faq() {
    var q = document.querySelector('.tvq'); if (!q || q.dataset.on) return; q.dataset.on = '1';
    var all = q.querySelectorAll('details');
    if (all.length && !q.querySelector('details[open]')) all[0].open = true; /* Dec 14: first answer open on load */
    all.forEach(function (d) { d.addEventListener('toggle', function () {
      if (!d.open) return; all.forEach(function (o) { if (o !== d) o.open = false; });
      try { if (window.gtag) gtag('event', 'tours_faq_open', { question: d.querySelector('summary').textContent, page_path: location.pathname }); } catch (e) {}
    }); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', faq); else faq();
})();
