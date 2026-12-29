# tennesseeinformation.com

Static guide to every Tennessee city, town, census-designated place, county and region: 504 places, 95 counties
and 9 regions, plus the home page, Tennessee facts, a moving guide, a visiting guide, and ZIP and area code
indexes. Sister site to oregoninformation.com, washingtoninformation.com and nevadainformation.com, built from
the Nevada site's generator with its own palette (Tennessee orange, walnut and river blue) and fonts.

## Build

```
python3 build/assemble.py        # build/sources/*.json -> build/data/places.json, counties.json
python3 build/generate_site.py   # writes public/
python3 build/check_site.py      # titles, descriptions, one h1, internal links (add --external for outbound links)
```

Pure Python 3, no packages. The generated `public/` folder is committed.

## Data

`.github/workflows/refresh-sources.yml` (run by hand from the Actions tab) fetches the Census Gazetteer,
2020 Census counts, Vintage 2025 estimates, Wikidata facts and photos, ZIP code tables and NCES schools and
districts into `build/sources/` and `build/data/`, then commits them.

## Deploy

Cloudflare Workers Builds runs `npx wrangler deploy` on every push to `main` (see `wrangler.jsonc`).
`worker/index.js` redirects www and http to https://tennesseeinformation.com and marks the workers.dev
preview noindex. The custom domains are attached by the routes in `wrangler.jsonc`.

## Analytics

Tag Manager GTM-WS7ZHVF8 (which loads GA4 G-690ELZFD9B) is set by `GTM_ID` and `ANALYTICS_ID` near the top of
`build/generate_site.py` and goes in the head of every page.

## Content rules

Evergreen wording (no years in titles, H1s or descriptions), titles under 70 characters, descriptions of
150 to 160 characters, a table of contents, FAQ and internal links on every guide page, sourced figures, and
Wikimedia Commons photos with credits.


## Lake levels

`/lakes/` and each lake's page are made by `build/lakes.py` (engine), `lakes_content.py` (the text, sources and list of lakes) and `lakes_site.py` (this site's look).
The **Update lake levels** GitHub Action runs `python3 build/lakes.py` every day: it reads the official levels, rewrites only the lake pages and updates their sitemap dates.
The full site build writes them too. Don't put live levels on other pages, or their sitemap date would change every day.
