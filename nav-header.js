/* ==============================================================================
 * FILE: nav-header.js
 * CATEGORY: MarlonWalksLA Website - Mobile Navigation Menu Toggle
 * ============================================================================== */

// Dec 27, 2026: the tour start QR code opens the First Time in LA guide in the phone's language. The code points to
// /guides/la-tourist?utm_source=qr&utm_medium=start; Spanish phones move on to the Spanish guide. Only scans of that code
// (utm_source=qr and utm_medium=start) are moved, so other visitors, Google and the EN | ES switch are never redirected.
(function () {
  try {
    var q = new URLSearchParams(location.search);
    if (q.get('utm_source') !== 'qr' || q.get('utm_medium') !== 'start') return;
    if (location.pathname.replace(/\/+$/, '') !== '/guides/la-tourist') return;
    if (/^es\b/i.test(navigator.language || '')) location.replace('/guias/turista-en-la' + location.search + location.hash);
  } catch (e) {}
})();

// Oct 26, 2026: mark the live domain so tour-pages.css can hide draft marks there (test site keeps them).
try { if (/^(www\.)?marlonwalksla\.com$/i.test(location.hostname)) document.documentElement.classList.add('mw-live'); } catch (e) {}

// Oct 26, 2026: the Private page is now /private-tour-los-angeles. Webflow's footer and the About page still link the older
// addresses (/private-tours and /private-tours-los-angeles), so point them at the new one on every page.
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('a[href]').forEach((a) => {
    const h = a.getAttribute('href');
    const m = h.match(/^((?:https?:\/\/(?:www\.)?marlonwalksla\.com)?)\/private-tours(?:-los-angeles)?(\/?(?:[?#].*)?)$/i);
    if (m) a.setAttribute('href', m[1] + '/private-tour-los-angeles' + m[2]);
  });
});

document.addEventListener('DOMContentLoaded', () => {
  const mobileToggle = document.querySelector('.mobile-toggle');
  const navCollapse = document.querySelector('.nav-collapse-area');

  if (mobileToggle && navCollapse) {
    mobileToggle.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      navCollapse.classList.toggle('active');
      mobileToggle.classList.toggle('active');
    });

    // Close menu when tapping outside
    document.addEventListener('click', (e) => {
      if (!mobileToggle.contains(e.target) && !navCollapse.contains(e.target)) {
        navCollapse.classList.remove('active');
        mobileToggle.classList.remove('active');
      }
    });
  }
});

// Nov 3, 2026: passports in the header and footer, and the EN | ES switch on the two passport pages.
// Nov 28, 2026: the guides live at /guides (ES /guias). /passports, /pasaportes, /stamps, /sellos are gone, so their
// EN | ES switches are removed; the footer Guides link now goes to /guides. The header has its own LA Guides item.
// ON everywhere since Nov 3, 2026 (Marlon said go). Set PP_NAV_LIVE to false to hide the passport links on marlonwalksla.com again.
(function () {
  var PP_NAV_LIVE = true;
  // Nov 4, 2026: Stamps page (/stamps, /sellos). Shown on the test site only until Marlon says OK; then set ST_NAV_LIVE to true.
  var ST_NAV_LIVE = false;
  var live = /^(www\.)?marlonwalksla\.com$/i.test(location.hostname);
  if (live && !PP_NAV_LIVE) return;
  document.addEventListener('DOMContentLoaded', function () {
    var path = (location.pathname.replace(/\/+$/, '') || '/');
    var ES = document.documentElement.lang === 'es' || /^\/guias(\/|$)/.test(path) || /^\/es(\/|$)/.test(path);
    var href = ES ? '/guias' : '/guides', label = ES ? 'Guías' : 'Guides';
    // Header: after the Maps link
    var maps = document.querySelector('.mwhd-nav a[data-k="maps"]');
    if (maps && !document.querySelector('.mwhd-nav a[data-k="passports"]')) {
      var a = document.createElement('a');
      a.className = 'mwhd-link'; a.setAttribute('data-k', 'passports'); a.href = href; a.textContent = label;
      if (path === href) a.setAttribute('aria-current', 'page');
      maps.parentNode.insertBefore(a, maps.nextSibling);
    }
    // Stamps link: after the Passports link (header) and after the Passports item (footer)
    var showSt = false && (!live || ST_NAV_LIVE), stHref = ES ? '/sellos' : '/stamps', stLabel = ES ? 'Sellos' : 'Stamps';
    if (showSt) {
      var hp = document.querySelector('.mwhd-nav a[data-k="passports"]');
      if (hp && !document.querySelector('.mwhd-nav a[data-k="stamps"]')) {
        var sa = document.createElement('a');
        sa.className = 'mwhd-link'; sa.setAttribute('data-k', 'stamps'); sa.href = stHref; sa.textContent = stLabel;
        if (path === stHref) sa.setAttribute('aria-current', 'page');
        hp.parentNode.insertBefore(sa, hp.nextSibling);
      }
    }
    // EN | ES switch on the two stamps pages (Nov 4, 2026)
    if (false) {
      var sen = document.getElementById('mwhd-en'), ses = document.getElementById('mwhd-es');
      if (sen) { sen.href = '/stamps'; if (!ES) sen.setAttribute('aria-current', 'true'); else sen.removeAttribute('aria-current'); }
      if (ses) { ses.href = '/sellos'; if (ES) ses.setAttribute('aria-current', 'true'); else ses.removeAttribute('aria-current'); }
    }
    // EN | ES switch on the two passport pages
    if (false) {
      var en = document.getElementById('mwhd-en'), es = document.getElementById('mwhd-es');
      var q = location.search.replace(/[?&]lang=[a-z]+/i, '').replace(/^&/, '?');
      if (en) { en.href = '/passports' + q; if (!ES) en.setAttribute('aria-current', 'true'); else en.removeAttribute('aria-current'); }
      if (es) { es.href = '/pasaportes' + q; if (ES) es.setAttribute('aria-current', 'true'); else es.removeAttribute('aria-current'); }
    }
    // Footer: after the Maps link in the footer
    var fm = Array.prototype.filter.call(document.querySelectorAll('a[href="/maps"], a[href="/mapa-los-angeles"]'), function (x) { return !x.closest('.mwhd'); })[0];
    [].forEach.call(document.querySelectorAll('a[data-pp-foot]'), function (x) { x.remove(); });
    if (fm) {
      var f = fm.cloneNode(false);
      f.setAttribute('data-pp-foot', '1'); f.href = href; f.textContent = label;
      // Own list item: another script copies the Maps item to make LA History, and would copy the link with it.
      var li = fm.parentNode;
      if (li && li.tagName === 'LI' && li.parentNode) {
        var nli = li.cloneNode(false); nli.appendChild(f); li.parentNode.insertBefore(nli, li.nextSibling);
      } else fm.parentNode.insertBefore(f, fm.nextSibling);
    }
    [].forEach.call(document.querySelectorAll('a[data-st-foot]'), function (x) { x.parentNode && x.parentNode.tagName === 'LI' ? x.parentNode.remove() : x.remove(); });
    var fp = document.querySelector('a[data-pp-foot]');
    if (showSt && fp) {
      var g = fp.cloneNode(false); g.removeAttribute('data-pp-foot'); g.setAttribute('data-st-foot', '1'); g.href = stHref; g.textContent = stLabel;
      var fli = fp.parentNode;
      if (fli && fli.tagName === 'LI' && fli.parentNode) { var sli = fli.cloneNode(false); sli.appendChild(g); fli.parentNode.insertBefore(sli, fli.nextSibling); }
      else fp.parentNode.insertBefore(g, fp.nextSibling);
    }
  });
})();
