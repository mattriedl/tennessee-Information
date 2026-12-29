#!/usr/bin/env python3
"""Lake level pages (/lakes/ and one page per main lake): data refresh and page templates.

  python3 build/lakes.py             # daily job: read new levels, rewrite the lake pages, update their sitemap dates
  python3 build/lakes.py --no-fetch  # rewrite the lake pages from the saved data only

What each page says lives in lakes_content.py. Numbers live in build/data/lakes.json: `daily` holds one level per day, and every average,
high and low on the pages is worked out from it. The full site build also writes these pages, through pages() below.
A lake that can't be read keeps its last reading, and its page shows that reading's date. Standard library only."""
import json, os, re, statistics, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lakes_content as C  # noqa: E402
from lakes_util import MONTHS, change, feet, ft, gap, iso, nice, table, when  # noqa: E402
PATH = os.path.join(HERE, 'data', 'lakes.json')
UA = {'User-Agent': f'{C.SITE.replace(" ", "")}/1.0 ({C.BASE}; contact@{C.BASE.split("//")[1]})'}


# ================================================================ reading the official sources
def get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r: return r.read().decode('utf-8', 'replace')
        except Exception as ex: err = ex; time.sleep(3 * (i + 1))
    raise RuntimeError(f'{url}: {err}')


def read_usgs(site, param, offset, days):
    """U.S. Geological Survey gauge: daily values, plus the newest reading of the day."""
    out, live, last = {}, {}, None
    for kind, n in (('dv', days), ('iv', 9)):
        j = json.loads(get(f'https://waterservices.usgs.gov/nwis/{kind}/?format=json&sites={site}&parameterCd={param}&startDT={date.today() - timedelta(days=n)}'))
        for x in (x for t in j['value']['timeSeries'] for block in t['values'] for x in block['value']):
            v = float(x['value'])
            if v < -900: continue                                 # -999999 = equipment trouble
            v = round(v + offset, 2)
            if kind == 'dv': out[x['dateTime'][:10]] = v
            else:
                live.setdefault(x['dateTime'][:10], []).append(v)
                if last is None or x['dateTime'] > last[0]: last = (x['dateTime'], v)
    for d, vs in live.items(): out.setdefault(d, round(statistics.median(vs), 2))
    return out, (last[0][:16], last[1]) if last else None


def read_pn(code, days):
    """Bureau of Reclamation, Columbia-Pacific Northwest: daily forebay level."""
    a, b = date.today() - timedelta(days=days), date.today()
    rows = get(f'https://www.usbr.gov/pn-bin/daily.pl?list={code}+FB&start={a}&end={b}&format=csv').strip().split('\n')[1:]
    return {r.split(',')[0]: round(float(r.split(',')[1]), 2) for r in rows if len(r.split(',')) > 1 and r.split(',')[1].strip()}, None


def read_usbr(num, days):
    """Bureau of Reclamation, Colorado River reservoirs: end-of-day level."""
    a = (date.today() - timedelta(days=days)).isoformat(); out = {}
    for r in get(f'https://www.usbr.gov/uc/water/hydrodata/reservoir_data/{num}/csv/49.csv').strip().split('\n')[1:]:
        p = r.split(',')
        if len(p) == 2 and p[0] >= a and p[1].strip(): out[p[0]] = round(float(p[1]), 2)
    return out, None


def read_corps(prov, series, days):
    now = datetime.now(timezone.utc); q = urllib.parse.urlencode({'name': series, 'begin': (now - timedelta(days=days)).strftime('%Y-%m-%dT00:00:00Z'), 'end': (now + timedelta(hours=1)).strftime('%Y-%m-%dT%H:00:00Z')}, quote_via=urllib.parse.quote)
    txt = get(f'https://water.usace.army.mil/cda/reporting/providers/{prov}/timeseries?{q}'); by = {}
    for d, v in re.findall(r'\["(\d{4}-\d\d-\d\d)T[\d:]+Z",\s*(-?\d+(?:\.\d+)?)', txt): by.setdefault(d, []).append(float(v))
    return {d: round(statistics.median(v), 2) for d, v in by.items()}, None


def read_tva(code, days):
    """Tennessee Valley Authority: this year and last year by day, TVA's flood guide, and the newest hourly reading."""
    out, last = {}, None; today = date.today(); a = today - timedelta(days=days)
    try: items = json.loads(get(f'https://www.tva.com/RestApi/operating-guide/{code}.json', 2)).get('items') or []
    except Exception: items = []
    guide = {}
    for x in items:
        md = x['Day'][:5].replace('/', '-'); g = [x.get('FloodGuide'), x.get('LowExptdElevRange'), x.get('UpperExptdEleRange')] if x.get('UpperExptdEleRange') else [x.get('GuideCurve'), x.get('BtmOpZone'), x.get('TopOpZone')]
        if all(g): guide[md] = g
        for y, k in ((today.year - 1, 'PrevYrElev'), (today.year, 'CurYrElev')):
            d = f'{y}-{md}'
            if x.get(k) and x[k] > 0 and a.isoformat() <= d < today.isoformat(): out[d] = round(x[k], 2)
    for x in json.loads(get(f'https://www.tva.com/RestApi/observed-data/{code}.json', 3)):
        v = float(x['ReservoirElevation'].replace(',', ''))
        if v > 0:
            m, d, y = x['Day'].split('/'); last = (f'{y}-{m}-{d}|{x["Time"].rsplit(" ", 1)[0]}', v)
    return out, last, guide


READ = {'usgs': read_usgs, 'pn': read_pn, 'usbr': read_usbr, 'corps': read_corps, 'tva': read_tva}


def summary(by, last):
    """Newest level plus the change over 7 days and a year. by = {'2026-12-28': level}"""
    ds = sorted(by); d = last[0][:10] if last else ds[-1]; v = last[1] if last else by[d]; D = date.fromisoformat(d)
    def ago(n):
        for k in (0, 1, -1, 2, -2):
            x = by.get((D - timedelta(days=n + k)).isoformat())
            if x is not None: return round(v - x, 2)
    return {'when': last[0] if last else d, 'level': v, 'd1': ago(1), 'd7': ago(7), 'yr': ago(365)}


def fetch(days=12):
    data = json.load(open(PATH, encoding='utf-8')); ok = 0
    jobs = [('main', k, v['source']) for k, v in C.LAKES.items()] + [('other', o[0], o[2]) for o in C.OTHER]
    def one(j):
        try: return j, READ[j[2][0]](*j[2][1:], 400 if j[0] == 'other' else days), None
        except Exception as ex: return j, None, str(ex)[:200]
    with ThreadPoolExecutor(4) as ex: got = list(ex.map(one, jobs))
    for (kind, key, src), res, err in got:
        if err or not (res[0] or res[1]): print(f'::warning::SKIPPED {key}: {err or "no readings"}'); continue   # shows as a warning on the GitHub run
        by, last = res[0], res[1]
        if kind == 'other': data['other'][key] = summary(by, last); print(key, data['other'][key]); continue
        L = data['main'][key]; start = date.fromisoformat(L['start']); daily = L['daily']; prev = next((x for x in reversed(daily) if x is not None), None)
        for d, v in sorted(by.items()):
            if prev is not None and abs(v - prev) > 45: print('IGNORED', key, d, v); continue
            i = (date.fromisoformat(d) - start).days
            if i < 0: continue
            while len(daily) <= i: daily.append(None)
            daily[i] = v; prev = v
            r = L.get('record')
            if r and v < r['lo'][1]: r['lo'] = [d, v]
            if r and v > r['hi'][1]: r['hi'] = [d, v]
        if len(res) > 2 and res[2]: L['guide'] = res[2]
        L['latest'] = summary({(start + timedelta(days=i)).isoformat(): v for i, v in enumerate(daily) if v is not None}, last)
        ok += 1; print(key, L['latest'])
    if not ok: sys.exit('No lake level could be read; nothing saved.')
    json.dump(data, open(PATH, 'w', encoding='utf-8'), separators=(',', ':'))


# ================================================================ numbers and words
class Lake:
    """Everything worked out from one lake's saved readings; passed to the text in lakes_content.py."""
    def __init__(s, key, data):
        s.key, s.c, L = key, C.LAKES[key], data['main'][key]
        s.now, s.guide, s.record = L['latest'], L.get('guide') or {}, L.get('record')
        a = date.fromisoformat(L['start']); s.series = [(a + timedelta(days=i), v) for i, v in enumerate(L['daily']) if v is not None]
        s.day = iso(s.now['when']); s.level = s.now['level']; s.year = s.day.year; s.years = {}
        for d, v in s.series: s.years.setdefault(d.year, []).append((v, d))
        s.years = {y: (max(v, key=lambda x: x[0]), min(v, key=lambda x: x[0]), len(v)) for y, v in s.years.items()}
        full = [y for y, v in s.years.items() if y < s.year and v[2] > 330]; s.first, s.last = min(full), max(full); s.nfull = len(full)
        s.typ = {m: statistics.median([v for d, v in s.series if d.month == m and d.year in full]) for m in range(1, 13)}
        s.rng = {m: (min(v for d, v in s.series if d.month == m and d.year in full), max(v for d, v in s.series if d.month == m and d.year in full)) for m in range(1, 13)}
        s.done = s.year if s.day.month == 12 or s.year - 1 not in s.years else s.year - 1   # last year whose high and low are settled
        s.ref = s.target(s.day); s.gap = gap(s.level - s.ref, s.c['ref_name'])
        s.hi = max(s.series, key=lambda x: x[1]); s.lo = min(s.series, key=lambda x: x[1])
    def target(s, d):
        if s.guide:
            g = s.guide.get(d.strftime('%m-%d')) or s.guide.get('02-28'); return g[0]
        r = s.c['ref']; return r(d) if callable(r) else r


# ================================================================ chart, tables
CSS = ('.lk-now{border:1px solid var(--lk-line);border-top:4px solid var(--lk-a);border-radius:10px;background:#fff;padding:18px 20px;margin:16px 0 20px;font-family:var(--lk-f)}.lk-now p{margin:0}'
       '.lk-big{font-size:1.15rem;color:var(--lk-m)}.lk-big b{font-size:clamp(2.6rem,9vw,3.6rem);line-height:1.05;font-weight:800;color:var(--lk-i);letter-spacing:-.02em}'
       '.lk-now .lk-gap{font-weight:700;font-size:1.1rem;color:var(--lk-r);margin:.2rem 0 1rem}.lk-now dl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;border-top:1px solid var(--lk-line);padding:12px 0;margin:0}'
       '.lk-now dt{font-size:.85rem;color:var(--lk-m)}.lk-now dd{margin:0;font-weight:800;color:var(--lk-i)}.lk-note{font-size:.86rem;line-height:1.5;color:var(--lk-m)}.lk-now .lk-old{margin-top:10px;padding:10px 12px;background:#fff4dc;border-radius:6px;font-weight:600}'
       '.lk p{margin:0 0 1rem}.lk h2[id]{scroll-margin-top:16px}.lk-chart{margin:1rem 0 1.4rem}.lk-chart svg{width:100%;height:auto;display:block}.lk-chart text{font:500 13px var(--lk-f);fill:var(--lk-m)}.lk-g{stroke:var(--lk-line)}'
       '.lk-line{fill:none;stroke:var(--lk-a);stroke-width:2.6;stroke-linejoin:round}.lk-ref{fill:none;stroke:var(--lk-r);stroke-width:1.8;stroke-dasharray:7 5}.lk-typ{fill:none;stroke:#8c99a8;stroke-width:1.6}.lk-band{fill:var(--lk-a);opacity:.13}.lk-dot{fill:var(--lk-a);stroke:#fff;stroke-width:2}'
       '.lk-chart figcaption{font:600 .88rem/1.5 var(--lk-f);display:flex;flex-wrap:wrap;gap:4px 20px}.lk-chart figcaption small{flex-basis:100%;font-weight:400;color:var(--lk-m)}'
       '.lk-chart span::before{content:"";display:inline-block;width:22px;vertical-align:middle;margin-right:7px;border-top:3px solid var(--lk-a)}.lk-chart .k2::before{border-top:2px dashed var(--lk-r)}.lk-chart .k3::before{border-top:2px solid #8c99a8}.lk-chart .k4::before{border-top:10px solid var(--lk-a);opacity:.2}'
       '.lk-t{overflow-x:auto;margin:1rem 0}.lk-t table{width:100%;border-collapse:collapse;font-family:var(--lk-f);font-size:.96rem;display:table}.lk-t th{text-align:left;padding:8px 10px;border-bottom:2px solid var(--lk-r);background:none;color:var(--lk-i);white-space:nowrap}'
       '.lk-t td{padding:8px 10px;border-bottom:1px solid var(--lk-line);vertical-align:top;min-width:0}.lk-t .r{text-align:right}.lk-t .d{white-space:nowrap}.lk-photo{margin:1.4rem 0}.lk-photo img{width:100%;height:auto;display:block;border-radius:6px}.lk-photo figcaption{font-size:.85rem;color:var(--lk-m);margin-top:6px}'
       '@media(max-width:640px){.lk-now dl{grid-template-columns:1fr 1fr}.lk-chart text{font-size:19px}.lk-alt{display:none}.lk-t th,.lk-t td{padding:7px 6px}}')
STALE = ("<script>(function(){document.querySelectorAll('[data-lk]').forEach(function(el){var a=(Date.now()-new Date(el.dataset.lk+'T12:00:00'))/864e5;"
         "if(a>4){var p=document.createElement('p');p.className='lk-old';p.textContent='This reading is '+Math.floor(a)+' days old. Check the official source linked below for the latest level.';el.appendChild(p)}})})();</script>")


def chart(k):
    end = k.series[-1][0]; begin = end - timedelta(days=365); days = [begin + timedelta(days=i) for i in range(366)]
    pts = [(d, v) for d, v in k.series if d >= begin]; W, H, L, R, T, B = 720, 300, 68, 10, 14, 34; lines = [pts]; band = None; extra = None
    ref = [(d, k.target(d)) for d in days] if k.c.get('ref_on_chart') else None
    if ref: lines.append(ref)
    if k.guide:
        g = lambda d: k.guide.get(d.strftime('%m-%d')) or k.guide['02-28']; band = ([(d, g(d)[2]) for d in days], [(d, g(d)[1]) for d in days]); lines += list(band)
    else: extra = [(d, k.typ[d.month]) for d in days]; lines.append(extra)
    lo = min(v for s in lines for _, v in s); hi = max(v for s in lines for _, v in s); step = next(s for s in (1, 2, 5, 10, 20, 50) if (hi - lo) / s <= 6)
    y0 = int(lo // step) * step; y1 = (int(hi // step) + 1) * step
    X = lambda d: L + (d - begin).days / 365 * (W - L - R)
    Y = lambda v: T + (y1 - v) / (y1 - y0) * (H - T - B)
    path = lambda s: 'M' + 'L'.join(f'{X(d):.1f} {Y(v):.1f}' for d, v in s)
    out = ''.join(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" class="lk-g"/><text x="{L - 7}" y="{Y(v) + 4:.1f}" text-anchor="end">{v:,}</text>' for v in range(y0, y1 + 1, step))
    out += ''.join(f'<text x="{X(d):.1f}" y="{H - 12}" text-anchor="middle"{" class=\"lk-alt\"" if i % 2 else ""}>{MONTHS[d.month - 1][:3]}</text>' for i, d in enumerate([d for d in days if d.day == 1]) if X(d) < W - 16)
    if band: out += f'<path d="{path(band[0])}L{path(band[1][::-1])[1:]}Z" class="lk-band"/>'
    if extra: out += f'<path d="{path(extra)}" class="lk-typ"/>'
    if ref: out += f'<path d="{path(ref)}" class="lk-ref"/>'
    ex, ev = pts[-1]
    return (f'<figure class="lk-chart"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{k.c["name"]} level from {nice(begin)} to {nice(end)}: from {ft(pts[0][1])} to {ft(ev)} feet">{out}<path d="{path(pts)}" class="lk-line"/>'
            f'<circle cx="{X(ex):.1f}" cy="{Y(ev):.1f}" r="4.5" class="lk-dot"/></svg><figcaption><span>Lake level</span>' + (f'<span class="k2">{k.c["ref_label"]}</span>' if ref else '')
            + ('<span class="k4">Range TVA expects</span>' if band else f'<span class="k3">Typical for the month, {k.first} to {k.last}</span>') + f'<small>Feet above sea level, one reading per day, {nice(begin)} to {nice(end)}.</small></figcaption></figure>')


# ================================================================ pages
def lake_page(key, data, S):
    k = Lake(key, data); c = k.c; the = c.get('the', c['name']); The = the[0].upper() + the[1:]; path = f'/lakes/{key}/'
    t = c['text'](k, S); mon = MONTHS[k.day.month - 1]; third = c['third'](k)
    card = (f'<div class="lk-now" data-lk="{k.now["when"][:10]}"><p class="lk-big"><b>{ft(k.level)}</b> feet</p><p class="lk-gap">{k.gap} ({k.ref:,g} feet{c.get("ref_when", "")})</p>'
            f'<dl><div><dt>Past 7 days</dt><dd>{change(k.now["d7"])}</dd></div><div><dt>Compared with a year ago</dt><dd>{change(k.now["yr"]).replace("up", "higher by").replace("down", "lower by")}</dd></div><div><dt>{third[0]}</dt><dd>{third[1]}</dd></div></dl>'
            f'<p class="lk-note">Reading for {when(k.now["when"])}, from the {c["agency"]}. This page updates daily.</p></div>')
    lead = f'<p><strong>{The} is at {ft(k.level)} feet above sea level, {k.gap}.</strong> '
    if k.nfull >= 5:
        vs = k.level - k.typ[k.day.month]
        lead += f'That is about average for {mon}.' if abs(vs) < 0.3 else f'That is {feet(abs(vs))} {"higher" if vs > 0 else "lower"} than a typical {mon} day since {k.first}.'
    lead += f'</p><p>{t["intro"]}</p>'
    body = S.h2('today', f'{c["name"]} level today') + card + lead + S.h2('chart', f'{c["name"]} level over the past 12 months') + chart(k)
    toc = [('Level today', 'today'), ('12-month chart', 'chart')]
    for sid, short, head_, html_ in t['sections']: body += S.h2(sid, head_) + html_; toc.append((short, sid))
    if key in C.PHOTO:
        s, w, h, alt, who, lic, page = C.PHOTO[key]
        body += f'<figure class="lk-photo"><img src="{s}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"><figcaption>{alt}. Photo: {S.ext(page, who)}, {lic}, via Wikimedia Commons</figcaption></figure>'
    this = {}
    for d, v in k.series:
        if d.year == k.year: this.setdefault(d.month, []).append(v)
    cur = lambda m: ft(statistics.median(this[m])) if m in this else '&ndash;'
    if k.nfull >= 5:
        body += (S.h2('months', 'Typical level by month') + f'<p>The first three columns cover {k.first} through {k.last}; &ldquo;typical&rdquo; is the middle value. The last column is the middle value for each month of {k.year}.</p>'
                 + table(['Month', 'Typical', 'Lowest', 'Highest', str(k.year)], [[MONTHS[m - 1], ft(k.typ[m]), ft(k.rng[m][0]), ft(k.rng[m][1]), cur(m)] for m in range(1, 13)], (1, 2, 3, 4)))
        toc.append(('By month', 'months'))
    sh = lambda d: f'{MONTHS[d.month - 1][:3]} {d.day}'
    if k.nfull >= 5:
        body += S.h2('years', 'Highs and lows by year') + table(['Year', 'High (feet)', 'Date', 'Low (feet)', 'Date'], [[f'{y}{" so far" if y == k.year else ""}', ft(h[0]), sh(h[1]), ft(l[0]), sh(l[1])] for y, (h, l, _) in sorted(k.years.items(), reverse=True)], (1, 3), (2, 4))
        body += f'<p class="lk-note">Worked out by {C.SITE} from the {c["agency"]}&rsquo;s daily readings.</p>'; toc.append(('By year', 'years'))
    body += S.h2('towns', f'Towns near {the}') + S.towns(c['towns']) + f'<p>County guides: {S.counties(c["counties"])}.</p>'; toc.append(('Nearby towns', 'towns'))
    faq = [(f'What is the water level at {the} today?', f'{The} was at {ft(k.level)} feet above sea level in the reading for {when(k.now["when"])}, {k.gap}.')] + t['faq']
    more = '<ul>' + ''.join(f'<li><a href="/lakes/{x}/">{v["name"]} level</a></li>' for x, v in C.LAKES.items() if x != key) + f'<li><a href="/lakes/">All {C.STATE} lake levels</a></li></ul>'
    src = (S.h2('more', 'More lake levels') + more + S.h2('sources', 'Sources') + '<ul>' + ''.join(f'<li>{S.ext(u, x)}</li>' for x, u in t['sources']) + '</ul>'
           + '<p class="lk-note">Readings are provisional and can be corrected later. Don&rsquo;t rely on this page for flood safety or navigation; follow the National Weather Service and the agency that runs the dam.</p>')
    toc += [('FAQ', 'faq'), ('Sources', 'sources')]
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': c['title'], 'url': C.BASE + path, 'dateModified': k.now['when'][:10], 'about': {'@type': 'LakeBodyOfWater', 'name': c['name'], 'containedInPlace': {'@type': 'State', 'name': C.STATE}}}
    return S.page(path, c['title'], c['desc'], c['h1'], f'{ft(k.level)} feet, {k.gap}', [('Home', '/'), ('Lakes', '/lakes/'), (c['name'], path)], toc, body, faq, src + STALE, ld, f'{c["name"]}: common questions')


def index_page(data, S):
    rows = []; newest = max(m['latest']['when'][:10] for m in data['main'].values())
    for key, c in C.LAKES.items():
        x = data['main'][key]['latest']; rows.append([f'<a href="/lakes/{key}/"><strong>{c["name"]}</strong></a>', f'<strong>{ft(x["level"])}</strong>', change(x['d7']), change(x['yr']).replace('up', 'higher by').replace('down', 'lower by'), S.town(c['towns'][0])])
    for nm, town, src, url in C.OTHER:
        x = data['other'].get(nm)
        if x: rows.append([S.ext(url, nm), f'<strong>{ft(x["level"])}</strong>', change(x['d7']), change(x['yr']).replace('up', 'higher by').replace('down', 'lower by'), S.town(town) if town else '&ndash;']); newest = max(newest, x['when'][:10])
    cards = ''.join(f'<h3><a href="/lakes/{key}/">{c["name"]}</a></h3><p><strong>{ft((q := Lake(key, data)).level)} feet, {q.gap}.</strong> {c["card"]}</p>' for key, c in C.LAKES.items())
    H = C.HUB
    body = (S.h2('levels', 'Lake levels today') + table(['Lake', 'Level (ft)', 'Past 7 days', 'Than a year ago', 'Nearby town'], rows, (1,), (2, 3))
            + f'<p class="lk-note" data-lk="{newest}">Newest reading: {nice(iso(newest))}. Levels are feet above sea level. Updated daily from {H["agencies"]}.</p>'
            + S.h2('guides', 'Lake guides') + cards + ''.join(S.h2(i, h) + b for i, _, h, b in H['sections'](S)))
    src = S.h2('sources', 'Sources') + '<ul>' + ''.join(f'<li>{S.ext(u, x)}</li>' for x, u in H['sources']) + '</ul><p class="lk-note">Readings are provisional. Don&rsquo;t rely on this page for flood safety or navigation.</p>'
    toc = [('All levels', 'levels'), ('Lake guides', 'guides')] + [(s, i) for i, s, _, _ in H['sections'](S)] + [('FAQ', 'faq'), ('Sources', 'sources')]
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': H['title'], 'url': C.BASE + '/lakes/', 'dateModified': newest}
    return S.page('/lakes/', H['title'], H['desc'], f'{C.STATE} lake levels', H['sub'].format(n=len(rows)), [('Home', '/'), ('Lakes', '/lakes/')], toc, body, H['faq'], src + STALE, ld, f'{C.STATE} lake levels: common questions')


def pages(S):
    data = json.load(open(PATH, encoding='utf-8'))
    return [('/lakes/', index_page(data, S))] + [(f'/lakes/{k}/', lake_page(k, data, S)) for k in C.LAKES]


def town_block(slug, S):
    """Link from a lakeside town's page. No live numbers, so town pages don't change every day."""
    ks = [k for k, v in C.LAKES.items() if slug in v['towns']]
    if not ks: return ''
    return S.h2('lake-levels', 'Lake levels nearby') + '<p>' + ' and '.join(f'<a href="/lakes/{k}/">{C.LAKES[k]["name"]} level today</a>' for k in ks) + ', with a 12-month chart and what the numbers mean.</p>'


def main():
    if '--no-fetch' not in sys.argv: fetch()
    import lakes_site as S
    import hashlib
    sm_path = os.path.join(S.OUT, 'sitemap.xml'); sm = open(sm_path, encoding='utf-8').read(); store = json.load(open(S.LASTMOD, encoding='utf-8')); today = date.today().isoformat()
    for path, html_ in pages(S):
        f = S.write(path, html_); h = S.digest(open(f, 'rb').read()); old = store.get(path)
        store[path] = old if old and old[0] == h else [h, today]
        line = f'  <url><loc>{C.BASE}{path}</loc><lastmod>{store[path][1]}</lastmod></url>'
        pat = re.compile(r'  <url><loc>' + re.escape(C.BASE + path) + r'</loc>.*?</url>')
        sm = pat.sub(line, sm) if pat.search(sm) else sm.replace('</urlset>', line + '\n</urlset>')
    open(sm_path, 'w', encoding='utf-8').write(sm); json.dump(store, open(S.LASTMOD, 'w', encoding='utf-8'), indent=0, sort_keys=True)
    print('Lake pages written.')


if __name__ == '__main__': main()
