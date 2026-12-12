#!/usr/bin/env python3
"""Tennessee Information - raw data downloader (runs in GitHub Actions; government sites block most cloud IPs).

Writes into build/sources/:
  census_raw.json  2020 Gazetteer places (land area, internal point), 2020 Census counts (P1_001N),
                   2010 Census counts (P001001) and Vintage 2024 estimates, keyed by GEOID
  county_gaz.json  2020 Gazetteer counties
  wd.json          Wikidata per GNIS ID: Wikipedia article, image, website, inception, elevation,
                   Commons category, county seat
and into build/data/:
  place_zips.json  ZIP codes per place (2020 ZCTA-to-place relationship file) with USPS area codes
  schools.json     public schools (NCES Common Core of Data via the Urban Institute Education Data API)

Each file is skipped when it already exists, unless FORCE=1. Run: python3 build/fetch_census.py
"""
import csv, io, json, os, re, sys, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SRC, DATA = os.path.join(HERE, 'sources'), os.path.join(HERE, 'data')
os.makedirs(SRC, exist_ok=True); os.makedirs(DATA, exist_ok=True)
UA = 'TennesseeInformationBot/1.0 (https://tennesseeinformation.com; site build script)'
ST, ABBR = '47', 'TN'
FORCE = os.environ.get('FORCE') == '1'


def get(url, data=None, accept=None, tries=6):
    for i in range(tries):
        try:
            h = {'User-Agent': UA}
            if accept: h['Accept'] = accept
            req = urllib.request.Request(url, data=data, headers=h)
            return urllib.request.urlopen(req, timeout=180).read()
        except Exception as ex:
            print(f'  {type(ex).__name__} {ex} for {url[:100]}, retry {i + 1}', flush=True); time.sleep(10 * (i + 1))
    raise SystemExit(f'giving up on {url}')


def need(path): return FORCE or not os.path.exists(path)


def tsv(raw):
    rows = list(csv.reader(io.StringIO(raw.decode('latin-1')), delimiter='\t'))
    head = [h.strip() for h in rows[0]]
    return [{k: v.strip() for k, v in zip(head, r)} for r in rows[1:] if r]


def census_api(url):
    rows = json.loads(get(url))
    return [dict(zip(rows[0], r)) for r in rows[1:]]


# ---------------------------------------------------------------- Census
raw_path = os.path.join(SRC, 'census_raw.json')
if need(raw_path):
    G = 'https://www2.census.gov/geo/docs/maps-data/data/gazetteer/2020_Gazetteer/'
    places = tsv(get(G + f'2020_gaz_place_{ST}.txt'))
    counties = tsv(get(G + f'2020_gaz_counties_{ST}.txt'))
    json.dump(counties, open(os.path.join(SRC, 'county_gaz.json'), 'w'), indent=0)
    pop20, pop10, est = {}, {}, {}
    # 2020 Census counts (P1_001N) from the PL 94-171 redistricting file (legacy pipe-delimited format)
    import zipfile
    z = zipfile.ZipFile(io.BytesIO(get(f'https://www2.census.gov/programs-surveys/decennial/2020/data/01-Redistricting_File--PL_94-171/Tennessee/{ABBR.lower()}2020.pl.zip')))
    geo = {}
    for line in z.read(f'{ABBR.lower()}geo2020.pl').decode('latin-1').splitlines():
        f = line.split('|')
        if f[2] in ('040', '050', '160') and f[4] == '00': geo[f[7]] = (f[8].split('US')[-1], f[87] if len(f) > 87 else '')
    for line in z.read(f'{ABBR.lower()}000012020.pl').decode('latin-1').splitlines():
        f = line.split('|')
        if f[4] in geo:
            g, name = geo[f[4]]
            pop20[g] = [int(f[5]), name]
    # 2010 Census counts (CENSUS2010POP) from the Vintage 2020 population estimates file
    try:
        for r in csv.DictReader(io.StringIO(get(f'https://www2.census.gov/programs-surveys/popest/datasets/2010-2020/cities/SUB-EST2020_{ST}.csv', tries=3).decode('latin-1'))):
            v = (r.get('CENSUS2010POP') or '').strip()
            if not v.isdigit(): continue
            if r['SUMLEV'] == '162': pop10[ST + r['PLACE']] = [int(v), r['NAME']]
            elif r['SUMLEV'] == '050': pop10[ST + r['COUNTY']] = [int(v), r['NAME']]
            elif r['SUMLEV'] == '040': pop10[ST] = [int(v), r['NAME']]
    except SystemExit:
        print('  2010 counts unavailable, continuing without them', flush=True)
    sub = csv.DictReader(io.StringIO(get(f'https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/cities/totals/sub-est2024_{ST}.csv').decode('latin-1')))
    for r in sub:
        if r['SUMLEV'] == '162': est[ST + r['PLACE']] = [int(r['POPESTIMATE2024']), r['NAME']]
        elif r['SUMLEV'] == '050': est[ST + r['COUNTY']] = [int(r['POPESTIMATE2024']), r['NAME']]
        elif r['SUMLEV'] == '040': est[ST] = [int(r['POPESTIMATE2024']), r['NAME']]
    json.dump({'pop20': pop20, 'pop10': pop10, 'est': est, 'places': places}, open(raw_path, 'w'), indent=0)
    print(f'census: {len(places)} places, {len(counties)} counties, {len(est)} estimates', flush=True)
raw = json.load(open(raw_path))
cgaz = json.load(open(os.path.join(SRC, 'county_gaz.json')))

# ---------------------------------------------------------------- Wikidata
wd_path = os.path.join(SRC, 'wd.json')
if need(wd_path):
    gnis = [str(int(p['ANSICODE'])) for p in raw['places']] + [str(int(c['ANSICODE'])) for c in cgaz]
    out = {}
    for i in range(0, len(gnis), 150):
        vals = ' '.join(f'"{g}"' for g in gnis[i:i + 150])
        q = f'''SELECT ?gnis ?item ?article ?image ?website ?inception ?elev ?commons ?seatLabel WHERE {{
 VALUES ?gnis {{ {vals} }} ?item wdt:P590 ?gnis.
 OPTIONAL {{ ?item wdt:P18 ?image }} OPTIONAL {{ ?item wdt:P856 ?website }} OPTIONAL {{ ?item wdt:P571 ?inception }}
 OPTIONAL {{ ?item wdt:P2044 ?elev }} OPTIONAL {{ ?item wdt:P373 ?commons }} OPTIONAL {{ ?item wdt:P36 ?seat }}
 OPTIONAL {{ ?article schema:about ?item; schema:isPartOf <https://en.wikipedia.org/> }}
 SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}'''
        d = json.loads(get('https://query.wikidata.org/sparql', urllib.parse.urlencode({'query': q}).encode(), 'application/sparql-results+json'))
        for b in d['results']['bindings']:
            g = str(int(b['gnis']['value'])); o = out.setdefault(g, {})
            for k in ('item', 'article', 'image', 'website', 'inception', 'elev', 'commons', 'seatLabel'):
                if k in b and k not in o: o[k] = b[k]['value']
            if 'website' in b and b['website']['value'].startswith('https'): o['website'] = b['website']['value']
        time.sleep(2)
    json.dump(out, open(wd_path, 'w'), indent=0, ensure_ascii=False)
    print(f'wikidata: {len(out)} items', flush=True)

# The three consolidated city-county governments carry a GNIS ID for the "balance" area, which Wikidata
# links to a thin item. Point them at the city's own Wikipedia article and item instead.
CONSOLIDATED = {'2405092': 'Nashville, Tennessee', '2405085': 'Hartsville, Tennessee', '2405090': 'Lynchburg, Tennessee'}
wd = json.load(open(wd_path))
if any(urllib.parse.unquote(wd.get(g, {}).get('article', '').split('/wiki/')[-1]).replace('_', ' ') != t for g, t in CONSOLIDATED.items()):
    try:
        for g, title in CONSOLIDATED.items():
            q = f'''SELECT ?item ?article ?image ?website ?elev ?commons WHERE {{
 ?article schema:about ?item; schema:isPartOf <https://en.wikipedia.org/>; schema:name "{title}"@en.
 OPTIONAL {{ ?item wdt:P18 ?image }} OPTIONAL {{ ?item wdt:P856 ?website }} OPTIONAL {{ ?item wdt:P2044 ?elev }} OPTIONAL {{ ?item wdt:P373 ?commons }} }}'''
            d = json.loads(get('https://query.wikidata.org/sparql', urllib.parse.urlencode({'query': q}).encode(), 'application/sparql-results+json', tries=3))
            o = {}
            for b in d['results']['bindings']:
                for k in ('item', 'article', 'image', 'website', 'elev', 'commons'):
                    if k in b and k not in o: o[k] = b[k]['value']
            if o.get('article'): wd[g] = o
            time.sleep(2)
        json.dump(wd, open(wd_path, 'w'), indent=0, ensure_ascii=False)
        print('wikidata: consolidated cities updated', flush=True)
    except SystemExit:
        print('  consolidated city lookup unavailable, continuing', flush=True)

# ---------------------------------------------------------------- ZIP codes
zip_path = os.path.join(DATA, 'place_zips.json')
if need(zip_path):
    try:
        import zipcodes
        ZC = {z['zip_code']: z for z in zipcodes.filter_by(state=ABBR)}
    except ImportError:
        ZC = {}
    rel = get('https://www2.census.gov/geo/docs/maps-data/data/rel2020/zcta520/tab20_zcta520_place20_natl.txt').decode('utf-8-sig')
    gaz = {p['GEOID']: p for p in raw['places']}
    out = {}
    for r in csv.DictReader(io.StringIO(rel), delimiter='|'):
        g = r['GEOID_PLACE_20']
        if g not in gaz or not r['GEOID_ZCTA5_20']: continue
        part = int(r['AREALAND_PART'] or 0); pl = int(r['AREALAND_PLACE_20'] or 0) or 1; zc = int(r['AREALAND_ZCTA5_20'] or 0) or 1
        if part / pl >= 0.05 or part / zc >= 0.2:
            out.setdefault(g, {'zips': []})['zips'].append(r['GEOID_ZCTA5_20'])
    for g, v in out.items():
        v['zips'] = sorted(set(v['zips']))
        v['area_codes'] = sorted({a for z in v['zips'] for a in (ZC.get(z, {}).get('area_codes') or [])})
        v['timezones'] = sorted({ZC[z]['timezone'] for z in v['zips'] if z in ZC and ZC[z].get('timezone')})
    json.dump(out, open(zip_path, 'w'), indent=0)
    print(f'zips: {len(out)} places with ZIP codes', flush=True)

# ---------------------------------------------------------------- schools
sch_path = os.path.join(DATA, 'schools.json')
if need(sch_path):
    keep = ('ncessch', 'school_name', 'leaid', 'lea_name', 'city_location', 'zip_location', 'latitude', 'longitude', 'school_level', 'charter',
            'virtual', 'lowest_grade_offered', 'highest_grade_offered', 'enrollment', 'school_status', 'school_type', 'county_code')
    rows = []
    for yr in (2023, 2022, 2021):
        url = f'https://educationdata.urban.org/api/v1/schools/ccd/directory/{yr}/?fips={int(ST)}'
        rows = []
        while url:
            d = json.loads(get(url))
            rows += d.get('results', []); url = d.get('next')
        if rows: print(f'schools: {len(rows)} from {yr}', flush=True); break
    rows = [{k: r.get(k) for k in keep} for r in rows if r.get('school_status') in (1, 3, 4, 5, 8)]
    json.dump(rows, open(sch_path, 'w'), indent=0, ensure_ascii=False)
    leas = {}
    for yr in (2023, 2022, 2021):
        url = f'https://educationdata.urban.org/api/v1/school-districts/ccd/directory/{yr}/?fips={int(ST)}'
        out = []
        while url:
            d = json.loads(get(url)); out += d.get('results', []); url = d.get('next')
        if out:
            leas = {str(r['leaid']): {'name': r.get('lea_name'), 'type': r.get('agency_type'), 'county_code': r.get('county_code'),
                                       'city': r.get('city_mailing'), 'enrollment': r.get('enrollment')} for r in out}
            break
    json.dump(leas, open(os.path.join(DATA, 'districts.json'), 'w'), indent=0, ensure_ascii=False)
    print(f'districts: {len(leas)}', flush=True)
print('fetch_census done')
