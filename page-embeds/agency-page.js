/* Agency group tours page (Dec 10, 2026): on this page only, the header button says "Ask for a quote"
   and jumps to the quote card, so agencies are not sent to the free tour. Pinned via tools/agency-assets-sha.txt. */
(function () {
  var es = (document.documentElement.lang || '').indexOf('es') === 0;
  var L = es ? { long: 'Pide una cotización', short: 'Cotizar' } : { long: 'Ask for a quote', short: 'Quote' };
  function swap() {
    var b = document.getElementById('mwhd-book');
    if (!b || !document.getElementById('agency')) return;
    b.setAttribute('href', '#quote');
    b.setAttribute('aria-label', L.long);
    var l = b.querySelector('.mwhd-bk-l'), s = b.querySelector('.mwhd-bk-s');
    if (l) l.textContent = L.long; if (s) s.textContent = L.short;
    if (!l && !s) b.textContent = L.long;
  }
  function run() { swap(); setTimeout(swap, 600); setTimeout(swap, 1800); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
