/* LA Guides overview (/guides, /guias), Sunlit redesign Dec 13, 2026. Look: guides-hub.css.
   The embed already holds the whole page as server HTML (built by tools/build_guides_hub_v2.py), so crawlers read every guide.
   This script: 1) rebuilds the directory from the hidden CMS list (.mwg-cg items, one per guide) so a new guide shows up with no code change,
   2) draws the featured guide's small map, 3) runs the category filter and "Show more", 4) Ernesto tap hop. Nothing runs while idle.
   Generated from guides-hub.src.js by tools/build_guides_hub_v2.py (the map outline data is copied in from guides-page.js). */
(function () {
  'use strict';
  var root = document.getElementById('mwg');
  if (!root || root.getAttribute('data-ready')) return;
  root.setAttribute('data-ready', '1');
  var ES = root.getAttribute('data-lang') === 'es';
  var HUB = ES ? '/guias/' : '/guides/';
  var FEATURED = 'la-tourist', CATS = ['start-here', 'food', 'areas-coast', 'local-picks'];
  var ICONS = {"downtown-classic": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M12 21s-6-5.6-6-11a6 6 0 0 1 12 0c0 5.4-6 11-6 11z\"/><circle cx=\"12\" cy=\"10\" r=\"2.2\"/></svg>", "downtown-la": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3 21h18M5 21V11h4v10M9 21V5h6v16M15 21V9h4v12\"/></svg>", "hollywood": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z\"/></svg>", "free-la": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3.5 7.5h17v3a1.8 1.8 0 0 0 0 3.6v3h-17v-3a1.8 1.8 0 0 0 0-3.6z\"/><path d=\"M14.5 7.5v9.6\" stroke-dasharray=\"1.6 2.2\"/></svg>", "la-tourist": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3 6.5l6-2.2 6 2.2 6-2.2v13.2l-6 2.2-6-2.2-6 2.2z\"/><path d=\"M9 4.3v13.2M15 6.5v13.2\"/></svg>", "la-tacos": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3 17.5a9 9 0 0 1 18 0z\"/><path d=\"M7 13.5c1-1.2 2 .8 3-.4s2-1.2 3 0 2 1.2 3-.2\"/></svg>", "alex-top-100": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M7 3v18M4.5 3v5a2.5 2.5 0 0 0 5 0V3M17.5 21V3c-2.2 1.2-3.5 4-3.5 7.5v2.5h3.5\"/></svg>", "beaches-and-coast": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M3 9.5c2-1.8 4-1.8 6 0s4 1.8 6 0 4-1.8 6 0M3 15.5c2-1.8 4-1.8 6 0s4 1.8 6 0 4-1.8 6 0\"/></svg>", "film-and-tv": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 10h16v10H4z\"/><path d=\"M4 10l1.4-4.6 14.2 0L20 10M9.5 5.4L8 10M15 5.4L13.5 10\"/></svg>", "photo-spots": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M4 8h3.2l1.8-2.6h6l1.8 2.6H20v11H4z\"/><circle cx=\"12\" cy=\"13.2\" r=\"3.4\"/></svg>", "latino-la": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><circle cx=\"12\" cy=\"12\" r=\"3.8\"/><path d=\"M12 2.5v2.8M12 18.7v2.8M2.5 12h2.8M18.7 12h2.8M5.3 5.3l2 2M16.7 16.7l2 2M5.3 18.7l2-2M16.7 7.3l2-2\"/></svg>", "music": "<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\" aria-hidden=\"true\"><path d=\"M9 18V5.5l11-2V16\"/><circle cx=\"6.5\" cy=\"18\" r=\"2.6\"/><circle cx=\"17.5\" cy=\"16\" r=\"2.6\"/></svg>"}, CAT_ICON = {"start-here": "downtown-classic", "food": "alex-top-100", "areas-coast": "beaches-and-coast", "local-picks": "photo-spots"};
  var T = ES ? { places: function (n) { return n + (n === 1 ? ' lugar' : ' lugares'); }, cue: 'Explorar guía', by: 'Por ', more: 'Ver más guías',
      cats: { 'start-here': 'Lo esencial de LA', food: 'Comida', 'areas-coast': 'Playas y parques', 'local-picks': 'Favoritos de Marlon' },
      subs: { 'start-here': 'Barrios clave, lugares famosos y planes gratis', food: 'Tacos y favoritos locales', 'areas-coast': 'Playas, parques y caminatas', 'local-picks': 'Cultura, cine, música y fotos' }, mapAlt: 'Mapa con los lugares de la guía' }
    : { places: function (n) { return n + (n === 1 ? ' place' : ' places'); }, cue: 'Explore guide', by: 'By ', more: 'Show more guides',
      cats: { 'start-here': 'LA Essentials', food: 'Food', 'areas-coast': 'Beaches and parks', 'local-picks': "Marlon's picks" },
      subs: { 'start-here': 'Core neighborhoods, landmarks, and free picks', food: 'Tacos and local favorites', 'areas-coast': 'Beaches, parks, and scenic walks', 'local-picks': 'Culture, film, music, and photo spots' }, mapAlt: 'Map of the places in this guide' };
  var CHEV = '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M6 3l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function rows(t) { return (t || '').split('\n').map(function (r) { return r.trim(); }).filter(Boolean); }

  /* ---------- guides from the hidden CMS list ---------- */
  var guides = [].slice.call(document.querySelectorAll('.mwg-cg[data-gid]')).map(function (el) {
    var at = function (k) { return (el.getAttribute('data-' + k) || '').trim(); };
    var locs = rows(at('locs')).map(function (r) { var p = r.split('|'), c = (p[2] || '').split(',').map(parseFloat); return { id: p[0], c: c.length === 2 && isFinite(c[0]) && isFinite(c[1]) ? [c[1], c[0]] : null }; });
    var cr = at('credit').replace(/^(List by|Lista de|Lista por)\s+/i, '');
    return { id: at('gid'), slug: at('slug'), name: at('gname'), tag: at('tagline'), order: +at('order') || 99, cat: at('cat') || 'local-picks', by: cr, locs: locs };
  }).filter(function (g) { return g.id && g.slug; });
  guides.sort(function (a, b) { return a.order - b.order; });

  /* Dec 14 (shelves): icon + count on top, title and tagline, then credit + "Explore guide ->". One shelf per category, fixed order. */
  var ARR = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  function icon(g) { return ICONS[g.id] || ICONS[CAT_ICON[g.cat] || 'photo-spots']; }
  function card(g) {
    return '<a class="mwg-card" data-cat="' + esc(g.cat) + '" data-g="' + esc(g.id) + '" href="' + HUB + esc(g.slug) + '">' +
      '<span class="mwg-card-top"><span class="mwg-ic">' + icon(g) + '</span><span class="mwg-pill is-count">' + esc(T.places(g.locs.length)) + '</span></span>' +
      '<span class="mwg-card-main"><span class="mwg-card-nm">' + esc(g.name) + '</span><span class="mwg-card-tg">' + esc(g.tag) + '</span></span>' +
      '<span class="mwg-card-foot">' + (g.by ? '<span class="mwg-card-by">' + esc(T.by + g.by) + '</span>' : '') +
      '<span class="mwg-card-cue">' + esc(T.cue) + ' ' + ARR + '</span></span></a>';
  }
  var box = root.querySelector('.mwg-shelves');
  if (box && guides.length) {
    var keys = CATS.slice();
    guides.forEach(function (g) { if (keys.indexOf(g.cat) < 0) keys.push(g.cat); });
    box.innerHTML = keys.map(function (k) {
      var mine = guides.filter(function (g) { return g.cat === k; });
      if (!mine.length) return '';
      return '<div class="mwg-shelf" data-cat="' + esc(k) + '" data-n="' + mine.length + '"><div class="mwg-shelf-h"><h3 class="mwg-sh">' + esc(T.cats[k] || k) + '</h3>' +
        '<p class="mwg-sh-sub">' + esc(T.subs[k] || '') + '</p></div><div class="mwg-grid">' + mine.map(card).join('') + '</div></div>';
    }).join('');
  }
  root.querySelectorAll('.mwg-filter').forEach(function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-f');
      root.querySelectorAll('.mwg-filter').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      root.querySelectorAll('.mwg-shelf').forEach(function (sh) { sh.hidden = !(f === 'all' || sh.getAttribute('data-cat') === f); });
    });
  });

  /* ---------- featured map ---------- */
  var COAST = [[-118.80, 34.03], [-118.68, 34.035], [-118.60, 34.04], [-118.54, 34.036], [-118.52, 34.03], [-118.498, 34.008], [-118.482, 33.99], [-118.47, 33.978], [-118.455, 33.965], [-118.445, 33.955], [-118.43, 33.92], [-118.41, 33.885], [-118.395, 33.84], [-118.40, 33.78]];
  var HILLS = [[-118.80, 34.20], [-118.80, 34.06], [-118.62, 34.06], [-118.54, 34.055], [-118.49, 34.072], [-118.45, 34.088], [-118.40, 34.095], [-118.365, 34.103], [-118.33, 34.108], [-118.30, 34.112], [-118.275, 34.12], [-118.26, 34.135], [-118.25, 34.20]];
  var ROADS = [
    [[-118.49, 34.017], [-118.44, 34.03], [-118.37, 34.036], [-118.30, 34.036], [-118.26, 34.036], [-118.22, 34.05], [-118.10, 34.07]],
    [[-118.235, 34.055], [-118.27, 34.067], [-118.30, 34.085], [-118.33, 34.10], [-118.34, 34.12], [-118.37, 34.145], [-118.40, 34.16]],
    [[-118.39, 33.90], [-118.40, 33.98], [-118.43, 34.02], [-118.45, 34.06], [-118.475, 34.10], [-118.48, 34.16]],
    [[-118.248, 34.052], [-118.27, 34.00], [-118.28, 33.92]],
    [[-118.50, 34.07], [-118.44, 34.075], [-118.40, 34.082], [-118.36, 34.09], [-118.32, 34.098], [-118.28, 34.09], [-118.25, 34.075]]
  ];
  var LABELS = [[-118.62, 33.98, 'Pacific Ocean', 'Océano Pacífico', 1], [-118.49, 34.022, 'Santa Monica', 'Santa Mónica'], [-118.465, 33.99, 'Venice', 'Venice'],
    [-118.40, 34.07, 'Beverly Hills', 'Beverly Hills'], [-118.33, 34.093, 'Hollywood', 'Hollywood'], [-118.245, 34.045, 'Downtown LA', 'Centro de LA']];
  function mapSvg(g, W, H) {
    var pts = g.locs.filter(function (s) { return s.c; });
    if (!pts.length) return '';
    var lat0 = 34.05, kx = Math.cos(lat0 * Math.PI / 180);
    var xs = pts.map(function (s) { return s.c[0] * kx; }), ys = pts.map(function (s) { return s.c[1]; });
    var x0 = Math.min.apply(0, xs), x1 = Math.max.apply(0, xs), y0 = Math.min.apply(0, ys), y1 = Math.max.apply(0, ys);
    var w = Math.max(x1 - x0, 0.02), h = Math.max(y1 - y0, 0.012), pad = 0.16;
    x0 -= w * pad; x1 += w * pad; y0 -= h * pad * 1.4; y1 += h * pad * 1.4; w = x1 - x0; h = y1 - y0;
    if (w / h > W / H) { var nh = w * H / W; y0 -= (nh - h) / 2; h = nh; } else { var nw = h * W / H; x0 -= (nw - w) / 2; w = nw; }
    var sc = W / w;
    function P(c) { return [(c[0] * kx - x0) * sc, (y0 + h - c[1]) * sc]; }
    function path(a, close) { return a.map(function (c, i) { var p = P(c); return (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1); }).join(' ') + (close ? 'Z' : ''); }
    var o = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="' + esc(T.mapAlt) + '" xmlns="http://www.w3.org/2000/svg">';
    o += '<defs><pattern id="mwgGridF" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="#EDE5D3" stroke-width="1.2"/></pattern></defs>';
    o += '<rect width="' + W + '" height="' + H + '" fill="#F6EFE4"/><rect width="' + W + '" height="' + H + '" fill="url(#mwgGridF)"/>';
    o += '<path d="' + path(HILLS, true) + '" fill="#DFF0E3"/>';
    o += '<path d="' + path([[-119.5, 34.5]].concat(COAST).concat([[-119.5, 33.5]]), true) + '" fill="#DDF0F9"/><path d="' + path(COAST) + '" fill="none" stroke="#F6E3B5" stroke-width="8" stroke-linejoin="round"/>';
    ROADS.forEach(function (r) { o += '<path d="' + path(r) + '" fill="none" stroke="rgba(29,36,43,.14)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'; });
    var R = 17, nodes = pts.map(function (s, i) { var p = P(s.c); return { n: i + 1, x: p[0], y: p[1] }; });
    for (var it = 0; it < 120; it++) {
      for (var i = 0; i < nodes.length; i++) for (var j = i + 1; j < nodes.length; j++) {
        var a = nodes[i], b = nodes[j], dx = b.x - a.x, dy = b.y - a.y, d = Math.sqrt(dx * dx + dy * dy) || 0.01, min = R * 2 + 3;
        if (d < min) { var m = (min - d) / 2, ux = dx / d, uy = dy / d; a.x -= ux * m; a.y -= uy * m; b.x += ux * m; b.y += uy * m; }
      }
      nodes.forEach(function (n) { n.x = Math.max(R + 2, Math.min(W - R - 2, n.x)); n.y = Math.max(R + 2, Math.min(H - R - 2, n.y)); });
    }
    /* Dec 14: the four area names always show (nudged off the pins) so the 12 pins make sense; the ocean label only when it fits */
    LABELS.forEach(function (l) {
      var p = P([l[0], l[1]]), txt = ES ? l[3] : l[2], hw = txt.length * 4.3 + 6, sea = !!l[4];
      var area = ['Hollywood', 'Beverly Hills', 'Santa Monica', 'Downtown LA'].indexOf(l[2]) >= 0;
      if (!area && !sea) return;
      function hit(x, y) { return x - hw < 4 || x + hw > W - 4 || y < 18 || y > H - 8 || nodes.some(function (n) { return Math.abs(n.x - x) < hw + R - 2 && n.y > y - 14 - R && n.y < y + 5 + R; }); }
      var tries = [[0, 0], [0, -30], [0, 30], [0, -52], [0, 52], [-46, 0], [46, 0], [-46, -30], [46, -30], [-46, 30], [46, 30]], pick = null;
      for (var k = 0; k < tries.length && !pick; k++) { var x = p[0] + tries[k][0], y = p[1] + tries[k][1]; if (!hit(x, y)) pick = [x, y]; }
      if (!pick) { if (!area) return; pick = [Math.max(hw + 4, Math.min(W - hw - 4, p[0])), Math.max(20, Math.min(H - 10, p[1]))]; }
      o += '<text x="' + pick[0].toFixed(0) + '" y="' + pick[1].toFixed(0) + '" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="600" font-size="' + (sea ? 14 : 16) + '" fill="' + (sea ? '#2A6C8A' : '#1D242B') + '" stroke="#FFFDF8" stroke-width="5" stroke-linejoin="round" paint-order="stroke">' + esc(txt) + '</text>';
    });
    nodes.forEach(function (n) {
      o += '<g><circle cx="' + n.x.toFixed(1) + '" cy="' + n.y.toFixed(1) + '" r="' + R + '" fill="#3A86A8" stroke="#FFFFFF" stroke-width="2.5"/>' +
        '<text x="' + n.x.toFixed(1) + '" y="' + (n.y + R * 0.4).toFixed(1) + '" text-anchor="middle" font-family="Lilita One, sans-serif" font-size="' + Math.round(R * 1.05) + '" fill="#FFFFFF">' + n.n + '</text></g>';
    });
    return o + '</svg>';
  }
  var fm = root.querySelector('.mwg-map'), fg = guides.filter(function (g) { return g.id === FEATURED; })[0];
  if (fm && fg) { try { fm.innerHTML = mapSvg(fg, 600, 400); } catch (e) { console.error('[guides] map', e); } }

  /* ---------- Ernesto: one short hop on tap, nothing while idle ---------- */
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.querySelectorAll('.mwg-ern').forEach(function (b) {
    b.addEventListener('click', function () { if (still) return; b.classList.add('hop'); setTimeout(function () { b.classList.remove('hop'); }, 260); });
  });

  /* ---------- analytics ---------- */
  root.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-g]');
    if (a && typeof window.gtag === 'function') window.gtag('event', 'guides_hub_click', { guide: a.getAttribute('data-g') });
  });
})();
