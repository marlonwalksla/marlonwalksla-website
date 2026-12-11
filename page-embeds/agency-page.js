/* Agency group tours page (Dec 10, 2026). Pinned via tools/agency-assets-sha.txt.
   1) Header button says "Ask for a quote" on this page only and jumps to the quote form.
   2) Quote form (5 steps; Dec 10 v15: group size first, then dates; email required, WhatsApp optional), one question at a time with a 5-dot tracker (Ernesto hops above the active dot). Choice buttons write into hidden Webflow form
      fields; the last step hands the answers to the hidden native Webflow form ("Agency Quote EN" / "Agency Quote ES") and shows the thank-you here. */
(function () {
  var es = (document.documentElement.lang || '').indexOf('es') === 0;
  var L = es ? { long: 'Pide una cotización', short: 'Cotizar', of: 'de', need: 'Elige una opción para seguir.', contact: 'Déjame tu correo para mandarte la cotización.' }
             : { long: 'Ask for a quote', short: 'Quote', of: 'of', need: 'Pick one to keep going.', contact: 'Add your email so I can send the quote.' };

  function swap() {
    var b = document.getElementById('mwhd-book');
    if (!b || !document.getElementById('agency')) return;
    b.setAttribute('href', '#quote'); b.setAttribute('aria-label', L.long);
    var l = b.querySelector('.mwhd-bk-l'), s = b.querySelector('.mwhd-bk-s');
    if (l) l.textContent = L.long; if (s) s.textContent = L.short;
    if (!l && !s) b.textContent = L.long;
  }

  function stepper() {
    var form = document.getElementById('agency-quote');
    if (!form) return;
    var steps = [].slice.call(form.querySelectorAll('.ag-step'));
    var dots = [].slice.call(form.querySelectorAll('.ag-dots span')), dotsIn = form.querySelector('.ag-dots-in'), rider = form.querySelector('.ag-rider'), lab = form.querySelector('.ag-prog-n');
    var back = form.querySelector('[data-back]'), next = form.querySelector('[data-next]'), send = form.querySelector('[data-send]');
    var err = form.querySelector('.ag-err');
    var cur = 0;

    function show(i, focus) {
      cur = Math.max(0, Math.min(i, steps.length - 1));
      steps.forEach(function (s, k) { s.hidden = k !== cur; });
      var last = cur === steps.length - 1;
      dots.forEach(function (d, k) { d.className = k < cur ? 'done' : (k === cur ? 'on' : ''); });
      if (dotsIn.style.getPropertyValue('--i') !== String(cur)) {
        dotsIn.style.setProperty('--i', cur);
        rider.classList.remove('hop'); void rider.offsetWidth; rider.classList.add('hop');
      }
      lab.textContent = (cur + 1) + ' ' + L.of + ' ' + steps.length;
      back.disabled = cur === 0; next.hidden = last; send.hidden = !last; form.classList.toggle('is-last', last);
      err.textContent = '';
      if (focus) { var lg = steps[cur].querySelector('legend'); if (lg) { lg.setAttribute('tabindex', '-1'); lg.focus({ preventScroll: true }); } }
    }

    function ok() {
      var s = steps[cur], need = s.getAttribute('data-need');
      if (need === 'pick') {
        var f = form.querySelector('input[name="' + s.getAttribute('data-field') + '"]');
        if (!f || !f.value) { err.textContent = L.need; return false; }
      }
      if (need === 'contact') {
        var c = form.querySelector('input[name="Email"]');
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(c.value.trim())) { err.textContent = L.contact; c.focus(); return false; }
      }
      return true;
    }

    form.addEventListener('click', function (e) {
      var ch = e.target.closest('.ag-choice');
      if (ch) {
        var grp = ch.closest('[data-field]'), field = grp.getAttribute('data-field');
        var input = form.querySelector('input[name="' + field + '"]');
        if (grp.hasAttribute('data-multi')) {
          ch.setAttribute('aria-pressed', ch.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
          input.value = [].slice.call(grp.querySelectorAll('.ag-choice[aria-pressed="true"]')).map(function (b) { return b.getAttribute('data-v'); }).join(', ');
        } else {
          grp.querySelectorAll('.ag-choice').forEach(function (b) { b.setAttribute('aria-pressed', b === ch ? 'true' : 'false'); });
          input.value = ch.getAttribute('data-v');
          err.textContent = '';
          if (grp.hasAttribute('data-auto')) setTimeout(function () { show(cur + 1, true); }, 220);
        }
        return;
      }
      if (e.target.closest('[data-next]')) { if (ok()) show(cur + 1, true); return; }
      if (e.target.closest('[data-back]')) { show(cur - 1, true); }
    });

    // Enter on an early step moves forward instead of sending the form.
    form.addEventListener('keydown', function (e) {
      if (e.key === 'Enter' && e.target.tagName === 'INPUT' && cur < steps.length - 1) { e.preventDefault(); if (ok()) show(cur + 1, true); }
    });
    // The last step sends. This form is custom (it lives in an embed), so Webflow does not handle it:
    // we copy the answers into a hidden native Webflow form ("Agency Quote EN" / "Agency Quote ES",
    // #agency-native-form on the page), let Webflow submit that one, then show Ernesto's thank-you here.
    var wrap = form.closest('.ag-formbox'), doneBox = wrap && wrap.querySelector('.ag-done'), failBox = wrap && wrap.querySelector('.ag-fail');
    var sending = false;
    function finish(okSend) {
      sending = false; send.disabled = false;
      if (send.hasAttribute('data-label')) send.value = send.getAttribute('data-label');
      if (!wrap) return;
      wrap.classList.toggle('is-done', okSend); wrap.classList.toggle('is-fail', !okSend);
      var box = okSend ? doneBox : failBox;
      if (box) { box.setAttribute('tabindex', '-1'); box.focus({ preventScroll: true }); box.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault(); e.stopImmediatePropagation();
      if (cur < steps.length - 1 || !ok() || sending) return;
      var nf = document.querySelector('form[data-name="Agency Quote EN"], form[data-name="Agency Quote ES"]');
      if (!nf) { finish(false); return; }
      sending = true; send.disabled = true;
      send.setAttribute('data-label', send.value); if (send.getAttribute('data-wait')) send.value = send.getAttribute('data-wait');
      [].slice.call(nf.elements).forEach(function (f) {
        if (!f.name || f.type === 'submit') return;
        var src = form.querySelector('[name="' + f.name + '"]');
        if (!src) return;
        f.value = src.type === 'checkbox' ? (src.checked ? 'Yes' : '') : src.value;
      });
      var nw = nf.closest('.w-form'), nd = nw && nw.querySelector('.w-form-done'), nfail = nw && nw.querySelector('.w-form-fail');
      var settled = false, mo = null, timer = null;
      function end(v) { if (settled) return; settled = true; if (mo) mo.disconnect(); clearTimeout(timer); finish(v); }
      function shown(el) { return el && el.style.display && el.style.display !== 'none'; }
      mo = new MutationObserver(function () { if (shown(nd)) end(true); else if (shown(nfail)) end(false); });
      [nd, nfail].forEach(function (el) { if (el) mo.observe(el, { attributes: true, attributeFilter: ['style', 'class'] }); });
      timer = setTimeout(function () { end(false); }, 15000);
      var btn = nf.querySelector('input[type="submit"]');
      if (btn) btn.click(); else if (nf.requestSubmit) nf.requestSubmit(); else end(false);
    }, true);

    var flex = form.querySelector('input[data-flex]');
    if (flex) flex.addEventListener('change', function () {
      form.querySelectorAll('input[type="date"]').forEach(function (d) { d.disabled = flex.checked; });
    });

    show(0, false);

    // Tier links ("Quote a medium group") and case buttons ("Plan this trip") jump to the form, go back to step 1 and pre-select the size (and places).
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a[data-pick]');
      if (!a) return;
      e.preventDefault();
      var v = a.getAttribute('data-pick'), grp = form.querySelector('.ag-choices[data-field="Group size"]');
      var input = form.querySelector('input[name="Group size"]');
      show(0, false);
      grp.querySelectorAll('.ag-choice').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-v') === v ? 'true' : 'false'); });
      input.value = v;
      var pl = a.getAttribute('data-places');
      if (pl) {
        var want = pl.split('|'), pg = form.querySelector('.ag-choices[data-field="Places"]');
        pg.querySelectorAll('.ag-choice').forEach(function (b) { b.setAttribute('aria-pressed', want.indexOf(b.getAttribute('data-v')) > -1 ? 'true' : 'false'); });
        form.querySelector('input[name="Places"]').value = want.join(', ');
      }
      var q = document.getElementById('quote');
      if (q) q.scrollIntoView({ behavior: 'smooth', block: 'start' });
      var lg = steps[0].querySelector('legend'); if (lg) { lg.setAttribute('tabindex', '-1'); lg.focus({ preventScroll: true }); }
    });
  }

  function run() { swap(); setTimeout(swap, 600); setTimeout(swap, 1800); stepper(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
