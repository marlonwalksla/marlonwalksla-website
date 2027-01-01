// Prints the two guides to PDF and the two 9:16 pictures. node build_beach_guide.js <workdir> <outdir>
const {chromium} = require('playwright'), [,, w, o] = process.argv;
const N = {en: 'santa-monica-venice-guide-en', es: 'guia-santa-monica-venice-es', 'en-path': 'santa-monica-venice-guide-en-with-path', 'es-path': 'guia-santa-monica-venice-es-con-camino'};
(async () => { const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1920}}); p.on('console', m => console.log(m.text()));
for (const l in N) {
  await p.goto(`file://${w}/guide-${l}.html`, {waitUntil: 'networkidle'}); await p.evaluate(() => document.fonts.ready);
  const bad = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src).concat([...document.querySelectorAll('.pg')].map(s => { const f = s.querySelector('.ft').getBoundingClientRect().top; const cs=[...s.querySelectorAll('.two > div')].map(e => Math.round([...e.children].pop().getBoundingClientRect().bottom - s.getBoundingClientRect().top)); console.log(cs); const b = Math.max(...[...s.querySelectorAll('.lp,.pick,.cta,.mp')].map(e => e.getBoundingClientRect().bottom)); console.log(f - b); return `space ${Math.round(f - b)}`; })));
  console.log(l, bad);
  await p.pdf({path: `${o}/${N[l]}.pdf`, width: '8.5in', height: '11in', scale: 816 / 1080, printBackground: true, tagged: true});
  await p.goto(`file://${w}/story-${l}.html`); await p.evaluate(() => document.fonts.ready); await p.screenshot({path: `${o}/${N[l]}-9x16.png`}); console.log('story', await p.evaluate(() => [...document.querySelectorAll('.col > *,.f')].map(e => e.className + ' ' + Math.round(e.getBoundingClientRect().top) + '-' + Math.round(e.getBoundingClientRect().bottom)).join(' | ') + ' x ' + [...document.querySelectorAll('.c')].map(e => e.scrollHeight - e.clientHeight)));
} await b.close(); })();
