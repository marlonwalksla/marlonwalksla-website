/* Individual tour pages (Dec 9, 2026; calendars replaced by a request form Dec 26): tour cards, request form, FAQ and the EN | ES header switch.
   Words live in each page's Webflow embed; this file is loaded from jsDelivr pinned to a commit (tools/tour-assets-sha.txt).
   Reads from <section id="tour">: data-en / data-es (twin pages); from #tq-form: data-tour (what Marlon sees in the request), data-price (whole group), data-total (text).
   The private tours page uses the same form with a "Which tour?" list (Dec 30).
   The visible form lives in an embed, so Webflow does not handle it: on send we copy the answers into the hidden native Webflow form
   (#tour-native), let Webflow submit that one, then show the thank-you here. */
(function () {
  function requestForm(root, ga) {
    var form = document.getElementById('tq-form');
    if (!form) return;
    var native = document.querySelector('#tour-native form'), nativeBox = document.getElementById('tour-native');
    var btn = form.querySelector('button[type="submit"]'), err = form.querySelector('.tq-err');
    var done = root.querySelector('.tq-done'), fail = root.querySelector('.tq-fail'), choice = root.querySelector('.tq-choice');
    var date = form.elements['Preferred date'], label = btn.textContent, sending = false;
    if (nativeBox) { nativeBox.setAttribute('aria-hidden', 'true'); nativeBox.querySelectorAll('input, textarea').forEach(function (f) { f.tabIndex = -1; }); }

    /* No past days: today in Los Angeles, as YYYY-MM-DD */
    date.min = new Date().toLocaleDateString('en-CA', { timeZone: 'America/Los_Angeles' });

    /* Which tour: the "Which tour?" list on the private tours page, or the one tour of a tour page. One price for the whole group. */
    var list = form.elements['Which tour'], total = form.querySelector('.tq-total');
    function chosen() {
      var o = list ? list.options[list.selectedIndex] : form;
      return { name: list ? o.value : form.getAttribute('data-tour'), price: o.getAttribute('data-price') };
    }
    function sumUp() {
      var c = chosen(); if (total) total.textContent = c.price ? form.getAttribute('data-total').replace('{t}', c.price) : '';
    }
    if (list) {
      list.addEventListener('change', function () { sumUp(); ga('tour_page_option', { option: list.value }); });
      document.querySelectorAll('[data-pick-tour]').forEach(function (b) {
        b.addEventListener('click', function () { list.value = b.getAttribute('data-pick-tour'); sumUp(); ga('tour_page_option', { option: list.value }); });
      });
    }
    sumUp();

    function valid() {
      var bad = [date, form.elements.Name, form.elements.Email].filter(function (f) {
        var ok = f.value.trim() && f.checkValidity(); f.setAttribute('aria-invalid', ok ? 'false' : 'true'); return !ok;
      });
      err.textContent = bad.length ? form.getAttribute('data-need') : '';
      if (bad.length) bad[0].focus();
      return !bad.length;
    }
    function finish(ok) {
      sending = false; btn.disabled = false; btn.textContent = label;
      form.hidden = ok; done.hidden = !ok; fail.hidden = ok;
      if (choice) choice.style.display = ok ? 'none' : '';
      var box = ok ? done : fail; box.focus({ preventScroll: true }); box.scrollIntoView({ block: 'center' });
      if (ok) ga('generate_lead');
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (sending || !valid()) return;
      fail.hidden = true;
      if (!native) { finish(false); return; }
      sending = true; btn.disabled = true; btn.textContent = btn.getAttribute('data-wait');
      var c = chosen(), sum = total && total.textContent;
      var extra = { Tour: c.name + (sum ? ' (price shown: $' + c.price + ' for the group)' : ''), Page: location.pathname };
      [].forEach.call(native.elements, function (f) {
        if (!f.name || f.type === 'submit') return;
        if (extra[f.name]) f.value = extra[f.name]; else if (form.elements[f.name]) f.value = form.elements[f.name].value;
      });
      var wrap = native.closest('.w-form'), nd = wrap.querySelector('.w-form-done'), nf = wrap.querySelector('.w-form-fail'), settled = false;
      function end(ok) { if (settled) return; settled = true; mo.disconnect(); clearTimeout(timer); finish(ok); }
      function shown(el) { return el && el.style.display && el.style.display !== 'none'; }
      if (nf) nf.style.display = 'none';
      var mo = new MutationObserver(function () { if (shown(nd)) end(true); else if (shown(nf)) end(false); });
      [nd, nf].forEach(function (el) { if (el) mo.observe(el, { attributes: true, attributeFilter: ['style', 'class'] }); });
      var timer = setTimeout(function () { end(false); }, 15000);
      native.querySelector('[type="submit"]').click();
    });
  }

  function start() {
    var root = document.getElementById('tour'); if (!root || root.dataset.on) return; root.dataset.on = '1';
    function ga(ev, p) { try { if (window.gtag) gtag('event', ev, Object.assign({ page_path: location.pathname }, p || {})); } catch (e) {} }
    root.querySelectorAll('a[href="#tq-book"]').forEach(function (a) { a.addEventListener('click', function () { ga('tour_page_book_click'); }); });
    document.querySelectorAll('[data-ai]').forEach(function (a) { a.href += '?q=' + encodeURIComponent(a.closest('.tq-ai').getAttribute('data-prompt')); a.addEventListener('click', function () { ga('ask_ai', { tool: a.getAttribute('data-ai') }); }); });
    root.querySelectorAll('[data-map]').forEach(function (a) { a.addEventListener('click', function () { ga('map_request'); }); });
    requestForm(root, ga);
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
