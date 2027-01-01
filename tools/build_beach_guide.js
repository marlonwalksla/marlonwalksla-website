// Prints the two guides to PDF and the two 9:16 pictures. node build_beach_guide.js <workdir> <outdir>
const {chromium} = require('playwright'), [,, w, o] = process.argv;
const N = {en: 'santa-monica-venice-guide-en', es: 'guia-santa-monica-venice-es'};
(async () => { const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1920}});
for (const l in N) {
  await p.goto(`file://${w}/guide-${l}.html`, {waitUntil: 'networkidle'}); await p.evaluate(() => document.fonts.ready);
  const bad = await p.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.src).concat([...document.querySelectorAll('.pg')].filter(s => [...s.children].some(c => !c.classList.contains('ft') && c.offsetTop + c.offsetHeight > 1272)).map((s, i) => 'overflow'), [...document.querySelectorAll('.s div+div')].filter(d => d.scrollHeight > d.clientHeight + 1).map(d => 'tall ' + d.innerText)));
  console.log(l, bad.length ? bad : 'fits');
  await p.pdf({path: `${o}/${N[l]}.pdf`, width: '1080px', height: '1350px', printBackground: true, preferCSSPageSize: true, tagged: true});
  await p.goto(`file://${w}/story-${l}.html`); await p.evaluate(() => document.fonts.ready); await p.screenshot({path: `${o}/${N[l]}-9x16.png`});
} await b.close(); })();
