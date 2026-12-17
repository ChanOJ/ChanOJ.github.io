# ChanOJ.github.io

GitHub Pages index of my historical websites, each kept in its own repository and
served from bunny.net. The page is `index.html`, rendered from [`sites.json`](sites.json).
`privacy.html` is the privacy notice of every archive (bunny.net logs imported into GoatCounter
by the private repository `ChanOJ/Site-Analytics`); the archives carry no privacy page of their
own. `scripts/build.py` also writes its list of hostnames from `sites.json`.

## Adding a site

Add an entry to `sites.json` (`title`, `date`, `description`, `changes`, `contribution`, `original_url`, `archive_url`, `url`, `repo`, `image`) in a
pull request with a screenshot in `shots/` (800 px wide JPEG), then run
`python3 scripts/build.py`: it renders the list into `index.html` as static HTML (no JavaScript,
so search engines and link previews see it), sorted by `date` then `title`, whatever the order in
`sites.json`. The *Check: index.html* workflow fails if `index.html` or `privacy.html` is out of date. Merging to
`main` publishes it.

A site in a **new repository** also needs a row in the table of
[`SECURITY.md` in `ChanOJ/.github`](https://github.com/ChanOJ/.github/blob/main/SECURITY.md)
(written by hand: site links, repository, bug and security report links), in a pull request there,
and private vulnerability reporting enabled on the new repository (*Settings > Advanced
Security*) so that its report link works. A new card for a repository already listed only needs its
link added to that row.

`date` is when the site started (or, for a site captured at a precise moment, the date of the
state it shows): `YYYY`, `YYYY-MM` or `YYYY-MM-DD`, as precise as known. A less precise date comes
before a more precise one of the same period (`1999` before `1999-09`). The year in a site name
(OrangeJuice99) is the year it started.

`contribution` is a list of trigrams for my part in the site: `cod` (code), `gfx` (graphics),
`hst` (hosting). The card shows them spelled out.

`original_url` (optional) is the address where the site was originally hosted, shown as "Original address"
(plain text, the host is dead). Leave it out when unknown.
`archive_url` (optional) is the latest Wayback Machine capture of that address that still looks like the
archived site (same page, same era), as `https://web.archive.org/web/<timestamp>/<original>`; the address
then links to it. Leave it out when no capture resembles the site.

`changes` is a one-line summary of what was changed from the original site so that it works
today (or "Served as-is..." if nothing was). Take it from the "Changes from the original site"
section of the site's own README, and update it when that README changes. `description` and `changes` are capped at 200 characters.
`build.py` fails on longer texts, so summarise.

Screenshots are 800×600 (4:3, so they stay sharp on retina screens), taken with an 800×600
viewport on the live site: the home page, the whole fake popup window for sites that have one
(Bomb, Made), the first English page when the site is bilingual (Orange Juice 98), or the main content page
(news), not the intro, when the entry is a Flash intro (LTP4).

Links on the page open in a new tab (`target="_blank"`, `rel="noopener noreferrer"`).

## Redirects

`ClamStop/` redirects every page of the former project site (home, `help/`, `privacy/`, in each
language) to `https://sleepsteward.mach73.eu/`, since the repository `ChanOJ/ClamStop`
became `ChanOJ/SleepSteward` (2026-12-09; own domain since 2026-12-10). The Mac App Store listing of ClamStop Lite links to
`ClamStop/help/` and `ClamStop/privacy/`: keep these pages.

`SleepSteward/` does the same for the project site of `ChanOJ/SleepSteward`, published by GitHub
Pages there until it moved to bunny.net (2026-12-10): every page (home, `help/`, `privacy/` and the
guides, in each language) goes to the same path on `https://sleepsteward.mach73.eu/`. Sleep
Steward 2.0.0 links to `SleepSteward/`, `SleepSteward/help/` and `SleepSteward/privacy/`: keep
these pages until 2.0.0 is no longer in use (TODO.md).

## SEO

`index.html` carries a title, description, canonical URL and Open Graph tags; `robots.txt`,
`sitemap.xml` and `favicon.svg` sit at the root. To submit the site, verify it in Google Search
Console and Bing Webmaster Tools (add the verification meta tag they give to the `<head>`, or
their verification file at the root) and submit `https://chanoj.github.io/sitemap.xml`.

The archives on `sauthier.family` are covered by a Search Console Domain property (verified); the
sitemap submitted for them is the one index `https://chandra97.sauthier.family/sitemap-all.xml`
(see Chandra97).

## Preview

```bash
python3 -m http.server 3412 --bind 0.0.0.0
```
