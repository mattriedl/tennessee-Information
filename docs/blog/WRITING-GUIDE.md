# Tennessee Information blog: writing and publishing guide

The rulebook for every article on the Tennessee Information blog (https://tennesseeinformation.com/blog/).
The scheduled blog task follows it end to end; a human writer should too. It is the same SEO standard used
by the sister sites oregoninformation.com, washingtoninformation.com, nevadainformation.com and missouriinformation.com.

The site is an independent guide to Tennessee for people **moving to, living in and visiting** the state.
Articles must be accurate, specific and useful, written for people rather than search engines. The bar is
Google's helpful-content and E-E-A-T standard: answer the search better than page one does. The long-term goal
is a site that schools, organizations and AI answers trust and cite as a Tennessee fact source.

---

## 0. Quality first (read this before every run)

The blog posts **twice a week** on purpose. In late November 2026 Google pulled back search visibility on
Matt's newest sites right after a burst of fast publishing. Fewer, clearly better articles is the response.
Every article must earn its place.

**Queued articles come first.** Before choosing a topic, look in `docs/blog/queue/`. If it holds an article
(a pair of files named `NN-<slug>.json` and `NN-<slug>.html`), this run publishes the lowest-numbered one
instead of researching a new topic:
1. Re-check every date, price, hour, opening status and "this season" claim in it against the official sources
   it cites (rule 6 still applies), and fix anything that changed or has gone stale.
2. Set `date` and `dateModified` to today's date.
3. Append the JSON object to `build/data/blog_articles.json`, save the HTML as `build/blog_content/<slug>.html`,
   and delete both queue files.
4. Build and pass every check in section 4, publish as section 5 says, and move its row in `topics.md` from
   Queued to Published.
This counts as the run's one article. Its information-gain points are in the queue table in `topics.md`; list
them in the report. When the queue is empty, carry on with section 1 as usual.

1. **Information gain or no article.** Before writing, read the top 5 results for the primary keyword
   (`get_serp_results`, then open them). Write down at least **3 specific things this article will give the
   reader that none of them do**: for example verified current dates, prices or hours; a comparison table built
   from official data; local details only a well-researched guide would have; a worked example; a decision
   checklist. If you can't find 3, choose a different topic.
2. **Refresh before you add.** If an existing article on this site already covers half or more of the search
   intent, don't write a near-duplicate. Improve that article instead (new verified facts, sections, FAQ
   entries, photos, an updated `dateModified`) and report the run as a refresh. A refresh counts as this run's post.
3. **Don't compete with the site's own city pages.** Every Tennessee city, town and census-designated place already has a page at
   `/cities/<slug>/`. A blog article must cover an intent those pages don't (a season, an event, a comparison,
   a neighborhood guide, a cost breakdown) and link to them.
4. **Can't beat page one? Skip it.** If page one is all official sites or huge publishers answering the question
   well, pick another backlog topic or target a long tail of it.
5. **No padding.** No generic intros, no restating the question, nothing written only to reach a word count.
6. **Every specific claim comes from a source you actually opened** during this run.
7. **One article per run, never more.** Don't change the schedule or publish extra posts.
8. In the final report, list the 3+ information-gain points and whether this was a new article or a refresh.

---

## 1. Choose the topic and keywords (OpenSEO + web search)

OpenSEO project: **`81c4f2fc-0f0d-4aba-ba81-c6fa6913aac4`** (tennesseeinformation.com, US/English).
Google Search Console (`sc-domain:tennesseeinformation.com`) and Google Analytics are connected to it.
Budget about 150-400 credits per article. Never start a batch over 2,000 credits.

1. Read `docs/blog/topics.md` (backlog, seasonal plan and published list) and the `keywords` of every article in
   `build/data/blog_articles.json`. Never reuse another article's primary keyword or search intent.
2. **Check what is timely.** Today's date (America/Los_Angeles) decides. Seasonal topics publish **2-6 weeks
   before** their peak. Tennessee calendar:
   - New Year's Eve (Nashville's Big Bash and Music Note drop, Memphis, Knoxville, Chattanooga, Gatlinburg): by mid-December
   - Snow and winter weather, skiing and tubing at Ober Mountain, bald eagles at Reelfoot Lake (Jan-Feb), winter in
     the Smokies and Gatlinburg/Pigeon Forge: December-early January
   - Tornado season and severe-weather prep, spring break in the Smokies: February
   - Waterfalls after spring rain, Smokies wildflowers (Spring Wildflower Pilgrimage), Dogwood Arts in Knoxville: March
   - Synchronous fireflies (Elkmont lottery opens in spring; confirm on nps.gov/grsm), Memphis in May, state parks,
     camping, lakes, CMA Fest (June): April-May
   - Fourth of July fireworks (Nashville), Bonnaroo (June), county fairs, Tennessee State Fair (September), trout
     fishing, swimming holes, Elvis Week at Graceland (August): June-July
   - Smoky Mountains fall colors (peak timing varies by elevation; confirm on nps.gov/grsm), Fall Creek Falls,
     pumpkin patches and corn mazes: early-mid September
   - Christmas lights (Gaylord Opryland, Cheekwood, Dollywood Smoky Mountain Christmas, Gatlinburg Winter Magic, Rock
     City Enchanted Garden of Lights, Memphis Zoo Lights): late October-mid November
   Use web search for Tennessee news and events right now (openings, closures, new laws, records, "2026"/"2027" searches).
3. **Pick a candidate** from the top of the backlog (or a better timely idea), then confirm it with OpenSEO:
   - `research_keywords` on 1-3 seeds (the default 150 results is enough). Keep Tennessee-related rows only;
     ignore look-alikes (Jackson MS, Memphis Egypt, Franklin/Columbia/Cleveland in other states, "Tennessee Titans" sports intent).
   - `get_keyword_metrics` on the shortlist (primary + 10-30 long-tail candidates).
   - `get_search_console_performance` filtered to the topic (queries containing a key word, last 3 months):
     queries the site already gets impressions for are the best long tails to include.
   - `get_serp_results` for the primary keyword (depth 10). Read who ranks, what they cover and the
     "People also ask" questions. Plan to beat them: more complete, more current, more specific.
4. **Pick ONE primary keyword**: real demand (ideally 500+/month, or a cluster that adds up), keyword
   difficulty preferably under 30, and a page one with blogs, forums, aggregators or thin pages to outdo.
   Avoid head terms dominated by official sites (e.g. "great smoky mountains national park", "cades cove", "tennessee weather")
   unless you target a long tail ("best hikes in the smoky mountains", "does it snow in tennessee").
5. **Pick 4-9 secondary keywords**: long-tail variations and questions (who/what/when/where/how/is/can/best/cost).
   They become H2/H3 headings and FAQ questions.
6. Record the choice in `docs/blog/topics.md` (move the row from Backlog to Published when you publish, with
   volume/KD for the primary and the main secondaries) and log it in OpenSEO with `update_project_context` →
   `appendResearchLog` (date, slug, primary keyword with volume/KD, secondaries, credits used).
7. Save the primary and every secondary keyword to the project's saved keywords with OpenSEO `save_keywords`
   (no tags). `save_keywords` uses no credits. Pass `searchVolume` and `keywordDifficulty` only from the
   `get_keyword_metrics` / `research_keywords` results you already have; never make an extra paid call just to
   fill them in. Never add keywords to a rank tracker (that costs credits and needs Matt's approval).

## 2. Research the facts

- Read **primary sources** with web search and WebFetch: tn.gov agencies (TDOT and SmartWay at smartway.tn.gov for
  road conditions, Department of Revenue at tn.gov/revenue for taxes, Department of Safety at tn.gov/safety for driver
  licenses, county clerks for vehicle registration, Tennessee State Parks at tnstateparks.com, TWRA at tn.gov/twra for
  hunting, fishing and wildlife, Department of Tourist Development at tnvacation.com), NPS (Great Smoky Mountains
  at nps.gov/grsm, Big South Fork, Obed, Natchez Trace Parkway, Chickamauga and Chattanooga), USFS (Cherokee National
  Forest), TVA lakes (tva.com), U.S. Army Corps of Engineers lakes, NOAA/NWS (weather.gov/ohx Nashville,
  weather.gov/mrx Morristown/Knoxville, weather.gov/meg Memphis) and the Tennessee Climate Office at ETSU, U.S.
  Census, BEA and BLS data, city and county sites, Visit Music City, Visit Knoxville, Memphis Travel, Visit
  Chattanooga, Gatlinburg and Pigeon Forge tourism offices, and official event and business sites.
- Write down exact figures, dates, prices, hours, addresses and URLs as you go.
- **Never invent** statistics, quotes, prices, events, reviews, personal experiences or "our team visited".
  If a fact can't be verified, leave it out or tell the reader what to check.
- Events and prices change yearly: give this season's dates only when an official source publishes them;
  otherwise "typically late November; check the official site for this year's dates".
- **Taxes and money (YMYL)**: summarize official Tennessee Department of Revenue rules with links and the tax
  year they apply to; never give personal tax, legal or financial advice. Tennessee has no tax on wages, but sales
  tax (state plus local), the franchise and excise taxes and property tax rules change, so always confirm current
  figures on tn.gov/revenue and the county trustee or assessor's site.
- No photos of real people as the subject, and no private individuals' details.

## 3. Write the article

Files:
- Body: `build/blog_content/<slug>.html` (HTML fragment: no `<html>`, `<head>` or `<h1>`).
- Metadata: add an object to `build/data/blog_articles.json` (keep it a JSON list, 2-space indent):

```json
{
  "slug": "new-years-eve-nashville",
  "title": "New Year's Eve in Nashville: Big Bash, Fireworks & Parties",
  "seo_title": "New Year's Eve in Nashville: Big Bash & Fireworks",
  "h1": "New Year's Eve in Nashville: Big Bash, Fireworks and Parties",
  "description": "150-160 characters: primary keyword early, the concrete benefit, a reason to click.",
  "excerpt": "1-2 sentences for article lists.",
  "hero_sub": "1-2 sentences under the H1.",
  "date": "YYYY-MM-DD (today, America/Los_Angeles)",
  "dateModified": "same as date",
  "category": "Visiting Tennessee | Living in Tennessee | Moving to Tennessee",
  "cta": "visiting | moving",
  "keywords": ["primary keyword", "secondary 1", "..."],
  "image": "https://upload.wikimedia.org/... or thumb.wikimedia.org/... 960px thumbnail",
  "image_page": "https://commons.wikimedia.org/wiki/File:...",
  "image_credit": "Author / License",
  "image_alt": "Specific description of what the photo shows"
}
```

Rules:
- **Evergreen**: no years in the slug, title, seo_title, h1, description or keywords. Dates belong in the body.
- **Slug**: the primary keyword, short, lowercase, hyphens.
- **seo_title** ≤ 60 characters (the `<title>`), primary keyword first. **description** 150-160 characters,
  primary keyword in the first half, written to earn the click.
- **Length** 1,800-3,000 words (1,500 minimum). Depth over padding.
- **Structure** (`docs/blog/examples/format-example-nevada.html` shows the exact HTML pattern from the sister site;
  copy its structure, never its content or links. Once Tennessee articles exist, use the newest one as the model):
  1. `<p class="lede">` answers the search in 2-3 sentences, primary keyword bolded once in the first 100 words.
  2. `<div class="callout"><p>Quick answer</p><ul>...` with 4-6 bullet facts (featured snippets and AI answers).
  3. 6-12 `<h2 id="...">` sections in the order a reader needs them; `<h3 id="...">` for each place or item.
     The template builds the table of contents from the H2s, so **do not add your own TOC**. Phrase several H2s
     as the questions people search ("When do the leaves change in the Smoky Mountains?") and answer each in a
     bolded first sentence (snippet-ready). Put the primary keyword in at least one H2.
  4. At least one comparison `<table class="tbl">` (place, best for, season, cost, distance...).
  5. For places, `<div class="visit-card"><dl><dt>Address</dt><dd>...</dd><dt>Hours</dt>...</dl></div>` with
     address, hours/season, fees and official website where known.
  6. `<h2 id="faq">` then `<div class="faq">` with 4-8 `<details><summary>Question?</summary><p>Answer</p></details>`
     (built into FAQPage schema). Use real "People also ask" questions.
  7. A closing paragraph with next steps and internal links, then `<p class="src">` on checking current details.
- **Internal links (6+ distinct)**: city names to `/cities/<slug>/` on first mention (every incorporated place and
  CDP has a page: Nashville is `/cities/nashville/`, Pigeon Forge `/cities/pigeon-forge/`; check `public/cities/` for
  slugs, and note split names like `halls-knox-county`), plus `/counties/<slug>/`, `/regions/<slug>/` (greater-nashville,
  memphis-mid-south, knoxville-smokies, chattanooga-southeast-tennessee, northeast-tennessee-tri-cities,
  upper-cumberland, south-central-tennessee, jackson-southwest-tennessee, northwest-tennessee), `/visit-tennessee/`,
  `/moving-to-tennessee/`, `/tennessee/`, `/tennessee-zip-codes/`, `/tennessee-area-codes/`, and at least one related
  `/blog/<slug>/` once others exist. Root-relative, trailing slash, descriptive anchor text.
- **External links (3+, 2+ official)**: cite inline where the fact appears, with `target="_blank" rel="noopener"`.
- **Photos**: the hero (metadata `image`) plus at least 2 in the body, Wikimedia Commons only, freely licensed
  (CC0, public domain, CC BY, CC BY-SA). Confirm author and license on the file page; never guess a license.
  960px thumbnail, `width`/`height`, `loading="lazy"`, `decoding="async"`, descriptive `alt` (15+ characters), and the credit:
  `<figure class="photo"><img ...><figcaption>Caption. <small>Photo: <a href="https://commons.wikimedia.org/wiki/File:..." target="_blank" rel="noopener">Author / License</a> via Wikimedia Commons</small></figcaption></figure>`.
  Wikimedia often rate-limits this environment (HTTP 429): wait and retry a few times with a descriptive
  User-Agent, then fall back to the verified photos already listed per town in `build/data/places.json`
  (`photos`: src, page, artist, license, caption). Skip maps, atlas pages and census diagrams there; use real
  photos whose caption matches what you say they show.
- **Voice**: plain, friendly US English. Short paragraphs, specific details (miles, prices, months), no hype or
  filler ("nestled", "bustling", "vibrant", "delve", "tapestry", "in conclusion"). Tell the reader what to do.
- **Safety**: winter driving and ice (TDOT SmartWay; Newfound Gap Road US-441 closes in winter weather), tornado and
  flash-flood safety (Cummins Falls gorge closes on high water), swift water at waterfalls, black bears in the
  Smokies, heat, ticks, Smokies parking tags, permits and park rules. No medical, legal or tax
  advice beyond summarizing official rules with a link.

## 4. Build and check (all must pass)

```bash
python3 build/generate_site.py                       # builds the whole site into public/, including the blog
python3 build/check_blog.py <slug>                   # must end "Problems: 0"
python3 build/check_blog.py --all | tail -1          # no new problems elsewhere: "Problems: 0"
python3 build/check_site.py | tail -1                # internal links and every page's title/description: no problems
```

Then view it like a reader: serve `public/` (`python3 -m http.server 8765 -d public` in the background) and load
`http://localhost:8765/blog/<slug>/` with Playwright at 390px and 1440px wide (launch Chromium with proxy
`{'server': $HTTPS_PROXY, 'bypass': 'localhost,127.0.0.1'}` if needed). No sideways scrolling, photos load after
scrolling, the table of contents jumps, FAQ opens. Screenshot both widths, look at them, then delete the
screenshots (never commit them). Re-read the article once as an editor against your notes: every number, date,
price and name.

## 5. Publish

- Move the topic from Backlog to Published in `docs/blog/topics.md` (add good new keyword ideas to the backlog
  with volume and KD).
- Commit `build/data/lastmod.json` together with the rebuilt `public/`. The build records there the day each page
  last changed, so the sitemap's lastmod dates stay accurate. It changes with every build; never revert, skip or
  hand-edit it. Check `git status`: only the article, its metadata, topics.md, lastmod.json and the rebuilt
  `public/` should change.
- Commit with message `Blog: <title>`, a blank line, then the Co-Authored-By and Claude-Session trailers.
  Use `git -c user.name="Matt Riedl" -c user.email="mattriedl@users.noreply.github.com"`. `git pull --rebase origin main`
  (rebuild and re-check if anything changed), then push to `main` (never a pull request). Pushing deploys
  https://tennesseeinformation.com through Cloudflare Workers Builds (worker `tennessee-information`) within a minute or two.
- Verify it is live: `https://tennesseeinformation.com/blog/<slug>/?v=<timestamp>` returns 200 with the new title,
  and `https://tennesseeinformation.com/sitemap.xml` lists it. If the build failed, check
  `gh api repos/mattriedl/tennessee-information/commits/<sha>/check-runs` and report it.
- Submit the article URL, `https://tennesseeinformation.com/blog/`, `https://tennesseeinformation.com/` and the city
  pages it links to with OpenSEO `submit_indexnow_urls` (free; OpenSEO's key file
  `206a442d121240e283bf13645e6143cc.txt` is served from `public/`, next to the site's own `2698eec829835cf78016cfccf01444b1.txt`).
- Never push an article that fails the checks. If you can't finish, leave it unpushed and report why.
