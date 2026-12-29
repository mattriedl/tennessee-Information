"""Hand-written long-form pages: home, Tennessee facts, moving guide, visiting guide.
Each function takes the generator's context dict (helpers + data) and returns HTML.
Figures here are evergreen or cited; update the sources list when a number changes."""
import json

STATE_AREA_SQMI = 42129      # 2020 Gazetteer, land + water (sum of the 95 counties)


def _src(c, items):
    return '<h2 id="sources">Sources</h2><ul class="links">' + ''.join(f'<li>{c["a_ext"](u, t)}</li>' for t, u in items) + '</ul>'


HOME_CSS = (
    '.hm-hero{position:relative;overflow:hidden;color:#fff;padding:64px 0 0;'
    'background:radial-gradient(ellipse at 78% 18%,rgba(200,97,31,.42),transparent 55%),linear-gradient(165deg,#1f1510 0%,#2a1d16 45%,#2f3d4c 100%)}'
    '.hm-hero .wrap{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:32px;align-items:center;padding-bottom:28px}'
    '.hm-hero h1{color:#fff;font-size:clamp(2rem,5vw,3.3rem);font-weight:800;letter-spacing:-.01em;text-shadow:0 2px 12px rgba(0,0,0,.35)}'
    '.hm-eye{font:700 .8rem var(--head);text-transform:uppercase;letter-spacing:.18em;color:#f4a261;margin-bottom:14px}'
    '.hm-sub{font:400 clamp(1rem,2vw,1.18rem)/1.55 var(--head);color:#eadfd4;margin:16px 0 0;max-width:38em}'
    '.hm-cta{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 0}'
    '.hm-cta a{display:inline-block;padding:12px 24px;border-radius:999px;font:700 1rem var(--head);text-decoration:none;transition:transform .15s,background .15s}'
    '.hm-cta .go1{background:#c8611f;color:#fff}.hm-cta .go1:hover{background:#d9732f;transform:translateY(-2px)}'
    '.hm-cta .go2{border:2px solid rgba(255,255,255,.7);color:#fff}.hm-cta .go2:hover{background:rgba(255,255,255,.12);border-color:#fff}'
    '.hm-state{width:100%;max-width:440px;justify-self:center}.hm-state path{fill:rgba(255,255,255,.07);stroke:rgba(255,255,255,.45);stroke-width:.8}'
    '.hm-hero .ridges{display:block;position:relative;z-index:1;margin-top:8px}'
    '.hm-find{background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 10px 30px rgba(42,29,22,.12);padding:18px 20px 8px;margin:-34px auto 0;position:relative;z-index:3;max-width:760px}'
    '.hm-find .search{margin:0 0 10px}.hm-find .search input{border-radius:8px;border-width:1px}'
    '.hm h2.st{border-top:0;padding:0 0 8px 14px;margin:44px 0 16px;font-size:1.5rem;position:relative;border-bottom:3px solid var(--dusk)}'
    '.hm h2.st:before{content:"";position:absolute;left:0;top:2px;bottom:12px;width:5px;border-radius:3px;background:#c8611f}'
    '.hm .prose p{max-width:none}'
    '.hm-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:16px;margin:20px 0}'
    '.hm-stats div{background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:18px;text-align:center;font-family:var(--head)}'
    '.hm-stats b{display:block;font-size:1.7rem;font-weight:800;color:var(--dusk)}.hm-stats span{font-size:.88rem;font-weight:600;color:var(--mute)}'
    '.hm-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px;margin:20px 0}'
    '.hm-card{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-top:4px solid var(--sage);border-radius:10px;padding:20px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-card:hover,.hm-city:hover,.hm-reg:hover,.hm-post:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(42,29,22,.13)}'
    '.hm-card h3{font-size:1.05rem;margin-bottom:8px}.hm-card p{font-size:.95rem;flex:1;margin:0}'
    '.hm-go{display:block;margin-top:10px;font:700 .9rem var(--head);color:var(--link)}'
    '.hm-cities{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:18px 0}'
    '.hm-city{background:#fff;border:1px solid var(--line);border-radius:10px;padding:16px;text-decoration:none;transition:transform .15s,box-shadow .15s}'
    '.hm-city h3{font-size:1.05rem;color:var(--link);margin:0}.hm-city p{font:400 .86rem/1.45 var(--head);color:var(--mute);margin:4px 0 0}'
    '.hm-more{font:700 .95rem var(--head)}'
    '.hm-regions{display:grid;grid-template-columns:1fr;gap:22px;align-items:start;margin-top:18px}'
    '.hm-regions .cmap{max-width:none}'
    '.hm-rgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}'
    '.hm-reg{background:#fff;border:1px solid var(--line);border-left:4px solid var(--dusk);border-radius:10px;padding:14px 16px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-reg h3{font-size:1.02rem;color:var(--link);margin:0 0 2px}.hm-reg span{display:block;font:600 .8rem var(--head);color:var(--mute);margin-bottom:6px}.hm-reg p{font-size:.9rem;margin:0}'
    '.hm-blog{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line);margin-top:48px;padding:6px 0 30px}'
    '.hm-blog h2.st{margin-top:30px}'
    '.hm-posts{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin:20px 0}'
    '.hm-post{display:flex;flex-direction:column;gap:8px;background:#fff;border:1px solid var(--line);border-top:4px solid var(--dusk);border-radius:10px;padding:22px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}'
    '.hm-post small{font:700 .72rem var(--head);text-transform:uppercase;letter-spacing:.12em;color:#a84f17}'
    '.hm-post h3{font-size:1.1rem;margin:0}.hm-post p{font-size:.93rem;color:var(--mute);flex:1;margin:0}'
    '.hm .faq details{background:#fff;border:1px solid var(--line);border-radius:8px;margin:9px 0;padding:0 16px}'
    '.hm .faq summary{padding:13px 28px 13px 0}.hm .faq p{font-size:.95rem}'
    '.hm-end{margin-bottom:48px}'
    '@media(max-width:820px){.hm-hero .wrap{grid-template-columns:1fr}.hm-state{display:none}.hm-regions{grid-template-columns:1fr}.hm-regions .cmap{max-width:none}}'
    '@media(prefers-reduced-motion:reduce){.hm-card,.hm-city,.hm-reg,.hm-post,.hm-cta a{transition:none}}'
)



def _state_svg(c):
    """Tennessee drawn from its 95 county outlines, for the home page hero."""
    return f'<svg class="hm-state" viewBox="0 0 440 112" aria-hidden="true">{c["county_paths"](440, 112, link=False)}</svg>'


def home(c):
    e, n = c['e'], c['n']
    custom = c.get('CUSTOM', {})
    names = [{'n': c['pname'](p), 's': p['slug'], 'c': c['county_label'](p['county']), 'p': p['pop2020']} for p in c['RANKED']]
    places = len(c['PLACES'])
    inc_n = sum(p['type'] == 'city' for p in c['PLACES'])
    cdps = places - inc_n
    counties = len(c['COUNTIES'])
    nreg = len(c['REGIONS'])
    pop = c['STATE_POP2020']
    big12 = c['RANKED'][:12]
    regions = ''.join(f'<a class="hm-reg" href="/regions/{v["slug"]}/"><h3>{e(r)}</h3><span>{len(v["counties"])} counties</span>'
                      f'<p>{e(v["desc"].split(". ")[0])}.</p></a>' for r, v in c['REGIONS'].items())
    posts = ''.join(f'<a class="hm-post" href="/blog/{a["slug"]}/"><small>{e(a["category"])}</small><h3>{e(a["title"])}</h3>'
                    f'<p>{e(a.get("excerpt") or a["description"])}</p><span class="hm-go">Read the guide &rarr;</span></a>' for a in c['ARTS'][:6])

    def city_note(p):
        tag = custom.get(p['name'], {}).get('tagline')
        base = f'{c["county_label"](p["county"])}, pop. {n(p["pop2020"])}'
        if tag: return f'{e(tag)}. {e(base)}'
        return f'Unincorporated community. {e(base)}' if p['type'] != 'city' else e(base)
    big = ''.join(f'<a class="hm-city" href="/cities/{p["slug"]}/"><h3>{e(c["pname"](p))}</h3><p>{city_note(p)}</p></a>' for p in big12)
    inc = [p for p in c['RANKED'] if p['type'] == 'city']
    js = ("<script>(function(){var D=" + json.dumps(names, separators=(',', ':')) + ",q=document.getElementById('hq'),o=document.getElementById('hr');"
          "q.addEventListener('input',function(){var v=q.value.trim().toLowerCase();o.innerHTML='';if(!v)return;"
          "D.filter(function(x){return x.n.toLowerCase().indexOf(v)===0}).concat(D.filter(function(x){var i=x.n.toLowerCase().indexOf(v);return i>0}))"
          ".slice(0,8).forEach(function(x){var li=document.createElement('li'),a=document.createElement('a');a.href='/cities/'+x.s+'/';a.textContent=x.n;"
          "var s=document.createElement('span');s.textContent=x.c+', pop. '+x.p.toLocaleString();li.appendChild(a);li.appendChild(s);o.appendChild(li)});"
          "if(!o.children.length){o.innerHTML='<li>No town by that name. Try the <a href=\"/cities/\">full list</a>.</li>'}});"
          "q.form.addEventListener('submit',function(ev){ev.preventDefault();var f=o.querySelector('a');if(f)location.href=f.href})})();</script>")

    intro = ('<h2 class="st">Tennessee Information for Residents, Visitors and Newcomers</h2>'
             '<section class="prose">' + f'<p>Tennessee Information is a free, independent guide to the State of Tennessee. Each of Tennessee&rsquo;s {places} cities, towns and communities has its own page with 2020 Census population, '
             'the county it belongs to, its school district and nearest high schools, its power company, live weather, ZIP and area codes, time zone, and links to official city and county websites. '
             f'You can also browse all {counties} counties and {nreg} regions, from the Tri-Cities and the Great Smoky Mountains to the Cumberland Plateau, Nashville, the farm country of West Tennessee and Memphis on the Mississippi.</p>'
             f'<p>Tennessee has {inc_n} incorporated cities and towns, and this site also covers {cdps} unincorporated communities that the Census Bureau tracks, such as Seymour, Powell and Fairfield Glade. '
             'The state is split between two time zones: most of East Tennessee is on Eastern Time, and Middle and West Tennessee are on Central Time, so every page says which one applies.</p>'
             '<p>Thinking about relocating? The <a href="/moving-to-tennessee/">moving to Tennessee guide</a> covers the 30-day license deadline, taxes, utilities, schools and how to pick a town. '
             'Planning a trip? The <a href="/visit-tennessee/">Visit Tennessee guide</a> covers the Smokies, Nashville&rsquo;s music venues, Memphis, Chattanooga and the state parks and waterfalls in between. '
             'Looking up an address? See every <a href="/tennessee-zip-codes/">Tennessee ZIP code</a> and <a href="/tennessee-area-codes/">area code</a>.</p></section>')
    glance = ('<h2 class="st">Tennessee at a Glance</h2><div class="hm-stats">'
              f'<div><b>{pop / 1e6:.1f}M</b><span>Population (2020 Census)</span></div>'
              f'<div><b>{counties}</b><span>Counties</span></div>'
              '<div><b>Nashville</b><span>Capital</span></div>'
              '<div><b>$0</b><span>State tax on wages</span></div></div>'
              '<p>Tennessee runs about 440 miles from the Appalachian Mountains to the Mississippi River and is divided into three Grand Divisions: East, Middle and West Tennessee. '
              f'Nashville and Memphis are the largest cities, and the Census Bureau estimated {n(c["STATE_EST2025"])} residents in mid-2025. More in <a href="/tennessee/">Tennessee facts</a>.</p>')
    paths = ('<h2 class="st">Explore by Topic</h2><div class="hm-cards">'
             '<a class="hm-card" href="/moving-to-tennessee/"><h3>Moving to Tennessee</h3><p>No tax on wages, the 30-day license deadline, sales tax, utilities, schools and how to choose a town.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/visit-tennessee/"><h3>Visiting Tennessee</h3><p>Great Smoky Mountains National Park, Music City, Memphis blues and barbecue, Chattanooga and the waterfalls of the Cumberland Plateau.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/tennessee/"><h3>Tennessee facts</h3><p>Statehood, the Grand Divisions, geography, population, state symbols, time zones and area codes.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             f'<a class="hm-card" href="/counties/"><h3>Tennessee counties</h3><p>A clickable map of all {counties} counties with county seats, population, towns and school districts.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             f'<a class="hm-card" href="/cities/"><h3>Every Tennessee city and town</h3><p>All {places} places A to Z, each with population, schools, utilities, weather and nearby towns.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/tennessee-zip-codes/"><h3>ZIP codes and area codes</h3><p>Every Tennessee ZIP code matched to its town, plus the eight area codes from 901 to 729.</p><span class="hm-go">Open the guide &rarr;</span></a>'
             '<a class="hm-card" href="/lakes/"><h3>Tennessee lake levels</h3><p>Daily levels for Douglas, Norris, Cherokee, Kentucky and more lakes, next to TVA&rsquo;s own guide.</p><span class="hm-go">See lake levels &rarr;</span></a></div>')
    fq = [('What is the capital of Tennessee?', 'Nashville is the capital of Tennessee and its largest city. Knoxville was the first capital, and Nashville became the permanent capital in 1843.', None),
          ('How many counties and cities are in Tennessee?',
           f'Tennessee has {counties} counties and {inc_n} incorporated cities and towns. This site also covers {cdps} census-designated places, for {places} places in all, grouped into {nreg} regions.',
           f'Tennessee has {counties} counties and {inc_n} incorporated cities and towns. This site also covers {cdps} census-designated places, for {places} places in all, grouped into <a href="/regions/">{nreg} regions</a>.'),
          ('What is the population of Tennessee?',
           f'Tennessee had {n(pop)} residents at the 2020 Census, and the Census Bureau estimated {n(c["STATE_EST2025"])} in mid-2025.', None),
          ('What are the largest cities in Tennessee?',
           'By 2020 Census population, the largest cities are ' + ', '.join(f'{p["name"]} ({n(p["pop2020"])})' for p in inc[:4]) + f' and {inc[4]["name"]} ({n(inc[4]["pop2020"])}).', None),
          ('Does Tennessee have a state income tax?',
           'Tennessee does not tax wages or salaries, and its old Hall tax on interest and dividends was fully repealed starting with the 2021 tax year. The state relies mainly on sales tax.',
           'Tennessee does not tax wages or salaries, and its old Hall tax on interest and dividends was fully repealed starting with the 2021 tax year. The state relies mainly on sales tax; see the <a href="/moving-to-tennessee/#costs">moving guide</a>.'),
          ('What time zone is Tennessee in?', 'Tennessee has two. Most of East Tennessee, 30 counties including Knoxville, Chattanooga and the Tri-Cities, is on Eastern Time; Bledsoe, Cumberland and Marion counties in East Tennessee use Central Time. Middle and West Tennessee, including Nashville and Memphis, are on Central Time.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Tennessee Quick Facts: Frequently Asked Questions')
    faq_html = faq_html.replace('<h2 id="faq">', '<h2 id="faq" class="st">')
    desc = c['fit_desc'](f'Free guide to Tennessee: all {places} cities and towns, {counties} counties and {nreg} regions, with population, ZIP codes, schools and weather, plus moving and travel guides.')
    base = c['BASE_URL'] + '/'
    ld = ({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Tennessee Information', 'url': base,
           'description': f'Free guide to the State of Tennessee: all {places} cities and towns, {counties} counties and {nreg} regions, plus moving and travel guides.'},
          {'@context': 'https://schema.org', '@type': 'Organization', '@id': base + '#organization', 'name': 'Tennessee Information', 'url': base,
           'logo': base + 'assets/og-image.png', 'areaServed': {'@type': 'State', 'name': 'Tennessee'}},
          faq_ld)
    hero = ('<div class="hm-hero"><div class="wrap"><div>'
            '<p class="hm-eye">&#10022; The Volunteer State &middot; Since 1796 &#10022;</p>'
            '<h1>Tennessee Information: Your Guide to Every Tennessee City, Town &amp; County</h1>'
            f'<p class="hm-sub">Facts, figures and official links for the State of Tennessee and all {places} cities, towns and communities, {counties} counties and {nreg} regions, for residents, visitors and everyone moving to Tennessee.</p>'
            f'<p class="hm-cta"><a class="go1" href="/cities/">Explore Tennessee cities &rarr;</a><a class="go2" href="/regions/">Browse the {nreg} regions</a></p>'
            f'</div>{_state_svg(c)}</div>{c["ridges"]("Tennessee home")}</div>')
    return (c['head']('Tennessee Information: Guide to Every City, Town & County', desc, '/', ld_objs=ld) + c['header']()
            + f'<style>{HOME_CSS}</style>' + hero
            + '<main id="main" class="hm"><div class="wrap">'
            + '<div class="hm-find"><form class="search" role="search"><label for="hq">Find a city or town</label><input id="hq" type="search" autocomplete="off" placeholder="Franklin, Cookeville, Johnson City&hellip;"></form>'
            + '<ul id="hr" class="near" aria-live="polite"></ul></div>'
            + intro + glance + paths
            + f'<h2 class="st">Largest Cities in Tennessee</h2><div class="hm-cities">{big}</div>'
            + f'<p class="hm-more"><a href="/cities/">See all {places} Tennessee cities and towns A to Z &rarr;</a> &nbsp; <a href="/counties/">Browse by county &rarr;</a></p>'
            + f'<h2 class="st">Explore Tennessee&rsquo;s Nine Regions</h2><p>From the Blue Ridge to the Mississippi, each region has its own guide with towns, counties and things to see.</p>'
            + f'<div class="hm-regions">{c["county_map"]()}<div class="hm-rgrid">{regions}</div></div></div>'
            + ('<section class="hm-blog"><div class="wrap"><h2 class="st">Latest Tennessee Guides from Our Blog</h2><p>In-depth articles on moving to, living in and exploring Tennessee.</p>'
               f'<div class="hm-posts">{posts}</div><p class="hm-more"><a href="/blog/">See all Tennessee Information blog articles &rarr;</a></p></div></section>' if c['ARTS'] else '')
            + f'<div class="wrap hm-end">{faq_html}<p>More state facts, symbols and history are on the <a href="/tennessee/">Tennessee facts</a> page.</p></div>'
            + '</main>' + js + c['footer'](' Population: U.S. Census Bureau.'))


def tennessee(c):
    e, n = c['e'], c['n']
    rows = [('Statehood', 'June 1, 1796 (16th state)'), ('Capital', '<a href="/cities/nashville/">Nashville</a>'),
            ('Largest city', '<a href="/cities/nashville/">Nashville</a>, then <a href="/cities/memphis/">Memphis</a>'), ('Population (2020 Census)', n(c['STATE_POP2020'])),
            ('Population estimate (2025)', n(c['STATE_EST2025'])), ('Total area', f'{n(STATE_AREA_SQMI)} sq mi'),
            ('Counties', '<a href="/counties/">95</a>'), ('Grand Divisions', 'East, Middle and West Tennessee'),
            ('Nickname', 'The Volunteer State'), ('Motto', 'Agriculture and Commerce'),
            ('Highest point', 'Kuwohi (formerly Clingmans Dome), 6,643 ft'), ('Lowest point', 'Mississippi River in Shelby County, 178 ft'),
            ('Bordering states', 'Kentucky, Virginia, North Carolina, Georgia, Alabama, Mississippi, Arkansas and Missouri'),
            ('Time zones', 'Eastern Time in 30 East Tennessee counties; Central Time in the other 65'),
            ('Area codes', '<a href="/tennessee-area-codes/">423, 615, 629, 729, 731, 865, 901, 931</a>')]
    facts = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in rows)
    sym = [('State bird', 'Northern mockingbird'), ('State cultivated flower', 'Iris'), ('State wildflower', 'Passion flower'), ('State tree', 'Tulip poplar'),
           ('State wild animal', 'Raccoon'), ('State horse', 'Tennessee Walking Horse'), ('State insects', 'Firefly and ladybug'),
           ('State reptile', 'Eastern box turtle'), ('State rock', 'Limestone'), ('State gem', 'Tennessee River pearl')]
    symt = ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in sym)
    cty = c['COUNTY']
    shelby = cty['Shelby']['pop2020'] / c['STATE_POP2020'] * 100
    dav = cty['Davidson']['pop2020'] / c['STATE_POP2020'] * 100
    fq = [('When did Tennessee become a state?', 'Tennessee was admitted to the Union on June 1, 1796, as the 16th state. Tennesseans celebrate June 1 as Statehood Day.', None),
          ('What is the capital of Tennessee?', 'Nashville is the capital and the largest city. Knoxville served as the first capital, and the capital moved several times before Nashville became permanent in 1843.', None),
          ('How many people live in Tennessee?', f'Tennessee had {n(c["STATE_POP2020"])} residents at the 2020 Census, and the Census Bureau estimated {n(c["STATE_EST2025"])} in mid-2025. Shelby County holds about {shelby:.0f}% of residents and Davidson County about {dav:.0f}%.', None),
          ('What are the Grand Divisions of Tennessee?', 'Tennessee law divides the state into three Grand Divisions: East, Middle and West Tennessee. The three stars on the state flag stand for them, and the state constitution requires the Tennessee Supreme Court to include justices from each one.', None),
          ('Why is Tennessee called the Volunteer State?', 'The name comes from the large numbers of Tennesseans who volunteered to fight in the War of 1812, especially at the Battle of New Orleans under Andrew Jackson.', None),
          ('What time zone is Tennessee in?', 'Most of East Tennessee (30 counties, including Knoxville, Chattanooga and the Tri-Cities) keeps Eastern Time; Bledsoe, Cumberland and Marion counties keep Central Time. Middle and West Tennessee, including Nashville and Memphis, keep Central Time.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Tennessee facts: common questions')
    crumbs = [('Home', '/'), ('Tennessee facts', '/tennessee/')]
    body = (c['toc_html']([('Overview', 'overview'), ('Quick facts', 'facts'), ('People', 'people'), ('Land', 'land'), ('Symbols', 'symbols'), ('FAQ', 'faq')])
            + '<div class="body prose"><h2 id="overview">Overview</h2>'
            + '<p>Tennessee stretches about 440 miles from the crest of the Great Smoky Mountains to the Mississippi River but only about 120 miles from north to south. '
            + 'Its three Grand Divisions differ in land and history: mountain and valley country in the east, the rolling Nashville Basin and Highland Rim in the middle, and the flat, fertile Gulf Coastal Plain in the west.</p>'
            + '<p>The state helped shape American music, from the Bristol Sessions and the Grand Ole Opry to the blues of Beale Street and the early rock and roll recorded at Sun Studio in Memphis. '
            + 'The Tennessee Valley Authority, created in 1933, built the dams and lakes along the Tennessee River and still supplies electricity to nearly all of the state through local power companies.</p>'
            + f'<h2 id="facts">Quick facts</h2><div class="facts" style="grid-template-columns:1fr"><table>{facts}</table></div>'
            + f'<h2 id="people">People</h2><p>Nashville&rsquo;s Davidson County and Memphis&rsquo;s Shelby County are the two most populous counties, together holding about {shelby + dav:.0f}% of residents, and the suburbs around Nashville have been among the fastest-growing places in the country. '
            + 'Knoxville, Chattanooga, Clarksville and Murfreesboro each have more than 150,000 people. See the <a href="/cities/">full list of cities and towns</a>.</p>'
            + '<h2 id="land">Land</h2><p>Great Smoky Mountains National Park, shared with North Carolina, protects the highest peaks in the state, including Kuwohi, formerly Clingmans Dome. The Cumberland Plateau, west of the Tennessee Valley, is known for gorges and waterfalls such as Fall Creek Falls. '
            + 'The Tennessee River flows south through East Tennessee into Alabama, then turns north and crosses the state again on its way to the Ohio River, and Reelfoot Lake in the northwest corner was formed by the New Madrid earthquakes of 1811 and 1812.</p>'
            + f'<h2 id="symbols">State symbols</h2><div class="facts" style="grid-template-columns:1fr"><table>{symt}</table></div>'
            + faq_html + _src(c, [('U.S. Census Bureau: 2020 Census and Vintage 2025 estimates', 'https://www.census.gov/'),
                                  ('Tennessee Secretary of State: Tennessee Blue Book', 'https://sos.tn.gov/blue-book'),
                                  ('National Park Service: Great Smoky Mountains', 'https://www.nps.gov/grsm/'),
                                  ('Tennessee Valley Authority', 'https://www.tva.com/')]) + '</div>')
    desc = c['fit_desc']('Tennessee facts: statehood in 1796, capital Nashville, population, the three Grand Divisions, geography, time zones, area codes and state symbols, with sources.', 'A quick reference.')
    state_ld = {'@context': 'https://schema.org', '@type': 'State', 'name': 'Tennessee', 'url': c['BASE_URL'] + '/tennessee/', 'description': desc,
                'alternateName': ['The Volunteer State'], 'containedInPlace': {'@type': 'Country', 'name': 'United States'}}
    return (c['head']('Tennessee Facts: Fun Facts, Capital, Population & Symbols', desc, '/tennessee/', 'article', ld_objs=(state_ld, c['crumbs_ld'](crumbs), faq_ld))
            + c['header']() + c['hero']('Tennessee Facts: Capital, Population &amp; Geography', 'The Volunteer State in figures', '', 'Tennessee facts', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())


def moving(c):
    e, n = c['e'], c['n']
    hubs = ('Nashville', 'Memphis', 'Knoxville', 'Chattanooga')
    big = ''.join(f'<li>{c["plink"](p)}<span>{e(c["county_label"](p["county"]))}, pop. {n(p["pop2020"])}</span></li>'
                  for p in c['RANKED'] if p['name'] not in hubs and p['pop2020'] > 40000)
    fq = [('Does Tennessee have a state income tax?', 'Tennessee does not tax wages, salaries, pensions or Social Security. The Hall tax on interest and dividends was repealed for tax years starting January 1, 2021.', None),
          ('How long do I have to get a Tennessee driver\'s license after moving?', 'New residents must get a Tennessee driver\'s license within 30 days of establishing residency, and should title and register their vehicles with the county clerk within 30 days as well.', None),
          ('What is the sales tax in Tennessee?', 'The state rate is 7% on most goods and 4% on groceries. Counties and cities add a local rate of up to 2.75%, so most purchases are taxed at around 9.25% to 9.75% in total.', None),
          ('Do I need an emissions test to register a car in Tennessee?', 'No. Tennessee ended vehicle emissions testing statewide, including the counties around Nashville, Chattanooga and Memphis that used to require it.', None),
          ('Can I register to vote online in Tennessee?', 'Yes, with a Tennessee driver\'s license or state ID. Register at least 30 days before an election, and bring a government photo ID when you vote.', None),
          ('Is Nashville or Knoxville cheaper to live in?', 'Housing prices change quickly, so compare current listings. In general the Nashville area is the most expensive part of the state, while Knoxville, Chattanooga, Memphis and smaller towns cost less.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Moving to Tennessee: common questions')
    crumbs = [('Home', '/'), ('Moving to Tennessee', '/moving-to-tennessee/')]
    a = c['a_ext']; L = c['L']
    body = (c['toc_html']([('Checklist', 'checklist'), ('Taxes and costs', 'costs'), ('Choosing a town', 'towns'), ('Climate', 'climate'), ('Utilities', 'utilities'), ('Schools', 'schools'), ('FAQ', 'faq')])
            + '<div class="body prose">'
            + '<p>Tennessee draws newcomers for its lack of a tax on wages, its growing job markets around Nashville, Knoxville and Chattanooga, and its mix of mountains, lakes and small towns. This guide covers the deadlines and costs that catch people out, and how to pick a town.</p>'
            + '<h2 id="checklist">First 30 days checklist</h2><ol>'
            + f'<li><strong>Driver\'s license:</strong> get a Tennessee license within 30 days of becoming a resident ({a(L["dl_new"], "Driver Services new resident guide")}). Bring your current license, proof of U.S. citizenship or legal presence, your Social Security number and two proofs of Tennessee residency.</li>'
            + f'<li><strong>Vehicle title and registration:</strong> title and register your vehicles with your county clerk within 30 days ({a(L["reg_new"], "new resident registration")}). From January 1, 2027, a first-time Tennessee registration also needs proof of citizenship or lawful presence; a REAL ID-compliant license or a Tennessee driver\'s license counts ({a("https://www.tn.gov/content/dam/tn/revenue/documents/notices/titlereg/tr26-15.pdf", "Department of Revenue notice")}). Tennessee no longer requires emissions testing anywhere in the state.</li>'
            + f'<li><strong>Voter registration:</strong> register online once you have your Tennessee license ({a(L["register"], "GoVoteTN online registration")}), at least 30 days before an election. Voters must show a government photo ID.</li>'
            + '<li><strong>Utilities:</strong> set up power, water, gas and trash before move-in day; see below for who provides what.</li>'
            + '<li><strong>Schools:</strong> enroll children with the school district for your address. Many counties have one district, but several cities run their own.</li></ol>'
            + '<h2 id="costs">Taxes and costs</h2>'
            + '<p><strong>No tax on wages.</strong> Tennessee does not tax salaries, retirement income or Social Security, and the Hall tax on investment income was repealed for tax years beginning January 1, 2021.</p>'
            + f'<p><strong>Sales tax</strong> is one of the highest in the country: the state rate is 7% (4% on groceries), and local governments add up to 2.75%. Check current rates with the {a(L["sales_tax"], "Tennessee Department of Revenue")}.</p>'
            + '<p><strong>Property tax</strong> is set by each county and city. Homes are assessed at 25% of appraised value, and the local tax rate is applied to that assessment, so bills vary a lot from one county to the next. Ask the county assessor or trustee before you buy.</p>'
            + '<p><strong>Housing</strong> is the biggest cost difference between places. Williamson County and the Nashville suburbs cost the most, while much of rural Tennessee, West Tennessee and the Upper Cumberland is among the most affordable housing in the eastern United States.</p>'
            + '<h2 id="towns">Choosing a town</h2>'
            + '<p><strong>Greater Nashville</strong> has the most jobs and the fastest growth. Franklin, Brentwood and Spring Hill are popular with families, Murfreesboro and Smyrna offer more room for the money, and Clarksville, next to Fort Campbell, is one of the state&rsquo;s largest cities. See the <a href="/regions/greater-nashville/">Greater Nashville</a> region.</p>'
            + '<p><strong>Knoxville and the Smokies</strong> pair a university city with mountain access; Maryville, Farragut and Oak Ridge are nearby options. <strong>Chattanooga</strong> is a riverfront city known for outdoor recreation. The <strong>Tri-Cities</strong> of Johnson City, Kingsport and Bristol have four seasons and low costs. See <a href="/regions/knoxville-smokies/">Knoxville &amp; the Smokies</a> and <a href="/regions/chattanooga-southeast-tennessee/">Chattanooga &amp; Southeast Tennessee</a>.</p>'
            + '<p><strong>Memphis</strong> has big-city amenities and some of the lowest metro housing costs in the country, with suburbs such as Collierville, Germantown and Bartlett. <strong>Smaller cities</strong> such as Jackson, Cookeville, Cleveland and Columbia offer regional hospitals and colleges without the traffic.</p>'
            + f'<p>Largest cities outside Nashville, Memphis, Knoxville and Chattanooga:</p><ul class="near">{big}</ul>'
            + '<h2 id="climate">Climate</h2><p>Most of Tennessee has hot, humid summers and short, mild winters, with rain spread through the year. Snow is usually light except in the mountains, where Mount LeConte and the high Smokies get far more. '
            + 'Severe storms and tornadoes are a risk in spring, especially in Middle and West Tennessee, so learn where to shelter and sign up for local alerts. The eastern mountains are noticeably cooler in summer.</p>'
            + f'<h2 id="utilities">Utilities</h2><p>Nearly all of Tennessee gets its electricity from the {a(L["tva"], "Tennessee Valley Authority")} through a local power company: a city utility such as Nashville Electric Service, Memphis Light, Gas and Water, KUB in Knoxville or EPB in Chattanooga, or a rural electric cooperative. '
            + 'Natural gas comes from city systems, utility districts or companies such as Piedmont, Atmos Energy and Chattanooga Gas, and many rural homes use propane. Water often comes from a utility district rather than the city. Each <a href="/cities/">city and town page</a> lists the providers for that area.</p>'
            + f'<h2 id="schools">Schools</h2><p>Most counties run one school system, but several cities run their own and a few areas have special school districts, so check which district serves an address. Memphis-Shelby County Schools and Metro Nashville Public Schools are the largest. '
            + f'Through Tennessee Promise, new high school graduates can attend a community or technical college with the tuition and fees left after other aid paid by the state. Search schools by address with the {a(L["nces"], "NCES school search")} or the {a(L["tdoe"], "Tennessee Department of Education")}.</p>'
            + c['blog_block']([x for x in c['ARTS'] if x['cta'] == 'moving'], 'More guides for moving to Tennessee')
            + faq_html + _src(c, [('Tennessee Driver Services: new residents', L['dl_new']), ('Tennessee Department of Revenue: sales and use tax rates', L['sales_tax']),
                                  ('Tennessee Department of Revenue: vehicle registration for new residents', L['reg_new']), ('Tennessee Secretary of State: elections', L['sos_elections']),
                                  ('U.S. Census Bureau: 2020 Census', 'https://www.census.gov/')]) + '</div>')
    desc = c['fit_desc']('Moving to Tennessee: the 30-day license deadline, no tax on wages, sales and property tax, utilities, schools, climate and how to choose a town.', 'A practical checklist.')
    return (c['head']('Moving to Tennessee: Taxes, License, Utilities & Best Towns', desc, '/moving-to-tennessee/', 'article', ld_objs=(c['crumbs_ld'](crumbs), faq_ld))
            + c['header']('/moving-to-tennessee/') + c['hero']('Moving to Tennessee', 'Deadlines, taxes, utilities and how to pick a town', '', 'moving', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())


def visiting(c):
    a = c['a_ext']; L = c['L']
    spots = [
        ('Great Smoky Mountains National Park', 'https://www.nps.gov/grsm/', 'gatlinburg', 'Gatlinburg', 'The most visited national park in the country: Cades Cove, Newfound Gap, Kuwohi (formerly Clingmans Dome) and more than 800 miles of trails. Entry is free, but a parking tag is needed to park for more than 15 minutes.'),
        ('Dollywood', 'https://www.dollywood.com/', 'pigeon-forge', 'Pigeon Forge', 'Dolly Parton\'s theme park in the Smoky Mountain foothills, with roller coasters, music and Appalachian crafts.'),
        ('Nashville\'s music venues', 'https://www.opry.com/', 'nashville', 'Nashville', 'The Grand Ole Opry, the Ryman Auditorium, the Country Music Hall of Fame and the honky-tonks of Lower Broadway.'),
        ('Memphis: Graceland and Beale Street', 'https://www.graceland.com/', 'memphis', 'Memphis', 'Elvis Presley\'s home, the National Civil Rights Museum, Sun Studio, Beale Street blues and Memphis-style barbecue.'),
        ('Chattanooga and Lookout Mountain', 'https://www.tnaqua.org/', 'chattanooga', 'Chattanooga', 'The Tennessee Aquarium on the riverfront, Ruby Falls, Rock City and the Incline Railway up Lookout Mountain.'),
        ('Fall Creek Falls State Park', 'https://tnstateparks.com/parks/fall-creek-falls', 'spencer', 'Spencer', 'A 256-foot waterfall, gorge overlooks, a lake and miles of trails on the Cumberland Plateau.'),
        ('Big South Fork National River and Recreation Area', 'https://www.nps.gov/biso/', 'oneida', 'Oneida', 'Sandstone arches, river gorges and quiet trails for hiking, paddling and horseback riding on the Kentucky line.'),
        ('Ocoee River', None, 'ducktown', 'Ducktown', 'Whitewater rafting on the river that hosted the 1996 Olympic canoe and kayak slalom, in the Cherokee National Forest.'),
        ('Shiloh National Military Park', 'https://www.nps.gov/shil/', 'savannah', 'Savannah', 'The 1862 Civil War battlefield on the Tennessee River, with a driving tour and the Shiloh Indian Mounds.'),
        ('Reelfoot Lake State Park', 'https://tnstateparks.com/parks/reelfoot-lake', 'tiptonville', 'Tiptonville', 'A shallow lake of flooded cypress forest formed by the New Madrid earthquakes; bald eagles winter here.'),
        ('Jack Daniel Distillery', 'https://www.jackdaniels.com/', 'lynchburg', 'Lynchburg', 'Tours and tastings in the small Moore County town where Jack Daniel\'s whiskey is made.'),
        ('Birthplace of Country Music Museum', 'https://www.birthplaceofcountrymusic.org/', 'bristol', 'Bristol', 'The story of the 1927 Bristol Sessions on State Street, where Tennessee and Virginia meet.'),
    ]
    items = ''.join(f'<li>{a(u, c["e"](t)) if u else "<strong>" + c["e"](t) + "</strong>"}<span>{c["e"](d)} Nearest town: <a href="/cities/{s}/">{c["e"](tn)}</a>.</span></li>' for t, u, s, tn, d in spots)
    fq = [('When is the best time to visit Tennessee?', 'Spring (April and May) and fall (late September to early November) are best for most of the state, with wildflowers in spring and color in the mountains in October. Summer is hot and humid but busy in the Smokies, and winter is mild in the cities.', None),
          ('How do I check road conditions in Tennessee?', 'Use TDOT SmartWay or dial 511 for closures, crashes and construction on Tennessee highways from the Tennessee Department of Transportation.', None),
          ('Do I need a pass for Great Smoky Mountains National Park?', 'There is no entrance fee, but the park requires a parking tag for any vehicle parked in the park for more than 15 minutes. Check the National Park Service website for current rules before you go.', None),
          ('How far apart are Memphis, Nashville and the Smokies?', 'Interstate 40 links all three. Memphis to Nashville is roughly a three-hour drive, and Nashville to Knoxville, the gateway to the Smokies, is about three hours more.', None)]
    faq_html, faq_ld = c['faq_block'](fq, 'Visiting Tennessee: common questions')
    crumbs = [('Home', '/'), ('Visiting Tennessee', '/visit-tennessee/')]
    body = (c['toc_html']([('Where to go', 'where'), ('When to go', 'when'), ('Lakes', 'lakes'), ('Driving', 'driving'), ('FAQ', 'faq')])
            + '<div class="body prose"><p>Tennessee packs a lot into one long state: the Great Smoky Mountains in the east, music and history in Nashville and Memphis, and state parks, lakes and waterfalls along the way.</p>'
            + f'<h2 id="where">Where to go</h2><ul class="list">{items}</ul>'
            + '<h2 id="when">When to go</h2><p>Spring brings wildflowers and waterfalls at full flow; fall color peaks in the mountains in October, when Smokies traffic is at its heaviest. Synchronous fireflies light up the Smokies for a short window in late May and June, and the park runs a lottery for viewing at Elkmont. '
            + 'Summer is hot and humid across the state, and winter is the quietest season, with occasional snow closing mountain roads such as Newfound Gap Road.</p>'
            + '<h2 id="lakes">Lakes and boating</h2><p>TVA lowers many of its lakes in fall and refills them by early summer, so check your ramp or dock before a winter trip. Check today&rsquo;s level for <a href="/lakes/douglas-lake/">Douglas Lake</a>, <a href="/lakes/norris-lake/">Norris Lake</a>, <a href="/lakes/cherokee-lake/">Cherokee Lake</a> and <a href="/lakes/kentucky-lake/">Kentucky Lake</a>, or see all <a href="/lakes/">Tennessee lake levels</a>.</p>'
            + f'<h2 id="driving">Driving tips</h2><ul><li>Check {a(L["smartway"], "TDOT SmartWay")} or dial 511 for closures and construction, especially on Interstate 40 and Interstate 24 through the mountains.</li>'
            + '<li>Remember the time zone change: crossing from Middle to East Tennessee moves the clock ahead one hour.</li>'
            + '<li>Expect slow traffic through Pigeon Forge and Gatlinburg on weekends and holidays, and in October.</li>'
            + f'<li>Find more ideas at {a(L["travel"], "Tennessee Department of Tourist Development")} and {a(L["parks"], "Tennessee State Parks")}.</li></ul>'
            + c['blog_block']([x for x in c['ARTS'] if x['cta'] == 'visiting'], 'Tennessee travel guides from our blog')
            + faq_html + _src(c, [('National Park Service: Great Smoky Mountains', 'https://www.nps.gov/grsm/'), ('Tennessee State Parks', L['parks']),
                                  ('Tennessee Department of Tourist Development', L['travel']), ('Tennessee Department of Transportation: SmartWay', L['smartway'])]) + '</div>')
    desc = c['fit_desc']('Visiting Tennessee: Great Smoky Mountains National Park, Nashville, Memphis, Chattanooga, Fall Creek Falls and more, plus when to go and road-trip tips.', 'Plan your trip.')
    return (c['head']('Visit Tennessee: Best Places to Go & Road Trip Tips', desc, '/visit-tennessee/', 'article', ld_objs=(c['crumbs_ld'](crumbs), faq_ld))
            + c['header']('/visit-tennessee/') + c['hero']('Visiting Tennessee', 'From the Smokies to the Mississippi: mountains, music and the roads between', '', 'visiting', crumbs)
            + f'<main id="main" class="wrap page">{body}</main>' + c['footer']())
