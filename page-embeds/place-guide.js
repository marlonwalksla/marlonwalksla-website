/* place-guide.js - MarlonWalksLA place guides, Dec 23, 2026.
   Only switches which words and colors show. No fetches, no storage: every word is already in the page HTML.
   Without this script all tap-point cards and times of day show in a list. */
(function () {
  function init(root) {
    if (root.classList.contains('is-on')) return;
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
  function go() { document.querySelectorAll('.pg').forEach(init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
