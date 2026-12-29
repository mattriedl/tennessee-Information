"""Connects lakes.py to this site's own header, hero, footer and town links."""
import hashlib, os, re
import generate_site as G
import lakes
OUT = G.OUT
LASTMOD = os.path.join(G.HERE, 'data', 'lastmod.json')
BY = {p['slug']: p for p in G.PLACES}
VARS = '.lk,.hero{--lk-line:var(--line);--lk-a:#43607b;--lk-m:var(--mute);--lk-i:var(--night);--lk-r:#b4541a;--lk-f:var(--head)}'
digest = lambda b: hashlib.sha256(b).hexdigest()
ext = G.a_ext
def h2(i, t): return f'<h2 id="{i}">{t}</h2>'
def town(s): return f'<a href="/cities/{s}/">{G.e(BY[s]["name"])}</a>'
def towns(ss): return '<ul class="near">' + ''.join(f'<li>{town(s)}<span>{G.e(G.county_label(BY[s]["county"]))}, pop. {G.n(BY[s]["pop2020"])}</span></li>' for s in ss) + '</ul>'
def counties(ns): return ', '.join(f'<a href="/counties/{G.slug(x)}/">{G.e(G.county_label(x))}</a>' for x in ns)
def page(path, title, desc, h1, sub, crumbs, toc, body, faq, tail, ld, faq_title):
    faq_html, faq_ld = G.faq_block([(q, re.sub(r'&rsquo;', '\u2019', a), None) for q, a in faq], faq_title)
    return (G.head(title, desc, path, 'article', ld_objs=(ld, G.crumbs_ld(crumbs), faq_ld)) + f'<style>{VARS}{lakes.CSS}</style>' + G.header('/lakes/') + G.hero(h1, sub, '', path, crumbs)
            + f'<main id="main" class="wrap page">{G.toc_html(toc)}<div class="body prose lk">{body}{faq_html}{tail}</div></main>' + G.footer(' Lake levels are provisional.'))
def write(path, html_): G.write(path, html_); return os.path.join(OUT, path.strip('/'), 'index.html')
