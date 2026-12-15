/* Ernesto Challenge scoring (/ernesto, /ernesto-es). Dec 15, 2026 (Sunlit Wave 3).
   Replaces the inline script in the old embed. Words come from the page (static HTML); the few labels
   that change on tap are below in EN and ES, picked from <html lang>. No storage, no timers. */
(function () {
  var L = (document.documentElement.lang || 'en').toLowerCase().indexOf('es') === 0 ? 'es' : 'en';
  var T = {
    en: { locked: 'Locked', claim: 'Claim it on tour!', open: 'Open the LA Guides', right: 'Correct! (+2 pts)', wrong: 'Not quite. It was ' },
    es: { locked: 'Bloqueado', claim: '¡Pídelo en el tour!', open: 'Abrir las Guías de LA', right: '¡Correcto! (+2 pts)', wrong: 'Casi. Era ' }
  }[L];
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function pts(n) { return n + (n === 1 ? ' pt' : ' pts'); }
  function init() {
    var root = $('.eg'); if (!root || root.getAttribute('data-ready')) return; root.setAttribute('data-ready', '1');
    var input = $('#eg-count', root);
    function score() {
      var find = Math.max(0, parseInt(input.value, 10) || 0);
      var trivia = 0; $$('.eg-q.is-right', root).forEach(function (q) { trivia += parseInt(q.getAttribute('data-points'), 10) || 0; });
      var miss = 0; $$('.is-missions input[type=checkbox]', root).forEach(function (c) {
        var t = c.closest('.eg-task'); if (t) t.classList.toggle('is-on', c.checked);
        if (c.checked) miss += parseInt(c.getAttribute('data-points'), 10) || 0; });
      $('#eg-t-find', root).textContent = pts(find);
      $('#eg-t-trivia', root).textContent = pts(trivia);
      $('#eg-t-missions', root).textContent = pts(miss);
      $('.eg-count', root).classList.toggle('is-on', find > 0);
      var total = find + trivia + miss; $('#eg-total', root).textContent = total;
      $$('.eg-prize', root).forEach(function (p) {
        var open = total >= (parseInt(p.getAttribute('data-goal'), 10) || 0), c = $('.eg-claim', p);
        p.classList.toggle('is-open', open);
        if (c.tagName === 'A') { c.classList.toggle('is-locked', !open); c.setAttribute('aria-disabled', String(!open)); c.textContent = open ? T.open + ' →' : T.locked; if (!open) c.setAttribute('tabindex', '-1'); else c.removeAttribute('tabindex'); }
        else c.textContent = open ? T.claim : T.locked;
      });
    }
    root.addEventListener('click', function (e) {
      var h = e.target.closest('.eg-head');
      if (h) { var s = h.closest('.eg-sec'); var closed = s.classList.toggle('is-closed'); h.setAttribute('aria-expanded', String(!closed)); return; }
      var b = e.target.closest('[data-step]');
      if (b) { input.value = Math.max(0, (parseInt(input.value, 10) || 0) + parseInt(b.getAttribute('data-step'), 10)); score(); return; }
      var o = e.target.closest('.eg-opts button');
      if (o && !o.disabled) {
        var q = o.closest('.eg-q'), ans = q.getAttribute('data-answer'), ok = o.textContent.trim() === ans;
        $$('button', q).forEach(function (x) { x.disabled = true; if (!ok && x.textContent.trim() === ans) x.classList.add('is-reveal'); });
        o.classList.add(ok ? 'is-right' : 'is-wrong'); q.classList.add(ok ? 'is-right' : 'is-wrong');
        $('.eg-status', q).textContent = ok ? T.right : T.wrong + ans + '.';
        score();
      }
    });
    root.addEventListener('change', function (e) {
      var c = e.target;
      if (c.id === 'eg-ig') { var sec = $('#eg-secret', root); sec.hidden = !c.checked; if (!c.checked) { var x = $('input', sec); if (x) x.checked = false; } }
      score();
    });
    input.addEventListener('input', score);
    score();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
