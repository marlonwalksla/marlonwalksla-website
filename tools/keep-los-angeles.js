/* Keeps "Los Angeles" on one line in titles, links and bold text. Registered in Webflow as "Keep Los Angeles together" (site footer). */
(function () {
  var Q = 'h1,h2,h3,h4,h5,h6,summary,figcaption,blockquote,strong,b,a,button,.hm-hl';
  function run() {
    [].forEach.call(document.querySelectorAll(Q), function (el) {
      if (!/Los[ \n]+[AÁ]ngeles/i.test(el.textContent)) return;
      var w = document.createTreeWalker(el, 4), n, t;
      while ((n = w.nextNode())) {
        t = n.data.replace(/(Los)[ \n]+([AÁ]ngeles)/gi, '$1\u00a0$2');
        if (t !== n.data) n.data = t;
      }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
  window.addEventListener('load', function () { run(); setTimeout(run, 1500); });
})();
