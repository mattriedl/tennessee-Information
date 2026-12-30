#!/usr/bin/env python3
"""Tennessee Information - static site generator.

Reads build/data/*.json (made by build/assemble.py) and build/content.py, and writes the whole
site into public/: home, Tennessee facts, moving and visiting guides, 9 region pages, 95 county pages,
a page for every incorporated city and census-designated place, the A-Z directory, ZIP code and
area code pages, about/contact/privacy/advertise, 404, sitemap.xml, robots.txt and server config.

Run from the repo root:  python3 build/generate_site.py
"""
import hashlib, html, json, math, os, re, shutil, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'public')
sys.path.insert(0, HERE)
from content import (REGIONS, REGION_OF, EASTERN, TN_AREA_CODES, COUNTY_AREA_CODE, OVERLAY, PLACE_EXTRA_AREA_CODES, TVA_LPC, ELECTRIC_PLACE, GAS_PLACE, TRANSIT_PLACE, DISTRICT_NAME,  # noqa: E402
                     L, STATE_LINKS, CUSTOM, TICKER_FACTS)
import pages  # noqa: E402  hand-written long-form pages (home, moving, visiting, Tennessee facts)
import local_guide  # noqa: E402
import photo_filter  # noqa: E402  drops off-topic or upsetting gallery photos  researched local guides for the largest cities
import blog  # noqa: E402  blog articles, index and cross-links
ARTS = blog.load()
CITY_POSTS = blog.city_posts(ARTS)

BASE_URL = 'https://tennesseeinformation.com'
SITE_NAME = 'Tennessee Information'
CONTACT_EMAIL = 'contact@tennesseeinformation.com'
# Analytics: paste the Tennessee GA4 measurement ID and Tag Manager container ID here when they exist.
# Nothing loads while they are empty, and the privacy page only mentions analytics once one is set.
ANALYTICS_ID = 'G-690ELZFD9B'   # GA4 property, configured inside the Tag Manager container below
GTM_ID       = 'GTM-WS7ZHVF8'   # Google Tag Manager container (loads GA4 G-690ELZFD9B); snippet as supplied by Matt
GTM_HEAD     = (f'<script async src="https://www.googletagmanager.com/gtm.js?id={GTM_ID}"></script>'
                '<script>window.dataLayer = window.dataLayer || [];function gtag(){dataLayer.push(arguments);}gtag(\'js\', new Date());</script>') if GTM_ID else ''
INDEXNOW_KEY = '2698eec829835cf78016cfccf01444b1'   # IndexNow key file served at /<key>.txt
INDEXNOW_KEYS_EXTRA = ['206a442d121240e283bf13645e6143cc']   # OpenSEO's IndexNow key, also served at /<key>.txt
YEAR = date.today().year
TODAY = date.today().isoformat()

D = lambda f: json.load(open(os.path.join(HERE, 'data', f), encoding='utf-8'))
PLACES = D('places.json')
COUNTIES = D('counties.json')
ZIPS = D('place_zips.json')
SCHOOLS = D('schools.json')
DISTRICTS = D('districts.json')
GEO = D('tennessee_counties_geo.json')['counties']
COUNTY = {k['name']: k for k in COUNTIES}
# Places that cross a county line (2020 Census, summary level 155). A place's main county is the part with the
# most residents; 'counties' lists every county where it has residents, main county first; 'parts' maps each
# county to the place's 2020 population there.
PARTS = D('place_county_parts.json')['places']
for _p in PLACES:
    _parts = PARTS.get(_p['geoid'])
    if _parts:
        _p['county'] = _parts[0][0]
        _p['counties'] = [c for c, pop, _ in _parts if pop > 0] or [_parts[0][0]]
        _p['parts'] = {c: pop for c, pop, _ in _parts}
    else:
        _p['counties'] = [_p['county']]
        _p['parts'] = {_p['county']: _p['pop2020']}
# Official websites that Wikidata lists but that no longer answer (404, dead domain or server errors in the
# outbound link check); rerun `python3 build/check_site.py --external` on Actions and update this list.
_DEAD = set(D('dead_websites.json')) if os.path.exists(os.path.join(HERE, 'data', 'dead_websites.json')) else set()
for _x in list(PLACES) + list(COUNTIES):
    if _x.get('website') in _DEAD: _x['website'] = ''
# Wikidata websites that now serve gambling, spam or a parked page, or that are not the government's own site,
# replaced with the address in the UT MTAS city directory or CTAS county directory (December 2026 link check).
# '' removes a link where the directory lists no working site.
PLACE_WEBSITE_FIX = {
    'huntland': 'https://www.huntlandtn.gov/', 'lafayette': 'http://www.lafayette-tn.org', 'minor-hill': '',
    'mosheim': 'https://www.mosheim.net/', 'south-pittsburg': 'https://www.southpittsburg-tn.org/', 'rockwood': 'https://cityofrockwoodtn.gov/',
    'cleveland': 'https://www.clevelandtn.gov/', 'ripley': 'https://cityofripleytn.com/', 'baneberry': 'https://cityofbaneberry.com/',
    'adams': 'https://adamstennessee.net/', 'new-johnsonville': '', 'tiptonville': '', 'white-house': 'https://www.whitehousetn.gov/',
    'atoka': 'https://www.atokatn.gov', 'smithville': 'http://www.smithvillecityhall.com', 'philadelphia': '',
    'grand-junction': 'https://www.grandjunctiontn.org', 'pigeon-forge': 'https://www.cityofpigeonforgetn.gov/', 'oneida': 'http://www.oneidatn.gov',
    'east-ridge': 'http://www.eastridgetn.gov', 'lynnville': 'https://historiclynnville.com/', 'dunlap': 'http://www.cityofdunlap.com',
}
COUNTY_WEBSITE_FIX = {
    'Bradley': 'https://www.bradleycountytn.gov/', 'Hamblen': 'http://hamblencountytn.gov', 'Houston': '', 'Clay': 'https://www.claycountytngov.com/',
    'Lake': 'https://lakecountytn.gov/', 'McNairy': 'https://www.mcnairycountytn.org', 'Sumner': 'https://sumnercountytn.gov/',
    'Grainger': 'https://www.graingercountytn.com/', 'Henry': 'https://henrycountytn.gov/', 'Anderson': 'http://www.andersoncountytn.gov/',
    'Roane': 'http://www.roanecountytn.gov', 'Union': 'https://www.unioncountytn.gov/',
}
# Old addresses that now forward to the government's own new domain (December 2026 link check). Linking the new
# address directly keeps the link working if the old domain lapses and is bought by someone else.
WEBSITE_MOVED = {
    'http://cityoflorettotn.com': 'https://cityoflorettotn.gov/',
    'http://cockecounty.net': 'https://www.cockecountytn.gov/',
    'http://coffeecountytn.org': 'https://www.coffeecountytn.gov/',
    'http://hickmanco.com': 'https://hickmancountytn.gov/',
    'http://lindentn.org/': 'https://www.townoflindentn.gov/',
    'http://spartatn.com/': 'https://spartatn.gov/',
    'http://townofburnstn.net/': 'https://www.burnstn.gov/',
    'http://www.blounttn.org': 'https://www.blounttn.gov/',
    'http://www.cityofbaxter.com/': 'https://www.baxtertn.gov/',
    'http://www.cityofclarksville.com': 'https://www.clarksvilletn.gov/',
    'http://www.cityofgoodlettsville.org/': 'https://www.goodlettsville.gov/',
    'http://www.cityofmanchestertn.com/': 'https://www.cityofmanchestertn.gov/',
    'http://www.cityofmtjuliet.org/': 'https://www.mtjuliet-tn.gov/',
    'http://www.cookeville-tn.org': 'https://www.cookeville-tn.gov/',
    'http://www.covingtontn.com/': 'https://www.covingtontn.gov/',
    'http://www.gallatin-tn.gov/': 'https://www.gallatintn.gov/',
    'http://www.greenfieldtn.com': 'https://www.greenfieldtn.org/',
    'http://www.hendersontn.org/': 'https://www.hendersontn.gov/',
    'http://www.humphreystn.com': 'https://www.humphreyscountytn.gov/',
    'http://www.jacksoncotn.com': 'https://jacksoncountytn.gov/',
    'http://www.jeffcitytn.com/': 'https://www.jeffersoncitytn.gov/',
    'http://www.laketansipoa.com/': 'https://laketansi-poa.com/',
    'http://www.oaklandtennessee.org/': 'https://www.oaklandtn.gov/',
    'http://www.overtoncountytn.com': 'https://overtoncountytn.gov/',
    'http://www.ridgeside.net': 'https://ridgesidetn.gov/',
    'http://www.robertsoncountytn.org': 'https://www.robertsoncountytn.gov/',
    'http://www.springfield-tn.org': 'https://springfieldtn.gov/',
    'http://www.thompsons-station.com': 'https://www.thompsons-station.gov/',
    'http://www.townofchapelhilltn.com/': 'https://www.townofchapelhilltn.gov/',
    'http://www.townofwhitebluff.com': 'https://townofwhitebluff.gov/',
    'http://www.wilsoncountytn.com': 'https://wilsoncountytn.gov/',
    'https://gibsoncounty-tn.com/': 'https://gibsontn.org/',
    'https://marshallcountytn.com/': 'https://marshallcountytn.gov/',
    'https://mcgtn.org/': 'https://montgomerytn.gov/',
    'https://www.sweetwatertn.net/': 'https://www.sweetwatertn.gov/',
}
for _x in list(PLACES) + list(COUNTIES):
    if _x.get('website') in WEBSITE_MOVED: _x['website'] = WEBSITE_MOVED[_x['website']]
for _x in PLACES:
    if _x['slug'] in PLACE_WEBSITE_FIX: _x['website'] = PLACE_WEBSITE_FIX[_x['slug']]
for _x in COUNTIES:
    if _x['name'] in COUNTY_WEBSITE_FIX: _x['website'] = COUNTY_WEBSITE_FIX[_x['name']]
# Places whose 2020 count the Census Bureau later corrected by 10% or more (prison, boundary and address fixes): the
# corrected April 1, 2020 base from the Vintage 2025 estimates file. Without it, the change to 2025 looks like real growth or loss.
REVISED_2020 = {'Charleston': 877, 'Crump': 908, 'Estill Springs': 2701, 'Huntsville': 1740, 'Vanleer': 566, 'Whiteville': 4585}
STATE_POP2020 = 6910840      # 2020 Census, Tennessee (P1_001N)
STATE_EST2025 = 7315076      # Census Bureau Vintage 2025 estimate


# ================================================================ helpers
def e(t): return html.escape(str(t), quote=True)
def n(v):
    try: return f'{int(float(v)):,}'
    except (TypeError, ValueError): return ''
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower().replace("'", '')).strip('-')
def host(u): return re.sub(r'^https?://(www\.)?', '', u or '').rstrip('/')
def ordinal(k): return f"{k}{'th' if 10 <= k % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(k % 10, 'th')}"
EXT = ' target="_blank" rel="noopener"'
def a_ext(url, text): return f'<a href="{e(url)}"{EXT}>{text}</a>'


def miles(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a['lat'], a['lon'], b['lat'], b['lon']))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 3958.8 * 2 * math.asin(math.sqrt(h))


FILLERS = ('Free, independent guide.', 'Sources cited.', 'Updated regularly.', 'Plan a move or a visit.', 'Free guide.', 'With FAQs.')


def fit_desc(*parts):
    """Meta description of 150-160 characters: add parts while they fit, then short fillers to reach 150."""
    out = ''
    for p in parts:
        if not p: continue
        if not out: out = p; continue
        if len(out) + 1 + len(p) <= 160: out += ' ' + p
    if len(out) > 160: out = out[:157].rsplit(' ', 1)[0].rstrip(',;:') + '...'
    for f in FILLERS:
        if len(out) >= 150: break
        if f not in out and len(out) + 1 + len(f) <= 160: out += ' ' + f
    return out


def summary_html(text, limit=1200):
    text = re.sub(r' \((?=[^)]*(?:/|ː|listen|pronounced|;| or ))[^)]*\)', '', text or '')   # pronunciation guides, alternate names
    text = re.sub(r'\(\s*\)', '', text); text = re.sub(r'\s+([,.;])', r'\1', text)
    out, total = [], 0
    for para in [p.strip() for p in text.split('\n') if p.strip()]:
        if total + len(para) > limit and out: break
        if len(para) > limit:
            cut = para[:limit]; para = cut[:cut.rfind('. ') + 1] if '. ' in cut else cut
        out.append(para); total += len(para)
    return ''.join(f'<p>{e(p)}</p>' for p in out)



PLACE_ABOUT = json.load(open(os.path.join(HERE, 'data', 'place_about.json'), encoding='utf-8'))
COMPASS = ['north', 'northeast', 'east', 'southeast', 'south', 'southwest', 'west', 'northwest']


def bearing(a, b):
    import math
    la1, la2 = math.radians(a['lat']), math.radians(b['lat']); dl = math.radians(b['lon'] - a['lon'])
    x = math.sin(dl) * math.cos(la2); y = math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(dl)
    return COMPASS[round((math.degrees(math.atan2(x, y)) % 360) / 45) % 8]


def place_story(p, cty):
    """Original data paragraph: setting, elevation, population trend. Built only from our own data."""
    nm = p['name']; out = []
    hubs = [o for o in PLACES if o is not p and o['type'] == 'city' and o['pop2020'] > p['pop2020']]
    hub = min(hubs, key=lambda o: miles(p, o)) if hubs else None
    if hub and miles(p, hub) <= 150 and p['pop2020'] < 100000:
        d = miles(p, hub)
        where = (f'about {d:.0f} miles {bearing(hub, p)} of {plink(hub)}' if d >= 3 else f'next to {plink(hub)}')
        elev = f' at an elevation of about {n(round(p["elev_ft"], -1))} feet' if p.get('elev_ft') else ''
        out.append(f'{e(nm)} lies {where}{elev}.')
    elif p.get('elev_ft'):
        out.append(f'{e(nm)} sits at an elevation of about {n(round(p["elev_ft"], -1))} feet.')
    a, b, c = p.get('pop2010'), p.get('pop2020'), p.get('est2025')
    if a and b and a >= 50:
        ch = (b - a) / a * 100
        verb = 'grew' if ch >= 3 else 'fell' if ch <= -3 else 'held roughly steady'
        trend = (f'Its population {verb} from {n(a)} in 2010 to {n(b)} in 2020' + (f' ({ch:+.0f}%)' if verb != 'held roughly steady' else ''))
        if c and b >= 1000:
            trend += f', and the Census Bureau estimated {n(c)} residents in 2025'
        out.append(trend + '.')
        if nm in REVISED_2020:
            out.append(f'The Census Bureau has since corrected its 2020 figure for {e(nm)} to {n(REVISED_2020[nm])}, so compare the 2025 estimate with that number rather than the original count.')
    if p['land_sqmi'] > 0 and b and b >= 2000:
        dens = b / p['land_sqmi']
        feel = ('densely built' if dens >= 4000 else 'suburban in density' if dens >= 1000 else 'spread out' if dens >= 100 else 'very rural')
        out.append(f'With about {dens:,.0f} people per square mile, it is {feel}.')
    return ' '.join(out)

def wiki_credit(url):
    return (f'<p class="src">Background adapted from {a_ext(url, "Wikipedia")}, available under '
            f'{a_ext("https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 4.0")}.</p>') if url else ''


# ================================================================ visuals
def ridges(seed, layers=4, w=1200, h=150):
    """Rolling Appalachian ridgelines seeded from the page name: soft, overlapping ridges that fade
    into blue haze toward the front, so each page gets its own skyline."""
    hsh = hashlib.sha256(seed.encode()).digest() * 4
    k = [0]
    def r():
        k[0] += 1
        return hsh[k[0] % len(hsh)] / 255
    fills = ['#3f5a73', '#5b7894', '#87a1b6', '#c3d2dd']
    paths = []
    for L_ in range(layers):
        base = h * (0.30 + 0.17 * L_)            # average ridge height for this layer
        amp = h * (0.16 - 0.025 * L_)            # how far crests rise and gaps dip
        n_ = 5 + int(r() * 4) + L_
        xs = [w * (i_ - 0.5 + 0.6 * (r() - 0.5)) / n_ for i_ in range(n_ + 2)]
        ys = [base - amp * (0.35 + 0.65 * r()) if i_ % 2 else base + amp * (0.2 + 0.5 * r()) for i_ in range(n_ + 2)]
        d = f'M{xs[0]:.0f} {ys[0]:.0f}'
        for i_ in range(1, len(xs)):                       # smooth curve through the points
            mx = (xs[i_ - 1] + xs[i_]) / 2
            d += f' C{mx:.0f} {ys[i_ - 1]:.0f} {mx:.0f} {ys[i_]:.0f} {xs[i_]:.0f} {ys[i_]:.0f}'
        d += f' L{w + 20} {h} L-20 {h}Z'
        paths.append(f'<path d="{d}" fill="{fills[L_]}"/>')
    return f'<svg class="ridges" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true" focusable="false">{"".join(paths)}</svg>'


BBOX = (34.95, 36.71, -90.34, -81.62)


def _xy(lat, lon, w, h, pad=6):
    la0, la1, lo0, lo1 = BBOX
    kx = math.cos(math.radians(35.8))
    sx = (w - 2 * pad) / ((lo1 - lo0) * kx); sy = (h - 2 * pad) / (la1 - la0)
    s = min(sx, sy)
    ox = (w - (lo1 - lo0) * kx * s) / 2; oy = (h - (la1 - la0) * s) / 2
    return (lon - lo0) * kx * s + ox, (la1 - lat) * s + oy


def county_paths(w, h, highlight=(), link=True, up=''):
    out = []
    for k in GEO:
        d = ''.join('M' + ' L'.join('%.1f %.1f' % _xy(y, x, w, h) for x, y in r) + 'Z' for r in k['rings'])
        cls = 'cty on' if k['name'] in highlight else 'cty'
        p = f'<path class="{cls}" d="{d}"><title>{e(k["name"])} County</title></path>'
        out.append(f'<a href="/counties/{slug(k["name"])}/">{p}</a>' if link else p)
    return ''.join(out)


def locator_map(lat, lon, label, county):
    w, h = 480, 124
    x, y = _xy(lat, lon, w, h)
    return (f'<figure class="loc"><svg viewBox="0 0 {w} {h}" role="img" aria-label="Map of Tennessee showing where {e(label)} is">'
            f'{county_paths(w, h, (county,), link=False)}<circle cx="{x:.1f}" cy="{y:.1f}" r="5" class="dot"/></svg>'
            f'<figcaption>{e(county)} County highlighted</figcaption></figure>')


def county_map(highlight=(), w=980, h=250, labels=True):
    lab = ''
    if labels:
        for k in COUNTIES:
            x, y = _xy(k['lat'], k['lon'], w, h)
            lab += f'<text x="{x:.0f}" y="{y + 3:.0f}" class="clab">{e(k["name"])}</text>'
    return (f'<figure class="cmap"><svg viewBox="0 0 {w} {h}" role="img" aria-label="Map of Tennessee\'s 95 counties">'
            f'{county_paths(w, h, highlight)}{lab}</svg><figcaption>Select a county to open its guide.</figcaption></figure>')


# ================================================================ page chrome
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;600;800&family=Lora:ital,wght@0,400;0,600;1,400&display=swap" rel="stylesheet">')
CSS = open(os.path.join(HERE, 'site.css'), encoding='utf-8').read()



# Scrolling fun-facts bar under the header on every page, like the other state sites. Facts live in content.py.
# Each page shows a rotating window of TICKER_PER_PAGE facts (seeded by its path), so the same
# block of text is not repeated ahead of the main content on every page.
TICKER_PER_PAGE = 16
_PAGE = {'path': ''}   # set by head() so header() can seed the facts bar for the page being built


def ticker(seed=''):
    """Facts bar that scrolls with CSS only; the facts are written twice so translateX(-50%) loops seamlessly."""
    facts = TICKER_FACTS
    if seed:
        start = sum(ord(ch) * (i + 1) for i, ch in enumerate(seed)) % len(facts)
        facts = (facts[start:] + facts[:start])[:TICKER_PER_PAGE]
    spans = ''.join(f'<span>{e(f)}</span>' for f in facts)
    dup = ''.join(f'<span aria-hidden="true">{e(f)}</span>' for f in facts)   # second copy for the loop; screen readers skip it
    dur = max(60, round(0.2 * sum(len(f) for f in facts)))
    return (f'<div class="ticker" role="region" aria-label="Tennessee fun facts"><div class="ticker-track" style="animation-duration:{dur}s">'
            f'{spans}{dup}</div></div>')


# Pages for very small places are mostly the shared template, so they stay on the site for visitors but are kept out of
# Google (noindex, follow) and out of the sitemap. A place counts as small when both its 2020 Census count and its latest
# Census estimate are under SMALL_PLACE_POP. Raise or lower the line here; the sitemap and the page tag follow it.
SMALL_PLACE_POP = 500
def is_small_place(p):
    return max(p.get('pop2020') or 0, p.get('est2025') or 0) < SMALL_PLACE_POP


def head(title, desc, path, og_type='website', image=None, ld_objs=(), noindex=False):
    url = BASE_URL + path
    _PAGE['path'] = path
    ga = GTM_HEAD   # Tag Manager sends the GA4 page view; no separate gtag config, so visits aren't counted twice
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(o, ensure_ascii=False)}</script>' for o in ld_objs)
    img = image or f'{BASE_URL}/assets/og-image.png'
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}">'
            + ('<meta name="robots" content="noindex, follow">' if noindex else '') +
            f'<link rel="canonical" href="{url}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">'
            f'<meta name="theme-color" content="#2a1d16">'
            f'<meta property="og:site_name" content="{SITE_NAME}"><meta property="og:locale" content="en_US"><meta property="og:type" content="{og_type}">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{e(img)}"><meta name="twitter:card" content="summary_large_image">'
            f'{FONTS}<link rel="stylesheet" href="/assets/site.css?v={hashlib.md5(CSS.encode()).hexdigest()[:8]}">{lds}{ga}</head><body>'
            '<a class="skip" href="#main">Skip to content</a>')


NAV = [('Moving', '/moving-to-tennessee/'), ('Visiting', '/visit-tennessee/'), ('Lakes', '/lakes/'), ('Regions', '/regions/'),
       ('Counties', '/counties/'), ('Cities &amp; towns', '/cities/')] + ([('Blog', '/blog/')] if ARTS else [])


def header(active=''):
    links = ''.join(f'<li><a href="{u}"{" aria-current=\"page\"" if u == active else ""}>{t}</a></li>' for t, u in NAV)
    return (f'<header class="hd"><div class="wrap hd-in"><a class="logo" href="/"><svg viewBox="0 0 34 24" aria-hidden="true">'
            f'<path d="M1 15C6 7 9 6 13 11s7-7 11-6 7 6 9 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>'
            f'<path d="M1 22c5-6 9-7 13-3s9-5 19-1" fill="none" stroke="#c8611f" stroke-width="2.4" stroke-linecap="round"/></svg>'
            f'<span>Tennessee Information</span></a><nav aria-label="Main"><ul>{links}</ul></nav></div></header>' + ticker(_PAGE['path']))


def footer(note=''):
    return (f'<footer class="ft"><div class="wrap"><nav aria-label="Footer"><a href="/tennessee/">Tennessee facts</a><a href="/regions/">Regions</a>'
            f'<a href="/counties/">Counties</a><a href="/cities/">Cities &amp; towns</a><a href="/tennessee-zip-codes/">ZIP codes</a>'
            f'<a href="/tennessee-area-codes/">Area codes</a>' + ('<a href="/blog/">Blog</a>' if ARTS else '') + '<a href="/about/">About</a><a href="/contact/">Contact</a>'
            f'<a href="/privacy/">Privacy</a><a href="/advertise/">Advertise</a></nav>'
            f'<p>&copy; {YEAR} Tennessee Information. An independent guide, not affiliated with the State of Tennessee.{note}</p></div></footer>'
            + WX_JS + '</body></html>')


def hero(h1, sub='', pills='', seed='', crumbs=None):
    cr = ''
    if crumbs:
        cr = '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(
            f'<a href="{u}">{e(t)}</a>' if u else f'<span aria-current="page">{e(t)}</span>' for t, u in crumbs) + '</nav>'
    return (f'<div class="hero"><div class="wrap">{cr}<h1>{h1}</h1>' + (f'<p class="sub">{sub}</p>' if sub else '')
            + (f'<div class="pills">{pills}</div>' if pills else '') + f'</div>{ridges(seed or h1)}</div>')


def crumbs_ld(items):
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': t, 'item': BASE_URL + u} for i, (t, u) in enumerate(items, 1)]}


def faq_block(fq, title):
    det = ''.join(f'<details><summary>{e(q)}</summary><p>{h or e(a)}</p></details>' for q, a, h in fq)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _ in fq]}
    return f'<h2 id="faq">{title}</h2><div class="faq">{det}</div>', ld


GALLERY_CURATED = json.load(open(os.path.join(HERE, 'data', 'gallery_curated.json'), encoding='utf-8'))


# Commons photos filed under a town that show another town, or have nothing to do with the place (fact check,
# December 2026): Waynesboro's square on Collinwood, Norris's Museum of Appalachia on Maynardville, Crump's
# city hall on Savannah, a TV screenshot, band and stock photos, and similar.
PHOTO_SKIP = ('Outdoor education STEMs into great learning', 'Welcome to NashVegas', 'Waynesboro-courthouse-square-tn3',
              '2025-3-11-middletennessee', 'Death Sundial', 'Founders Johnny Abbott', 'AIRMAN First Class', 'CCC-Tennessee-Tree-Planting',
              'Monroe-kitchen-moa', 'Britcher 000028', 'Biennial report of the Department of Agriculture', '- panoramio - Epic Chill',
              'Foggy Morning in Newbern', 'Abraham Lincoln and the battles', 'Cobra Helicopter P9111079', 'Corps seeks public input', 'Nashville WX Dec.')


def clean_caption(p, name):
    """Photo caption without library-catalog fields, uploader notes or a trailing "Tennessee, United States"."""
    cap = photo_filter.tidy(p.get('caption') or p['file'])
    if re.match(r'(Production Date|Collection|Identifier):', cap):       # catalog record only: the file name is the title
        cap = photo_filter.tidy(re.sub(r'\s*\(\d+\)\s*(?=\.\w+$)|\s*\(\d+\)$', '', p['file']))
        cap = cap.replace(' - Large Letter Postcard', ' (vintage postcard)')
    cap = re.sub(r'^(Original Caption|Title):\s*', '', cap)
    cap = re.split(r'\s+(?:Alternative Title|Subjects|Places|Place|Physical description|Abstract(?:/medium)?|Identifier|Notes|Creator|Extent|Year|Authors):|\s+HABS TENN|'
                   r'\s+This is an image of a place|\s+I made the photo|\s+From the collection of', cap)[0]
    cap = re.sub(r'(Tennessee|TN),? (?:United States|USA)\b(?: of America)?', r'\1', cap)
    cap = cap.replace(']', '').strip().rstrip(' /:')
    if cap in ('City image', name) or re.fullmatch(re.escape(name) + r'(, (TN|Tennessee))?( \d+)?', cap): cap = f'{name}, Tennessee'
    return cap


def gallery(item, name, key=None):
    curated = GALLERY_CURATED.get(key or slug(name))
    if curated is not None:       # hand-picked, license-checked photos for the biggest places
        photos = curated
    else:
        photos = [p for p in item.get('photos') or [] if p.get('src')]
        skip = ('map', 'locator', 'seal', 'flag', 'logo', 'sign', 'diagram', 'chart', 'grave', 'cemetery', 'unsplash')
        photos = [p for p in photos if not any(s in (p['file'] + ' ' + p.get('caption', '')).lower() for s in skip)]
        photos = [p for p in photos if not p['file'].startswith(PHOTO_SKIP)]
        photos = [p for p in photos if p.get('w', 0) >= p.get('h', 0)]   # landscape only
        photos = photo_filter.pick(photos, name, lambda p: (p.get('file', ''), p.get('caption', '')), limit=6)
    if not photos: return ''
    figs = []
    for p in photos:
        cap = clean_caption(p, name)
        if len(cap) > 110: cap = cap[:108].rsplit(' ', 1)[0].rstrip(',;:') + '...'
        if re.match(r'^[\w-]*\d{5,}', cap): cap = f'{name}, Tennessee'
        who = re.sub(r'^(.+?)\1$', r'\1', (p.get('artist') or '').strip()) or 'Wikimedia Commons'
        who = re.sub(r'\s*\((?:[^)]*@[^)]*|photographer|talk)\)', '', who).strip() or 'Wikimedia Commons'
        if who.lower().startswith('unknown'): who = 'unknown photographer'
        credit = e(who) + (f', {e(p["license"])}' if p.get('license') else '')
        figs.append(f'<figure><img src="{e(p["src"])}" alt="{e(cap if name.lower() in cap.lower() else cap + " in " + name + ", Tennessee")}" '
                    f'loading="lazy" width="960" height="640"><figcaption>{e(cap)}<small>Photo: {credit}, {a_ext(p["page"], "source")}</small></figcaption></figure>')
    return f'<h2 id="photos">{e(name)} in pictures</h2><div class="gallery">{"".join(figs)}</div>'


# ================================================================ weather (Open-Meteo, no key)
WX_JS = ("<script>(function(){var c={0:'Clear',1:'Mostly clear',2:'Partly cloudy',3:'Overcast',45:'Fog',48:'Freezing fog',51:'Light drizzle',53:'Drizzle',55:'Heavy drizzle',"
         "61:'Light rain',63:'Rain',65:'Heavy rain',71:'Light snow',73:'Snow',75:'Heavy snow',77:'Snow grains',80:'Showers',81:'Heavy showers',82:'Violent showers',"
         "85:'Snow showers',86:'Heavy snow showers',95:'Thunderstorm',96:'Thunderstorm, hail',99:'Thunderstorm, hail'};"
         "document.querySelectorAll('[data-wx]').forEach(function(el){var p=el.dataset.wx.split(',');"
         "fetch('https://api.open-meteo.com/v1/forecast?latitude='+p[0]+'&longitude='+p[1]+'&current=temperature_2m,weather_code,wind_speed_10m,relative_humidity_2m"
         "&daily=temperature_2m_max,temperature_2m_min,weather_code&temperature_unit=fahrenheit&wind_speed_unit=mph&timezone='+encodeURIComponent(p[2])+'&forecast_days=7')"
         ".then(function(r){return r.json()}).then(function(d){var k=d.current,y=d.daily,days=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];"
         "var h='<p class=\"wx-now\"><b>'+Math.round(k.temperature_2m)+'&deg;F</b> '+(c[k.weather_code]||'')+'<span>Wind '+Math.round(k.wind_speed_10m)+' mph, humidity '+Math.round(k.relative_humidity_2m)+'%</span></p><ol class=\"wx-days\">';"
         "for(var i=1;i<7;i++){var t=new Date(y.time[i]+'T12:00:00');h+='<li><b>'+days[t.getDay()]+'</b><span>'+Math.round(y.temperature_2m_max[i])+'&deg; / '+Math.round(y.temperature_2m_min[i])+'&deg;</span><small>'+(c[y.weather_code[i]]||'')+'</small></li>'}"
         "el.innerHTML=h+'</ol><p class=\"src\">Forecast from <a href=\"https://open-meteo.com/\" target=\"_blank\" rel=\"noopener\">Open-Meteo</a>, loaded when you open this page.</p>'})"
         ".catch(function(){el.innerHTML='<p>Forecast unavailable right now. Try <a href=\"https://forecast.weather.gov/\">weather.gov</a>.</p>'})})})();</script>")


def weather(name, lat, lon, tz):
    return (f'<h2 id="weather">Weather in {e(name)}</h2><div class="wx" data-wx="{lat:.4f},{lon:.4f},{tz}">'
            f'<p>Loading the 7-day forecast&hellip;</p></div>')


# ================================================================ place data helpers
TZ_NAME = {'America/New_York': 'Eastern Time', 'America/Chicago': 'Central Time'}
CONSOLIDATED = {'Nashville': 'Davidson', 'Hartsville': 'Trousdale', 'Lynchburg': 'Moore'}   # metro governments that cover the whole county
HUBS = ('Nashville', 'Memphis', 'Knoxville', 'Chattanooga')


def county_tz(county): return 'America/New_York' if county in EASTERN else 'America/Chicago'


def zips_for(p):
    z = ZIPS.get(p['geoid'], {})
    return z.get('zips', []), [county_tz(p['county'])]


def _with_overlays(base):
    codes = set(base)
    for b in base:
        if b in OVERLAY: codes.add(OVERLAY[b])
    return sorted(codes)


def area_codes(p):
    """Area codes for a place: its county's code (and overlay), plus any extra code where the place crosses a boundary."""
    return _with_overlays({COUNTY_AREA_CODE[p['county']], *PLACE_EXTRA_AREA_CODES.get(p['name'], ())})


def county_area_codes(county):
    return _with_overlays({COUNTY_AREA_CODE[county]})


def electric(p): return ELECTRIC_PLACE.get(p['name']) or [TVA_LPC]


def gas(p):
    g = GAS_PLACE.get(p['name'])
    return f'{a_ext(g[1], e(g[0]))}' if g else 'the local city or utility district gas system where lines reach, otherwise propane'


def place_kind(p):
    if p['name'] in CONSOLIDATED: return 'consolidated city-county government'
    return {'city': 'incorporated city', 'town': 'incorporated town'}.get(p.get('kind'), 'unincorporated community (census-designated place)')


def pname(p): return p.get('label', p['name'])


def plink(p): return f'<a href="/cities/{p["slug"]}/">{e(pname(p))}</a>'


def is_virtual(s):
    # NCES (Urban Institute coding): 1 full virtual, 2 primarily virtual, 3 regular school with supplemental virtual
    # courses (Cookeville High, Shelbyville Central and 60-odd other high schools), 0 no virtual instruction.
    return s.get('virtual') in (1, 2)


def nearby_high_schools(p, k=4):
    hs = [s for s in SCHOOLS if s['school_level'] == 3 and s.get('school_type') == 1 and not is_virtual(s) and s.get('latitude')
          and (s.get('enrollment') or 0) > 40 and DISTRICTS.get(s['leaid'], {}).get('type') == 1]
    ranked = sorted(((miles(p, {'lat': s['latitude'], 'lon': s['longitude']}), s) for s in hs), key=lambda t: t[0])
    return [(d, s) for d, s in ranked[:k] if d < 30]


def title_case_school(s):
    s = re.sub(r'\s*-\s*', '-', s.title())
    s = re.sub(r' (Hs|High Sch)$', ' High School', s)
    s = re.sub(r'\bMc([a-z])', lambda m: 'Mc' + m.group(1).upper(), s)      # McNairy, McGavock, McKenzie, McMinn
    s = re.sub(r'\s*/\s*', '/', s)
    for a, b in (("'S ", "'s "), (' Of ', ' of '), (' And ', ' and '), (' Ii', ' II'), ('Dek', 'DeK'), ('Lavergne', 'LaVergne')): s = s.replace(a, b)
    return s


# ---------------------------------------------------------------- school districts
def district_name(leaid):
    if leaid in DISTRICT_NAME: return DISTRICT_NAME[leaid]
    nm = DISTRICTS[leaid]['name']
    if nm.endswith('County'): return nm + ' Schools'
    if nm.endswith(' City'): return nm + ' Schools'
    return nm if 'School' in nm else nm + ' City Schools'


def district_url(leaid): return L['nces_district'] + leaid


def district_link(leaid): return a_ext(district_url(leaid), e(district_name(leaid)))


def _regular(s):
    return (s.get('school_type') == 1 and not is_virtual(s) and s.get('charter') != 1 and s.get('latitude')
            and DISTRICTS.get(s['leaid'], {}).get('type') == 1)


REG_SCHOOLS = [s for s in SCHOOLS if _regular(s)]
CNTY_FIPS = {k['name']: k['geoid'] for k in COUNTIES}
# Home county of each district: where most of its schools are (the NCES district county code is off for some, such as
# Metro Nashville's).
from collections import Counter as _C
DIST_COUNTY = {lid: _C(s['county_code'] for s in REG_SCHOOLS if s['leaid'] == lid).most_common(1)[0][0]
               for lid in {s['leaid'] for s in REG_SCHOOLS}}


def county_district(county):
    """The county-wide school system, matched by name ("X County" or "X County Public Schools") because some NCES county codes are off."""
    names = (f'{county} County', f'{county} County Schools', f'{county} County Public Schools')
    for lid, d in DISTRICTS.items():
        if d['type'] == 1 and (d['name'] in names): return lid
    return None


def county_districts(county):
    """Every regular district with schools located in the county, largest first."""
    from collections import Counter
    c = Counter(s['leaid'] for s in REG_SCHOOLS if s.get('county_code') == CNTY_FIPS[county])
    return [lid for lid, _ in c.most_common()]


def place_districts(p):
    """Most likely district for a place: the one running most regular schools within 4 miles of its center, as long as
    that district sits in one of the place's own counties (a district across a county line does not serve it), then
    the county system as a second option when it differs."""
    from collections import Counter
    own = {CNTY_FIPS[c] for c in p['counties']}
    near = Counter(s['leaid'] for s in REG_SCHOOLS if miles(p, {'lat': s['latitude'], 'lon': s['longitude']}) <= 4
                   and DIST_COUNTY.get(s['leaid']) in own)
    main = [lid for lid, _ in near.most_common() if DIST_COUNTY.get(lid) == CNTY_FIPS[p['county']]]
    out = [(main or [lid for lid, _ in near.most_common()])[0]] if near else []
    county_systems = {county_district(c) for c in COUNTY}
    # A city or special school district covers its whole area, so add only the main county's system after it;
    # otherwise list the county system of each county the place reaches into.
    for c in (p['counties'] if not out or out[0] in county_systems else [p['county']]):
        cd = county_district(c)
        if cd and cd not in out: out.append(cd)
    if not out: out = county_districts(p['county'])[:2]
    return out[:3]


def county_label(c): return f'{c} County'


def and_list(xs):
    xs = list(xs)
    return ' and '.join(xs) if len(xs) < 3 else ', '.join(xs[:-1]) + ' and ' + xs[-1]


def county_link(c): return f'<a href="/counties/{slug(c)}/">{e(county_label(c))}</a>'


def region_link(r): return f'<a href="/regions/{REGIONS[r]["slug"]}/">{e(r)}</a>'


def seat_place(k):
    return next((p for p in PLACES if p['name'] == k['seat'] and p['county'] == k['name']), None)


# ================================================================ city / town pages
RANKED = sorted(PLACES, key=lambda x: -x['pop2020'])
RANK = {p['geoid']: i for i, p in enumerate(RANKED, 1)}


def place_title(p, nz):
    nm = pname(p)
    z = 'ZIP Code' if nz == 1 else 'ZIP Codes'
    for t in (f'{nm}, Tennessee: Population, {z}, Schools & Weather', f'{nm}, Tennessee: Population, {z} & Weather',
              f'{nm}, TN: Population, {z} & Weather', f'{nm}, TN: Population & {z}', f'{nm}, Tennessee Guide', f'{nm}, TN Guide'):
        if len(t) <= 60: return t
    return t


def place_faq(p, near):
    nm, cty = p['name'], p['county']; reg = REGION_OF[cty]; fq = []
    pop = n(p['pop2020'])
    a = f"{nm} had {pop} residents at the 2020 U.S. Census"
    if p.get('pop2010') and p['type'] == 'city': a += f" ({'up' if p['pop2020'] >= p['pop2010'] else 'down'} from {n(p['pop2010'])} in 2010)"
    a += '.'
    if p.get('est2025'): a += f" The Census Bureau estimated {n(p['est2025'])} residents in mid-2025."
    if nm in REVISED_2020: a += f" The bureau later corrected its 2020 figure to {n(REVISED_2020[nm])}."
    fq.append((f'What is the population of {nm}, Tennessee?', a, None))
    rk = RANK[p['geoid']]
    a = f"{nm} covers about {p['land_sqmi']:,.1f} square miles of land"
    if p['land_sqmi'] > 0 and p['pop2020']: a += f", about {p['pop2020'] / p['land_sqmi']:,.0f} people per square mile"
    a += '. ' + ('It is the largest city in Tennessee by population.' if rk == 1 else
                 f"By 2020 population it ranks {ordinal(rk)} of the {len(PLACES)} cities, towns and census-designated places in Tennessee.")
    fq.append((f'How big is {nm}, Tennessee?', a, None))
    if nm in CONSOLIDATED:
        a = f"{nm} has a consolidated metropolitan government with {county_label(cty)}, in the {reg} region, so the city and county are run as one."
    else:
        other = p['counties'][1:]
        if other:
            a = (f"{nm} is mostly in {county_label(cty)}, in the {reg} region, and also extends into "
                 f"{county_label(other[0]) if len(other) == 1 else and_list(other) + ' counties'}. At the 2020 Census, {n(p['parts'][cty])} of its residents lived in {county_label(cty)}.")
        else:
            a = f"{nm} is in {county_label(cty)}, in the {reg} region."
        if p['type'] == 'cdp': a += f" It is not incorporated, so {county_label(cty) if not other else 'each county'} provides local government services."
        seat = COUNTY[cty]['seat']
        if seat and seat != nm: a += f" The county seat is {seat}."
        elif seat == nm: a += f" {nm} is the county seat."
    fq.append((f'What county is {nm}, Tennessee in?', a, None))
    zl, tzs = zips_for(p)
    if zl:
        a = (f"The ZIP code covering {nm} is {zl[0]}." if len(zl) == 1 else
             f"ZIP codes that cover part of {nm} include {', '.join(zl[:12])}" + (f" and {len(zl) - 12} more." if len(zl) > 12 else '.'))
        a += ' Mailing addresses do not always match town boundaries, so confirm a specific address with USPS.'
        fq.append((f'What is the ZIP code for {nm}, Tennessee?', a, None))
    ac = area_codes(p)
    if ac:
        ov = [f'{b} and {o}' for b, o in OVERLAY.items() if b in ac]
        if ov:
            a = f"{nm} uses area codes {and_list(ac)}. " + ('Area codes ' + ', and '.join(ov) + (' overlay each other' if len(ov) == 1 else ' are overlay pairs') + ', so local calls need all ten digits.')
        else:
            a = f"{nm} uses area code{'s' if len(ac) > 1 else ''} {and_list(ac)}."
        fq.append((f'What area code does {nm} use?', a, None))
    tz = TZ_NAME[tzs[0]]
    fq.append((f'What time zone is {nm} in?', f"{nm} is on {tz}. " + (
        'Most of East Tennessee keeps Eastern Time, while Middle and West Tennessee and three East Tennessee counties (Bledsoe, Cumberland and Marion) keep Central Time.' if tz == 'Eastern Time'
        else 'Middle and West Tennessee keep Central Time; most of East Tennessee is one hour ahead on Eastern Time.'), None))
    if nm not in HUBS:
        d, h = min((miles(p, x), x) for x in PLACES if x['name'] in HUBS)
        fq.append((f'How far is {nm} from {h["name"]}?', f"{nm} is about {d:.0f} miles from {h['name']} in a straight line. Driving distance is longer and depends on the route.", None))
    if near:
        d, o = near[0]
        fq.append((f'What towns are near {nm}?', f"The closest is {pname(o)}, about {d:.0f} miles away. Others nearby include {and_list(pname(x) for _, x in near[1:4])}.", None))
    ds = place_districts(p)
    if ds:
        t = f"Public schools in and around {nm} are run by {district_name(ds[0])}"
        h = f"Public schools in and around {e(nm)} are run by {district_link(ds[0])}"
        if len(ds) > 1:
            t += f"; some addresses are served by {district_name(ds[1])}"; h += f"; some addresses are served by {district_link(ds[1])}"
        tail = '. The school a student attends depends on the home address.'
        fq.append((f'What school district serves {nm}?', t + tail, h + tail))
    a = ("Tennessee has no state income tax on wages or salaries. The state sales tax is 7% (4% on groceries), and counties and cities add a local rate of up to 2.75%. "
         "Housing is the biggest cost difference between towns.")
    fq.append((f'What is the cost of living in {nm}, Tennessee?', a + ' See our moving guide for more on taxes and costs.',
               e(a) + ' See our <a href="/moving-to-tennessee/#costs">Tennessee moving guide</a> for more on taxes and costs.'))
    fq.append((f'How soon do I need a Tennessee license and plates after moving to {nm}?',
               "New residents must get a Tennessee driver's license within 30 days of becoming residents, and should register their vehicles with the county clerk within 30 days as well.", None))
    return fq


def place_page(p):
    nm, cty = p['name'], p['county']; reg = REGION_OF[cty]; x = CUSTOM.get(nm, {}) if 'label' not in p else {}
    path = f'/cities/{p["slug"]}/'
    zl, tzs = zips_for(p)
    near = sorted(((miles(p, o), o) for o in PLACES if o is not p), key=lambda t: t[0])[:8]
    pop = n(p['pop2020'])
    ac = area_codes(p)
    rows = [('County' if len(p['counties']) == 1 else 'Counties', ', '.join(county_link(c) for c in p['counties'])), ('Region', region_link(reg)), ('Type', e(place_kind(p)).capitalize()), ('Population (2020 Census)', pop)]
    if p.get('est2025'): rows.append(('Population estimate (2025)', n(p['est2025'])))
    if p.get('pop2010') and p['type'] == 'city': rows.append(('Population (2010 Census)', f"{n(p['pop2010'])} ({e(p['change'])} by 2020)"))
    rows.append(('Land area', f"{p['land_sqmi']:,.1f} sq mi"))
    if p['land_sqmi'] > 0: rows.append(('Density', f"{p['pop2020'] / p['land_sqmi']:,.0f} people per sq mi"))
    if p.get('elev_ft'): rows.append(('Elevation', f"{n(p['elev_ft'])} ft"))
    if zl: rows.append(('ZIP code' if len(zl) == 1 else 'ZIP codes', ', '.join(zl[:14]) + (f' and {len(zl) - 14} more' if len(zl) > 14 else '')))
    if ac: rows.append(('Area code' if len(ac) == 1 else 'Area codes', and_list(ac) + ' (<a href="/tennessee-area-codes/">Tennessee area codes</a>)'))
    rows.append(('Time zone', TZ_NAME[tzs[0]]))
    if p.get('website'): rows.append(('Official website' if p['type'] == 'city' else 'Community website', a_ext(p['website'], e(host(p['website'])))))
    if TRANSIT_PLACE.get(nm): rows.append(('Public transit', a_ext(TRANSIT_PLACE[nm][1], e(TRANSIT_PLACE[nm][0]))))
    facts = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)

    art = 'an' if place_kind(p)[0] in 'aeiou' else 'a'
    if nm == 'Nashville':
        lead = f'Nashville is the capital of Tennessee and its largest city, governed together with Davidson County as Metro Nashville, in the {region_link(reg)} region, with {pop} residents at the 2020 Census.'
    elif nm in CONSOLIDATED:
        lead = f'{e(nm)} shares a consolidated metropolitan government with {county_link(cty)}, in the {region_link(reg)} region, with {pop} residents at the 2020 Census.'
    else:
        lead = f'{e(nm)} is {art} {e(place_kind(p))} in {county_link(cty)}, in the {region_link(reg)} region, with {pop} residents at the 2020 Census.'
    if p['type'] == 'cdp':
        lead += f' Because it is not incorporated, {e(county_label(cty))} runs local services such as roads, policing and planning.'
    bg = PLACE_ABOUT.get(p['slug'])
    about = f'<p>{lead}</p>' + (f'<p>{bg}</p>' if bg else '') + f'<p>{place_story(p, cty)}</p>'

    el_html = ' or '.join(a_ext(u, e(t)) for t, u in electric(p))
    el_note = ('confirm by address' if any('appalachianpower' in (u or '') for t, u in electric(p))
               else 'confirm by address; TVA supplies the power')
    ds = place_districts(p)
    hs = nearby_high_schools(p)
    hs_html = ''.join(f'<li>{a_ext("https://nces.ed.gov/ccd/schoolsearch/school_detail.asp?ID=" + s["ncessch"], e(title_case_school(s["school_name"])))}'
                      f' <span class="m">{d:.1f} mi</span></li>' for d, s in hs)
    attractions = ''
    if x.get('attractions'):
        attractions = (f'<h2 id="things-to-do">Things to do in {e(nm)}</h2><ul class="list">' + ''.join(
            f'<li>{a_ext(u, e(t)) if u else "<strong>" + e(t) + "</strong>"}<span>{e(dsc)}</span></li>' for t, u, dsc in x['attractions']) + '</ul>')
    employers = x.get('employers')
    water = (f'the City of {e(nm)} or a utility district' if p['kind'] == 'city' else f'the Town of {e(nm)} or a utility district' if p['kind'] == 'town' else 'a local utility district or nearby city')
    if nm in CONSOLIDATED: water = f'Metro {e(nm)}' if nm == 'Nashville' else f'the {e(nm)} metro government or a local utility district'
    moving = (f'<h2 id="moving">Moving to {e(nm)}</h2><div class="ledger">'
              f'<section><h3>Utilities</h3><ul><li>Electricity: {el_html} ({el_note})</li><li>Natural gas: {gas(p)}</li>'
              f'<li>Water and sewer: {water} (confirm by address)</li>'
              f'<li>Internet: compare providers on the {a_ext(L["fcc"], "FCC broadband map")}</li></ul></section>'
              f'<section><h3>Schools</h3><ul>' + ''.join(f'<li>{"District" if i == 0 else "Also serving the area"}: {district_link(lid)}</li>' for i, lid in enumerate(ds))
              + (f'<li>Nearest public high schools:<ul class="sub">{hs_html}</ul></li>' if hs_html else '')
              + f'<li>{a_ext(L["nces"], "Look up the schools for an address (NCES)")}</li></ul></section>'
              f'<section><h3>Car and license</h3><ul><li>Tennessee driver\'s license within <strong>30 days</strong> of becoming a resident</li>'
              f'<li>Register your vehicle with the {e(county_label(cty))} Clerk</li>'
              f'<li>{a_ext(L["dl_new"], "Driver Services new resident guide")}</li><li>No emissions test is required anywhere in Tennessee</li></ul></section>'
              f'<section><h3>Jobs</h3><ul>' + (f'<li>Major employers: {e(employers)}</li>' if employers else '')
              + f'<li>{a_ext(L["jobs4tn"], "Jobs4TN job board")}</li><li>{a_ext(L["labor"], "Tennessee Department of Labor")} (unemployment and job training)</li></ul></section>'
              f'<section><h3>Voting</h3><ul><li>{a_ext(L["register"], "Register to vote online")}</li>'
              f'<li>Bring a government photo ID to vote; absentee voting by mail requires a reason or age 60+</li>'
              + (f'<li>{a_ext(COUNTY[cty]["website"], e(county_label(cty)) + " website")}</li>' if COUNTY[cty].get('website') else '')
              + f'</ul></section>'
              f'<section><h3>Help and health care</h3><ul><li>{a_ext(L["dhs"], "Tennessee Department of Human Services")} for SNAP</li>'
              f'<li>{a_ext(L["tenncare"], "TennCare")} (Medicaid) or {a_ext(L["healthcare_gov"], "HealthCare.gov")} for health insurance</li><li>{a_ext(L["tn211"], "Tennessee 211")}, or dial 211</li></ul></section></div>')
    near_html = ''.join(f'<li>{plink(o)}<span>{d:.0f} mi, pop. {n(o["pop2020"])}</span></li>' for d, o in near[:6])
    fq = place_faq(p, near)
    fq = fq + local_guide.faq(p['slug'])
    faq_html, faq_ld = faq_block(fq, f'{e(nm)}, Tennessee: common questions')
    local = []
    if p.get('website'): local.append(a_ext(p['website'], f'{"Town" if p["kind"] == "town" else "City"} of {e(nm)} official website' if p['type'] == 'city' else f'{e(nm)} community website'))
    if COUNTY[cty].get('website') and nm not in CONSOLIDATED: local.append(a_ext(COUNTY[cty]['website'], f'{e(county_label(cty))} official website'))
    if p.get('wiki_url'): local.append(a_ext(p['wiki_url'], f'{e(nm)} on Wikipedia'))
    links = '<ul class="links">' + ''.join(f'<li>{x_}</li>' for x_ in local + [a_ext(u, t) for t, u in STATE_LINKS]) + '</ul>'

    tagline = x.get('tagline') or f'{place_kind(p).capitalize()} in {county_label(cty)}'
    pills = (f'<span>Pop. {pop}</span><span>{e(county_label(cty))}</span><span>{TZ_NAME[tzs[0]]}</span>' +
             ('<span>State capital</span>' if nm == 'Nashville' else '<span>County seat</span>' if COUNTY[cty]['seat'] == nm else ''))
    nz = len(zl)
    title = place_title(p, nz)
    desc = fit_desc(f'{nm}, Tennessee: {pop} residents (2020 Census), {county_label(cty)}.',
                    f'ZIP code{"s" if nz != 1 else ""}, schools, weather,' if nz else 'Schools, weather,',
                    'things to do,' if x.get('attractions') else '', 'nearby towns and moving tips.', f'Guide to {nm}, TN.')
    crumbs = [('Home', '/'), ('Cities & towns', '/cities/'), (county_label(cty), f'/counties/{slug(cty)}/'), (nm, path)]
    ld_city = {'@context': 'https://schema.org', '@type': 'City' if p['type'] == 'city' else 'Place', 'name': f'{nm}, Tennessee', 'url': BASE_URL + path,
               'geo': {'@type': 'GeoCoordinates', 'latitude': p['lat'], 'longitude': p['lon']},
               'containedInPlace': {'@type': 'AdministrativeArea', 'name': f'{county_label(cty)}, Tennessee'}}
    same = [u for u in (p.get('wiki_url'), p.get('website')) if u]
    if same: ld_city['sameAs'] = same
    gal = gallery(p, nm, p['slug'])
    toc = [('About', 'about'), ('Quick facts', 'facts'), ('Weather', 'weather')] + ([('Photos', 'photos')] if gal else []) \
        + local_guide.toc(p['slug'], nm) \
        + ([('Things to do', 'things-to-do')] if attractions else []) + [('Moving', 'moving'), ('Nearby', 'nearby'), ('FAQ', 'faq')]
    return (head(title, desc, path, 'article', p.get('image'), (ld_city, crumbs_ld(crumbs), faq_ld), noindex=is_small_place(p))
            + header('/cities/') + hero(f'{e(nm)}, Tennessee', e(tagline), pills, p['slug'], crumbs)
            + '<main id="main" class="wrap page">' + toc_html(toc)
            + f'<div class="body"><h2 id="about">About {e(nm)}</h2><div class="prose">{about}</div>'
            + f'<h2 id="facts">Quick facts</h2><div class="facts"><table>{facts}</table>{locator_map(p["lat"], p["lon"], nm, cty)}</div>'
            + weather(nm, p['lat'], p['lon'], tzs[0]) + gal + local_guide.render(p['slug'], e(nm), h2_class='lg') + attractions + moving
            + (f'<h2 id="guides">{e(nm)} in our guides</h2>' + blog.cards(CITY_POSTS[p['slug']][:4], e) if CITY_POSTS.get(p['slug']) else '')
            + lake_links(p['slug'])
            + f'<h2 id="nearby">Towns near {e(nm)}</h2><ul class="near">{near_html}</ul>'
            + faq_html + f'<h2 id="links">Official links</h2>{links}</div></main>'
            + footer(' Population: U.S. Census Bureau. Schools: NCES Common Core of Data.'))


def toc_html(items):
    return '<nav class="toc" aria-label="On this page"><p>On this page</p><ol>' + ''.join(f'<li><a href="#{a}">{t}</a></li>' for t, a in items) + '</ol></nav>'


# ================================================================ county pages
def county_page(k):
    nm = k['name']; lab = county_label(nm); reg = REGION_OF[nm]
    path = f'/counties/{slug(nm)}/'
    members = sorted([p for p in PLACES if nm in p['counties']], key=lambda x: -x['parts'][nm])
    in_places = sum(p['parts'][nm] for p in members if p['type'] == 'city')
    ds = county_districts(nm)
    sp = seat_place(k)
    ac = county_area_codes(nm)
    tz = TZ_NAME[county_tz(nm)]
    rows = [('Region', region_link(reg)), ('County seat', plink(sp) if sp else (e(k['seat']) or 'n/a')), ('Population (2020 Census)', n(k['pop2020']))]
    if k.get('est2025'): rows.append(('Population estimate (2025)', n(k['est2025'])))
    rows += [('Share of Tennessee', f"{k['pop2020'] / STATE_POP2020 * 100:.1f}%"), ('Land area', f"{n(k['land_sqmi'])} sq mi"),
             ('Density', f"{k['pop2020'] / k['land_sqmi']:,.1f} people per sq mi"),
             ('Cities, towns and communities', f'{len(members)} ({sum(p["type"] == "city" for p in members)} incorporated)'),
             ('School district' if len(ds) == 1 else 'School districts', ', '.join(district_link(lid) for lid in ds) or 'n/a'), ('Time zone', tz)]
    if ac: rows.append(('Area code' if len(ac) == 1 else 'Area codes', and_list(ac)))
    if k.get('website'): rows.append(('Official website', a_ext(k['website'], e(host(k['website'])))))
    facts = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    lst = ''.join(f'<li>{plink(p)}<span>{"town" if p["kind"] == "town" else "city" if p["type"] == "city" else "community (CDP)"}, pop. {n(p["pop2020"])}'
                  + (f' ({n(p["parts"][nm])} in this county)' if len(p['counties']) > 1 else '') + '</span></li>' for p in members)
    rank = sorted(COUNTIES, key=lambda c: -c['pop2020']).index(k) + 1
    area_rank = sorted(COUNTIES, key=lambda c: -c['land_sqmi']).index(k) + 1
    fq = [(f'What is the population of {lab}, Tennessee?', f"{lab} had {n(k['pop2020'])} residents at the 2020 Census, the {ordinal(rank)} most of Tennessee's 95 counties."
           + (f" The 2025 estimate is {n(k['est2025'])}." if k.get('est2025') else ''), None),
          (f'What is the county seat of {lab}?', f"The county seat is {k['seat']}." if k.get('seat') else 'See the county website.', None),
          (f'How big is {lab}?', f"{lab} covers about {n(k['land_sqmi'])} square miles of land, the {ordinal(area_rank)} largest of Tennessee's 95 counties.", None),
          (f'What cities and towns are in {lab}?', ((f"{lab} includes {', '.join(pname(p) for p in members[:8])} and {len(members) - 8} other communities.") if len(members) > 8 else f"{lab} includes {and_list(pname(p) for p in members)}.") if members else 'No incorporated cities or census-designated places are listed.', None),
          (f'What time zone is {lab} in?', f"{lab} is on {tz}.", None)]
    if ds:
        fq.append((f'What school district serves {lab}?', (f"{district_name(ds[0])} runs the public schools." if len(ds) == 1 else
                   f"Public schools are run by {', '.join(district_name(lid) for lid in ds[:-1])} and {district_name(ds[-1])}. Which one serves a home depends on the address."), None))
    if members and nm not in CONSOLIDATED.values():
        fq.append((f'How many people in {lab} live in a city or town?', f"About {in_places / k['pop2020'] * 100:.0f}% of residents live inside an incorporated city or town; the rest live in unincorporated areas served by the county.", None))
    faq_html, faq_ld = faq_block(fq, f'{e(lab)}: common questions')
    bg = PLACE_ABOUT.get('County:' + nm)
    about = (f'<p>{e(lab)} is in the {region_link(reg)} region of Tennessee, on {tz}. ' + (f'Its county seat is {plink(sp) if sp else e(k["seat"])}, and ' if k.get('seat') else '')
             + f'it had {n(k["pop2020"])} residents at the 2020 Census.</p>' + (f'<p>{bg}</p>' if bg else ''))
    title = next((t for t in (f'{lab}, Tennessee: Towns, Population, Schools & Map', f'{lab}, TN: Towns, Population, Schools & Map', f'{lab}, TN: Towns, Population & Map') if len(t) <= 60), f'{lab}, TN: Towns & Map')
    desc = fit_desc(f'{lab}, Tennessee guide: {n(k["pop2020"])} residents at the 2020 Census' + (f', county seat {k["seat"]}.' if k.get('seat') else '.'),
                    f'All {len(members)} cities, towns and communities, schools, map, facts and FAQs.', 'Plan a move or a visit.')
    crumbs = [('Home', '/'), ('Counties', '/counties/'), (lab, path)]
    others = ''.join(f'<li><a href="/counties/{slug(c)}/">{e(county_label(c))}</a></li>' for c in REGIONS[reg]['counties'] if c != nm)
    return (head(title, desc, path, 'article', k.get('image'), ({'@context': 'https://schema.org', '@type': 'AdministrativeArea', 'name': f'{lab}, Tennessee', 'url': BASE_URL + path, 'description': desc,
                 'geo': {'@type': 'GeoCoordinates', 'latitude': k['lat'], 'longitude': k['lon']}, 'containedInPlace': {'@type': 'State', 'name': 'Tennessee', 'url': BASE_URL + '/tennessee/'}}, crumbs_ld(crumbs), faq_ld))
            + header('/counties/') + hero(f'{e(lab)}, Tennessee', f'{e(n(k["pop2020"]))} residents, {e(reg)}', '', nm + ' county', crumbs)
            + '<main id="main" class="wrap page">' + toc_html([('About', 'about'), ('Facts', 'facts'), ('Towns', 'towns'), ('FAQ', 'faq')])
            + f'<div class="body"><h2 id="about">About {e(lab)}</h2><div class="prose">{about}</div>'
            + f'<h2 id="facts">Quick facts</h2><div class="facts"><table>{facts}</table>{locator_map(k["lat"], k["lon"], lab, nm)}</div>'
            + f'<h2 id="towns">Cities and towns in {e(lab)}</h2>' + (f'<ul class="near">{lst}</ul>' if lst else '<p>No incorporated cities or census-designated places.</p>')
            + faq_html + (f'<h2>Other counties in the {e(reg)} region</h2><ul class="links">{others}</ul>' if others else '') + '</div></main>'
            + footer(' Population and area: U.S. Census Bureau. Schools: NCES Common Core of Data.'))


# ================================================================ index pages
def cities_index():
    letters = sorted({p['name'][0] for p in PLACES})
    groups = ''.join(f'<h2 id="l-{c}">{c}</h2><ul class="near az">' + ''.join(
        f'<li data-n="{e(p["name"].lower())}">{plink(p)}<span>{e(county_label(p["county"]))}, pop. {n(p["pop2020"])}</span></li>'
        for p in PLACES if p['name'][0] == c) + '</ul>' for c in letters)
    alpha = ''.join(f'<a href="#l-{c}">{c}</a>' for c in letters)
    kind = lambda p: 'Town' if p['kind'] == 'town' else 'City' if p['type'] == 'city' else 'CDP'
    top = ''.join(f'<tr><td>{i}</td><td>{plink(p)}</td><td>{e(county_label(p["county"]))}</td><td>{kind(p)}</td><td class="r">{n(p["pop2020"])}</td></tr>'
                  for i, p in enumerate(RANKED[:25], 1))
    js = ("<script>(function(){var q=document.getElementById('q');q.addEventListener('input',function(){var v=q.value.trim().toLowerCase();"
          "document.querySelectorAll('.az li').forEach(function(li){li.hidden=v&&li.dataset.n.indexOf(v)<0});"
          "document.querySelectorAll('.az').forEach(function(u){var h=u.previousElementSibling;var any=[].some.call(u.children,function(l){return !l.hidden});u.hidden=!any;h.hidden=!any})})})();</script>")
    nc = sum(p['type'] == 'city' for p in PLACES)
    ntown = sum(p['kind'] == 'town' for p in PLACES)
    title = f'List of Cities in Tennessee: All {len(PLACES)} Cities & Towns A–Z'
    desc = fit_desc(f'Every Tennessee city and town: the {nc} incorporated cities and towns and {len(PLACES) - nc} census-designated places, with population, county and a guide to each.', 'Search by name.')
    crumbs = [('Home', '/'), ('Cities & towns', '/cities/')]
    body = (f'<div class="prose"><p>Tennessee has {nc} incorporated municipalities: {nc - ntown} cities and {ntown} towns, counting the consolidated '
            f'metro governments of Nashville, Hartsville and Lynchburg. The Census Bureau also counts {len(PLACES) - nc} unincorporated communities as census-designated places (CDPs), '
            f'such as Halls and Seymour near Knoxville and Fairfield Glade on the Cumberland Plateau. This directory covers all {len(PLACES)} of them.</p></div>'
            f'<label class="search"><span>Find a city or town</span><input id="q" type="search" autocomplete="off" placeholder="Type a name, e.g. Cookeville"></label>'
            f'<nav class="alpha" aria-label="Jump to letter">{alpha}</nav>{groups}'
            f'<h2 id="largest">The 25 largest places in Tennessee</h2><div class="tbl-wrap"><table class="tbl"><thead><tr><th>#</th><th>Name</th><th>County</th><th>Type</th><th class="r">Population (2020)</th></tr></thead><tbody>{top}</tbody></table></div>')
    items = [{'@type': 'ListItem', 'position': i, 'name': f'{pname(p)}, Tennessee', 'url': f'{BASE_URL}/cities/{p["slug"]}/'} for i, p in enumerate(PLACES, 1)]
    coll = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'List of Cities in Tennessee', 'description': desc, 'url': BASE_URL + '/cities/',
            'about': {'@type': 'State', 'name': 'Tennessee', 'url': BASE_URL + '/tennessee/'}, 'mainEntity': {'@type': 'ItemList', 'name': 'Cities and towns in Tennessee', 'numberOfItems': len(items), 'itemListElement': items}}
    return (head(title, desc, '/cities/', ld_objs=(coll, crumbs_ld(crumbs))) + header('/cities/')
            + hero('List of Cities and Towns in Tennessee (A–Z)', f'{len(PLACES)} places, from Memphis to Mountain City', '', 'cities index', crumbs)
            + f'<main id="main" class="wrap narrow">{body}</main>' + js + footer(' Population: U.S. Census Bureau, 2020 Census.'))


def counties_index():
    rows = ''.join(f'<tr><td><a href="/counties/{slug(k["name"])}/">{e(county_label(k["name"]))}</a></td><td>{e(k["seat"])}</td><td>{e(REGION_OF[k["name"]])}</td>'
                   f'<td class="r">{n(k["pop2020"])}</td><td class="r">{n(k["land_sqmi"])}</td></tr>' for k in sorted(COUNTIES, key=lambda c: -c['pop2020']))
    big = max(COUNTIES, key=lambda c: c['pop2020']); small = min(COUNTIES, key=lambda c: c['pop2020'])
    title = "Tennessee Counties: Map and Guide to All 95"
    desc = fit_desc("Map and guide to all 95 Tennessee counties: county seats, population, land area, time zones, towns and school districts for each one.", 'Pick a county to start.')
    crumbs = [('Home', '/'), ('Counties', '/counties/')]
    body = (f'<div class="split">{county_map()}<div class="prose"><p>Tennessee is divided into 95 counties. {e(big["name"])} County, home of Memphis, is the most populous, with '
            f'{n(big["pop2020"])} residents at the 2020 Census, and {e(small["name"])} County is the least populous, with {n(small["pop2020"])}. '
            f'Nashville, Hartsville and Lynchburg each share a consolidated government with their county.</p>'
            f'<p>30 counties in the eastern part of the state keep Eastern Time; the other 65 keep Central Time. Most counties run one school system, '
            f'and some cities run their own, so check which district serves an address.</p></div></div>'
            f'<div class="tbl-wrap"><table class="tbl"><thead><tr><th>County</th><th>Seat</th><th>Region</th><th class="r">Population (2020)</th><th class="r">Land (sq mi)</th></tr></thead><tbody>{rows}</tbody></table></div>')
    return (head(title, desc, '/counties/', ld_objs=(crumbs_ld(crumbs),)) + header('/counties/')
            + hero("Tennessee's counties", '95 counties across East, Middle and West Tennessee', '', 'counties index', crumbs)
            + f'<main id="main" class="wrap">{body}</main>' + footer(' Population and area: U.S. Census Bureau.'))


def region_page(r):
    v = REGIONS[r]; path = f'/regions/{v["slug"]}/'
    full = r if 'Tennessee' in r else f'{r}, Tennessee'
    members = sorted([p for p in PLACES if REGION_OF[p['county']] == r], key=lambda x: -x['pop2020'])
    pop = sum(COUNTY[c]['pop2020'] for c in v['counties'])
    land = sum(COUNTY[c]['land_sqmi'] for c in v['counties'])
    ncity = sum(p['type'] == 'city' for p in members)
    lst = ''.join(f'<li>{plink(p)}<span>{e(county_label(p["county"]))}, pop. {n(p["pop2020"])}</span></li>' for p in members)
    cts = ''.join(f'<li><a href="/counties/{slug(c)}/">{e(county_label(c))}</a><span>pop. {n(COUNTY[c]["pop2020"])}</span></li>' for c in v['counties'])
    title = next((t for t in (f'{full}: Cities, Counties & Travel Guide', f'{r}: Cities, Counties & Travel Guide', f'{full}: Region Guide', f'{r}: Region Guide') if len(t) <= 60), f'{r} Region Guide')
    desc = fit_desc(f'{r} region of Tennessee: {n(pop)} residents across {len(v["counties"])} counties and {len(members)} cities, towns and communities.',
                    'What living here is like, what to see and a guide to every town.')
    crumbs = [('Home', '/'), ('Regions', '/regions/'), (r, path)]
    cnames = [county_label(c) for c in v['counties']]
    clist = ', '.join(cnames[:-1]) + ' and ' + cnames[-1]
    tzs = {TZ_NAME[county_tz(c)] for c in v['counties']}
    fq = [(f'What counties are in the {r} region?', f"The {r} region covers {len(cnames)} counties: {clist}.", None),
          (f'What is the population of the {r} region?', f"About {n(pop)} people lived in the region at the 2020 Census, about {pop / STATE_POP2020 * 100:.1f}% of Tennessee's population.", None),
          (f'How big is the {r} region?', f"Its counties cover about {n(land)} square miles of land.", None),
          (f'What time zone is the {r} region in?', (f"The whole region is on {tzs.pop()}." if len(tzs) == 1 else
           f"Most of the region is on {TZ_NAME[county_tz(v['counties'][0])]}, but " + ', '.join(county_label(c) for c in v['counties'] if county_tz(c) != county_tz(v['counties'][0]))
           + f" {'keeps' if sum(county_tz(c) != county_tz(v['counties'][0]) for c in v['counties']) == 1 else 'keep'} {TZ_NAME['America/Chicago' if county_tz(v['counties'][0]) == 'America/New_York' else 'America/New_York']}."), None)]
    if members:
        top = members[0]
        fq.append((f'What is the largest city in the {r} region?',
                   f"{pname(top)} is the largest, with {n(top['pop2020'])} residents at the 2020 Census.", None))
        fq.append((f'How many cities and towns are in the {r} region?',
                   f"This guide lists {len(members)}: {ncity} incorporated cities and towns" + (f" and {len(members) - ncity} census-designated place{'s' if len(members) - ncity != 1 else ''}." if len(members) > ncity else '.'), None))
    faq_html, faq_ld = faq_block(fq, f'{e(r)}: common questions')
    place_ld = {'@context': 'https://schema.org', '@type': 'Place', 'name': full, 'url': BASE_URL + path, 'description': desc,
                'containedInPlace': {'@type': 'State', 'name': 'Tennessee', 'url': BASE_URL + '/tennessee/'},
                'containsPlace': [{'@type': 'AdministrativeArea', 'name': f'{c}, Tennessee', 'url': f'{BASE_URL}/counties/{slug(c0)}/'} for c, c0 in zip(cnames, v['counties'])]}
    return (head(title, desc, path, ld_objs=(place_ld, crumbs_ld(crumbs), faq_ld)) + header('/regions/')
            + hero(e(full), f'{n(pop)} residents, {len(members)} cities, towns and communities', '', r, crumbs)
            + f'<main id="main" class="wrap"><div class="split">{county_map(v["counties"], labels=False)}<div class="prose"><p>{e(v["desc"])}</p>'
            + f'<h2>Living in {e(r)}</h2><p>{e(v["living"])}</p><h2>Visiting {e(r)}</h2><p>{e(v["visit"])}</p></div></div>'
            + f'<h2>Counties in {e(r)}</h2><ul class="near">{cts}</ul><h2>Cities and towns in {e(r)}</h2><ul class="near">{lst}</ul>'
            + faq_html + '</main>'
            + footer(' Population and area: U.S. Census Bureau, 2020 Census.'))


def regions_index():
    cards = ''
    for r, v in REGIONS.items():
        pop = sum(COUNTY[c]['pop2020'] for c in v['counties'])
        cards += (f'<li><a href="/regions/{v["slug"]}/"><b>{e(r)}</b></a><span>{n(pop)} residents in {len(v["counties"])} counties</span>'
                  f'<p>{e(v["desc"].split(". ")[0])}.</p></li>')
    crumbs = [('Home', '/'), ('Regions', '/regions/')]
    return (head('Regions of Tennessee: Nine Areas to Live and Explore', fit_desc('The nine regions of Tennessee, from the Tri-Cities and the Smokies to Nashville, the Upper Cumberland and Memphis.', 'Cities, counties and what each area is like.'),
                 '/regions/', ld_objs=(crumbs_ld(crumbs),)) + header('/regions/')
            + hero('Regions of Tennessee', 'Nine regions across the three Grand Divisions, each built from whole counties', '', 'regions', crumbs)
            + f'<main id="main" class="wrap"><div class="split">{county_map()}<ul class="regions">{cards}</ul></div></main>' + footer())


def zip_page():
    rows = ''
    for p in PLACES:
        zl, _ = zips_for(p)
        if zl: rows += f'<tr><td>{plink(p)}</td><td>{e(county_label(p["county"]))}</td><td>{", ".join(zl)}</td></tr>'
    allz = sorted({z for v in ZIPS.values() for z in v['zips']})
    fq = [('What ZIP codes does Tennessee use?', 'Nearly all Tennessee ZIP codes start with 370 to 385; the exception is 42223, the Kentucky ZIP code for Fort Campbell, which reaches into the Clarksville area. Nashville-area codes start with 370 and 372, Chattanooga with 374, Memphis with 380 and 381, Knoxville with 377 to 379, and the Tri-Cities with 376.', None),
          ('Why does my mailing address name a different town?', 'The Postal Service names each ZIP code after its main post office, so homes outside a city limit, or in a census-designated place, often have a nearby city in their mailing address.', None),
          ('How were these ZIP codes matched to towns?', 'We used the Census Bureau\'s 2020 relationship file between ZIP Code Tabulation Areas and places, listing a ZIP code when a meaningful share of it falls inside the town. Always confirm an address with USPS.', None)]
    faq_html, faq_ld = faq_block(fq, 'Tennessee ZIP code questions')
    crumbs = [('Home', '/'), ('ZIP codes', '/tennessee-zip-codes/')]
    return (head('Tennessee ZIP Codes by City and Town', fit_desc('Tennessee ZIP codes for every city, town and census-designated place, from Memphis and Nashville to Knoxville, Chattanooga and Johnson City.', 'Look up a town to see its ZIP codes.'),
                 '/tennessee-zip-codes/', ld_objs=(crumbs_ld(crumbs), faq_ld)) + header()
            + hero('Tennessee ZIP codes', f'{len(allz)} ZIP codes across {sum(1 for p in PLACES if zips_for(p)[0])} cities, towns and communities', '', 'zip', crumbs)
            + f'<main id="main" class="wrap narrow"><div class="tbl-wrap"><table class="tbl"><thead><tr><th>City or town</th><th>County</th><th>ZIP codes</th></tr></thead><tbody>{rows}</tbody></table></div>{faq_html}</main>'
            + footer(' ZIP-to-place matching: U.S. Census Bureau 2020 ZCTA relationship file.'))


AREA_CODES = [
    ('901', 'Memphis and Shelby County, plus Tipton and Fayette counties.'),
    ('731', 'West Tennessee outside the Memphis area: Jackson, Dyersburg, Union City, Paris and Martin.'),
    ('615', 'Nashville and the surrounding Middle Tennessee counties. Area code 629 overlays it, so local calls need ten digits.'),
    ('629', 'An overlay on the same area as 615, added in 2015. New numbers in the Nashville area can get either code.'),
    ('931', 'The rest of Middle Tennessee around the Nashville area: Clarksville, Columbia, Cookeville, Tullahoma and Crossville.'),
    ('865', 'Knoxville and the surrounding counties, including Oak Ridge, Maryville and the Sevier County resort towns.'),
    ('423', 'Chattanooga and southeast Tennessee, the Tri-Cities of Johnson City, Kingsport and Bristol, and the northeast corner. Area code 729 overlays it, so local calls need ten digits.'),
    ('729', 'An overlay on the same area as 423. Ten-digit dialing began on August 5, 2025, and new numbers could get 729 from September 5, 2025.'),
]


def area_code_page():
    def biggest(code, k=8):
        return ', '.join(plink(p) for p in [p for p in RANKED if code in area_codes(p)][:k])
    fq = [('What are the area codes in Tennessee?', 'Tennessee has eight: 901 (Memphis), 731 (West Tennessee), 615 and 629 (Nashville area), 931 (surrounding Middle Tennessee), 865 (Knoxville), and 423 and 729 (Chattanooga and the Tri-Cities).', None),
          ('Do I need to dial 10 digits in Nashville?', 'Yes. Because 615 and 629 share the same area, local calls there need the area code plus the seven-digit number.', None),
          ('What area code is Memphis?', 'Memphis and most of Shelby County use 901.', None),
          ('What area code is Knoxville?', 'Knoxville uses 865. Chattanooga, Johnson City, Kingsport and Bristol use 423, and newer numbers there can be 729.', None)]
    faq_html, faq_ld = faq_block(fq, 'Tennessee area code questions')
    crumbs = [('Home', '/'), ('Area codes', '/tennessee-area-codes/')]
    secs = ''.join(f'<h2>{c}</h2><p>{e(t)} Largest places: {biggest(c)}.</p>' for c, t in AREA_CODES)
    return (head('Tennessee Area Codes: Map and Cities for All 8 Codes', fit_desc('Tennessee area codes explained: 901 Memphis, 731 West Tennessee, 615 and 629 Nashville, 931 Middle Tennessee, 865 Knoxville, 423 and 729 Chattanooga.', 'See which code each town uses.'),
                 '/tennessee-area-codes/', ld_objs=(crumbs_ld(crumbs), faq_ld)) + header()
            + hero('Tennessee area codes', 'Eight area codes, from 901 in Memphis to 423 and 729 in the Tri-Cities', '', 'area codes', crumbs)
            + f'<main id="main" class="wrap narrow prose">{county_map(labels=False)}{secs}<p class="src">Area codes for each town follow its county, using the area code boundaries published by NANPA and the Tennessee Public Utility Commission. A few phone exchanges near a boundary cross county lines.</p>{faq_html}</main>'
            + footer())


def simple_page(path, title, desc, h1, sub, body, typ='WebPage'):
    crumbs = [('Home', '/'), (h1, path)]
    return (head(title, desc, path, ld_objs=({'@context': 'https://schema.org', '@type': typ, 'name': title, 'url': BASE_URL + path}, crumbs_ld(crumbs)))
            + header() + hero(e(h1), sub, '', h1, crumbs) + f'<main id="main" class="wrap narrow prose">{body}</main>' + footer())


ABOUT = f'''<p>Tennessee Information is an independent guide to the State of Tennessee. It has a page for every incorporated city and town and every census-designated place in the state, each of the 95 counties, and nine regions, plus guides for people moving to or visiting Tennessee.</p>
<h2>Where the information comes from</h2><p>Population, land area and ZIP code boundaries come from the U.S. Census Bureau (2010 and 2020 Censuses and the Vintage 2025 estimates). School and district data comes from the National Center for Education Statistics. Tax, license and voting rules link to the Tennessee state agencies that publish them. Background text is written by our editors from public sources, and photos come from Wikimedia Commons with the photographer and license shown under each one. Weather forecasts load live from Open-Meteo.</p>
<h2>What we are not</h2><p>We are not part of, or endorsed by, the State of Tennessee or any city or county government. For official business, follow the government links on each page.</p>
<h2>Corrections</h2><p>If something is out of date or wrong, <a href="/contact/">tell us</a> and we will fix it.</p>'''
CONTACT = f'''<p>Questions, corrections and suggestions about any Tennessee city, county or guide are welcome.</p>
<p>Email: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a></p>
<p>When reporting a correction, include the page address and, if you can, a source for the right information.</p>'''
ADVERTISE = f'''<p>Tennessee Information reaches people researching a move to Tennessee or planning a trip, town by town. Banner placements and sponsorships are available on city, county, region and guide pages.</p>
<p>Email <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a> with the area and audience you want to reach.</p>'''
ANALYTICS_TEXT = ('<h2>Analytics</h2><p>We use Google Analytics, loaded through Google Tag Manager, to count visits and see which pages are useful. It sets cookies and collects data such as your browser, approximate location and the pages you view. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics opt-out add-on</a> or by blocking cookies.</p>'
                  if GTM_ID or ANALYTICS_ID else '<h2>Analytics</h2><p>This site does not currently use analytics or tracking cookies. If we add a visitor-counting service such as Google Analytics, this policy will say so first.</p>')
PRIVACY = f'''<p><em>Last updated: December 12, 2026</em></p>
<h2>Information we collect</h2><p>This site has no accounts or sign-up forms. If you email us, we keep your message and address only to reply.</p>
<h2>Weather and fonts</h2><p>City pages request a forecast from Open-Meteo using the town's coordinates, not your location. Fonts load from Google Fonts, which receives your IP address as part of the request.</p>
{ANALYTICS_TEXT}
<h2>Advertising</h2><p>If we show ads, advertisers or ad networks may use cookies to measure them. We do not sell personal information.</p>
<h2>Children</h2><p>This site is not directed at children under 13, and we do not knowingly collect their information.</p>
<h2>Contact</h2><p>Questions about this policy: <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>.</p>'''


def not_found():
    big = ''.join(f'<li>{plink(p)}</li>' for p in RANKED[:8])
    return (head('Page Not Found | Tennessee Information', 'This page does not exist. Find a Tennessee city, town or county from the directory.', '/404.html', noindex=True)
            + header() + hero('That page isn\'t here', 'The address may be mistyped, or the page may have moved.', '', '404')
            + f'<main id="main" class="wrap narrow prose"><p>Try the <a href="/cities/">cities and towns directory</a> or the <a href="/counties/">county list</a>. Popular places:</p><ul class="links">{big}</ul></main>' + footer())


# ================================================================ server config
HTACCESS = r'''# Tennessee Information - Apache config (only if the site is ever served from Apache). Cloudflare uses worker/index.js and _headers.
Options -Indexes
ErrorDocument 404 /404.html
<IfModule mod_rewrite.c>
RewriteEngine On
# one hop to https://tennesseeinformation.com/...
RewriteCond %{HTTP_HOST} ^www\. [NC,OR]
RewriteCond %{HTTP:X-Forwarded-Proto} !https
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://tennesseeinformation.com/$1 [R=301,L]
RewriteCond %{THE_REQUEST} \s/+(.*?/)?index\.html[\s?]
RewriteRule ^ /%1 [R=301,L,NE]
</IfModule>
<IfModule mod_headers.c>
Header set Cache-Control "public, max-age=600, no-transform"
<FilesMatch "\.(css|svg|png|jpg|ico|woff2)$">
Header set Cache-Control "public, max-age=2592000"
</FilesMatch>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
</IfModule>
'''
HEADERS = '''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Strict-Transport-Security: max-age=31536000
  Cache-Control: public, max-age=600, no-transform
/assets/*
  Cache-Control: public, max-age=2592000
'''


def lake_links(s):
    """'Lake levels nearby' block for towns next to a lake with its own page (lakes_content.py)."""
    import lakes, lakes_site
    return lakes.town_block(s, lakes_site)


# ================================================================ build
def write(rel, content):
    p = os.path.join(OUT, rel.lstrip('/'))
    if p.endswith('/'): p += 'index.html'
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(content)


def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(HERE, 'static'), OUT)
    os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
    open(os.path.join(OUT, 'assets', 'site.css'), 'w').write(CSS)
    urls = []
    hashes = {}
    hidden = set()   # pages tagged noindex: built and kept in lastmod.json, but left out of the sitemap
    def put(path, html_):
        write(path, html_); urls.append(path)
        if 'content="noindex' in html_[:3000]: hidden.add(path)
        hashes[path] = hashlib.sha256(html_.encode('utf-8')).hexdigest()
    ctx = dict(PLACES=PLACES, COUNTIES=COUNTIES, COUNTY=COUNTY, RANKED=RANKED, REGIONS=REGIONS, REGION_OF=REGION_OF, STATE_POP2020=STATE_POP2020, STATE_EST2025=STATE_EST2025,
               head=head, header=header, footer=footer, hero=hero, crumbs_ld=crumbs_ld, faq_block=faq_block, toc_html=toc_html, county_map=county_map,
               fit_desc=fit_desc, e=e, n=n, slug=slug, plink=plink, pname=pname, a_ext=a_ext, county_label=county_label, L=L, CUSTOM=CUSTOM, ridges=ridges,
               BASE_URL=BASE_URL, ARTS=ARTS, county_paths=county_paths, EASTERN=EASTERN, blog_block=lambda arts, title, k=4: blog.block(arts, title, e, k))
    put('/', pages.home(ctx))
    put('/tennessee/', pages.tennessee(ctx))
    put('/moving-to-tennessee/', pages.moving(ctx))
    put('/visit-tennessee/', pages.visiting(ctx))
    if ARTS:
        put('/blog/', blog.index_page(ARTS, ctx))
        for a in ARTS: put(f'/blog/{a["slug"]}/', blog.article_page(a, ARTS, ctx))
    import lakes, lakes_site   # lake level pages; python3 build/lakes.py refreshes them daily
    for path, html_ in lakes.pages(lakes_site): put(path, html_)
    put('/regions/', regions_index())
    for r in REGIONS: put(f'/regions/{REGIONS[r]["slug"]}/', region_page(r))
    put('/counties/', counties_index())
    for k in COUNTIES: put(f'/counties/{slug(k["name"])}/', county_page(k))
    put('/cities/', cities_index())
    for p in PLACES: put(f'/cities/{p["slug"]}/', place_page(p))
    put('/tennessee-zip-codes/', zip_page())
    put('/tennessee-area-codes/', area_code_page())
    put('/about/', simple_page('/about/', 'About Tennessee Information | Independent Tennessee Guide', fit_desc('About Tennessee Information: an independent, free guide to every Tennessee city, town and county, with sources for every figure.', 'Who we are and how the site works.'), 'About Tennessee Information', 'An independent, plain-language guide to Tennessee.', ABOUT, 'AboutPage'))
    put('/contact/', simple_page('/contact/', 'Contact Tennessee Information', fit_desc('Contact Tennessee Information with questions, corrections or suggestions about any Tennessee city, town, county or guide.', 'We read every message.'), 'Contact us', 'Questions and corrections are welcome.', CONTACT, 'ContactPage'))
    put('/privacy/', simple_page('/privacy/', 'Privacy Policy | Tennessee Information', fit_desc('Privacy policy for tennesseeinformation.com: what information we collect, how cookies, analytics and third-party services are used, and your choices.'), 'Privacy policy', 'How tennesseeinformation.com handles information.', PRIVACY))
    put('/advertise/', simple_page('/advertise/', 'Advertise on Tennessee Information', fit_desc('Advertise on Tennessee Information and reach people researching a move to Tennessee or planning a trip, with placements on city, county and region pages.'), 'Advertise with us', 'Reach people planning a Tennessee move or trip.', ADVERTISE))
    write('/404.html', not_found())
    # lastmod = the day a page's HTML last changed (not the build date), so search engines can trust it
    # and the IndexNow job only resubmits pages that really changed. State is kept in build/data/lastmod.json.
    state_path = os.path.join(HERE, 'data', 'lastmod.json')
    try: state = json.load(open(state_path, encoding='utf-8'))
    except (OSError, ValueError): state = {}
    new_state = {}
    for u in urls:
        old = state.get(u)
        new_state[u] = old if old and old[0] == hashes[u] else [hashes[u], TODAY]
    json.dump(new_state, open(state_path, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{BASE_URL}{u}</loc><lastmod>{new_state[u][1]}</lastmod></url>\n' for u in urls if u not in hidden) + '</urlset>\n'
    write('/sitemap.xml', sm)
    write('/robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n')
    write('/.htaccess', HTACCESS)
    write('/.assetsignore', '.htaccess\n')   # Cloudflare: don't serve the Apache config
    write('/_headers', HEADERS)
    write(f'/{INDEXNOW_KEY}.txt', INDEXNOW_KEY)
    for extra_key in INDEXNOW_KEYS_EXTRA:
        write(f'/{extra_key}.txt', extra_key)
    print(f'Left {len(hidden)} small-place pages out of the sitemap (noindex).')
    print(f'Built {len(urls)} pages into public/ ({len(PLACES)} cities and towns, {len(COUNTIES)} counties, {len(REGIONS)} regions).')


if __name__ == '__main__':
    main()
