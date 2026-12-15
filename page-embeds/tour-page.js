/* Individual tour pages (Dec 9, 2026): booking calendar, full-day switch, FAQ and the EN | ES header switch.
   Words live in each page's Webflow embed; this file is loaded from jsDelivr pinned to a commit (tools/tour-assets-sha.txt).
   Reads from <section id="tour">: data-cal-tour (Cal.com link), data-cal-full (optional full-day link), data-en / data-es (twin pages). */
(function (C, A, L) { let p = function (a, ar) { a.q.push(ar); }; let d = C.document; C.Cal = C.Cal || function () { let cal = C.Cal; let ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if (typeof namespace === "string") { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ["initNamespace", namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");
(function () {
  function start() {
    var root = document.getElementById('tour'); if (!root || root.dataset.on) return; root.dataset.on = '1';
    var OPTS = { tour: root.getAttribute('data-cal-tour') }, cur = null, started = false;
    if (root.getAttribute('data-cal-full')) OPTS.full = root.getAttribute('data-cal-full');
    function ga(ev, p) { try { if (window.gtag) gtag('event', ev, Object.assign({ page_path: location.pathname }, p || {})); } catch (e) {} }
    function show(k) {
      if (cur === k || !OPTS[k] || typeof Cal !== 'function') return; cur = k;
      var box = document.getElementById('tq-cal'); box.innerHTML = '';
      var ns = 'tq-' + k;
      Cal('init', ns, { origin: 'https://app.cal.com' });
      Cal.ns[ns]('inline', { elementOrSelector: '#tq-cal', config: { layout: 'month_view', theme: 'light' }, calLink: OPTS[k] });
      Cal.ns[ns]('ui', { theme: 'light', hideEventTypeDetails: true, layout: 'month_view' });
    }
    root.querySelectorAll('.tq-opt').forEach(function (b) {
      b.addEventListener('click', function () {
        root.querySelectorAll('.tq-opt').forEach(function (o) { var on = o === b; o.classList.toggle('is-on', on); o.setAttribute('aria-checked', on); });
        started = true; show(b.getAttribute('data-cal')); ga('tour_page_option', { option: b.getAttribute('data-cal') });
      });
    });
    root.querySelectorAll('a[href="#tq-book"]').forEach(function (a) { a.addEventListener('click', function () { ga('tour_page_book_click'); }); });
    /* Start the calendar when the booking box gets close to the screen */
    var box = document.getElementById('tq-book');
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); if (!started) show('tour'); } }, { rootMargin: '400px 0px' });
      io.observe(box);
    } else show('tour');
    if (location.hash === '#full' && OPTS.full) { var f = root.querySelector('[data-cal="full"]'); if (f) setTimeout(function () { f.click(); box.scrollIntoView({ block: 'start' }); }, 400); }
    /* Good to know: first answer open on load, one open at a time */
    var dl = root.querySelectorAll('.tq-faq details'); if (dl.length && !root.querySelector('.tq-faq details[open]')) dl[0].open = true;
    root.querySelectorAll('details').forEach(function (d) { d.addEventListener('toggle', function () { if (d.open) root.querySelectorAll('details').forEach(function (o) { if (o !== d) o.open = false; }); }); });
    /* Header EN | ES switch jumps to the twin tour page (the site footer script leaves links marked data-mw-pair alone) */
    var en = document.getElementById('mwhd-en'), es = document.getElementById('mwhd-es'), isEs = (document.documentElement.lang || '').indexOf('es') === 0;
    if (en && root.dataset.en) { en.setAttribute('href', root.dataset.en); en.setAttribute('data-mw-pair', '1'); en.setAttribute('aria-current', isEs ? 'false' : 'true'); }
    if (es && root.dataset.es) { es.setAttribute('href', root.dataset.es); es.setAttribute('data-mw-pair', '1'); es.setAttribute('aria-current', isEs ? 'true' : 'false'); }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
