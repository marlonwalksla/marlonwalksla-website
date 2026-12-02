/* Home and /es hero: ink stamps, slider and form helpers. Built by tools/make_home_draft.py. Do not edit by hand. */
(function(){var S={"en": "", "es": ""};var b=document.querySelector('.mwh .mwh-stamps');if(b&&!b.firstChild){var l=(document.querySelector('.mwh')||{}).lang==='es'?'es':'en';b.innerHTML=S[l];}})();
;
/* Oct 17, 2026 (Marlon): Ernesto stands on the LEFT of the send button of each inquiry form: he takes you there.
   The forms are native Webflow forms, so the button is wrapped here instead of being edited in the Designer. */
(function () {
  var ERN = "https://cdn.prod.website-files.com/6a050f29c558b4d909196aad/6ae436f5cb91c1dbb4ea1298_Tour%20Guide%20541%20x%20800.avif";
  function wrap() {
    document.querySelectorAll(".mw-form-card .mw-form-submit").forEach(function (b) {
      if (b.parentNode.classList.contains("pc-cta")) return;
      var w = document.createElement("div"); w.className = "pc-cta";
      b.parentNode.insertBefore(w, b);
      var i = document.createElement("img"); i.className = "pc-cta-ern"; i.src = ERN; i.alt = ""; i.setAttribute("aria-hidden", "true"); i.loading = "lazy";
      w.appendChild(i); w.appendChild(b);
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", wrap); else wrap();
})();
;
(function () {
  var car = document.querySelector(".mwh-car"); if (!car) return;
  var slides = [].slice.call(car.querySelectorAll(".mwh-slide")), dots = [].slice.call(document.querySelectorAll(".mwh-dots i")), hls = [].slice.call(document.querySelectorAll(".mwh-hl"));
  var i = 0, timer = null, stopped = false;
  function show(n) {
    i = (n + slides.length) % slides.length;
    slides.forEach(function (s, k) { var on = k === i; s.classList.toggle("is-on", on); s.setAttribute("aria-hidden", on ? "false" : "true"); [].forEach.call(s.querySelectorAll("a"), function (a) { a.tabIndex = on ? 0 : -1; }); });
    dots.forEach(function (d, k) { d.classList.toggle("on", k === i); });
    hls.forEach(function (b, k) { b.classList.toggle("is-on", k === i); b.setAttribute("aria-pressed", k === i ? "true" : "false"); });
  }
  function stop() { stopped = true; if (timer) { clearInterval(timer); timer = null; } }
  function user(n) { stop(); show(n); }
  hls.forEach(function (b) { b.addEventListener("click", function () { user(+b.getAttribute("data-i")); }); });
  show(0);
  car.querySelector(".mwh-prev").addEventListener("click", function () { user(i - 1); });
  car.querySelector(".mwh-next").addEventListener("click", function () { user(i + 1); });
  var x0 = null; car.addEventListener("touchstart", function (e) { x0 = e.touches[0].clientX; stop(); }, { passive: true });
  car.addEventListener("touchend", function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) show(i + (dx < 0 ? 1 : -1)); x0 = null; });
  ["mouseenter", "focusin"].forEach(function (ev) { document.querySelector(".mwh").addEventListener(ev, stop); });
  // slow autoplay (7s) until anyone hovers, touches or focuses; never with reduced motion
  if (!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches)) {
    timer = setInterval(function () { if (!document.hidden && !stopped) show(i + 1); }, 7000);
  }
})();
;
(function () {
  var car = document.querySelector(".mwh-car"); if (!car) return;
  car.addEventListener("click", function (e) {
    var a = e.target.closest(".mwh-slide:not(.is-on) .mwh-photo"); if (!a) return;
    e.preventDefault();
    var slides = [].slice.call(car.querySelectorAll(".mwh-slide")), k = slides.indexOf(a.closest(".mwh-slide"));
    var pill = document.querySelector('.mwh-hl[data-i="' + k + '"]');
    if (pill) pill.click(); else { var n = car.querySelector(".mwh-next"); if (n) n.click(); }
  }, true);
})();
