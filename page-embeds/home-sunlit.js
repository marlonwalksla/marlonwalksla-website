/* Home and /es, sunlit redo (Dec 11, 2026): behaviour. Built by tools/build_home_sunlit.py; edit there or here, then repin.
   Kept from home-sections-en.js: free tour calendar (Cal.com, real live times), scroll guard, "Ver en espanol" bar, review count-up.
   New: Camera Ernesto flash (hero), Explorer Ernesto tips (guides and Good to know), strict single-open FAQ, guide click events. No loops, no idle timers. */
/* home-book-draft */
try {
(function (C, A, L) { let p = function (a, ar) { a.q.push(ar); }; let d = C.document; C.Cal = C.Cal || function () { let cal = C.Cal; let ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if (typeof namespace === "string") { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ["initNamespace", namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");

  (function () {
    const calEvents = {
      en: { ns: "free-tour-dtla", link: "marlonwalksla/free-tour-dtla", el: "#mwla-cal-en" },
      es: { ns: "free-tour-dtla-es", link: "marlonwalksla/free-tour-dtla-espanol", el: "#mwla-cal-es" }
    };
    const loaded = {};
    // Dec 21, 2026: a guest on Android saw a blank Spanish calendar. The card has a plain "Book here" link to the
    // Cal.com page (works even if this script never runs). Once a calendar shows, the link hides; if it has not shown
    // 10 s after it started loading (blocked, slow network, Cal.com down), the link comes back.
    const calState = {};
    let curLang = null;
    function altSync() {
      const box = document.getElementById("mwla-cal-alt"), a = document.getElementById("mwla-cal-alt-link");
      if (!box || !curLang) return;
      if (a) a.href = "https://cal.com/" + calEvents[curLang].link;
      box.style.display = calState[curLang] === "fail" ? "" : "none";
    }
    function calShown(lang) {
      const el = document.querySelector(calEvents[lang].el);
      const ci = el && el.querySelector("cal-inline"), f = el && el.querySelector("iframe");
      return !!((ci && ci.getAttribute("loading") === "done") || (f && f.offsetHeight > 150));
    }
    function watchCal(lang) {
      const t0 = Date.now();
      (function tick() {
        if (calShown(lang)) { calState[lang] = "ok"; altSync(); return; }
        if (Date.now() - t0 > 10000) { if (calState[lang] !== "fail") { calState[lang] = "fail"; altSync(); } }
        if (Date.now() - t0 < 60000) setTimeout(tick, 1000);
      })();
    }
    // Oct 29, 2026 (speed): Cal.com starts after the first scroll, touch or key press (or 8 s), once the calendar is within 250 px of the screen.
    let gateOpen = false, gateArmed = false, pendingLang = null;
    const gateEvs = ["scroll", "touchstart", "pointerdown", "keydown", "mousemove"];
    function openGate() {
      gateOpen = true;
      if (pendingLang) doLoadCal(pendingLang);
    }
    function armGate() {
      if (gateArmed) return; gateArmed = true;
      gateEvs.forEach(function (e) { window.removeEventListener(e, armGate); });
      const box = document.getElementById("mwla-cal-" + (pendingLang || "en")) || document.getElementById("book");
      if (!("IntersectionObserver" in window) || !box) { openGate(); return; }
      const io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); openGate(); } }, { rootMargin: "250px 0px" });
      io.observe(box);
    }
    gateEvs.forEach(function (e) { window.addEventListener(e, armGate, { passive: true, once: true }); });
    setTimeout(armGate, 8000);
    // Dec 21: a link to #book means the guest came to book, so the calendar starts right away.
    if (/^#(book|reserva)/i.test(location.hash)) setTimeout(openGate, 0);
    function loadCal(lang) {
      pendingLang = lang;
      if (gateOpen) doLoadCal(lang);
    }
    function doLoadCal(lang) {
      if (loaded[lang] || typeof Cal !== "function") return;
      const ev = calEvents[lang];
      Cal("init", ev.ns, { origin: "https://app.cal.com" });
      const sc = document.querySelector('script[src="https://app.cal.com/embed/embed.js"]');
      if (sc && !sc.__mwErr) { sc.__mwErr = 1; sc.addEventListener("error", function () { Object.keys(calEvents).forEach(function (l) { calState[l] = "fail"; }); altSync(); }); }
      Cal.ns[ev.ns]("inline", { elementOrSelector: ev.el, config: { layout: "month_view", theme: "light" }, calLink: ev.link });
      Cal.ns[ev.ns]("ui", { theme: "light", hideEventTypeDetails: true, layout: "month_view", cssVarsPerTheme: { light: { "cal-brand": "#F4C430", "cal-brand-emphasis": "#E5B420", "cal-brand-text": "#1D242B" } } }); // Dec 11: sunlit gold accent // details panel hidden; the line above the calendar says length and meeting point
      // Dec 26, 2026: count finished bookings in Google Analytics. Only the tour language is sent, never guest details.
      let lastUid = null;
      Cal.ns[ev.ns]("on", { action: "bookingSuccessfulV2", callback: function (e) {
        const uid = (e && e.detail && e.detail.data && e.detail.data.uid) || "";
        if (uid && uid === lastUid) return;
        lastUid = uid;
        try { if (window.gtag) gtag("event", "tour_booked", { tour: "free_tour", tour_language: lang, page_path: location.pathname }); } catch (err) {}
      } });
      loaded[lang] = true;
      watchCal(lang);
    }
    const T = {"en": {"eyebrow": "Free DTLA Walking Tour", "title": "Free walking tour: Historic Downtown LA", "tag": "Historic walking tour for first-time visitors", "sub": "Walk back in time through 240 years of Los Angeles history with a local guide. Booking takes under a minute.", "wa": "Questions? WhatsApp Marlon", "back": "Walk backwards through LA history", "pf1": "2.5 hours", "pf2": "English and Spanish", "tip": "Tip-based", "pf4": "On foot", "line": "A free, <mark class=\"mk\" data-tone=\"green\">2.5-hour walk</mark> through Downtown LA&#39;s history, to places guests say they&#39;d never have found. We go from Bunker Hill to Olvera Street (Placita Olvera), where the Spanish and Mexican pueblo began. It&#39;s <mark class=\"mk\" data-tone=\"orange\">tip-based</mark> and in <mark class=\"mk\" data-tone=\"blue\">English or Spanish</mark>.", "qt": "Marlon nos ha llevado durante dos horas por un Los Ángeles que no conocíamos.", "qwho": "Angel · Google (in Spanish)", "p1n": "Walt Disney Concert Hall", "p1l": "Where we meet", "p2n": "City Hall", "p2l": "The 1928 tower", "p3n": "Placita Olvera", "p3l": "Where LA began", "from": "From: Marlon · MarlonWalksLA, Los Angeles", "toL": "To:", "to": "you · Walt Disney Concert Hall, 111 S Grand Ave", "pm": "LOS ANGELES", "cardh": "Pick your date", "meet": "2.5 hours · We meet at Walt Disney Concert Hall, 111 S Grand Ave · Tip-based", "maplabel": "Route map", "waHref": "https://wa.me/12692670410?text=Hi%20Marlon,%20I'm%20interested%20in%20joining%20the%20free%20Downtown%20LA%20walking%20tour!"}, "es": {"eyebrow": "Free Tour por Downtown LA", "title": "Free tour a pie: Centro Histórico de LA", "tag": "Visita guiada histórica en español por el centro de LA", "sub": "Viaja hacia atrás en el tiempo por 240 años de historia de Los Ángeles con un guía local. Reservar toma menos de un minuto.", "wa": "¿Preguntas? Escríbele a Marlon por WhatsApp", "back": "Camina hacia atrás en la historia de LA", "pf1": "2,5 horas", "pf2": "Español e inglés", "tip": "Con propina", "pf4": "A pie", "line": "Una <mark class=\"mk\" data-tone=\"green\">caminata gratis de 2,5 horas</mark> por la historia del centro de LA, a lugares que los invitados dicen que nunca habrían encontrado solos. Vamos de Bunker Hill a la Placita Olvera (Olvera Street), donde nació el pueblo. Es <mark class=\"mk\" data-tone=\"orange\">a base de propinas</mark> y en <mark class=\"mk\" data-tone=\"blue\">español o inglés</mark>.", "qt": "Marlon nos ha llevado durante dos horas por un Los Ángeles que no conocíamos.", "qwho": "Angel · Google", "p1n": "Walt Disney Concert Hall", "p1l": "Punto de encuentro", "p2n": "City Hall", "p2l": "La torre de 1928", "p3n": "La Placita Olvera", "p3l": "Donde nació LA", "from": "De: Marlon · MarlonWalksLA, Los Ángeles", "toL": "Para:", "to": "ti · Walt Disney Concert Hall, 111 S Grand Ave", "pm": "LOS ÁNGELES", "cardh": "Elige tu fecha", "meet": "2,5 horas · Nos vemos en Walt Disney Concert Hall, 111 S Grand Ave · Con propina", "maplabel": "Mapa de la ruta", "waHref": "https://wa.me/12692670410?text=Hola%20Marlon,%20me%20interesa%20el%20free%20tour%20en%20espa%C3%B1ol"}};
    const root = document.getElementById("book");
    const pageLang = (document.documentElement.getAttribute("lang") || "").toLowerCase().indexOf("es") === 0 ? "es" : "en";
    // Oct 17, 2026 (Marlon): the switch changes ONLY the calendar card. The rest of the page keeps the page language.
    (function () {
      const t = T[pageLang];
      root.querySelectorAll("[data-pi]").forEach(function (el) { const k = el.getAttribute("data-pi"); if (t[k] != null) { if (k === "line") el.innerHTML = t[k]; else el.textContent = t[k]; } });
    })();
    function apply(lang) {
      lang = lang === "es" ? "es" : "en";
      const t = T[lang];
      root.querySelectorAll("[data-i18n]").forEach(function (el) { const k = el.getAttribute("data-i18n"); if (t[k] != null) el.textContent = t[k]; });
      ["en", "es"].forEach(function (l) {
        const b = document.getElementById("mwla-lang-" + l);
        if (b) { b.classList.toggle("is-active", l === lang); b.setAttribute("aria-pressed", l === lang); }
        const c = document.getElementById("mwla-cal-" + l);
        if (c) c.style.display = l === lang ? "" : "none";
      });
      curLang = lang; altSync();
      loadCal(lang);
    }
    window.mwlaBookSet = apply;
    apply((document.documentElement.getAttribute("lang") || "").toLowerCase().indexOf("es") === 0 ? "es" : "en");
  })();
} catch (e) { console.error('[home-sections] home-book-draft', e); }
;
/* home-book-draft */
try {
/* Oct 21, 2026 (Marlon): the static map is gone. What's included, pills (with what is not included) and a scroll of photos from the stops. Text follows the page language. */
(function () {
  var root = document.getElementById("book"); if (!root) return;
  var es = (document.documentElement.getAttribute("lang") || "").toLowerCase().indexOf("es") === 0 || /^\/es(\/|$)/.test(location.pathname);
  if (!es) return;
  [].slice.call(root.querySelectorAll("[data-aria-label-es]")).forEach(function (el) { el.setAttribute("aria-label", el.getAttribute("data-aria-label-es")); });
  [].slice.call(root.querySelectorAll("[data-es]")).forEach(function (el) {
    if (el.closest(".mws")) return;
    if (el.tagName === "IMG") el.alt = el.getAttribute("data-es"); else el.textContent = el.getAttribute("data-es");
  });
})();
} catch (e) { console.error('[home-sections] home-book-draft', e); }
;
/* home-book-draft */
try {
(function () {
  if (window.__mwCalNoScroll) return; window.__mwCalNoScroll = true;
  // After a date tap the calendar also scrolls its own time list into view, and the browser passes that scroll up
  // to the page. So for 1.5 s after each tap, keep the page where it was unless the visitor scrolls on the page.
  var holdY = 0, until = 0;
  function release() { until = 0; }
  ['wheel', 'touchmove', 'keydown'].forEach(function (ev) { window.addEventListener(ev, release, { passive: true }); });
  window.addEventListener('scroll', function () {
    if (until && Date.now() < until && Math.abs(window.scrollY - holdY) > 2) window.scrollTo({ top: holdY, behavior: 'instant' });
  }, { passive: true });
  window.addEventListener('message', function (e) {
    var d = e.data;
    if (!d || typeof d !== 'object' || typeof d.fullType !== 'string') return;
    if (!/(^|\.)cal\.com$/.test((e.origin || '').replace(/^https?:\/\//, ''))) return;
    if (/__routeChanged$/.test(d.fullType)) { holdY = window.scrollY; until = Date.now() + 1500; }
    if (/__(scrollByDistance|routeChanged)$/.test(d.fullType)) e.stopImmediatePropagation();
  }, true);
})();
} catch (e) { console.error('[home-sections] home-book-draft', e); }
;
/* home-book-draft */
try {
/* Dec 3, 2026: "Ver en español" bar on the English Home for Spanish-language browsers. No redirect. Dismiss is remembered. */
(function () {
  try {
    if ((location.pathname.replace(/\/+$/, '') || '/') !== '/' || document.getElementById('mw-esbar')) return;
    var langs = (navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || '']).join(',').toLowerCase();
    if (!/(^|,)es/.test(langs)) return;
    try { if (localStorage.getItem('mwEsBar') === 'no') return; } catch (e) {}
    var b = document.createElement('div'); b.id = 'mw-esbar'; b.setAttribute('lang', 'es');
    b.innerHTML = '<a href="/es' + (location.hash || '') + '">&iquest;Hablas espa&ntilde;ol? <b>Ver en espa&ntilde;ol &rarr;</b></a><button type="button" aria-label="Cerrar">&times;</button>';
    var st = document.createElement('style');
    st.textContent = '#mw-esbar{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:9999;display:flex;align-items:center;gap:6px;background:#27302E;color:#FFF6E6;border-radius:999px;padding:6px 6px 6px 18px;box-shadow:0 8px 24px rgba(0,0,0,.25);font:600 15px/1.3 Nunito,system-ui,sans-serif;max-width:calc(100% - 24px)}#mw-esbar a{color:#FFF6E6!important;text-decoration:none}#mw-esbar b{color:#FFD43B}#mw-esbar button{background:none;border:0;color:#FFF6E6;font-size:22px;line-height:1;width:36px;height:36px;border-radius:50%;cursor:pointer}';
    document.head.appendChild(st); document.body.appendChild(b);
    b.querySelector('button').addEventListener('click', function () { b.remove(); try { localStorage.setItem('mwEsBar', 'no'); } catch (e) {} });
    b.querySelector('a').addEventListener('click', function () { try { if (window.gtag) gtag('event', 'es_bar_click', { page_path: '/' }); } catch (e) {} });
  } catch (e) {}
})();
} catch (e) { console.error('[home-sections] home-book-draft', e); }
;
/* home-reviews-strip */
try {
(function () {
    var nums = document.querySelectorAll('.rv-banner .rv-num[data-count]');
    if (!nums.length || !('IntersectionObserver' in window)) return;
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    var banner = document.querySelector('.rv-banner');
    var done = false;
    new IntersectionObserver(function (entries, obs) {
      if (done || !entries[0].isIntersecting) return;
      done = true; obs.disconnect();
      nums.forEach(function (el) {
        var end = parseInt(el.getAttribute('data-count'), 10), t0 = null;
        el.style.minWidth = el.offsetWidth + 'px';
        function step(ts) {
          if (!t0) t0 = ts;
          var p = Math.min((ts - t0) / 1400, 1), e = 1 - Math.pow(1 - p, 3);
          el.textContent = Math.round(end * e);
          if (p < 1) requestAnimationFrame(step); else el.textContent = end;
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.4 }).observe(banner);
  })();
} catch (e) { console.error('[home-sections] home-reviews-strip', e); }
;
;
/* home-guides: click events (same GA event as before) */
try {
(function () {
  var r = document.querySelectorAll('.hm-guides a');
  for (var i = 0; i < r.length; i++) r[i].addEventListener('click', function () { var hr = this.getAttribute('href') || '', p = (hr.match(/[/]gui(?:de|a)s[/]([a-z0-9-]+)/) || [])[1] || 'all'; try { if (window.gtag) gtag('event', 'home_guides_click', { lang: document.documentElement.lang || '', passport: p }); } catch (e) {} });
})();
} catch (e) { console.error('[home-sunlit] guides', e); }
;
/* Ernesto easter eggs and the FAQ (Gemini, Dec 11, 2026) */
try {
(function () {
  var isEs = (document.documentElement.lang || '').toLowerCase().indexOf('es') === 0 || /^\/es(\/|$)/.test(location.pathname);
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* 1. Hero Camera Ernesto: still at rest, a quick flash and tilt on hover or tap */
  var camBtn = document.querySelector('.hm-ernesto-cam');
  var heroFrame = document.querySelector('.hm-hero-frame');
  var camTimer = null;
  function triggerCamFlash() {
    if (!camBtn || reduce) return;
    if (camTimer) clearTimeout(camTimer);
    camBtn.classList.remove('is-flashing');
    void camBtn.offsetWidth;
    camBtn.classList.add('is-flashing');
    if (heroFrame) heroFrame.style.transform = 'rotate(0deg)';
    camTimer = setTimeout(function () {
      camBtn.classList.remove('is-flashing');
      if (heroFrame) heroFrame.style.transform = '';
    }, 460);
  }
  if (camBtn) {
    camBtn.addEventListener('click', triggerCamFlash);
    camBtn.addEventListener('mouseenter', triggerCamFlash);
  }

  /* 2. Explorer Ernesto: local tips you can flip through. Tap Ernesto or use the arrows; tap outside or press Escape to close.
        Used twice: next to the guides and in Good to know (the second starts on a different tip). */
  var tipsEn = [
    'Skip Griffith Observatory parking. The cheap DASH Observatory shuttle takes you to the top.',
    'Santa Monica Pier to Venice Beach is about a 30 minute walk along the beach.',
    'Parking at Ovation Hollywood is only $3 with validation.',
    'Most museums are closed on Mondays. Check the hours before you go.',
    'Try Villa\u2019s Tacos at Grand Central Market.'
  ];
  var tipsEs = [
    'Evita estacionar en el Griffith Observatory. El shuttle barato DASH Observatory te lleva hasta arriba.',
    'De Santa Monica Pier a Venice Beach son unos 30 minutos caminando por la playa.',
    'El estacionamiento en Ovation Hollywood cuesta solo $3 con validaci\u00f3n.',
    'La mayor\u00eda de los museos cierran los lunes. Revisa los horarios antes de ir.',
    'Prueba Villa\u2019s Tacos en Grand Central Market.'
  ];
  var tipList = isEs ? tipsEs : tipsEn;
  var factsEn = [
    'Angels Flight opened in 1901. It is known as the world\u2019s shortest railway.',
    'Grand Central Market opened in 1917. Today it has more than 30 restaurants.',
    'LA City Hall opened in 1928. It was the tallest building in the city for more than 30 years.',
    'The Hollywood Sign first said \u201cHollywoodland\u201d in 1923. The \u201cland\u201d was dropped in 1949.',
    'Urban Light at LACMA is made of 202 vintage street lamps.',
    'Los Angeles was founded in 1781 by 44 settlers.'
  ];
  var factsEs = [
    'Angels Flight abri\u00f3 en 1901. Se le conoce como el ferrocarril m\u00e1s corto del mundo.',
    'Grand Central Market abri\u00f3 en 1917. Hoy tiene m\u00e1s de 30 restaurantes.',
    'El City Hall de LA abri\u00f3 en 1928. Fue el edificio m\u00e1s alto de la ciudad por m\u00e1s de 30 a\u00f1os.',
    'El letrero de Hollywood dec\u00eda \u201cHollywoodland\u201d en 1923. Le quitaron \u201cland\u201d en 1949.',
    'Urban Light, en el LACMA, est\u00e1 hecho de 202 faroles antiguos.',
    'Los \u00c1ngeles se fund\u00f3 en 1781 con 44 colonos.'
  ];
  var factList = isEs ? factsEs : factsEn;
  [].forEach.call(document.querySelectorAll('.hm-ernesto-fact-wrap'), function (wrap) {
    var fbtn = wrap.querySelector('.hm-ernesto-fact-btn');
    var fb = wrap.querySelector('.hm-fact-bubble');
    if (!fbtn || !fb) return;
    var fi = 0, shown = false, hideT = null, popT = null;
    fbtn.addEventListener('click', function () {
      fb.textContent = factList[fi];
      fi = (fi + 1) % factList.length;
      fb.classList.add('is-open');
      fbtn.setAttribute('aria-expanded', 'true');
      fbtn.classList.remove('is-pop');
      void fbtn.offsetWidth;
      fbtn.classList.add('is-pop');
      clearTimeout(popT); popT = setTimeout(function () { fbtn.classList.remove('is-pop'); }, 520);
      clearTimeout(hideT);
      hideT = setTimeout(function () { fb.classList.remove('is-open'); fbtn.setAttribute('aria-expanded', 'false'); }, 3500);
    });
    document.addEventListener('click', function (e) {
      if (!wrap.contains(e.target)) { fb.classList.remove('is-open'); fbtn.setAttribute('aria-expanded', 'false'); clearTimeout(hideT); }
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { fb.classList.remove('is-open'); fbtn.setAttribute('aria-expanded', 'false'); clearTimeout(hideT); }
    });
  });
  var arrowL = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3 5 8l5 5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var arrowR = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var tipBoxes = [];
  function closeAllTips(except) {
    tipBoxes.forEach(function (b) { if (b !== except) b.close(); });
  }
  [].forEach.call(document.querySelectorAll('.hm-ernesto-guide-wrap'), function (wrap, n) {
    var btn = wrap.querySelector('.hm-ernesto-guide-btn');
    var bubble = wrap.querySelector('.hm-tip-bubble');
    if (!btn || !bubble) return;
    var idx = (n * 2) % tipList.length, hopTimer = null, hideTimer = null;
    bubble.innerHTML = '<span class="hm-tip-text" role="status" aria-live="polite"></span>' +
      '<span class="hm-tip-nav"><button type="button" class="hm-tip-btn hm-tip-prev" aria-label="' + (isEs ? 'Consejo anterior' : 'Previous tip') + '">' + arrowL + '</button>' +
      '<span class="hm-tip-count" aria-hidden="true"></span>' +
      '<button type="button" class="hm-tip-btn hm-tip-next" aria-label="' + (isEs ? 'Siguiente consejo' : 'Next tip') + '">' + arrowR + '</button></span>';
    var textEl = bubble.querySelector('.hm-tip-text');
    var countEl = bubble.querySelector('.hm-tip-count');
    function render() {
      textEl.textContent = tipList[idx];
      countEl.textContent = (idx + 1) + ' / ' + tipList.length;
    }
    function go(step) {
      idx = (idx + step + tipList.length) % tipList.length;
      render();
      armHide();
    }
    function armHide() {
      clearTimeout(hideTimer);
      hideTimer = setTimeout(close, 3500);
    }
    function open() {
      render();
      armHide();
      bubble.classList.add('is-open');
      btn.setAttribute('aria-expanded', 'true');
    }
    function close() {
      clearTimeout(hideTimer);
      bubble.classList.remove('is-open');
      btn.setAttribute('aria-expanded', 'false');
    }
    btn.addEventListener('click', function () {
      closeAllTips(box);
      if (bubble.classList.contains('is-open')) go(1); else open();
      if (!reduce) {
        if (hopTimer) clearTimeout(hopTimer);
        btn.classList.add('is-hop');
        hopTimer = setTimeout(function () { btn.classList.remove('is-hop'); }, 260);
      }
    });
    bubble.querySelector('.hm-tip-prev').addEventListener('click', function () { go(-1); });
    bubble.querySelector('.hm-tip-next').addEventListener('click', function () { go(1); });
    var box = { wrap: wrap, close: close };
    tipBoxes.push(box);
  });
  document.addEventListener('click', function (ev) {
    tipBoxes.forEach(function (b) { if (!b.wrap.contains(ev.target)) b.close(); });
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape') closeAllTips(null);
  });

  /* 3. Strict single-open FAQ: question 1 open on load; opening one closes the others; tapping the open one closes it */
  var faqItems = document.querySelectorAll('.hm-faq-item');
  function setItem(item, open) {
    var trigger = item.querySelector('.hm-faq-trigger');
    var panel = item.querySelector('.hm-faq-panel');
    item.classList.toggle('is-open', open);
    if (trigger) trigger.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (panel) { if (open) panel.removeAttribute('inert'); else panel.setAttribute('inert', ''); }
  }
  [].forEach.call(faqItems, function (item, idx) {
    var trigger = item.querySelector('.hm-faq-trigger');
    if (!trigger) return;
    setItem(item, idx === 0);
    trigger.addEventListener('click', function () {
      var wasOpen = item.classList.contains('is-open');
      [].forEach.call(faqItems, function (other) { setItem(other, false); });
      if (!wasOpen) setItem(item, true);
    });
  });
})();
} catch (e) { console.error('[home-sunlit] ernesto/faq', e); }
