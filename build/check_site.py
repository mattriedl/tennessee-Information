#!/usr/bin/env python3
"""Checks the built site in public/: every internal link resolves, titles are under 70 characters,
meta descriptions are 150-160 characters, and (with --external) every outside link answers.
Run: python3 build/check_site.py [--external]"""
import glob, os, re, sys, html, urllib.request, concurrent.futures

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public')
pages = sorted(glob.glob(f'{ROOT}/**/*.html', recursive=True))
bad, ext = [], {}
for f in pages:
    s = open(f, encoding='utf-8').read()
    rel = '/' + os.path.relpath(f, ROOT).replace('index.html', '')
    t = html.unescape(re.search(r'<title>(.*?)</title>', s).group(1))
    d = html.unescape(re.search(r'<meta name="description" content="(.*?)"', s).group(1))
    if len(t) > 70: bad.append(f'{rel}: title {len(t)} chars: {t}')
    if not f.endswith('404.html') and not 150 <= len(d) <= 160: bad.append(f'{rel}: description {len(d)} chars: {d}')
    if len(re.findall(r'<h1', s)) != 1: bad.append(f'{rel}: {len(re.findall("<h1", s))} h1 tags')
    for href in re.findall(r'href="([^"]+)"', s):
        href = html.unescape(href)
        if href.startswith(('http://', 'https://')):
            if 'tennesseeinformation.com' not in href and 'fonts.g' not in href: ext.setdefault(href, rel)
        elif href.startswith('/'):
            p = href.split('#')[0].split('?')[0]
            target = os.path.join(ROOT, p.lstrip('/'))
            if not (os.path.isfile(target) or os.path.isfile(os.path.join(target, 'index.html'))):
                bad.append(f'{rel}: broken internal link {href}')
print(f'{len(pages)} pages, {len(ext)} distinct external links')

if '--external' in sys.argv:
    # Reads each outside page as well as its status, so a dead official site that now serves a parked domain,
    # gambling or adult content, or a redirect to another site, is reported instead of passing as "200".
    SPAM = re.compile(r'\b(casino|slot ?gacor|slot online|togel|judi|bandar|poker online|sportsbook|porn|xxx|escort|viagra|cialis|'
                      r'this domain (is|may be) for sale|buy this domain|domain for sale|parked free|hugedomains|sedo\.com|dan\.com|'
                      r'afternic|related searches|domain has expired)\b', re.I)
    def regdom(h):
        h = (h or '').lower().split(':')[0]
        if h.startswith('www.'): h = h[4:]
        parts = h.split('.')
        return '.'.join(parts[-3:]) if len(parts) > 2 and parts[-2] in ('tn', 'co', 'gov', 'k12', 'state') else '.'.join(parts[-2:])
    def check(u):
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (compatible; TennesseeInformationLinkCheck/1.0)'})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                body = r.read(400000).decode('utf-8', 'replace')
                return u, r.status, r.geturl(), body
        except urllib.error.HTTPError as e: return u, e.code, u, ''
        except Exception as e: return u, type(e).__name__, u, ''
    skip = ('nces.ed.gov/ccd/schoolsearch/school_detail', 'upload.wikimedia.org', 'commons.wikimedia.org', 'wikipedia.org')
    todo = [u for u in ext if not any(k in u for k in skip)]
    from urllib.parse import urlparse
    with concurrent.futures.ThreadPoolExecutor(12) as ex:
        for u, st, final, body in ex.map(check, todo):
            if st != 200 and st not in (401, 403, 405, 429):   # bot-blocking sites answer 403/429 but work in a browser
                bad.append(f'external {st}: {u} (first seen on {ext[u]})')
                continue
            elif st in (403, 429): print(f'  note {st} (likely bot-blocking): {u}')
            if st != 200: continue
            t = re.search(r'<title[^>]*>(.*?)</title>', body, re.S | re.I)
            title = re.sub(r'\s+', ' ', html.unescape(t.group(1))).strip()[:90] if t else ''
            text = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', body, flags=re.S | re.I)
            text = re.sub(r'<[^>]+>', ' ', text)
            hit = SPAM.search(title + ' ' + text[:60000])
            if hit: bad.append(f'external spam/parked ({hit.group(0)}): {u} -> {final} title "{title}" (first seen on {ext[u]})')
            if regdom(urlparse(final).hostname) != regdom(urlparse(u).hostname):
                print(f'  redirect to another site: {u} -> {final} title "{title}"')
            if '/cities/' in ext[u] or '/counties/' in ext[u]:
                print(f'  page: {u} -> {final} | {title}')
for b in bad: print('FAIL', b)
print('OK' if not bad else f'{len(bad)} problems')
