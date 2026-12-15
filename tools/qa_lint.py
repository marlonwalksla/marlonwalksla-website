#!/usr/bin/env python3
"""MarlonWalksLA QA linter. Free to run: no AI, no API keys, Python 3 standard library only.

Checks every page in the sitemap (and, with --embeds, the HTML/JS/CSS in this repo) for:
  1. Retired or banned words in visible copy (Polaroid, Instax, stamp, passport, "Team" as a label,
     hidden history, tour gratis, Earnie, LATAM)
  2. Em dashes and emoji in copy (emoji allowed on the map pages)
  3. Images with no width/height, images below the fold with no loading="lazy",
     and any raw.githubusercontent.com address
  4. Broken internal links, broken booking/OTA links, EN/ES hreflang pairs that are missing,
     broken or not pointing back
  5. FAQ questions that are on the page but not in the FAQPage schema, or the other way round

Usage (from the repo folder):
  python3 tools/qa_lint.py                      # live site, report to qa-report.md
  python3 tools/qa_lint.py --base https://marlonwalksla.webflow.io   # test site
  python3 tools/qa_lint.py --embeds             # also scan the repo's embed files
  python3 tools/qa_lint.py --no-links           # skip link checks (faster)
Exceptions you accept go in tools/qa_allow.txt, one per line: "<page path or file>|<exact phrase>".
"""
import argparse, concurrent.futures as cf, datetime, html, json, os, re, sys, urllib.error, urllib.parse, urllib.request
from html.parser import HTMLParser

UA = 'MarlonWalksLA-QA/1.0 (+https://www.marlonwalksla.com)'
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

# ---------- rules ----------
BANNED = [
    (re.compile(r'\bpolaroids?\b', re.I), 'Polaroid (say "instant photo")'),
    (re.compile(r'\binstax\b', re.I), 'Instax (say "instant photo")'),
    (re.compile(r'\bstamp(s|ed|ing)?\b', re.I), 'stamp (say "Visited" or "sticker")'),
    (re.compile(r'\bpassports?\b', re.I), 'passport (say "LA Guides")'),
    (re.compile(r'\bpasaportes?\b', re.I), 'pasaporte (say "Guías de LA")'),
    (re.compile(r'\bhidden histor(y|ies)\b', re.I), '"hidden history"'),
    (re.compile(r'\bhistoria oculta\b', re.I), '"historia oculta"'),
    (re.compile(r'\btour gratis\b', re.I), '"tour gratis" (say "free tour")'),
    (re.compile(r'\bearnie\b', re.I), 'Earnie (always "Ernesto")'),
    (re.compile(r'\bLATAM\b'), 'LATAM (write "Latin America" / "Latinoamérica")'),
    (re.compile(r'\b5 to 35\b|\b5 a 35\b', re.I), '"5 to 35" group size (never true)'),
]
# "Team" as an offer label: capital T, used as a name (Team tour, Team building, Team page...)
TEAM_LABEL = re.compile(r'\bTeam(?=\s+(tours?|building|walking|page|offer|card|package)\b|\s*$)')
EM_DASH = re.compile('—')
SPACED_EN_DASH = re.compile(' – ')
# Pictographic emoji only. Typographic symbols such as the review stars and check marks are fine.
EMOJI = re.compile('[\U0001F000-\U0001FAFF⭐✅❌✨❤☀⚡✈☕⛱⌚⌛⏰⏳]')
SITEWIDE_SHARE = 0.4   # a finding on 40%+ of pages is reported once, under Sitewide
EMOJI_OK_PATHS = ('/maps', '/mapa-los-angeles')
OTA_HOSTS = ('cal.com', 'civitatis.com', 'guruwalk.com', 'freetour.com', 'viator.com', 'tripadvisor.com',
             'getyourguide.com', 'g.page', 'google.com/maps', 'maps.app.goo.gl', 'wa.me', 'api.whatsapp.com')
LAZY_FREE_IMAGES = 2   # the first N images on a page count as "above the fold"

# ---------- HTML parsing ----------
class Page(HTMLParser):
    SKIP = {'script', 'style', 'svg', 'template'}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.text, self.attr_text = [], [], []
        self.imgs, self.links, self.alternates, self.jsonld, self.summaries = [], [], [], [], []
        self.canonical = None; self._skip = 0; self._jsonld = None; self._summary = None; self._label = None
        self.labels = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.SKIP:
            self._skip += 1
            if tag == 'script' and (a.get('type') or '').lower() == 'application/ld+json':
                self._jsonld = []
        if tag == 'img':
            self.imgs.append(a)
        if tag == 'a' and a.get('href'):
            self.links.append(a['href'])
        if tag == 'link':
            rel = (a.get('rel') or '').lower()
            if rel == 'alternate' and a.get('hreflang'):
                self.alternates.append((a['hreflang'].lower(), a.get('href', '')))
            if rel == 'canonical':
                self.canonical = a.get('href')
        if tag == 'meta' and (a.get('name') in ('description',) or a.get('property') in ('og:title', 'og:description')):
            self.attr_text.append(('meta ' + (a.get('name') or a.get('property')), a.get('content') or ''))
        for k in ('alt', 'title', 'aria-label', 'placeholder'):
            if a.get(k) and tag != 'link':
                self.attr_text.append((f'{tag} {k}', a[k]))
        if tag == 'summary':
            self._summary = []
        if tag in ('a', 'button', 'h1', 'h2', 'h3', 'h4', 'h5', 'li', 'span', 'label'):
            self._label = []
        self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in self.SKIP and self._skip:
            self._skip -= 1
            if tag == 'script' and self._jsonld is not None:
                self.jsonld.append(''.join(self._jsonld)); self._jsonld = None
        if tag == 'summary' and self._summary is not None:
            self.summaries.append(' '.join(''.join(self._summary).split())); self._summary = None
        if tag in ('a', 'button', 'h1', 'h2', 'h3', 'h4', 'h5', 'li', 'span', 'label') and self._label is not None:
            t = ' '.join(''.join(self._label).split())
            if t: self.labels.append(t)
            self._label = None
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
    def handle_data(self, data):
        if self._jsonld is not None:
            self._jsonld.append(data); return
        if self._skip:
            return
        self.text.append(data)
        if self._summary is not None: self._summary.append(data)
        if self._label is not None: self._label.append(data)
    def visible(self):
        return ' '.join(' '.join(self.text).split())

def norm(s):
    s = html.unescape(s or '').lower()
    s = re.sub(r'[¿?¡!.,:;"\'’“”()]', ' ', s)
    return ' '.join(s.split())

def snippet(text, m, width=60):
    a = max(0, m.start() - width); b = min(len(text), m.end() + width)
    return ('...' if a else '') + text[a:b].strip() + ('...' if b < len(text) else '')

# ---------- network ----------
def fetch(url, method='GET', timeout=25):
    req = urllib.request.Request(url, method=method, headers={'User-Agent': UA, 'Accept': 'text/html,*/*'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read() if method == 'GET' else b''
            return r.status, r.geturl(), body.decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        return e.code, url, ''
    except Exception as e:
        return 0, url, str(e)

def sitemap_urls(base):
    st, _, body = fetch(base.rstrip('/') + '/sitemap.xml')
    if st != 200:
        sys.exit(f'Could not read the sitemap ({st}).')
    urls = re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', body)
    # the sitemap names the live domain; point them at --base
    out = []
    for u in urls:
        p = urllib.parse.urlparse(u)
        out.append(base.rstrip('/') + (p.path or '/') + (('?' + p.query) if p.query else ''))
    return sorted(set(out))

# ---------- checks on one document ----------
def allowed(allow, where, phrase):
    return (where, phrase.lower()) in allow or ('*', phrase.lower()) in allow

def check_copy(where, pg, allow, emoji_ok=False):
    out = []
    sources = [('page text', pg.visible())] + pg.attr_text
    for ld in pg.jsonld:
        sources.append(('schema', ld))
    for label, text in sources:
        for rx, why in BANNED:
            for m in rx.finditer(text):
                if label == 'schema' and rx.pattern.startswith(r'\bstamp'):
                    continue   # schema never shows the word; skip false hits like "dateModified" stamps
                if not allowed(allow, where, m.group(0)):
                    out.append(('Banned word', f'{why} in {label}: "{snippet(text, m)}"'))
        for m in EM_DASH.finditer(text):
            if label != 'schema' and not allowed(allow, where, '—'):
                out.append(('Em dash', f'in {label}: "{snippet(text, m, 40)}"'))
        for m in SPACED_EN_DASH.finditer(text):
            if label != 'schema' and not allowed(allow, where, '–'):
                out.append(('Dash', f'spaced en dash used as a dash in {label}: "{snippet(text, m, 40)}"'))
        if not emoji_ok and label != 'schema':
            for m in EMOJI.finditer(text):
                if not allowed(allow, where, m.group(0)):
                    out.append(('Emoji', f'{m.group(0)} in {label}: "{snippet(text, m, 40)}"'))
    for lab in pg.labels:
        if TEAM_LABEL.search(lab) and not allowed(allow, where, lab):
            out.append(('Banned word', f'"Team" used as an offer label: "{lab[:80]}"'))
    return out

def check_images(pg, raw_text):
    out = []
    for i, a in enumerate(pg.imgs):
        src = a.get('src') or a.get('data-src') or '(no src)'
        name = src.split('/')[-1].split('?')[0][:60]
        if not (a.get('width') and a.get('height')):
            out.append(('Image size', f'no width/height: {name}'))
        if i >= LAZY_FREE_IMAGES and (a.get('loading') or '').lower() != 'lazy' and (a.get('fetchpriority') or '').lower() != 'high':
            out.append(('Lazy loading', f'image #{i+1} has no loading="lazy": {name}'))
    # HTML comments are notes, not fetches: skip them
    for m in re.finditer(r'raw\.githubusercontent\.com[^\s"\'<>)]*', re.sub(r'<!--.*?-->', '', raw_text, flags=re.S)):
        out.append(('Raw GitHub fetch', m.group(0)[:120]))
    return out

def check_faq(pg):
    out = []
    schema_qs = []
    for ld in pg.jsonld:
        try:
            data = json.loads(ld)
        except Exception:
            out.append(('Schema', 'a JSON-LD block does not parse')); continue
        items = data if isinstance(data, list) else data.get('@graph', [data]) if isinstance(data, dict) else []
        for it in items:
            if isinstance(it, dict) and it.get('@type') == 'FAQPage':
                for q in it.get('mainEntity', []):
                    if isinstance(q, dict) and q.get('name'):
                        schema_qs.append(q['name'])
    if not schema_qs:
        return out
    vis = norm(pg.visible())
    for q in schema_qs:
        if norm(q) not in vis:
            out.append(('FAQ mismatch', f'in schema but not on the page: "{q[:90]}"'))
    sq = {norm(q) for q in schema_qs}
    for s in pg.summaries:
        if s.strip().endswith('?') and norm(s) not in sq:
            out.append(('FAQ mismatch', f'on the page but not in the schema: "{s[:90]}"'))
    return out

# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='https://www.marlonwalksla.com')
    ap.add_argument('--out', default='qa-report.md')
    ap.add_argument('--embeds', action='store_true', help='also scan HTML/JS/CSS files in this repo')
    ap.add_argument('--no-links', action='store_true')
    ap.add_argument('--workers', type=int, default=8)
    args = ap.parse_args()

    allow = set()
    allow_file = os.path.join(HERE, 'qa_allow.txt')
    if os.path.exists(allow_file):
        for line in open(allow_file, encoding='utf-8'):
            line = line.strip()
            if line and not line.startswith('#') and '|' in line:
                w, p = line.split('|', 1); allow.add((w.strip(), p.strip().lower()))

    base = args.base.rstrip('/')
    host = urllib.parse.urlparse(base).netloc
    hosts_same = {host, host.replace('www.', ''), 'www.' + host.replace('www.', ''), 'marlonwalksla.com', 'www.marlonwalksla.com', 'marlonwalksla.webflow.io'}
    urls = sitemap_urls(base)
    print(f'{len(urls)} pages in the sitemap')

    findings = {}   # where -> list of (kind, detail)
    pages = {}
    with cf.ThreadPoolExecutor(args.workers) as ex:
        for url, (st, final, body) in zip(urls, ex.map(fetch, urls)):
            path = urllib.parse.urlparse(url).path or '/'
            if st != 200:
                findings.setdefault(path, []).append(('Page', f'sitemap page answers {st}'))
                continue
            pg = Page(); pg.feed(body)
            pages[path] = (url, pg, body)

    links = {}   # target -> set of pages
    for path, (url, pg, body) in pages.items():
        f = findings.setdefault(path, [])
        f += check_copy(path, pg, allow, emoji_ok=path.startswith(EMOJI_OK_PATHS))
        f += check_images(pg, body)
        f += check_faq(pg)
        # hreflang
        alts = dict(pg.alternates)
        if not ({'en', 'es'} <= set(k.split('-')[0] for k in alts)):
            f.append(('hreflang', f'missing EN/ES pair (has: {", ".join(sorted(alts)) or "none"})'))
        for lang, href in pg.alternates:
            links.setdefault(('hreflang', urllib.parse.urljoin(url, href)), set()).add(path)
        for href in pg.links:
            if href.startswith(('mailto:', 'tel:', 'javascript:', '#', 'sms:')):
                continue
            absu = urllib.parse.urljoin(url, href).split('#')[0]
            p = urllib.parse.urlparse(absu)
            if p.netloc in hosts_same:
                absu = base + (p.path or '/') + (('?' + p.query) if p.query else '')
                links.setdefault(('internal', absu), set()).add(path)
            elif any(h in absu for h in OTA_HOSTS):
                links.setdefault(('booking/OTA', absu), set()).add(path)

    # reciprocal hreflang: page A lists B, B must list A
    alt_map = {}
    for path, (url, pg, body) in pages.items():
        alt_map[path] = {urllib.parse.urlparse(urllib.parse.urljoin(url, h)).path or '/' for _, h in pg.alternates}
    for path, others in alt_map.items():
        for o in others:
            if o != path and o in alt_map and path not in alt_map[o]:
                findings[path].append(('hreflang', f'points to {o}, but {o} does not point back'))

    if not args.no_links:
        targets = sorted(links)
        print(f'checking {len(targets)} links')
        def head(t):
            kind, u = t
            st, final, _ = fetch(u, method='HEAD')
            if st in (0, 403, 405, 429, 400):
                st, final, _ = fetch(u)
            return t, st, final
        with cf.ThreadPoolExecutor(args.workers) as ex:
            for (kind, u), st, final in ex.map(head, targets):
                if st >= 400 or st == 0:
                    if kind == 'booking/OTA' and st in (403, 429, 0, 405):
                        detail = f'{u} answers {st or "no response"} to robots; open it by hand'
                        k = 'Check by hand'
                    else:
                        detail = f'{u} answers {st or "no response"}'
                        k = f'Broken {kind} link'
                    for p in sorted(links[(kind, u)]):
                        findings[p].append((k, detail))

    # repo files
    repo_findings = {}
    if args.embeds:
        skip_dirs = {'legacy', 'archive', '.git', '__pycache__', 'cms-backups', 'node_modules'}
        for root, dirs, files in os.walk(REPO):
            dirs[:] = [d for d in dirs if d not in skip_dirs]
            for fn in files:
                if not fn.endswith(('.html', '.js', '.css', '.json')) or fn == os.path.basename(args.out):
                    continue
                if '-draft' in fn:
                    continue
                fp = os.path.join(root, fn); rel = os.path.relpath(fp, REPO)
                try:
                    raw = open(fp, encoding='utf-8').read()
                except Exception:
                    continue
                f = repo_findings.setdefault(rel, [])
                for m in re.finditer(r'raw\.githubusercontent\.com[^\s"\'<>)]*', re.sub(r'<!--.*?-->', '', raw, flags=re.S)):
                    f.append(('Raw GitHub fetch', m.group(0)[:120]))
                if fn.endswith('.html'):
                    pg = Page(); pg.feed(raw)
                    f += check_copy(rel, pg, allow, emoji_ok='map' in fn)
                    f += [x for x in check_images(pg, '') if x[0] == 'Image size']
                    f += check_faq(pg)

    # roll up findings that repeat on most pages (header, footer, head code) into one line each
    from collections import Counter
    n = max(1, len(pages))
    per = Counter((k, d) for fs in findings.values() for k, d in set(fs))
    sitewide = {kd: c for kd, c in per.items() if c >= max(5, SITEWIDE_SHARE * n)}
    for w in findings:
        findings[w] = [x for x in findings[w] if x not in sitewide]
    if sitewide:
        findings['Sitewide (head code, header or footer)'] = [(k, f'{d} (on {c} of {n} pages)') for (k, d), c in sitewide.items()]
    def keep(where, kind, detail):
        for w, p in allow:
            if (w == '*' or w == where) and (p in kind.lower() or p in detail.lower()):
                return False
        return True
    for group in (findings, repo_findings):
        for w in group:
            group[w] = [(k, d) for k, d in group[w] if keep(w, k, d)]
    write_report(args, base, pages, findings, repo_findings)

ORDER = ['Page', 'Broken internal link', 'Broken hreflang link', 'Broken booking/OTA link', 'hreflang', 'FAQ mismatch',
         'Schema', 'Banned word', 'Em dash', 'Dash', 'Emoji', 'Raw GitHub fetch', 'Image size', 'Lazy loading', 'Check by hand']

def write_report(args, base, pages, findings, repo_findings):
    from collections import Counter
    allf = [(w, k, d) for w, fs in findings.items() for k, d in fs] + [(w, k, d) for w, fs in repo_findings.items() for k, d in fs]
    counts = Counter(k for _, k, _ in allf)
    lines = [f'# QA report: {base}', '', f'Run {datetime.datetime.now():%Y-%m-%d %H:%M}. {len(pages)} pages checked'
             + (f', plus {len(repo_findings)} repo files' if repo_findings else '') + '.', '', '## Totals', '']
    for k in ORDER:
        if counts.get(k): lines.append(f'- **{k}:** {counts[k]}')
    if not allf: lines.append('- Nothing found.')
    for title, group in (('Live pages', findings), ('Repo files', repo_findings)):
        rows = {w: fs for w, fs in group.items() if fs}
        if not rows: continue
        lines += ['', f'## {title}', '']
        for w in sorted(rows, key=lambda w: (min(ORDER.index(k) if k in ORDER else 99 for k, _ in rows[w]), w)):
            lines.append(f'### {w}')
            seen = set()
            for k, d in sorted(rows[w], key=lambda x: ORDER.index(x[0]) if x[0] in ORDER else 99):
                if (k, d) in seen: continue
                seen.add((k, d)); lines.append(f'- **{k}:** {d}')
            lines.append('')
    open(args.out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    json.dump({'base': base, 'pages': findings, 'repo': repo_findings}, open(os.path.splitext(args.out)[0] + '.json', 'w'), ensure_ascii=False, indent=1)
    print(f'wrote {args.out}: ' + ', '.join(f'{k} {counts[k]}' for k in ORDER if counts.get(k)))

if __name__ == '__main__':
    main()
