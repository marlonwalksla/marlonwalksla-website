/* Every place in this guide (Dec 9, 2026): links each name to its map card (?stop=N) and folds "A little history".
   The words are in the page HTML (native Webflow CMS elements); this only adds the tap behavior. */
(function () {
  function init() {
    var root = document.querySelector('.mwp-all');
    if (!root) return;
    root.classList.add('mwp-js');
    root.querySelectorAll('.mwp-pl').forEach(function (card, i) {
      var num = (card.querySelector('.mwp-num') || {}).textContent;
      num = (num || '').trim() || String(i + 1);
      var h = card.querySelector('.mwp-name');
      if (h && !h.querySelector('a')) {
        var a = document.createElement('a');
        a.href = '?stop=' + num;
        a.textContent = h.textContent;
        h.textContent = '';
        h.appendChild(a);
        a.addEventListener('click', function (e) {
          var b = document.querySelector('button[data-stop="' + num + '"]');
          if (!b) return;
          e.preventDefault();
          b.scrollIntoView({ behavior: 'smooth', block: 'center' });
          b.click();
        });
      }
      var hl = card.querySelector('.mwp-hl'), hist = card.querySelector('.mwp-hist');
      if (hl && hist && !hl.querySelector('button')) {
        var id = 'mwp-hist-' + num, btn = document.createElement('button');
        btn.type = 'button';
        btn.textContent = hl.textContent;
        btn.setAttribute('aria-expanded', 'false');
        btn.setAttribute('aria-controls', id);
        hist.id = id;
        hist.hidden = true;
        hl.textContent = '';
        hl.appendChild(btn);
        btn.addEventListener('click', function () {
          var open = btn.getAttribute('aria-expanded') === 'true';
          btn.setAttribute('aria-expanded', String(!open));
          hist.hidden = open;
        });
      }
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
