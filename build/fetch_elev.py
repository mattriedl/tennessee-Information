#!/usr/bin/env python3
"""Elevation check: reads every place's Wikidata elevation WITH its unit, and the USGS ground elevation
(Elevation Point Query Service, 3DEP) at the place's Wikidata map point and at its Census internal point.

Why: build/sources/wd.json saved Wikidata's raw elevation number without its unit, and assemble.py treated
every value as metres, so places that Wikidata records in feet showed about 3.28 times too high.
Writes build/sources/elev_check.json, keyed by Census GEOID; assemble.py picks the elevation from it.

Runs in GitHub Actions (Wikimedia and USGS block most cloud sandboxes). Run: python3 build/fetch_elev.py
"""
import concurrent.futures, json, os, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
UA = os.environ.get('BOT_UA', 'StateInformationBot/1.0 (site build script)')
FT, M = 'http://www.wikidata.org/entity/Q3710', 'http://www.wikidata.org/entity/Q11573'
raw = json.load(open(os.path.join(SRC, 'census_raw.json')))
wd = json.load(open(os.path.join(SRC, 'wd.json')))


def fetch(url, tries=6):
    for attempt in range(tries):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60).read())
        except Exception as ex:
            print(f'  {type(ex).__name__} for {url[:90]}, retrying', flush=True); time.sleep(4 * (attempt + 1))
    return None


def best(claims):
    cs = [c for c in claims if c.get('rank') != 'deprecated' and c.get('mainsnak', {}).get('datavalue')]
    pref = [c for c in cs if c.get('rank') == 'preferred']
    return (pref or cs or [None])[0]


def usgs(lat, lon):
    d = fetch('https://epqs.nationalmap.gov/v1/json?' + urllib.parse.urlencode(
        {'x': lon, 'y': lat, 'units': 'Feet', 'wkid': 4326, 'includeDate': 'false'}), tries=2)
    try:
        v = float((d or {}).get('value'))
        return round(v) if v > -1000 else None
    except (TypeError, ValueError):
        return None


qid_of = {}
for p in raw['places']:
    it = wd.get(str(int(p['ANSICODE'])), {})
    if it.get('item'): qid_of[p['GEOID']] = it['item'].rsplit('/', 1)[1]
ents = {}
ids = sorted(set(qid_of.values()))
for i in range(0, len(ids), 50):
    d = fetch('https://www.wikidata.org/w/api.php?' + urllib.parse.urlencode(
        {'action': 'wbgetentities', 'ids': '|'.join(ids[i:i + 50]), 'props': 'claims', 'format': 'json'}))
    ents.update((d or {}).get('entities', {}))
    time.sleep(1)
print(f'{len(ents)} Wikidata items', flush=True)

out, jobs = {}, []
for p in raw['places']:
    g = p['GEOID']; rec = {'name': p['NAME']}
    q = qid_of.get(g)
    if q:
        rec['qid'] = q
        cl = ents.get(q, {}).get('claims', {})
        c = best(cl.get('P2044', []))
        if c:
            v = c['mainsnak']['datavalue']['value']; amt = float(v['amount']); unit = v.get('unit', '')
            rec['wd_amount'] = amt; rec['wd_unit'] = 'ft' if unit == FT else 'm' if unit == M else unit
            if unit == FT: rec['wd_ft'] = round(amt)
            elif unit == M: rec['wd_ft'] = round(amt / 0.3048)
        c = best(cl.get('P625', []))
        if c:
            v = c['mainsnak']['datavalue']['value']
            rec['wd_lat'], rec['wd_lon'] = v['latitude'], v['longitude']
            jobs.append((g, 'usgs_wd_ft', v['latitude'], v['longitude']))
    jobs.append((g, 'usgs_census_ft', float(p['INTPTLAT']), float(p['INTPTLONG'])))
    out[g] = rec

# Earlier readings are kept (same place, same map point), so each run only asks USGS for what is missing.
_old_path = os.path.join(SRC, 'elev_check.json')
old = json.load(open(_old_path)) if os.path.exists(_old_path) else {}
for g, rec in out.items():
    o = old.get(g) or {}
    if 'wd_ft' not in rec and 'wd_ft' in o and not ents:
        for k in ('qid', 'wd_amount', 'wd_unit', 'wd_ft', 'wd_lat', 'wd_lon'):
            if k in o: rec.setdefault(k, o[k])
    if o.get('usgs_wd_ft') is not None and (o.get('wd_lat'), o.get('wd_lon')) == (rec.get('wd_lat'), rec.get('wd_lon')):
        rec['usgs_wd_ft'] = o['usgs_wd_ft']
    if o.get('usgs_census_ft') is not None:
        rec['usgs_census_ft'] = o['usgs_census_ft']
jobs = [j for j in jobs if out[j[0]].get(j[1]) is None]
jobs.sort(key=lambda j: j[1] != 'usgs_wd_ft')   # readings at the Wikidata point first

# USGS readings: the 3DEP image service answers 20 points per request; points it misses are read from the
# Elevation Point Query Service one at a time. Both can be slow, so stop after USGS_MINUTES and save.
SAMPLES = 'https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/getSamples'
deadline = time.time() + 60 * float(os.environ.get('USGS_MINUTES', '40'))


def batch_feet(pts):
    q = urllib.parse.urlencode({
        'geometry': json.dumps({'points': [[lo, la] for la, lo in pts], 'spatialReference': {'wkid': 4326}}),
        'geometryType': 'esriGeometryMultipoint', 'returnFirstValueOnly': 'true', 'f': 'json'})
    d = fetch(SAMPLES + '?' + q, tries=2) or {}
    res = {}
    for smp in d.get('samples', []):
        try:
            v = float(smp['value'])
            if v > -1000: res[int(smp['locationId'])] = round(v / 0.3048)   # 3DEP values are metres
        except (KeyError, TypeError, ValueError):
            pass
    return res


got_n = epqs_n = 0
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    for i in range(0, len(jobs), 20):
        if time.time() > deadline: break
        chunk = jobs[i:i + 20]
        got = batch_feet([(la, lo) for g, key, la, lo in chunk])
        for k, (g, key, la, lo) in enumerate(chunk):
            if k in got: out[g][key] = got[k]; got_n += 1
        miss = [j for k, j in enumerate(chunk) if k not in got]
        if miss and time.time() < deadline:
            for (g, key, la, lo), val in zip(miss, pool.map(lambda j: usgs(j[2], j[3]), miss)):
                if val is not None: out[g][key] = val; epqs_n += 1
        print(f'  {min(i + 20, len(jobs))} of {len(jobs)} points tried', flush=True)
print(f'USGS: {got_n} from 3DEP batches, {epqs_n} from EPQS; '
      f'{sum(1 for g, key, la, lo in jobs if out[g].get(key) is None)} still missing', flush=True)

json.dump(out, open(os.path.join(SRC, 'elev_check.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False, sort_keys=True)
print(f"{sum('wd_ft' in r for r in out.values())} Wikidata elevations with units; "
      f"{sum(bool(r.get('usgs_wd_ft')) for r in out.values())} USGS at Wikidata points; "
      f"{sum(bool(r.get('usgs_census_ft')) for r in out.values())} USGS at Census points")
