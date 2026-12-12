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
2020 Census counts, Vintage 2024 estimates, Wikidata facts and photos, ZIP code tables and NCES schools and
districts into `build/sources/` and `build/data/`, then commits them.

## Deploy

Cloudflare Workers Builds runs `npx wrangler deploy` on every push to `main` (see `wrangler.jsonc`).
`worker/index.js` redirects www and http to https://tennesseeinformation.com and marks the workers.dev
preview noindex. Add the custom-domain routes in `wrangler.jsonc` once the zone is active in Cloudflare.

## Analytics

`ANALYTICS_ID` (GA4) and `GTM_ID` near the top of `build/generate_site.py` are empty; the tags and the
privacy-policy wording switch on when they are set.

## Content rules

Evergreen wording (no years in titles, H1s or descriptions), titles under 70 characters, descriptions of
150 to 160 characters, a table of contents, FAQ and internal links on every guide page, sourced figures, and
Wikimedia Commons photos with credits.
