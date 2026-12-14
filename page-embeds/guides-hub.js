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
  var FEATURED = 'la-tourist', PAGE = 12;
  var T = ES ? { places: function (n) { return n + (n === 1 ? ' lugar' : ' lugares'); }, cue: 'Explorar guía', by: 'Por ', more: 'Ver más guías',
      cats: { 'start-here': 'Lo esencial de LA', food: 'Comida', 'areas-coast': 'Playas y parques', 'local-picks': 'Favoritos de Marlon' }, mapAlt: 'Mapa con los lugares de la guía' }
    : { places: function (n) { return n + (n === 1 ? ' place' : ' places'); }, cue: 'Explore guide', by: 'By ', more: 'Show more guides',
      cats: { 'start-here': 'LA Essentials', food: 'Food', 'areas-coast': 'Beaches and parks', 'local-picks': "Marlon's picks" }, mapAlt: 'Map of the places in this guide' };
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

  /* Dec 14: pills on top, full-width title, tagline, then credit + "Explore guide ->" on the bottom line */
  var ARR = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  function card(g) {
    return '<a class="mwg-card" data-cat="' + esc(g.cat) + '" data-g="' + esc(g.id) + '" href="' + HUB + esc(g.slug) + '">' +
      '<span class="mwg-card-top"><span class="mwg-pill">' + esc(T.cats[g.cat] || T.cats['local-picks']) + '</span><span class="mwg-pill is-count">' + esc(T.places(g.locs.length)) + '</span></span>' +
      '<span class="mwg-card-nm">' + esc(g.name) + '</span>' +
      '<span class="mwg-card-tg">' + esc(g.tag) + '</span>' +
      '<span class="mwg-card-foot">' + (g.by ? '<span class="mwg-card-by">' + esc(T.by + g.by) + '</span>' : '') +
      '<span class="mwg-card-cue">' + esc(T.cue) + ' ' + ARR + '</span></span></a>';
  }

  var grid = root.querySelector('.mwg-grid'), moreWrap = root.querySelector('.mwg-more'), empty = root.querySelector('.mwg-empty');
  var filter = 'all', expanded = false;
  if (grid && guides.length) {
    grid.innerHTML = guides.filter(function (g) { return g.id !== FEATURED; }).map(card).join('');
  }
  function apply() {
    if (!grid) return;
    var cards = [].slice.call(grid.querySelectorAll('.mwg-card')), shown = 0, match = 0;
    cards.forEach(function (c) {
      var ok = filter === 'all' || c.getAttribute('data-cat') === filter;
      if (ok) match++;
      var vis = ok && (filter !== 'all' || expanded || match <= PAGE);
      c.hidden = !vis; if (vis) shown++;
    });
    if (moreWrap) moreWrap.hidden = !(filter === 'all' && !expanded && match > PAGE);
    if (empty) empty.hidden = match > 0;
  }
  root.querySelectorAll('.mwg-filter').forEach(function (b) {
    b.addEventListener('click', function () {
      filter = b.getAttribute('data-f');
      root.querySelectorAll('.mwg-filter').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      apply();
    });
  });
  if (moreWrap) { var mb = moreWrap.querySelector('button'); if (mb) mb.addEventListener('click', function () { expanded = true; apply(); }); }
  apply();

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
    LABELS.forEach(function (l) { var p = P([l[0], l[1]]), txt = ES ? l[3] : l[2], hw = txt.length * 3.9 + 4;
      if (p[0] - hw < 4 || p[0] + hw > W - 4 || p[1] < 14 || p[1] > H - 8) return;
      if (nodes.some(function (n) { return Math.abs(n.x - p[0]) < hw + R && n.y > p[1] - 12 - R && n.y < p[1] + 4 + R; })) return;
      o += '<text x="' + p[0].toFixed(0) + '" y="' + p[1].toFixed(0) + '" text-anchor="middle" font-family="Fredoka, sans-serif" font-weight="600" font-size="14" fill="' + (l[4] ? '#2A6C8A' : '#3A4148') + '" stroke="#F6EFE4" stroke-width="4" paint-order="stroke">' + esc(txt) + '</text>';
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
