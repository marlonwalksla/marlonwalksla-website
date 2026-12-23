/* place-guide.js - MarlonWalksLA place guides, Dec 23, 2026.
   Only points the header's EN | ES switch at the twin page, read from the hreflang links.
   Everything else on the page is plain HTML and CSS: the scene buttons are normal links to parts of the page. */
(function () {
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
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', twin); else twin();
})();
