"""Renders the hand-researched "local guide" section for the largest city pages.

Data lives in data/city_local.json (built from data/city_local_src.py). Shared by the
Washington, Oregon, Nevada and Tennessee sites; keep the copies identical apart from DATA.
"""
import json, os, re, datetime

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'city_local.json')
LOCAL = json.load(open(DATA, encoding='utf-8')) if os.path.exists(DATA) else {}
EXT = ' target="_blank" rel="noopener"'


def plain(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html)).replace('&rsquo;', '’').replace('&amp;', '&') \
        .replace('&ndash;', '–').replace('&mdash;', '—').strip()


def get(slug):
    return LOCAL.get(slug)


def faq(slug):
    """Extra (question, plain answer, html answer) tuples for the page FAQ and FAQPage schema."""
    x = LOCAL.get(slug) or {}
    return [(q, plain(a), a) for q, a in x.get('faq', [])]


def toc(slug, name):
    x = LOCAL.get(slug)
    return [(f'Living in {name}', 'local-guide')] if x else []


def render(slug, name, h2_class='st', anchor='local-guide'):
    x = LOCAL.get(slug)
    if not x:
        return ''
    when = datetime.date.fromisoformat(x['updated']).strftime('%B %Y')
    out = [f'<h2 class="{h2_class}" id="{anchor}">Living in {name}: local guide</h2>',
           f'<style>{CSS}</style><section class="prose local-guide">',
           f'<p>{x["intro"]}</p>']
    if x.get('areas'):
        rows = ''.join(f'<tr><th scope="row">{a}</th><td>{d}</td></tr>' for a, d in x['areas'])
        out.append(f'<h3>Neighborhoods at a glance</h3><div class="table-wrap"><table class="lg-table">'
                   f'<thead><tr><th scope="col">Area</th><th scope="col">What it&rsquo;s like</th></tr></thead><tbody>{rows}</tbody></table></div>')
    for h, items in x.get('sections', []):
        out.append(f'<h3>{h}</h3><ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>')
    src = ', '.join(f'<a href="{u}"{EXT}>{t}</a>' for t, u in x.get('sources', []))
    out.append(f'<p class="lg-src"><small>Researched and written by the editors from official sources'
               + (f' including {src}' if src else '') + f'. Last reviewed {when}. Details such as schedules and tolls change, '
               'so confirm with the official source before you rely on them.</small></p></section>')
    return ''.join(out)


CSS = ('.local-guide h3{margin-top:1.4em}.local-guide .table-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch}'
       '.local-guide table.lg-table{width:100%;border-collapse:collapse;font-size:.95em}'
       '.local-guide table.lg-table th,.local-guide table.lg-table td{padding:.55em .7em;border-bottom:1px solid rgba(127,127,127,.25);text-align:left;vertical-align:top}'
       '.local-guide table.lg-table tbody th{white-space:nowrap;font-weight:600}'
       '@media(max-width:600px){.local-guide table.lg-table tbody th{white-space:normal}}'
       '.local-guide .lg-src{margin-top:1.2em;opacity:.85}')
