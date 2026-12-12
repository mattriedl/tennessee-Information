"""Hand-written long-form pages: home, Nevada facts, moving guide, visiting guide.
Each function takes the generator's context dict (helpers + data) and returns HTML.
Figures here are evergreen or cited; update the sources list when a number changes."""
import json

STATE_EST_2024 = 3267467      # Census Vintage 2024 estimate, July 1, 2024
STATE_AREA_SQMI = 110571      # 2020 Gazetteer, land + water


def _src(c, items):
    return '<h2 id="sources">Sources</h2><ul class="links">' + ''.join(f'<li>{c["a_ext"](u, t)}</li>' for t, u in items) + '</ul>'


HOME_CSS = (
    '.hm-hero{position:relative;overflow:hidden;color:#fff;padding:64px 0 0;'
    'background:radial-gradient(ellipse at 78% 18%,rgba(224,135,74,.38),transparent 55%),linear-gradient(160deg,#121826 0%,#1d2433 45%,#4a3d6e 100%)}'
    '.hm-hero .wrap{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:32px;align-items:center;padding-bottom:28px}'
    '.hm-hero h1{color:#fff;font-size:clamp(2rem,5vw,3.3rem);font-weight:800;letter-spacing:-.01em;text-shadow:0 2px 12px rgba(0,0,0,.35)}'
    '.hm-eye{font:700 .8rem var(--head);text-transform:uppercase;letter-spacing:.18em;color:#f2b27a;margin-bottom:14px}'
    '.hm-sub{font:400 clamp(1rem,2vw,1.18rem)/1.55 var(--head);color:#dcdfe8;margin:16px 0 0;max-width:38em}'
    '.hm-cta{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 0}'
    '.hm-cta a{display:inline-block;padding:12px 24px;border-radius:999px;font:700 1rem var(--head);text-decoration:none;transition:transform .15s,background .15s}'
    '.hm-cta .go1{background:#e0874a;color:#fff}.hm-cta .go1:hover{background:#ea9a62;transform:translateY(-2px)}'
    '.hm-cta .go2{border:2px solid rgba(255,255,255,.7);color:#fff}.hm-cta .go2:hover{background:rgba(255,255,255,.12);border-color:#fff}'
    '.hm-state{width:100%;max-width:300px;justify-self:center;fill:rgba(255,255,255,.06);stroke:rgba(255,255,255,.55);stroke-width:2}'
    '.hm-hero .ridges{display:block;position:relative;z-index:1;margin-top:8px}'
    '.hm-find{background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 10px 30px rgba(29,36,51,.12);padding:18px 20px 8px;margin:-34px auto 0;position:relative;z-index:3;max-width:760px}'
    '.hm-find .search{margin:0 0 10px}.hm-find .search input{border-radius:8px;border-width:1px}'
    '.hm h2.st{border-top:0;padding:0 0 8px 14px;margin:44px 0 16px;font-size:1.5rem;position:relative;border-bottom:3px solid var(--dusk)}'
    '.hm h2.st:before{content:"";position:absolute;left:0;top:2px;bottom:12px;width:5px;border-radius:3px;background:#e0874a}'
    '.hm .prose p{max-width:none}'
    '.hm-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:16px;margin:20px 0}'
    '.hm-stats div{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:18px;text-align:center;font-family:var(--head)}'
    '.hm-stats b{display:block;font-size:1.7rem;font-weight:800;color:var(--dusk)}.hm-stats span{font-size:.88rem;font-weight:600;color:var(--mute)}'
    '.hm-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px;margin:20px 0}'
    '.hm-card{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-top:4px solid var(--sage);border-radius:10px;padding:20px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-card:hover,.hm-city:hover,.hm-reg:hover,.hm-post:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(29,36,51,.13)}'
    '.hm-card h3{font-size:1.05rem;margin-bottom:8px}.hm-card p{font-size:.95rem;flex:1;margin:0}'
    '.hm-go{display:block;margin-top:10px;font:700 .9rem var(--head);color:var(--link)}'
    '.hm-cities{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}'
    '.hm-city{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px;text-decoration:none;transition:transform .15s,box-shadow .15s}'
    '.hm-city h3{font-size:1.05rem;color:var(--link);margin:0}.hm-city p{font:400 .86rem/1.45 var(--head);color:var(--mute);margin:4px 0 0}'
    '.hm-more{font:700 .95rem var(--head)}'
    '.hm-regions{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:28px;align-items:start;margin-top:18px}'
    '.hm-regions .cmap{max-width:400px}'
    '.hm-rgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}'
    '.hm-reg{background:#fff;border:1px solid var(--line);border-left:4px solid var(--dusk);border-radius:10px;padding:14px 16px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-reg h3{font-size:1.02rem;color:var(--link);margin:0 0 2px}.hm-reg span{display:block;font:600 .8rem var(--head);color:var(--mute);margin-bottom:6px}.hm-reg p{font-size:.9rem;margin:0}'
    '.hm-blog{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:48px;padding:6px 0 30px}'
    '.hm-blog h2.st{margin-top:30px}'
    '.hm-posts{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin:20px 0}'
    '.hm-post{display:flex;flex-direction:column;gap:8px;background:#fff;border:1px solid var(--line);border-top:4px solid var(--dusk);border-radius:10px;padding:22px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-post small{font:700 .72rem var(--head);text-transform:uppercase;letter-spacing:.12em;color:#b8622e}'
    '.hm-post h3{font-size:1.1rem;margin:0}.hm-post p{font-size:.93rem;color:var(--mute);flex:1;margin:0}'
    '.hm .faq details{background:#fff;border:1px solid var(--line);border-radius:8px;margin:9px 0;padding:0 16px}'
    '.hm .faq summary{padding:13px 28px 13px 0}.hm .faq p{font-size:.95rem}'
    '.hm-end{margin-bottom:48px}'
    '@media(max-width:820px){.hm-hero .wrap{grid-template-columns:1fr}.hm-state{display:none}.hm-regions{grid-template-columns:1fr}.hm-regions .cmap{max-width:360px}}'
    '@media(prefers-reduced-motion:reduce){.hm-card,.hm-city,.hm-reg,.hm-post,.hm-cta a{transition:none}}'
)

# Nevada's border, as (lat, lon), for the outline drawn in the home page hero
NV_OUTLINE = [(42.0, -120.0), (42.0, -114.04), (36.2, -114.04), (36.06, -114.15), (36.12, -114.5), (36.02, -114.74),
              (35.5, -114.67), (35.0, -114.63), (39.0, -120.0)]


def _state_svg():
    la0, la1, lo0, lo1 = 34.9, 42.1, -120.1, -113.9
    kx = 0.78; w = (lo1 - lo0) * kx * 40; h = (la1 - la0) * 40
    pts = ' '.join(f'{(lo - lo0) * kx * 40:.1f},{(la1 - la) * 40:.1f}' for la, lo in NV_OUTLINE)
    return f'<svg class="hm-state" viewBox="0 0 {w:.0f} {h:.0f}" aria-hidden="true"><polygon points="{pts}" stroke-linejoin="round"/></svg>'


def home(c):
    e, n, slug = c['e'], c['n'], c['slug']
    custom = c.get('CUSTOM', {})
    names = [{'n': p['name'], 's': slug(p['name']), 'c': c['county_label'](p['county']), 'p': p['pop2020']} for p in c['RANKED']]
    places = len(c['PLACES'])
    cities = sum(p['type'] == 'city' for p in c['PLACES'])
    towns = places - cities
    counties = len(c['COUNTIES'])
    nreg = len(c['REGIONS'])
    pop = c['STATE_POP2020']
    clark = c['COUNTY']['Clark']['pop2020'] / pop * 100
    washoe = c['COUNTY']['Washoe']['pop2020'] / pop * 100
    big12 = c['RANKED'][:12]
    regions = ''.join(f'<a class="hm-reg" href="/regions/{v["slug"]}/"><h3>{e(r)}</h3><span>{", ".join(c["county_label"](x) for x in v["counties"])}</span>'
                      f'<p>{e(v["desc"].split(". ")[0])}.</p></a>' for r, v in c['REGIONS'].items())
    posts = ''.join(f'<a class="hm-post" href="/blog/{a["slug"]}/"><small>{e(a["category"])}</small><h3>{e(a["title"])}</h3>'
                    f'<p>{e(a.get("excerpt") or a["description"])}</p><span class="hm-go">Read the guide &rarr;</span></a>' for a in c['ARTS'][:6])

    def city_note(p):
        tag = custom.get(p['name'], {}).get('tagline')
        base = f'{c["county_label"](p["county"])}, pop. {n(p["pop2020"])}'
        if tag: return f'{e(tag)}. {e(base)}'
        return f'Unincorporated town. {e(base)}' if p['type'] != 'city' else e(base)
    big = ''.join(f'<a class="hm-city" href="/cities/{slug(p["name"])}/"><h3>{e(p["name"])}</h3><p>{city_note(p)}</p></a>' for p in big12)
    inc = [p for p in c['RANKED'] if p['type'] == 'city']
    top5 = ', '.join(p['name'] for p in inc[:4]) + ' and ' + inc[4]['name']
    bigcdp = [p['name'] for p in c['RANKED'] if p['type'] != 'city' and p['pop2020'] > inc[4]['pop2020']]
    word = {6: 'six', 7: 'seven', 5: 'five', 8: 'eight'}.get(nreg, str(nreg))
    js = ("<script>(function(){var D=" + json.dumps(names, separators=(',', ':')) + ",q=document.getElementById('hq'),o=document.getElementById('hr');"
          "q.addEventListener('input',function(){var v=q.value.trim().toLowerCase();o.innerHTML='';if(!v)return;"
          "D.filter(function(x){return x.n.toLowerCase().indexOf(v)===0}).concat(D.filter(function(x){var i=x.n.toLowerCase().indexOf(v);return i>0}))"
          ".slice(0,8).forEach(function(x){var li=document.createElement('li'),a=document.createElement('a');a.href='/cities/'+x.s+'/';a.textContent=x.n;"
          "var s=document.createElement('span');s.textContent=x.c+', pop. '+x.p.toLocaleString();li.appendChild(a);li.appendChild(s);o.appendChild(li)});"
          "if(!o.children.length){o.innerHTML='<li>No town by that name. Try the <a href=\"/cities/\">full list</a>.</li>'}});"
          "q.form.addEventListener('submit',function(ev){ev.preventDefault();var f=o.querySelector('a');if(f)location.href=f.href})})();</script>")

    intro = (f'<h2 class="st">Nevada Information for Residents, Visitors and Newcomers</h2>'
             '<section class="prose">' + f'<p>Nevada Information is a free, independent guide to the State of Nevada. Each of Nevada&rsquo;s {places} cities and towns has its own page with 2020 Census population, '
             'the county it belongs to, local public schools, electric, gas and water providers, live weather, ZIP and area codes, and links to official city and county websites. '
             f'You can also browse all {counties} counties and the state&rsquo;s {word} regions, from the Las Vegas Valley and Lake Tahoe to the ranch country along Interstate 80 and the old mining camps of central Nevada.</p>'
             f'<p>Only {cities} Nevada communities are incorporated cities. Most people outside {top5} live in unincorporated towns that are run by their county, '
             f'and many guides skip them. This site covers all {towns} of those census-designated towns as well, from Pahrump and Spring Creek to Spanish Springs and Gardnerville Ranchos.</p>'
             '<p>Thinking about relocating? The <a href="/moving-to-nevada/">moving to Nevada guide</a> covers taxes, the 30-day DMV deadline, utilities, schools and how to pick a town. '
             'Planning a trip? The <a href="/visit-nevada/">Visit Nevada guide</a> covers Red Rock Canyon, Valley of Fire, Lake Tahoe, Great Basin National Park and the long, empty highways between them. '
             'Looking up an address? See every <a href="/nevada-zip-codes/">Nevada ZIP code</a> and <a href="/nevada-area-codes/">area code</a>.</p></section>')
    glance = ('<h2 class="st">Nevada at a Glance</h2><div class="hm-stats">'
              f'<div><b>{pop / 1e6:.1f}M</b><span>Population (2020 Census)</span></div>'
              f'<div><b>{n(STATE_AREA_SQMI)}</b><span>Square miles</span></div>'
              '<div><b>Carson City</b><span>Capital</span></div>'
              '<div><b>$0</b><span>State income tax</span></div></div>'
              f'<p>Nevada is the 7th-largest state by area, yet it is one of the most urban: Clark County holds about {clark:.0f}% of residents and Washoe County, centered on Reno, about {washoe:.0f}%. '
              'More than 300 mountain ranges cross the state, and about 80 percent of the land is managed by federal agencies. More in <a href="/nevada/">Nevada facts</a>.</p>')
    paths = ('<h2 class="st">Explore by Topic</h2><div class="hm-cards">'
             '<a class="hm-card" href="/moving-to-nevada/"><h3>Moving to Nevada</h3><p>No state income tax, the 30-day DMV deadline, utilities, schools and how to choose a town.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/visit-nevada/"><h3>Visiting Nevada</h3><p>Red Rock and Valley of Fire, Lake Tahoe, Great Basin National Park and US 50, the Loneliest Road in America.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/nevada/"><h3>Nevada facts</h3><p>Statehood, geography, population, state symbols, time zones and area codes.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             f'<a class="hm-card" href="/counties/"><h3>Nevada counties</h3><p>A clickable map of all {counties} counties with county seats, population, towns and school districts.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             f'<a class="hm-card" href="/cities/"><h3>Every Nevada city and town</h3><p>All {places} places A to Z, each with population, schools, utilities, weather and nearby towns.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/nevada-zip-codes/"><h3>ZIP codes and area codes</h3><p>Every Nevada ZIP code matched to its town, plus the 702, 725 and 775 area codes.</p><span class="hm-go">Open the guide &rarr;</span></a></div>')
    fq = [('What is the capital of Nevada?', 'Carson City is the capital of Nevada. Las Vegas is the largest city, and Reno is the largest city in northern Nevada.', None),
          ('How many cities and counties are in Nevada?',
           f'Nevada has {cities} incorporated cities and {counties} counties: 16 counties plus Carson City, which is an independent city that serves as its own county. '
           f'This site also covers {towns} census-designated towns, for {places} places in all, grouped into {nreg} regions.',
           f'Nevada has {cities} incorporated cities and {counties} counties: 16 counties plus Carson City, which is an independent city that serves as its own county. '
           f'This site also covers {towns} census-designated towns, for {places} places in all, grouped into <a href="/regions/">{nreg} regions</a>.'),
          ('What is the population of Nevada?',
           f'Nevada had {n(pop)} residents at the 2020 Census, and the Census Bureau estimated {n(STATE_EST_2024)} in mid-2024. About {clark:.0f}% of Nevadans live in Clark County.', None),
          ('What are the largest cities in Nevada?',
           'By 2020 Census population, the largest incorporated cities are ' + ', '.join(f'{p["name"]} ({n(p["pop2020"])})' for p in inc[:4]) + f' and {inc[4]["name"]} ({n(inc[4]["pop2020"])}). '
           + (f'Several unincorporated towns around the Las Vegas Strip are larger than {inc[4]["name"]}: ' + ', '.join(bigcdp[:-1]) + f' and {bigcdp[-1]}.' if len(bigcdp) > 1 else ''), None),
          ('Does Nevada have a state income tax?',
           'No. Nevada does not tax personal income, including wages, pensions and Social Security. The state relies on sales tax and taxes on gaming and tourism instead.',
           'No. Nevada does not tax personal income, including wages, pensions and Social Security. The state relies on sales tax and taxes on gaming and tourism instead. See the <a href="/moving-to-nevada/">moving guide</a> for sales and property tax.'),
          ('What time zone is Nevada in?', 'Nevada is on Pacific Time. The exception is West Wendover on the Utah line, which keeps Mountain Time.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Nevada Quick Facts: Frequently Asked Questions')
    faq_html = faq_html.replace('<h2 id="faq">', '<h2 id="faq" class="st">')
    desc = c['fit_desc'](f'Free guide to Nevada: all {places} cities and towns, {counties} counties and {nreg} regions, with population, ZIP codes, schools and weather, plus moving and travel guides.')
    base = c['BASE_URL'] + '/'
    ld = ({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Nevada Information', 'url': base,
           'description': f'Free guide to the State of Nevada: all {places} cities and towns, {counties} counties and {nreg} regions, plus moving and travel guides.'},
          {'@context': 'https://schema.org', '@type': 'Organization', '@id': base + '#organization', 'name': 'Nevada Information', 'url': base,
           'logo': base + 'assets/og-image.png', 'areaServed': {'@type': 'State', 'name': 'Nevada'}},
          faq_ld)
    hero = ('<div class="hm-hero"><div class="wrap"><div>'
            '<p class="hm-eye">&#10022; The Silver State &middot; Battle Born 1864 &#10022;</p>'
            '<h1>Nevada Information: Your Guide to Every Nevada City, Town &amp; County</h1>'
            f'<p class="hm-sub">Facts, figures and official links for the State of Nevada and all {places} cities and towns, {counties} counties and {word} regions, for residents, visitors and everyone moving to Nevada.</p>'
            f'<p class="hm-cta"><a class="go1" href="/cities/">Explore Nevada cities &rarr;</a><a class="go2" href="/regions/">Browse the {word} regions</a></p>'
            f'</div>{_state_svg()}</div>{c["ridges"]("Nevada home")}</div>')
    return (c['head']('Nevada Information: Guide to Every Nevada City & County', desc, '/', ld_objs=ld) + c['header']()
            + f'<style>{HOME_CSS}</style>' + hero
            + '<main id="main" class="hm"><div class="wrap">'
            + '<div class="hm-find"><form class="search" role="search"><label for="hq">Find a city or town</label><input id="hq" type="search" autocomplete="off" placeholder="Henderson, Pahrump, Elko&hellip;"></form>'
            + '<ul id="hr" class="near" aria-live="polite"></ul></div>'
            + intro + glance + paths
            + f'<h2 class="st">Largest Cities and Towns in Nevada</h2><div class="hm-cities">{big}</div>'
            + f'<p class="hm-more"><a href="/cities/">See all {places} Nevada cities and towns A to Z &rarr;</a> &nbsp; <a href="/counties/">Browse by county &rarr;</a></p>'
            + f'<h2 class="st">Explore Nevada&rsquo;s {word.capitalize()} Regions</h2><p>From the Mojave Desert to the Sierra Nevada and the Great Basin, each region has its own guide with towns, counties and things to see.</p>'
            + f'<div class="hm-regions">{c["county_map"]()}<div class="hm-rgrid">{regions}</div></div></div>'
            + ('<section class="hm-blog"><div class="wrap"><h2 class="st">Latest Nevada Guides from Our Blog</h2><p>In-depth articles on moving to, living in and exploring Nevada.</p>'
               f'<div class="hm-posts">{posts}</div><p class="hm-more"><a href="/blog/">See all Nevada Information blog articles &rarr;</a></p></div></section>' if c['ARTS'] else '')
            + f'<div class="wrap hm-end">{faq_html}<p>More state facts, symbols and history are on the <a href="/nevada/">Nevada facts</a> page.</p></div>'
            + '</main>' + js + c['footer'](' Population: U.S. Census Bureau.'))


def nevada(c):
    e, n = c['e'], c['n']
    rows = [('Statehood', 'October 31, 1864 (36th state)'), ('Capital', '<a href="/cities/carson-city/">Carson City</a>'),
            ('Largest city', '<a href="/cities/las-vegas/">Las Vegas</a>'), ('Population (2020 Census)', n(c['STATE_POP2020'])),
            ('Population estimate (2024)', n(STATE_EST_2024)), ('Total area', f'{n(STATE_AREA_SQMI)} sq mi (7th-largest state)'),
            ('Counties', '<a href="/counties/">16, plus the independent city of Carson City</a>'),
            ('Nicknames', 'The Silver State; Battle Born State'), ('Motto', 'All For Our Country'),
            ('Highest point', 'Boundary Peak, 13,147 ft'), ('Lowest point', 'Colorado River below Laughlin, about 480 ft'),
            ('Time zones', 'Pacific Time; West Wendover keeps Mountain Time'), ('Area codes', '<a href="/nevada-area-codes/">702, 725, 775</a>')]
    facts = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    sym = [('State bird', 'Mountain bluebird'), ('State flower', 'Sagebrush'), ('State trees', 'Single-leaf piñon and bristlecone pine'),
           ('State animal', 'Desert bighorn sheep'), ('State reptile', 'Desert tortoise'), ('State fish', 'Lahontan cutthroat trout'), ('State metal', 'Silver')]
    symt = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in sym)
    clark = c['COUNTY']['Clark']['pop2020'] / c['STATE_POP2020'] * 100
    wash = c['COUNTY']['Washoe']['pop2020'] / c['STATE_POP2020'] * 100
    fq = [('When did Nevada become a state?', 'Nevada was admitted to the Union on October 31, 1864, during the Civil War, which is why its state flag and nickname say "Battle Born." Nevada Day is still a state holiday.', None),
          ('What is the capital of Nevada?', 'Carson City is the capital. Las Vegas is by far the largest city, and Reno is the largest in northern Nevada.', None),
          ('How many people live in Nevada?', f'Nevada had {n(c["STATE_POP2020"])} residents at the 2020 Census. The Census Bureau estimated {n(STATE_EST_2024)} in mid-2024. About {clark:.0f}% live in Clark County and {wash:.0f}% in Washoe County.', None),
          ('What time zone is Nevada in?', 'Nevada is on Pacific Time. The exception is West Wendover on the Utah line, which observes Mountain Time, as does the border town of Jackpot by local practice.', None),
          ('Why is Nevada called the Silver State?', 'The Comstock Lode silver strike near Virginia City in 1859 set off a mining rush that led to statehood five years later.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Nevada facts: common questions')
    crumbs = [('Home', '/'), ('Nevada facts', '/nevada/')]
    body = (c['toc_html']([('Overview', 'overview'), ('Quick facts', 'facts'), ('People', 'people'), ('Land', 'land'), ('Symbols', 'symbols'), ('FAQ', 'faq')])
            + '<div class="body prose"><h2 id="overview">Overview</h2>'
            + '<p>Nevada sits almost entirely within the Great Basin, a region where rivers drain inward rather than to the sea, and the state is crossed by more than 300 north-south mountain ranges separated by flat valleys. '
            + 'The far south is Mojave Desert, home to Las Vegas, and the far west climbs into the Sierra Nevada at Lake Tahoe.</p>'
            + '<p>Mining built the state, starting with the Comstock Lode in 1859, and gold mining remains a major industry in northern Nevada. Legalized casino gambling in 1931 set Las Vegas and Reno on course to become resort cities.</p>'
            + f'<h2 id="facts">Quick facts</h2><div class="facts" style="grid-template-columns:1fr"><table>{facts}</table></div>'
            + f'<h2 id="people">People</h2><p>Nevada is one of the most urban states in the country despite its empty map: Clark County holds about {clark:.0f}% of residents, and Washoe County, centered on Reno, holds about {wash:.0f}%. '
            + 'The other 15 county areas share the remaining population across most of the state\'s land. See the <a href="/cities/">full list of cities and towns</a>.</p>'
            + '<h2 id="land">Land</h2><p>About 80 percent of Nevada is managed by federal agencies, chiefly the Bureau of Land Management, along with national forests, military ranges and national parks. '
            + 'That public land is why so much of the state is open for hiking, off-roading, hunting and camping, and also why towns rarely sprawl beyond their valleys.</p>'
            + f'<h2 id="symbols">State symbols</h2><div class="facts" style="grid-template-columns:1fr"><table>{symt}</table></div>'
            + faq_html + _src(c, [('U.S. Census Bureau: 2020 Census and Vintage 2024 estimates', 'https://www.census.gov/'),
                                  ('Nevada State Library: Nevada state symbols', 'https://nsla.nv.gov/'),
                                  ('Bureau of Land Management: Nevada', 'https://www.blm.gov/nevada')]) + '</div>')
    desc = c['fit_desc']('Nevada facts: statehood in 1864, capital Carson City, population, counties, geography, time zones, area codes and state symbols, with sources.', 'A quick reference.')
    state_ld = {'@context': 'https://schema.org', '@type': 'State', 'name': 'Nevada', 'url': c['BASE_URL'] + '/nevada/', 'description': desc,
                'alternateName': ['The Silver State', 'The Battle Born State'], 'containedInPlace': {'@type': 'Country', 'name': 'United States'}}
    return (c['head']('Nevada Facts: Capital, Population, Geography & Symbols', desc, '/nevada/', 'article', ld_objs=(state_ld, c['crumbs_ld'](crumbs), faq_ld))
            + c['header']() + c['hero']('Nevada Facts: Capital, Population &amp; Geography', 'The Silver State in figures', '', 'Nevada facts', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())


def moving(c):
    e, n, slug = c['e'], c['n'], c['slug']
    big = ''.join(f'<li><a href="/cities/{slug(p["name"])}/">{e(p["name"])}</a><span>{e(c["county_label"](p["county"]))}, pop. {n(p["pop2020"])}</span></li>'
                  for p in c['RANKED'] if p['county'] != 'Clark' and p['pop2020'] > 15000)
    fq = [('Does Nevada have a state income tax?', 'No. Nevada does not tax personal income, including wages, pensions and Social Security benefits.', None),
          ('How long do I have to get a Nevada driver\'s license after moving?', 'New residents must get a Nevada driver\'s license and register their vehicles within 30 days of moving to the state.', None),
          ('What is the sales tax in Nevada?', 'The statewide minimum is 6.85%, and counties can add more. Clark County\'s combined rate is 8.375%, the highest in the state.', None),
          ('Do I need a smog check to register a car in Nevada?', 'Most gasoline and diesel vehicles registered in the urban parts of Clark and Washoe counties need an emissions test. Rural counties do not require one.', None),
          ('Can I register to vote online in Nevada?', 'Yes, with a current Nevada driver\'s license or ID card. Nevada also offers same-day registration in person during early voting and on Election Day.', None),
          ('Is Las Vegas or Reno cheaper to live in?', 'It depends on the neighborhood and the year, so compare current listings. Both are much more expensive than rural towns such as Elko, Fallon or Winnemucca, where housing is the biggest savings.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Moving to Nevada: common questions')
    crumbs = [('Home', '/'), ('Moving to Nevada', '/moving-to-nevada/')]
    a = c['a_ext']; L = c['L']
    body = (c['toc_html']([('Checklist', 'checklist'), ('Taxes and costs', 'costs'), ('Choosing a town', 'towns'), ('Climate', 'climate'), ('Utilities', 'utilities'), ('Schools', 'schools'), ('FAQ', 'faq')])
            + '<div class="body prose">'
            + '<p>Nevada draws newcomers for its lack of a state income tax, its job markets in Las Vegas and Reno, and the open land in between. This guide covers the deadlines and costs that catch people out, and how to pick a town.</p>'
            + '<h2 id="checklist">First 30 days checklist</h2><ol>'
            + f'<li><strong>Driver\'s license:</strong> get a Nevada license within 30 days of becoming a resident ({a(L["dmv_new"], "DMV new resident guide")}). Book an appointment early; urban DMV offices are busy.</li>'
            + f'<li><strong>Vehicle registration:</strong> register your vehicles within the same 30 days. You will need Nevada insurance, and in the Las Vegas and Reno areas most vehicles need an emissions (smog) test first ({a(L["dmv_reg"], "registration requirements")}).</li>'
            + f'<li><strong>Voter registration:</strong> update it online once you have your Nevada license ({a(L["register"], "registertovotenv.gov")}). Active voters are mailed a ballot for each election unless they opt out.</li>'
            + '<li><strong>Utilities:</strong> set up electricity, gas, water and trash before move-in day; see below for who provides what.</li>'
            + '<li><strong>Schools:</strong> enroll children with the county school district, which assigns schools by address.</li></ol>'
            + '<h2 id="costs">Taxes and costs</h2>'
            + '<p><strong>No state income tax.</strong> Nevada does not tax wages, retirement income or Social Security. The state relies instead on sales tax and taxes on gaming and tourism.</p>'
            + '<p><strong>Sales tax</strong> is at least 6.85% everywhere in the state and reaches 8.375% in Clark County, which includes Las Vegas and Henderson.</p>'
            + '<p><strong>Property tax</strong> is limited by a partial abatement: for an owner-occupied primary home, the tax bill generally cannot rise more than 3% a year, regardless of how fast the assessed value climbs. Rental and second homes have a higher cap.</p>'
            + '<p><strong>Vehicle registration</strong> includes the Governmental Services Tax, based on the vehicle\'s original price and age, so the first registration of a newer car can cost more than newcomers expect.</p>'
            + f'<p>Check rates with the {a(L["tax"], "Nevada Department of Taxation")} and your county assessor before you buy.</p>'
            + '<h2 id="towns">Choosing a town</h2>'
            + '<p><strong>The Las Vegas Valley</strong> has most of the state\'s jobs and housing. Henderson and Summerlin South (west of the city) are popular with families; Paradise and Winchester are close to the Strip; North Las Vegas and Enterprise have much of the newer construction. See the <a href="/regions/las-vegas-southern-nevada/">Las Vegas &amp; Southern Nevada</a> region.</p>'
            + '<p><strong>Reno and Sparks</strong> offer four seasons and quick access to Lake Tahoe, with a job base in logistics, manufacturing and the university. Nearby Fernley, Dayton and Spanish Springs are lower-cost commuter options. See <a href="/regions/reno-tahoe/">Reno-Tahoe</a>.</p>'
            + '<p><strong>Carson City and the Carson Valley</strong> (Minden, Gardnerville) are quieter, with government and health-care jobs. <strong>Rural Nevada</strong> towns such as Elko, Winnemucca, Fallon and Ely have lower housing costs and mining or military jobs, but long drives to specialists and big-box shopping.</p>'
            + f'<p>Largest towns outside Clark County:</p><ul class="near">{big}</ul>'
            + '<h2 id="climate">Climate</h2><p>Southern Nevada is hot desert: summer highs above 100&deg;F are normal in Las Vegas, winters are mild, and rain is rare. Northern Nevada is high desert, at 4,000 feet and above, with cold winters, snow in the mountains, big day-night temperature swings and dry, warm summers. '
            + 'Wildfire smoke can affect air quality in summer statewide; check the <a href="https://fire.airnow.gov/" target="_blank" rel="noopener">AirNow fire and smoke map</a>.</p>'
            + '<h2 id="utilities">Utilities</h2><p>NV Energy provides electricity to most of the state, including Las Vegas, Reno and Carson City. Some areas are served by local cooperatives or districts instead, such as Valley Electric Association around Pahrump, Overton Power District No. 5 in the Moapa Valley and Mesquite, Mt. Wheeler Power around Ely and Wells Rural Electric in parts of Elko County. '
            + 'Natural gas comes from Southwest Gas in most of the state and NV Energy in the Reno area; many rural homes use propane. Each <a href="/cities/">city and town page</a> lists the providers for that area.</p>'
            + '<p>Southern Nevada gets about 90 percent of its water from the Colorado River through Lake Mead, and outdoor watering is restricted by season. Ask your water provider about landscaping rules before you plant a lawn.</p>'
            + f'<h2 id="schools">Schools</h2><p>Nevada has one public school district per county, so the Clark County School District serves all of the Las Vegas Valley and the Washoe County School District serves Reno, Sparks and Incline Village. Charter schools, many sponsored by the State Public Charter School Authority, are another option. Search schools by address with the {a(L["nces"], "NCES school search")} or the {a(L["nde"], "Nevada Department of Education")}.</p>'
            + c['blog_block']([x for x in c['ARTS'] if x['cta'] == 'moving'], 'More guides for moving to Nevada')
            + faq_html + _src(c, [('Nevada DMV: new residents', L['dmv_new']), ('Nevada Department of Taxation', L['tax']), ('Nevada Secretary of State: elections', L['sos_elections']),
                                  ('Southern Nevada Water Authority: water resources', 'https://www.snwa.com/'), ('U.S. Census Bureau: 2020 Census', 'https://www.census.gov/')]) + '</div>')
    desc = c['fit_desc']('Moving to Nevada: the 30-day DMV deadline, no state income tax, sales and property tax, utilities, schools, climate and how to choose a town.', 'A practical checklist.')
    return (c['head']('Moving to Nevada: Taxes, DMV, Utilities & Best Towns', desc, '/moving-to-nevada/', 'article', ld_objs=(c['crumbs_ld'](crumbs), faq_ld))
            + c['header']('/moving-to-nevada/') + c['hero']('Moving to Nevada', 'Deadlines, taxes, utilities and how to pick a town', '', 'moving', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())


def visiting(c):
    a = c['a_ext']; L = c['L']
    spots = [
        ('Red Rock Canyon National Conservation Area', 'https://www.redrockcanyonlv.org/', 'las-vegas', 'Las Vegas', 'Sandstone cliffs and a 13-mile scenic drive about 20 minutes west of the Strip. Timed entry reservations are required for the drive in the busy season.'),
        ('Valley of Fire State Park', 'https://parks.nv.gov/parks/valley-of-fire', 'moapa-valley', 'Moapa Valley', 'Nevada\'s oldest state park, with red Aztec sandstone, petroglyphs and the Fire Wave hike, about an hour northeast of Las Vegas.'),
        ('Hoover Dam and Lake Mead', 'https://www.nps.gov/lake/', 'boulder-city', 'Boulder City', 'Tour the dam, then swim, boat or walk the Historic Railroad Trail in the national recreation area.'),
        ('Lake Tahoe\'s Nevada shore', 'https://parks.nv.gov/parks/sand-harbor', 'incline-village', 'Incline Village', 'Sand Harbor\'s clear water and boulders, the Tahoe East Shore Trail and ski areas above Incline Village and Stateline.'),
        ('Virginia City', 'https://www.virginiatruckee.com/', 'virginia-city', 'Virginia City', 'The Comstock boomtown, with wooden boardwalks, saloons, mine tours and steam train rides, 35 minutes from Reno.'),
        ('Great Basin National Park', 'https://www.nps.gov/grba/', 'ely', 'Ely', 'Wheeler Peak, Lehman Caves tours and 4,000-year-old bristlecone pines on the Utah line. Some of the darkest night skies in the country.'),
        ('Ruby Mountains and Lamoille Canyon', None, 'elko', 'Elko', 'An alpine canyon of glacier-carved walls and lakes above Elko, often called the Swiss Alps of Nevada.'),
        ('Pyramid Lake', None, 'reno', 'Reno', 'A desert lake on the Pyramid Lake Paiute Reservation, 40 minutes north of Reno; buy a tribal permit before fishing or camping.'),
        ('US 50, "The Loneliest Road"', None, 'fallon', 'Fallon', 'Fallon to Ely by way of Austin and Eureka: hundreds of miles of basins, ranges and historic mining towns.'),
    ]
    items = ''.join(f'<li>{a(u, c["e"](t)) if u else "<strong>" + c["e"](t) + "</strong>"}<span>{c["e"](d)} Nearest town: <a href="/cities/{s}/">{c["e"](tn)}</a>.</span></li>' for t, u, s, tn, d in spots)
    fq = [('When is the best time to visit Nevada?', 'Spring (March to May) and fall (September to November) are best for most of the state. Summer is ideal for Lake Tahoe and the high country but very hot in southern Nevada, and winter brings skiing near Reno and snow-closed roads in the mountains.', None),
          ('How do I check road conditions in Nevada?', 'Use NVRoads.com or dial 511 for closures, chain controls and construction from the Nevada Department of Transportation.', None),
          ('Do I need a reservation for Red Rock Canyon?', 'Timed-entry reservations are required for the Red Rock Canyon Scenic Drive during the busy season. Check the Bureau of Land Management\'s current rules before you go.', None),
          ('Is it safe to drive across rural Nevada?', 'Yes, with preparation. Gas stations can be 100 miles or more apart, cell service drops out between towns, and summer heat is dangerous, so fill up often and carry water.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Visiting Nevada: common questions')
    crumbs = [('Home', '/'), ('Visiting Nevada', '/visit-nevada/')]
    body = (c['toc_html']([('Where to go', 'where'), ('When to go', 'when'), ('Driving', 'driving'), ('FAQ', 'faq')])
            + '<div class="body prose"><p>Most visitors see Las Vegas and Lake Tahoe. The rest of Nevada rewards a road trip: red-rock parks, alpine lakes, mining towns and national parks, separated by long empty highways.</p>'
            + f'<h2 id="where">Where to go</h2><ul class="list">{items}</ul>'
            + '<h2 id="when">When to go</h2><p>Spring and fall are the best seasons for hiking in southern Nevada; summer highs in Las Vegas regularly pass 100&deg;F. Northern Nevada and Lake Tahoe are at their best in summer and early fall, and the Reno-Tahoe area becomes a ski destination from December into spring.</p>'
            + f'<h2 id="driving">Driving tips</h2><ul><li>Check {a(L["nvroads"], "NVRoads")} or dial 511 before mountain drives, especially in winter.</li>'
            + '<li>Fill up whenever you can on rural highways; stretches of US 50, US 6 and US 95 run 100 miles or more without services.</li>'
            + '<li>Carry extra water, and do not rely on phone navigation alone in areas with no cell signal.</li>'
            + f'<li>Watch for open-range cattle and wildlife at night. Find more ideas at {a(L["travel"], "Travel Nevada")} and {a(L["parks"], "Nevada State Parks")}.</li></ul>'
            + c['blog_block']([x for x in c['ARTS'] if x['cta'] == 'visiting'], 'Nevada travel guides from our blog')
            + faq_html + _src(c, [('Nevada State Parks', L['parks']), ('National Park Service: Great Basin', 'https://www.nps.gov/grba/'), ('Bureau of Land Management: Red Rock Canyon', 'https://www.blm.gov/programs/national-conservation-lands/nevada/red-rock-canyon'),
                                  ('Nevada Department of Transportation: NVRoads', L['nvroads'])]) + '</div>')
    desc = c['fit_desc']('Visiting Nevada: Red Rock Canyon, Valley of Fire, Lake Tahoe, Virginia City, Great Basin National Park and US 50, plus when to go and road-trip tips.', 'Plan your trip.')
    return (c['head']('Visit Nevada: Best Places to Go & Road Trip Tips', desc, '/visit-nevada/', 'article', ld_objs=(c['crumbs_ld'](crumbs), faq_ld))
            + c['header']('/visit-nevada/') + c['hero']('Visiting Nevada', 'Beyond the Strip: parks, lakes and the long roads between them', '', 'visiting', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())
