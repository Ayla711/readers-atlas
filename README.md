# The Reader's Atlas

**Start from a line, arrive at a place.**

The Reader's Atlas is a literary map of the world. Every marker is a real place that a book was written about, set in, or inspired by. Click it and you read the lines that put it there. You can then keep the places you want to visit, the trips you plan and the books you want to read, all in one place, in English and Chinese.

**Live site:** https://ayla711.github.io/readers-atlas/

| Books | Excerpts | Places | Countries and territories |
|---:|---:|---:|---:|
| 2,545 | 2,832 | 2,577 | 203 |

<sub>Counted on 2026-12-06 with `node tools/world_stats.js "$PWD"`.</sub>

---

## Quick start

You do not need to install anything, run a build, or get an API key.

### Option 1: open the live site
Go to https://ayla711.github.io/readers-atlas/ in a desktop browser.

### Option 2: run it on your computer (recommended for development)

Requirements:
- A current desktop browser with WebGL (Chrome, Edge, Firefox or Safari).
- Python 3. It is already installed on macOS and most Linux systems. On Windows, get it from python.org. Any other static file server also works.
- An internet connection, for the web fonts, the street basemap and accounts. The map and all book data load from local files.

```bash
git clone https://github.com/Ayla711/readers-atlas.git
cd readers-atlas
python3 -m http.server 8000
```

Then open **http://localhost:8000** in your browser. Press `Ctrl+C` in the terminal to stop the server.

### Option 3: double-click `index.html`
This also works, even offline. A page opened as a file cannot use accounts, so everything you save stays in that browser only.

### Useful URL switches
| Add to the URL | Effect |
|---|---|
| `?intro=0` | Skip the opening animation |
| `?intro=1` | Always play the opening animation |
| `#/uk`, `#/us`, `#/fr` … | Open a country (two-letter code) |
| `#/place/<id>`, `#/book/<id>`, `#/author/<id>` | Open a place, book or author directly |

---

## Accounts and the backend

Browsing needs no account. You need an account to save things: places you want to visit or have visited, trips, the bookshelf, notes. You sign in with your email and a one-time code, so there is no password.

The backend is [Supabase](https://supabase.com) (Postgres + Auth). **It works out of the box, with no setup.** `js/cloud.js` already holds the project URL and its *publishable* key. That key is meant to be public: row-level security in the database lets each reader read and write only their own row.

Running locally uses the same live database as the website, so an account you create on `localhost` is a real account on the site.

---

## What it does

- **Opening animation.** A turning globe unrolls into a flat world map. Click or press a key to skip it.
- **World page.** One line sums up what the atlas holds. My travels and My books cards come next, then every country as a small parchment sheet with its flag, counts and a drawn landmark.
- **The map.** Countries are divided into their first-level regions (counties, states, provinces). Zoom in further and a vintage street basemap appears, with rivers, roads and street names. Clickable labels always win over basemap labels. The rules are in [`docs/map-layers.md`](docs/map-layers.md).
- **Four kinds of places**, which double as legend filters: places in the book, real-life models for fictional places, writers' pilgrimages, and film and TV locations.
- **Excerpts.** Each place shows the lines written about it, with the place name highlighted. Books not originally in English can switch to the original text. Books still in copyright get a short scene note instead of a quotation.
- **Country portraits.** Each country has a card with its key writers and signature book.
- **Search.** Titles, authors and places, in English or Chinese. Results light up on the map as you type.
- **My travels.** Flag places as want-to-go or visited, plan trips with dates, and see regions covered per country and a readers' board ranked by places visited.
- **My books.** Want-to-read and read lists, notes in a handwriting font, and a hand-drawn bookshelf. Pull a book out and it opens with a cover that matches its spine.
- **First-visit tour.** A short guided tour that clicks through the real page. It plays once for new visitors or new accounts, and the **?** button replays it.
- **Two languages.** English and Chinese. The switch is in the top right corner.
- **Shareable URLs** for every view. The back button works.

---

## How it is built

- **Stack:** vanilla HTML, CSS and JavaScript, with no framework and no build step.
- **Map:** a custom Web Mercator projection rendered in SVG handles all interaction. A view-only vintage basemap ([MapLibre GL](https://maplibre.org), [OpenFreeMap](https://openfreemap.org) vector tiles) is drawn underneath, pixel-aligned with the SVG.
- **Content:** per-country data modules (`data/<code>/`) are loaded on demand by `js/data.js`. Map geometry is generated from Natural Earth by the scripts in `tools/`.
- **User data:** all records go through `js/store.js` and are synced by `js/cloud.js` to Supabase as one JSON document per reader, protected by row-level security.

### Project structure
```
index.html            the app
review.html           review page for excerpts (rules: docs/review-rules.md)
css/style.css         all styles; design tokens at the top
js/app.js             map, routing, panels, search, travels, reading
js/i18n.js            every interface string, English and Chinese
js/data.js            on-demand loading of country data
js/store.js           personal records (single read/write entry point)
js/cloud.js           sign-in and sync (Supabase)
js/intro.js           opening animation
js/basemap.js         street basemap (MapLibre, view only)
js/shelf.js           hand-drawn bookshelf
js/bookopen.js        the opened book
js/tour.js            first-visit tour
js/portrait.js        reader avatars
js/sounds.js          book sounds
js/vendor/            MapLibre GL 4.7.1, supabase-js (bundled, no CDN)
data/                 countries, world outlines, and one folder per country
images/               flags, landmark thumbnails, place photos, icons
tools/                data builders, validators, page checks, content scripts
docs/                 specs and rules (mostly in Chinese)
```

---

## For developers

These are needed only if you change the data or the map. The app itself needs none of them.

| Task | Command | Needs |
|---|---|---|
| Database tables, security policies and board functions | [`docs/cloud-sync.sql`](docs/cloud-sync.sql) | Supabase |
| Validate data after editing `data/` | `node tools/validate.js [country]` | Node.js 18+ |
| Count books, places, excerpts | `node tools/world_stats.js "$PWD"` | Node.js |
| Page checks: label overlap, contrast, accessibility, Chinese UI | `tools/checks/run_all.sh` | `pip install playwright && playwright install chromium` |
| Rebuild map geometry | see `tools/build_geo.py` and [`docs/map-layers.md`](docs/map-layers.md) | Python 3, `shapely`, Natural Earth files |
| Redraw landmark drawings | `python3 tools/emblems/build.py "$PWD"`, then `tools/emblems/thumbs.py` | `numpy`, `shapely`, Playwright |

**Cache busting:** after you change a CSS, JS or data file, bump its `?v=` number in `index.html`. For lazily loaded country data, bump `data-v` on the `js/data.js` tag. Otherwise browsers keep serving the old file.

### Content rules
- Excerpts are cut word for word from downloaded public-domain texts (Project Gutenberg, Wikisource), never typed from memory. Books still in copyright get a short scene note in our own words.
- Every fact and coordinate is checked against a public source.
- New content starts as `status: "draft"` and becomes reviewed only after a human signs it off in `review.html`.
- The full rules are in [`docs/selection-rubric.md`](docs/selection-rubric.md), [`docs/content-pack-spec.md`](docs/content-pack-spec.md) and [`docs/review-rules.md`](docs/review-rules.md).

---

## Status

**In progress**
- Editorial review of excerpts and translations. Most are currently marked as drafts.
- A dedicated mobile layout. Below 900 px the interface currently stacks into a single column.

**Limitations**
- The street basemap requires WebGL and an internet connection. Without either, the region map remains fully functional.
- Diary photos are stored in the browser that added them and are not synced across devices.

---

## Credits

- Map data: [Natural Earth](https://www.naturalearthdata.com) (public domain).
- Basemap: [OpenFreeMap](https://openfreemap.org), © [OpenMapTiles](https://openmaptiles.org), data © [OpenStreetMap](https://www.openstreetmap.org/copyright) contributors.
- [MapLibre GL JS](https://maplibre.org) (BSD-3-Clause, see `js/vendor/maplibre-gl.LICENSE.txt`) and [supabase-js](https://github.com/supabase/supabase-js) (MIT).
- Texts: [Project Gutenberg](https://www.gutenberg.org) and [Wikisource](https://wikisource.org).
- Place photos: Wikimedia Commons and Geograph, credited one by one in [`docs/photo-credits.md`](docs/photo-credits.md).
- Sounds: public-domain recordings, credited in [`docs/sound-credits.md`](docs/sound-credits.md).
- Flags: [country-flag-icons](https://github.com/catamphetamine/country-flag-icons) (MIT).
- Fonts: Bona Nova, Josefin Sans, Cedarville Cursive, IBM Plex Mono and Noto Serif SC, via Google Fonts (SIL Open Font License).

Built with an AI coding partner (Claude).
