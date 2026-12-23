/* place-guide.js - MarlonWalksLA place guides, Dec 23, 2026.
   Only switches which words and colors show. No fetches, no storage: every word is already in the page HTML.
   The page ships showing card 1 at sunset; with scripts off, a noscript rule shows every card.
   Also points the header's EN | ES switch at the twin page, read from the hreflang links. */
(function () {
  function init(root) {
    if (root.dataset.ready) return;
    root.dataset.ready = '1';
    var pins = [].slice.call(root.querySelectorAll('.pg-pin'));
    var cards = [].slice.call(root.querySelectorAll('.pg-spot'));
    var times = [].slice.call(root.querySelectorAll('.pg-times button'));
    function spot(id) {
      pins.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.spot === id)); });
      cards.forEach(function (c) { c.classList.toggle('is-cur', c.dataset.spot === id); });
    }
    function time(t) {
      root.dataset.time = t;
      times.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.time === t)); });
    }
    pins.forEach(function (b) {
      b.addEventListener('click', function () {
        spot(b.dataset.spot);
        var cur = root.querySelector('.pg-spot.is-cur');
        var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        if (cur) cur.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' });
      });
    });
    times.forEach(function (b) { b.addEventListener('click', function () { time(b.dataset.time); }); });
    root.classList.add('is-on');
    spot(pins[0].dataset.spot);
    time(root.dataset.time || 'sunset');
  }
  function twin() {
    var isEs = (document.documentElement.lang || '').indexOf('es') === 0;
    ['en', 'es'].forEach(function (l) {
      var a = document.getElementById('mwhd-' + l), h = document.querySelector('link[rel="alternate"][hreflang="' + l + '"]');
      if (!a || !h) return;
      a.setAttribute('href', new URL(h.href).pathname);
      a.setAttribute('data-mw-pair', '1');
      a.setAttribute('aria-current', String((l === 'es') === isEs));
    });
  }
  function go() { twin(); document.querySelectorAll('.pg').forEach(init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
