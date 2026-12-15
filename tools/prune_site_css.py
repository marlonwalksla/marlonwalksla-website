# Coverage step for sunlit-base.css (Dec 15, 2026): loads every test page (list in /tmp/urls.txt, from the sitemap plus QR and group pages) at 390 and 1280
# and records which site.css selectors match an element. sunlit-base.css keeps only those rules (plus the fonts).
import tinycss2, json, re, sys
from playwright.sync_api import sync_playwright
css=open('/home/claude/marlonwalksla-website/site.css').read()
rules=tinycss2.parse_stylesheet(css, skip_comments=True, skip_whitespace=True)
sels=set()
def collect(rs):
    for r in rs:
        if r.type=='qualified-rule':
            for s in tinycss2.serialize(r.prelude).split(','):
                sels.add(s.strip())
        elif r.type=='at-rule' and r.lower_at_keyword in ('media','supports') and r.content:
            collect(tinycss2.parse_rule_list(r.content, skip_comments=True, skip_whitespace=True))
collect(rules)
def clean(s):
    s=re.sub(r'::?(before|after|placeholder|marker|selection|-webkit-[a-z-]+|-moz-[a-z-]+)','',s)
    s=re.sub(r':(hover|focus|focus-visible|focus-within|active|visited|checked|disabled|first-child|last-child|nth-child\([^)]*\)|nth-of-type\([^)]*\)|not\([^)]*\)|only-child|empty)','',s)
    return s.strip() or '*'
sels=sorted(sels); cl={s:clean(s) for s in sels}
used=set(); urls=[u.strip() for u in open('/tmp/urls.txt') if u.strip()]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w in (390,1280):
        pg=b.new_page(viewport={'width':w,'height':900})
        for u in urls:
            try:
                pg.goto(u, wait_until='load', timeout=45000); pg.wait_for_timeout(1200)
                hits=pg.evaluate("""(L)=>L.filter(s=>{try{return !!document.querySelector(s)}catch(e){return true}})""", [cl[s] for s in sels if s not in used])
                hs=set(hits); used |= {s for s in sels if cl[s] in hs}
            except Exception as e: print('ERR',u,e, file=sys.stderr)
        pg.close()
    b.close()
json.dump({'all':sels,'used':sorted(used)},open('/tmp/cov/used.json','w'),indent=0)
print(len(sels), len(used))
