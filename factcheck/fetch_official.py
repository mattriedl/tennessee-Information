#!/usr/bin/env python3
"""One-off fact check (branch fact-check-2 only): download the official Census and NANPA files behind
build/data so they can be compared field by field. Writes factcheck/out/. Never runs on main."""
import io, os, time, urllib.request, zipfile
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out'); os.makedirs(OUT, exist_ok=True)
UA = 'Mozilla/5.0 (compatible; TennesseeInformationFactCheck/1.0)'
def get(url, tries=4):
    for i in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=300).read()
        except Exception as ex: print('retry', url, ex, flush=True); time.sleep(10 * (i + 1))
    print('FAILED', url, flush=True)
def save(name, data):
    if data is None: return
    open(os.path.join(OUT, name), 'wb').write(data); print('saved', name, len(data), flush=True)
C = 'https://www2.census.gov/'
save('sub-est2024_47.csv', get(C + 'programs-surveys/popest/datasets/2020-2024/cities/totals/sub-est2024_47.csv'))
save('co-est2024-alldata.csv', get(C + 'programs-surveys/popest/datasets/2020-2024/counties/totals/co-est2024-alldata.csv'))
save('SUB-EST2020_47.csv', get(C + 'programs-surveys/popest/datasets/2010-2020/cities/SUB-EST2020_47.csv'))
for f in ('2020_gaz_place_47.txt', '2020_gaz_counties_47.txt'):
    z = get(C + 'geo/docs/maps-data/data/gazetteer/2020_Gazetteer/' + f.replace('.txt', '.zip'))
    if z: save(f, zipfile.ZipFile(io.BytesIO(z)).read(f))
z = get(C + 'programs-surveys/decennial/2020/data/01-Redistricting_File--PL_94-171/Tennessee/tn2020.pl.zip')
if z:
    z = zipfile.ZipFile(io.BytesIO(z)); keep = {}; geo = []
    for line in z.read('tngeo2020.pl').decode('latin-1').splitlines():
        f = line.split('|')
        if f[2] in ('040', '050', '155', '160') and f[4] == '00': geo.append(line); keep[f[7]] = 1
    seg = [l for l in z.read('tn000012020.pl').decode('latin-1').splitlines() if l.split('|')[4] in keep]
    save('pl2020_geo.txt', '\n'.join(geo).encode('latin-1')); save('pl2020_seg1.txt', '\n'.join(seg).encode('latin-1'))
n = get('https://www.nationalnanpa.com/nanp1/allutlzd.zip')
if n:
    zf = zipfile.ZipFile(io.BytesIO(n)); lines = zf.read(zf.namelist()[0]).decode('latin-1').splitlines()
    save('nanpa_tn.tsv', '\n'.join([lines[0]] + [l for l in lines[1:] if l.split('\t')[0].strip() == 'TN']).encode())
print('done')
