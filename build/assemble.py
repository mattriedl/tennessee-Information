#!/usr/bin/env python3
"""Tennessee Information - data assembler.

Combines the raw downloads in build/sources/ (Census, Wikidata, Wikipedia, Commons)
into build/data/places.json and build/data/counties.json, which the site generator reads.

Raw sources (re-download with build/fetch_census.py and build/fetch_sources.py):
  census_raw.json   2020 Census redistricting counts (P1), 2010 Census counts, Vintage 2024 estimates,
                    2020 Gazetteer place list (land area, internal point)
  county_gaz.json   2020 Gazetteer counties
  wd.json           Wikidata per GNIS ID: Wikipedia article, image, official website, elevation, seat
  wiki.json         Wikipedia lead text (REST API)
  images.json       Wikimedia Commons photos per place (author + license)
Run: python3 build/assemble.py
"""
import json, os, re
from urllib.parse import unquote

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, DATA = os.path.join(HERE, 'sources'), os.path.join(HERE, 'data')


def load(name, default=None):
    p = os.path.join(SRC, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default


raw = load('census_raw.json')
wd = load('wd.json', {})
wiki = load('wiki.json', {})
images = load('images.json', {})
cgaz = load('county_gaz.json', [])
geo = json.load(open(os.path.join(DATA, 'tennessee_counties_geo.json')))['counties']

# Hand-checked corrections: values Wikidata gets wrong or lacks.
WEBSITE_FIX = {}
DROP_SITE = ()
# Census names for the consolidated city-county governments, shortened to the names people use.
NAME_FIX = {'Nashville-Davidson metropolitan government (balance)': 'Nashville', 'Hartsville/Trousdale County': 'Hartsville',
            'Lynchburg, Moore County metropolitan government': 'Lynchburg'}
CITY_LSAD = ('25', '43', '00', 'MG')  # 25 city, 43 town, 00/MG consolidated governments; 57 = census-designated place


def inside(lon, lat, ring):
    c = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]; xj, yj = ring[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi + 1e-12) + xi:
            c = not c
        j = i
    return c


def county_of(lon, lat):
    for k in geo:
        if any(inside(lon, lat, r) for r in k['rings']):
            return k['name']
    # fall back to the nearest ring vertex
    best = min(((x - lon) ** 2 + (y - lat) ** 2, k['name']) for k in geo for r in k['rings'] for x, y in r)
    return best[1]


def wiki_for(item):
    art = item.get('article')
    if not art: return {}, None
    t = unquote(art.split('/wiki/')[1])
    return wiki.get(t, {}), art


def commons_main(item):
    img = item.get('image')
    if not img: return None, None
    f = unquote(img.split('Special:FilePath/')[-1]).replace('_', ' ')
    from urllib.parse import quote
    return f'https://commons.wikimedia.org/wiki/Special:FilePath/{quote(f.replace(" ", "_"))}?width=960', f


def year(v):
    m = re.match(r'^-?(\d{4})', v or '')
    return m.group(1) if m else ''


def clean_name(n):
    return NAME_FIX.get(n) or re.sub(r' (city|town|CDP)$', '', n)


def slugify(s): return re.sub(r'[^a-z0-9]+', '-', s.lower().replace("'", '')).strip('-')



# Elevation (Dec 2026 fact check): wd.json keeps Wikidata's number without its unit, and some places are
# recorded in feet, others in metres. build/fetch_elev.py saves each value with its unit, plus the USGS ground
# elevation at the place's map point. Use Wikidata's figure when it is within 300 ft of USGS, otherwise USGS.
_ELEV = json.load(open(os.path.join(SRC, 'elev_check.json'))) if os.path.exists(os.path.join(SRC, 'elev_check.json')) else {}
ELEV_LOG = {'wikidata': 0, 'usgs': 0, 'none': 0}


def pick_elev(geoid):
    r = _ELEV.get(geoid) or {}
    wd, ref = r.get('wd_ft'), r.get('usgs_wd_ft') if r.get('usgs_wd_ft') is not None else r.get('usgs_census_ft')
    if wd is not None and (ref is None or abs(wd - ref) <= 300):
        ELEV_LOG['wikidata'] += 1; return wd
    if ref is not None:
        if wd is not None: print(f"  elevation: {r.get('name')} Wikidata {wd} ft vs USGS {ref} ft, using USGS")
        ELEV_LOG['usgs'] += 1; return ref
    ELEV_LOG['none'] += 1; return None


places = []
for p in raw['places']:
    g = p['GEOID']; gn = str(int(p['ANSICODE']))
    item = wd.get(gn, {})
    name = clean_name(p['NAME'])
    lat, lon = float(p['INTPTLAT']), float(p['INTPTLONG'])
    w, art = wiki_for(item)
    img, imgfile = commons_main(item)
    pop20 = raw['pop20'].get(g, [0])[0]
    pop10 = raw['pop10'].get(g, [None])[0]
    est = raw['est'].get(g, [None])[0]
    change = ''
    if pop10:
        change = f'{(pop20 - pop10) / pop10 * 100:+.1f}%'
    places.append({
        'name': name, 'geoid': g, 'type': 'city' if p['LSAD'] in CITY_LSAD else 'cdp',
        'kind': 'town' if p['LSAD'] == '43' else ('city' if p['LSAD'] in CITY_LSAD else 'cdp'),
        'county': county_of(lon, lat), 'pop2020': pop20, 'pop2010': pop10, 'change': change, 'est2024': est,
        'land_sqmi': float(p['ALAND_SQMI']), 'water_sqmi': float(p['AWATER_SQMI'] or 0), 'lat': lat, 'lon': lon,
        'elev_ft': pick_elev(g),
        'website': '' if any(d in item.get('website', '') for d in DROP_SITE) else WEBSITE_FIX.get(name, item.get('website', '')), 'wiki_url': art or '',
        'summary': w.get('extract') or w.get('summary') or '', 'image': img, 'image_file': imgfile,
        'photos': images.get(gn, []),
    })

# Two or more places share a name (Halls, Oak Grove, Walnut Grove): their pages get the county in the address.
from collections import Counter
dup = Counter(p['name'] for p in places)
for p in places:
    p['slug'] = slugify(p['name'] + (f" {p['county']} County" if dup[p['name']] > 1 else ''))
    if dup[p['name']] > 1: p['label'] = f"{p['name']} ({p['county']} County)"

pops = {k: v for k, v in raw['pop20'].items() if len(k) == 5}
counties = []
for r in cgaz:
    g = r['GEOID']; gn = str(int(r['ANSICODE']))
    item = wd.get(gn, {})
    name = re.sub(r' County$', '', r['NAME'])
    w, art = wiki_for(item)
    img, imgfile = commons_main(item)
    counties.append({
        'name': name, 'geoid': g, 'pop2020': pops.get(g, [0])[0], 'est2024': raw['est'].get(g, [None])[0],
        'land_sqmi': float(r['ALAND_SQMI']), 'lat': float(r['INTPTLAT']), 'lon': float(r['INTPTLONG']),
        'seat': item.get('seatLabel', ''), 'website': item.get('website', ''),
        'wiki_url': art or '', 'summary': w.get('extract') or w.get('summary') or '', 'image': img, 'image_file': imgfile,
    })

json.dump(sorted(places, key=lambda x: x['name']), open(os.path.join(DATA, 'places.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
json.dump(sorted(counties, key=lambda x: x['name']), open(os.path.join(DATA, 'counties.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print(f'{len(places)} places ({sum(p["type"] == "city" for p in places)} cities), {len(counties)} counties; '
      f'{sum(1 for p in places if p["summary"])} place summaries, {sum(1 for p in places if p["photos"])} with photo galleries')
print(f"elevations: {ELEV_LOG['wikidata']} from Wikidata, {ELEV_LOG['usgs']} from USGS, {ELEV_LOG['none']} without a figure")
