// Prints page 1 for paper (letter) and says if anything spills out of its box. node build_beach_print.js <workdir> <outdir>
const {chromium} = require('playwright'), [,, w, o] = process.argv;
const N = {en: 'santa-monica-venice-print-page-1-en', es: 'santa-monica-venice-imprimir-pagina-1-es'};
(async () => { const b = await chromium.launch(), p = await b.newPage({viewport: {width: 816, height: 1056}});
for (const l in N) {
  await p.goto(`file://${w}/print-${l}.html`, {waitUntil: 'networkidle'}); await p.evaluate(() => document.fonts.ready);
  console.log(l, await p.evaluate(() => { const B = e => e.getBoundingClientRect(), f = B(document.querySelector('.fr')), out = [];
    for (const e of document.querySelectorAll('.hd,.st,.l,.r,.in,.k,.in>div,.bd,.a>div,.pk li,td')) if (e.scrollHeight > e.clientHeight + 1 || e.scrollWidth > e.clientWidth + 1) out.push(`${e.className || e.tagName} ${e.scrollWidth - e.clientWidth}x${e.scrollHeight - e.clientHeight}`);
    for (const e of document.querySelectorAll('.fr *')) { const r = B(e); if (!e.closest('svg') && r.width && (r.right > f.right + .5 || r.bottom > f.bottom + .5)) out.push('outside ' + (e.className || e.tagName) + Math.round(r.bottom - f.bottom)); }
    const kids = [...document.querySelectorAll('.st > *')].map(e => B(e)), bad = [...document.images].filter(i => !i.naturalWidth).length;
    const inn = B(document.querySelector('.in')); return {out: out.slice(0, 12), missing: bad, margins: [f.left, f.top, 816 - f.right, 1056 - f.bottom].map(x => (x / 96).toFixed(2)), stripGap: kids.slice(1).map((k, i) => Math.round(k.left - kids[i].right)), panel: Math.round(inn.height), transit: Math.round(inn.bottom - B(document.querySelector('.ve')).bottom), titleGap: Math.round(B(document.querySelector('.ct')).left - (() => { const r = document.createRange(); r.selectNodeContents(document.querySelector('h1')); return B(r).right; })())}; }));
  await p.pdf({path: `${o}/${N[l]}.pdf`, preferCSSPageSize: true, printBackground: true, tagged: true});
} await b.close(); })();
