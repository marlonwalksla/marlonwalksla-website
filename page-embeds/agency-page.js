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
      if (okSend) { try { if (window.gtag) gtag('event', 'generate_lead', { page_path: location.pathname }); } catch (e) {} }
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

/* v27: Ernesto celebration engine (confetti + candy), watches .ag-done */
(function () {
      'use strict';

      const CANVAS_W = 360;
      const CANVAS_H = 240;
      const CONFETTI_COLORS = ['#F4C430', '#E07A5F', '#3A86A8', '#5A9367', '#F032B6', '#F26B1D', '#84E13A'];
      const CANDY_COLORS = ['#F032B6', '#F26B1D', '#1F85B0', '#84E13A', '#F4C430', '#E07A5F', '#9B5DE5'];

      /**
       * Initializes the lightweight, glitch-free Ernesto piñata engine
       * inside any container holding `.ernesto-celebrate-stage`.
       */
      function initErnestoCelebration(successContainer) {
        if (!successContainer || successContainer.dataset.ernestoBound === 'true') return;

        const stage = successContainer.querySelector('.ernesto-celebrate-stage');
        const canvas = stage ? stage.querySelector('.ernesto-fx-canvas') : null;
        const btn = stage ? stage.querySelector('.ernesto-tap-btn') : null;
        if (!stage || !canvas || !btn) return;

        successContainer.dataset.ernestoBound = 'true';

        let ctx = null;
        let particles = [];
        let animFrameId = null;
        let hopTimer = null;
        let wasVisible = false;

        function prefersReducedMotion() {
          return window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        }

        function prepCanvas() {
          try {
            const dpr = Math.min(window.devicePixelRatio || 1, 2);
            if (canvas.width !== CANVAS_W * dpr || canvas.height !== CANVAS_H * dpr) {
              canvas.width = CANVAS_W * dpr;
              canvas.height = CANVAS_H * dpr;
            }
            ctx = canvas.getContext('2d');
            if (!ctx) return false;
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            return true;
          } catch (err) {
            console.error('Ernesto celebration canvas error:', err);
            return false;
          }
        }

        function drawConfetti(p) {
          ctx.save();
          ctx.globalAlpha = p.alpha;
          ctx.translate(p.x, p.y);
          ctx.rotate(p.rot);
          ctx.scale(1, Math.cos(p.tilt));
          ctx.fillStyle = p.color;

          if (p.shape === 'circle') {
            ctx.beginPath();
            ctx.arc(0, 0, p.size * 0.44, 0, Math.PI * 2);
            ctx.fill();
          } else if (p.shape === 'ribbon') {
            ctx.fillRect(-p.size * 0.75, -p.size * 0.2, p.size * 1.5, p.size * 0.4);
          } else {
            ctx.fillRect(-p.size / 2, -p.size / 3, p.size, p.size * 0.66);
          }
          ctx.restore();
        }

        function drawCandy(p) {
          const s = p.size;
          ctx.save();
          ctx.globalAlpha = p.alpha;
          ctx.translate(p.x, p.y);
          ctx.rotate(p.rot);
          ctx.strokeStyle = '#1C2617';
          ctx.lineWidth = 1.3;
          ctx.lineJoin = 'round';
          ctx.lineCap = 'round';

          if (p.shape === 'wrapped') {
            ctx.fillStyle = p.color;
            // Left wrapper tail
            ctx.beginPath();
            ctx.moveTo(-s * 0.48, 0);
            ctx.lineTo(-s * 0.92, -s * 0.36);
            ctx.lineTo(-s * 0.82, 0);
            ctx.lineTo(-s * 0.92, s * 0.36);
            ctx.closePath();
            ctx.fill();
            ctx.stroke();

            // Right wrapper tail
            ctx.beginPath();
            ctx.moveTo(s * 0.48, 0);
            ctx.lineTo(s * 0.92, -s * 0.36);
            ctx.lineTo(s * 0.82, 0);
            ctx.lineTo(s * 0.92, s * 0.36);
            ctx.closePath();
            ctx.fill();
            ctx.stroke();

            // Candy oval + highlight
            ctx.beginPath();
            ctx.ellipse(0, 0, s * 0.52, s * 0.36, 0, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            ctx.strokeStyle = '#FFFDF8';
            ctx.lineWidth = 1.6;
            ctx.beginPath();
            ctx.moveTo(-s * 0.22, -s * 0.14);
            ctx.lineTo(s * 0.22, -s * 0.14);
            ctx.stroke();
          } else if (p.shape === 'swirl') {
            const r = s * 0.48;
            ctx.fillStyle = p.color;
            ctx.beginPath();
            ctx.arc(0, 0, r, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            ctx.strokeStyle = '#FFFDF8';
            ctx.lineWidth = 1.6;
            ctx.beginPath();
            ctx.arc(0, 0, r * 0.55, 0, Math.PI * 1.25);
            ctx.stroke();
            ctx.beginPath();
            ctx.arc(0, 0, r * 0.22, Math.PI, Math.PI * 2.2);
            ctx.stroke();
          } else if (p.shape === 'lollipop') {
            const r = s * 0.44;
            ctx.strokeStyle = '#FFFDF8';
            ctx.lineWidth = 2.6;
            ctx.beginPath();
            ctx.moveTo(0, r * 0.6);
            ctx.lineTo(0, r * 2.1);
            ctx.stroke();

            ctx.strokeStyle = '#1C2617';
            ctx.lineWidth = 1.2;
            ctx.fillStyle = p.color;
            ctx.beginPath();
            ctx.arc(0, -r * 0.2, r, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();

            ctx.fillStyle = '#FFFDF8';
            ctx.beginPath();
            ctx.arc(-r * 0.3, -r * 0.42, r * 0.2, 0, Math.PI * 2);
            ctx.fill();
          } else {
            // 5-point piñata star candy
            const outerR = s * 0.52;
            const innerR = s * 0.24;
            ctx.fillStyle = p.color;
            ctx.beginPath();
            for (let i = 0; i < 10; i++) {
              const rad = i % 2 === 0 ? outerR : innerR;
              const a = (i * Math.PI) / 5 - Math.PI / 2;
              const x = Math.cos(a) * rad;
              const y = Math.sin(a) * rad;
              if (i === 0) ctx.moveTo(x, y);
              else ctx.lineTo(x, y);
            }
            ctx.closePath();
            ctx.fill();
            ctx.stroke();
          }

          ctx.restore();
        }

        function startLoop() {
          if (animFrameId) return;
          function tick() {
            if (!ctx) {
              animFrameId = null;
              return;
            }
            ctx.clearRect(0, 0, CANVAS_W, CANVAS_H);

            for (let i = particles.length - 1; i >= 0; i--) {
              const p = particles[i];
              p.life++;

              if (p.kind === 'candy') {
                p.vx *= 0.965;
                p.vy *= 0.965;
                p.vy += 0.165;
                p.x += p.vx;
                p.y += p.vy;
                p.rot += p.vRot;
                if (p.life > p.maxLife * 0.62) {
                  p.alpha = Math.max(0, 1 - (p.life - p.maxLife * 0.62) / (p.maxLife * 0.38));
                }
                if (p.life >= p.maxLife || p.y > CANVAS_H + 24) {
                  particles.splice(i, 1);
                } else {
                  drawCandy(p);
                }
              } else {
                p.vx *= 0.92;
                p.vy *= 0.92;
                p.vy += 0.095;
                p.sway += 0.09;
                p.x += p.vx + Math.sin(p.sway) * 0.35;
                p.y += p.vy;
                p.rot += p.vRot;
                p.tilt += p.vTilt;
                if (p.life > p.maxLife * 0.58) {
                  p.alpha = Math.max(0, 1 - (p.life - p.maxLife * 0.58) / (p.maxLife * 0.42));
                }
                if (p.life >= p.maxLife || p.y > CANVAS_H + 18) {
                  particles.splice(i, 1);
                } else {
                  drawConfetti(p);
                }
              }
            }

            if (particles.length > 0) {
              animFrameId = requestAnimationFrame(tick);
            } else {
              // 0% idle CPU once burst finishes
              ctx.clearRect(0, 0, CANVAS_W, CANVAS_H);
              animFrameId = null;
            }
          }
          animFrameId = requestAnimationFrame(tick);
        }

        function spawnPinataBurst(confettiCount, candyCount) {
          if (prefersReducedMotion() || !prepCanvas()) return;

          if (particles.length > 180) {
            particles.splice(0, particles.length - 140);
          }

          const originX = CANVAS_W / 2;
          const originY = CANVAS_H / 2 - 6;
          const confettiShapes = ['rect', 'circle', 'ribbon'];
          const candyShapes = ['wrapped', 'swirl', 'lollipop', 'star'];

          for (let i = 0; i < confettiCount; i++) {
            const angle = -Math.PI / 2 + (Math.random() - 0.5) * 2.7;
            const speed = 3.2 + Math.random() * 5.2;
            particles.push({
              kind: 'confetti',
              shape: confettiShapes[i % confettiShapes.length],
              x: originX + (Math.random() - 0.5) * 34,
              y: originY + (Math.random() - 0.5) * 18,
              vx: Math.cos(angle) * speed,
              vy: Math.sin(angle) * speed - 1.2,
              size: 4.2 + Math.random() * 3.8,
              color: CONFETTI_COLORS[Math.floor(Math.random() * CONFETTI_COLORS.length)],
              rot: Math.random() * Math.PI * 2,
              vRot: (Math.random() - 0.5) * 0.22,
              tilt: Math.random() * Math.PI,
              vTilt: 0.08 + Math.random() * 0.11,
              sway: Math.random() * Math.PI * 2,
              alpha: 1,
              life: 0,
              maxLife: 92 + Math.random() * 26
            });
          }

          for (let i = 0; i < candyCount; i++) {
            const slot = (i + 0.5) / candyCount;
            const angle = -Math.PI * 0.92 + slot * (Math.PI * 0.84) + (Math.random() - 0.5) * 0.28;
            const speed = 3.6 + Math.random() * 4.2;
            particles.push({
              kind: 'candy',
              shape: candyShapes[i % candyShapes.length],
              x: originX + (Math.random() - 0.5) * 28,
              y: originY + (Math.random() - 0.5) * 16,
              vx: Math.cos(angle) * speed * 1.05,
              vy: Math.sin(angle) * speed - 1.6,
              size: 11 + Math.random() * 3.5,
              color: CANDY_COLORS[Math.floor(Math.random() * CANDY_COLORS.length)],
              rot: Math.random() * Math.PI * 2,
              vRot: (Math.random() - 0.5) * 0.16,
              alpha: 1,
              life: 0,
              maxLife: 88 + Math.random() * 22
            });
          }

          startLoop();
        }

        // Play the one-time entrance pop + full piñata burst when .w-form-done becomes visible
        function playReveal() {
          if (hopTimer) {
            clearTimeout(hopTimer);
            hopTimer = null;
          }
          btn.classList.remove('ernesto-pop', 'ernesto-hop');
          void btn.offsetWidth;
          btn.classList.add('ernesto-pop');
          particles = [];
          requestAnimationFrame(() => spawnPinataBurst(48, 14));
        }

        // Clean up .ernesto-pop as soon as it finishes so clicking Ernesto never replays/glitches it
        btn.addEventListener('animationend', (e) => {
          if (e.animationName === 'ernestoSpringPop') {
            btn.classList.remove('ernesto-pop');
          }
        });

        // Every tap on Ernesto = smooth hop + fresh piñata confetti & candy shower
        btn.addEventListener('click', () => {
          btn.classList.remove('ernesto-pop', 'ernesto-hop');
          void btn.offsetWidth;
          btn.classList.add('ernesto-hop');
          if (hopTimer) clearTimeout(hopTimer);
          hopTimer = setTimeout(() => { btn.classList.remove('ernesto-hop'); hopTimer = null; }, 520);
          spawnPinataBurst(30, 8);
        });

        // Watch .ag-done AND its ancestor wrappers (fires when wrapper receives `is-done`)
        function checkVisibility() {
          const cs = window.getComputedStyle(successContainer);
          const isVisible =
            cs.display !== 'none' &&
            cs.visibility !== 'hidden' &&
            (successContainer.offsetWidth > 0 ||
              successContainer.offsetHeight > 0 ||
              successContainer.getClientRects().length > 0);

          if (isVisible && !wasVisible) {
            wasVisible = true;
            playReveal();
          } else if (!isVisible) {
            wasVisible = false;
          }
        }

        const observer = new MutationObserver(checkVisibility);
        let watchedNode = successContainer;
        for (let depth = 0; depth < 4 && watchedNode && watchedNode !== document.body; depth++) {
          observer.observe(watchedNode, { attributes: true, attributeFilter: ['style', 'class'] });
          watchedNode = watchedNode.parentElement;
        }

        // Expose manual replay hook for testing
        successContainer._replayErnesto = playReveal;

        // Fire immediately if already visible on load
        checkVisibility();
      }

      function boot() {
        document.querySelectorAll('.ag-done, .w-form-done, [data-ernesto-celebrate="true"]').forEach(initErnestoCelebration);
      }

      if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', boot);
      } else {
        boot();
      }
    })();

/* Dec 12: Ernesto stickers (same idea as the Home hero, no idle timers or loops) and strict single-open Good to know.
   Camera Ernesto: flash + tilt on tap or hover, the photo frame straightens for the moment (same as Home).
   Explorer Ernesto (Venice hero): a small hop on tap (hover is pure CSS). Pointing Ernesto (Good to know): a small wave on tap. */
try {
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function pulse(el, cls, ms, frame) {
    if (reduce || !el) return;
    if (el._t) clearTimeout(el._t);
    el.classList.remove(cls);
    void el.offsetWidth;
    el.classList.add(cls);
    if (frame) frame.style.transform = 'rotate(0deg)';
    el._t = setTimeout(function () { el.classList.remove(cls); if (frame) frame.style.transform = ''; }, ms);
  }
  function run() {
    [].forEach.call(document.querySelectorAll('.ag-sticker-btn:not(.ag-explorer)'), function (cam) {
      var frame = cam.closest('.ag-pol');
      function go() { pulse(cam, 'is-flashing', 460, frame); }
      cam.addEventListener('click', go);
      cam.addEventListener('mouseenter', go);
    });
    (function () {
      var btn = document.querySelector('.ag-sunset-btn');
      if (!btn) return;
      var photoFrame = btn.closest('.ag-hero-photo');
      var timer = null;
      btn.addEventListener('click', function () {
        if (timer) clearTimeout(timer);
        btn.classList.remove('is-sunset');
        if (photoFrame) photoFrame.classList.remove('is-golden');
        void btn.offsetWidth;
        btn.classList.add('is-sunset');
        if (photoFrame) photoFrame.classList.add('is-golden');
        timer = setTimeout(function () {
          btn.classList.remove('is-sunset');
          if (photoFrame) photoFrame.classList.remove('is-golden');
        }, 1100);
      });
    })();
    [].forEach.call(document.querySelectorAll('.ag-ern-point'), function (pt) {
      pt.addEventListener('click', function () { pulse(pt, 'is-pop', 520); });
    });
    var items = document.querySelectorAll('.ag-faq details');
    [].forEach.call(items, function (d) {
      d.addEventListener('toggle', function () {
        if (!d.open) return;
        [].forEach.call(items, function (o) { if (o !== d && o.open) o.open = false; });
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();
} catch (e) { console.error('[agency-page] camera/faq', e); }
