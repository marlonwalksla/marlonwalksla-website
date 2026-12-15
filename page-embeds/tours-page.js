/* Los Angeles Tours / Excursiones pages (Dec 9, 2026). Words live in the two Webflow embeds; built by tools/build_tours_v4.py.
   1) Old links ?tour=sunset|date|beach go to the tour pages (map in data-tour-pages on #tours).
   2) FAQ: one answer open at a time, GA event tours_faq_open. */
(function () {
  var root = document.getElementById('tours');
  if (root) {
    try {
      var H = JSON.parse(root.getAttribute('data-tour-pages') || '{}'), t = new URLSearchParams(location.search).get('tour');
      if (t && H[t]) location.replace(H[t]);
    } catch (e) {}
  }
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
