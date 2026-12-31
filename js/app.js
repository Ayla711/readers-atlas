/* The Reader's Atlas — front-end prototype (no backend, no third-party libraries).
   Data: window.RA_WORLD (world outlines), window.RA_COUNTRIES (country list); each country's map and content (data/<code>/) is loaded
   on demand through window.RA_LOAD (js/data.js) and mounted cumulatively; window.RA_I18N (interface text).
   Personal data (wishlist, visited, itinerary, booklist, notes, language) goes through js/store.js. */
(function () {
  "use strict";

  // Countries load on demand (js/data.js) and stay: every map below is cumulative over the countries mounted so far.
  const LOADER = window.RA_LOAD;
  const COUNTRIES = window.RA_COUNTRIES || []; // data/countries.js
  const OPEN = COUNTRIES.filter((c) => c.open);
  const WORLD = window.RA_WORLD || []; // every country's outline; a mounted country hides its own and shows regions instead
  const I18N = window.RA_I18N;
  const SVG_NS = "http://www.w3.org/2000/svg";
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------- lookups ----------
  const books = new Map(), places = new Map(), regions = new Map();
  const linesByPlace = new Map(), linesByBook = new Map();
  const allLines = [];
  // authors are not a data file of their own: one entry per distinct English name on the book list (the same
  // author in two countries' packs is one author)
  const slug = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
  const authors = new Map();
  function indexCountry(geo, data) {
    data.lines = data.lines.filter((l) => l.status !== "rejected"); // turned down in review (docs/review-rules.md): not shown
    for (const b of data.books) books.set(b.id, b);
    for (const p of data.places) places.set(p.id, p);
    for (const r of geo.regions) regions.set(r.id, r);
    for (const l of data.lines) {
      allLines.push(l);
      for (const pid of l.place_ids) push(linesByPlace, pid, l);
      push(linesByBook, l.book_id, l);
    }
    for (const b of data.books) {
      const id = slug(b.author);
      if (!authors.has(id)) authors.set(id, { id, name: b.author, name_zh: b.author_zh, orig: b.author_orig || "", books: [] });
      if (!authors.get(id).books.some((x) => x.id === b.id)) authors.get(id).books.push(b); // a book list shared by several countries (South America) arrives once per country
    }
  }
  function push(map, key, val) {
    if (!map.has(key)) map.set(key, []);
    map.get(key).push(val);
  }
  const TYPE_KEYS = ["original", "prototype", "pilgrimage", "film_location"];
  // a book's form (data: book.form), in the order the legend lists them; rules in docs/genre-tags-proposal-1211.md
  const FORM_KEYS = ["Fiction", "Poetry", "Drama", "Essays & Ideas", "Life Writing", "Comics"];
  // region washes: the country config names one per region; regions it leaves out cycle through the palette so that
  // neighbours in the data order differ
  const WASH_CYCLE = ["--wash-rose", "--wash-sage", "--wash-ochre", "--wash-aqua", "--wash-peach", "--wash-lilac"];
  const WASH = new Map(); // region id -> CSS variable
  const SMALL = new Set(); // regions too small to label at country scale; markers carry them
  const mounted = new Map(); // country code -> { cfg, geo, data } once its files are loaded and drawn
  const regionCountry = new Map(); // region id -> country code
  const OPEN_BY_ISO = new Map(OPEN.map((c) => [c.iso, c]));
  // the mounted countries in a fixed order: the one the page opened on, then the order of data/countries.js. (The
  // order they happen to arrive in changes with what was asked for first, see ensureCountry.)
  const openOrder = new Map(OPEN.map((c, i) => [c.code, i]));
  let firstCode = null;
  const mountedList = () => [...mounted.values()].sort((a, b) => (b.cfg.code === firstCode) - (a.cfg.code === firstCode) || openOrder.get(a.cfg.code) - openOrder.get(b.cfg.code));
  // the country the reader is looking at: set by goCountry, else the one of the open region or place, else the first mounted
  function cur() {
    const code = state.country || (state.region && regionCountry.get(state.region)) || (state.place && places.get(state.place) && places.get(state.place).country);
    return (code && COUNTRIES.find((c) => c.code === code)) || (mounted.size ? mountedList()[0].cfg : OPEN[0]);
  }
  const countryLabel = (c = cur()) => (zh() ? c.name_zh : c.name);
  const countryShort = (c = cur()) => (zh() ? c.short_zh || c.name_zh : c.short || c.name);

  // ---------- storage ----------
  // Personal data lives in js/store.js (RA_STORE); app.js reads the live objects and saves through it (R-6, 11-09).
  const RS = window.RA_STORE;
  const store = { get: (key, fallback) => RS.prefs.get(key, fallback), set: (key, val) => RS.prefs.set(key, val) };
  const me = RS.state; // wishlist, visited (Sets of place ids); itinerary (array); shelf, notes (objects); faves (Set)

  // ---------- language ----------
  let lang = store.get("lang", "en") === "zh" ? "zh" : "en";
  const T = () => I18N[lang];
  const zh = () => lang === "zh";
  // data fields in the current language
  const placeName = (p) => (zh() ? p.name_zh : p.name);
  const regionName = (r) => (zh() ? r.name_zh : r.name);
  const bookTitle = (b) => (zh() ? `《${b.title_zh}》` : b.title);
  const bookAuthor = (b) => (zh() ? b.author_zh : b.author);
  const authorName = (a) => (zh() ? a.name_zh : a.name);
  const bookLabel = (b) => (zh() ? `${bookTitle(b)}${bookAuthor(b)}` : `${b.title}, ${b.author}`);
  const lineLocation = (l) => (zh() ? l.location_zh || l.location : l.location);
  const typeLabel = (type) => T().types[type].label;
  const langName = (code) => T().langName[code] || code;

  // ---------- projection (Web Mercator, world = 1000 units wide) ----------
  const W = 1000;
  // The map stops at 85 deg N and at SOUTH. Mercator gives the last three degrees to 85 deg S as much height as it gives
  // the fifteen from 60 to 75, all of it ice with nothing marked on it, and Antarctica stood far taller than on other maps
  // (Ayla, 12-26). Nothing the atlas has lies beyond 82 deg S but the Pole, which no such map can show where it is: it
  // stands on the last line, as it did at 85.
  const SOUTH = -82;
  function project(lon, lat) {
    const phi = Math.max(SOUTH, Math.min(85, lat)) * Math.PI / 180;
    return [
      (lon + 180) / 360 * W,
      W / (2 * Math.PI) * (Math.PI - Math.log(Math.tan(Math.PI / 4 + phi / 2))),
    ];
  }
  const POLE_Y = W * 4; // far below any view the map can reach
  function ringPath(ring, close) {
    let d = "";
    for (let i = 0; i < ring.length; i++) {
      const [x, y0] = project(ring[i][0], ring[i][1]);
      // Antarctica's outline is closed by an edge along the pole, which Mercator cannot reach: that edge is drawn
      // well below SOUTH (where project() stops), so the land runs off the bottom of the map and does not end in a line
      const y = ring[i][1] <= -89.9 ? POLE_Y : y0;
      d += (i ? "L" : "M") + x.toFixed(2) + "," + y.toFixed(2);
    }
    return close ? d + "Z" : d;
  }

  // point in polygon on lon/lat rings (even-odd over all rings of a unit)
  function inRings(lon, lat, rings) {
    let inside = false;
    for (const r of rings) {
      for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
        const [xi, yi] = r[i], [xj, yj] = r[j];
        if ((yi > lat) !== (yj > lat) && lon < (xj - xi) * (lat - yi) / (yj - yi) + xi) inside = !inside;
      }
    }
    return inside;
  }
  function assignRegions(list, geo) {
    // each unit's bounding box, worked out once: a place is only tested against the outlines whose box it is in
    // (same answer as testing every outline, a fraction of the work for Russia, the US or China)
    const boxes = geo.units.map((unit) => {
      let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
      for (const ring of unit.g) for (const [x, y] of ring) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      return [x0, y0, x1, y1];
    });
    for (const p of list) {
      if (p.region && geo.regions.some((r) => r.id === p.region)) continue; // set in the data: a border town the simplified map puts on the wrong side
      const u = geo.units.find((unit, i) => p.lon >= boxes[i][0] && p.lon <= boxes[i][2] && p.lat >= boxes[i][1] && p.lat <= boxes[i][3] && inRings(p.lon, p.lat, unit.g));
      if (u) { p.region = u.r; continue; }
      // coastal points just outside the simplified coastline (a pier, a harbour wall): take the region
      // of the nearest boundary point — the same rule tools/validate.js uses
      let best = null, bd = Infinity;
      const c = Math.cos(p.lat * Math.PI / 180);
      for (const unit of geo.units) for (const ring of unit.g) for (const [x, y] of ring) {
        const d = ((x - p.lon) * c) ** 2 + (y - p.lat) ** 2;
        if (d < bd) { bd = d; best = unit.r; }
      }
      p.region = best;
    }
  }

  // ---------- DOM refs ----------
  const svg = document.getElementById("map");
  const reader = document.getElementById("reader");
  const crumbs = document.getElementById("crumbs");
  const mapTitle = document.getElementById("map-title");
  const tooltip = document.getElementById("tooltip");
  const legend = document.getElementById("legend");
  const root = el("g", { id: "viewport" });
  const gWorld = el("g", { class: "world" });
  const gUK = el("g", { class: "uk country-regions" }); // the regions of every mounted country (class "uk" kept for the stylesheet)
  const gCountryLabels = el("g", { class: "country-labels", "aria-hidden": "true" }); // country level: a name and its counts on each open country
  const gUnitLabels = el("g", { class: "unit-labels", "aria-hidden": "true" });
  const gLabels = el("g", { class: "labels" });
  const gMarkers = el("g", { class: "markers" });
  root.append(gWorld, gUK, gCountryLabels, gUnitLabels, gLabels, gMarkers);
  // the vintage street basemap underneath (js/basemap.js); purely visual
  const basemap = window.RA_BASEMAP || null;
  if (basemap) basemap.init(document.getElementById("basemap"), false);
  if (basemap) basemap.onTiles(() => applyView()); // offline the painted regions stay solid
  svg.append(root);

  function el(tag, attrs, parent) {
    const n = document.createElementNS(SVG_NS, tag);
    for (const k in attrs || {}) n.setAttribute(k, attrs[k]);
    if (parent) parent.append(n);
    return n;
  }
  function h(html) {
    const t = document.createElement("template");
    t.innerHTML = html.trim();
    return t.content;
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  }
  function cssVar(name) { return getComputedStyle(document.documentElement).getPropertyValue(name).trim(); }
  function darken(hex, f) {
    const n = parseInt(hex.slice(1), 16);
    const c = [n >> 16, (n >> 8) & 255, n & 255].map((v) => Math.round(v * f));
    return "rgb(" + c.join(",") + ")";
  }

  // ---------- inland borders: segments shared by two areas are borders, unshared ones are coastline ----------
  const segKey = (a, b) => {
    const A = a[0].toFixed(5) + "," + a[1].toFixed(5), B = b[0].toFixed(5) + "," + b[1].toFixed(5);
    return A < B ? A + "|" + B : B + "|" + A;
  };
  // how many *different* areas use each segment (a coastline repeated inside one area stays coast)
  function countSegments(owners) { // owners: [[ownerId, [[points, closed]]]]
    const m = new Map();
    for (const [owner, lines] of owners) {
      for (const [pts, closed] of lines) {
        const n = pts.length;
        for (let i = 1; i < n + (closed ? 1 : 0); i++) {
          const k = segKey(pts[i - 1], pts[i % n]);
          if (!m.has(k)) m.set(k, new Set());
          m.get(k).add(owner);
        }
      }
    }
    const out = new Map();
    for (const [k, set] of m) out.set(k, set.size);
    return out;
  }
  const regionSegs = new Map(), unitSegs = new Map(); // over all mounted countries
  function addCounts(into, from) { for (const [k, n] of from) into.set(k, (into.get(k) || 0) + n); }
  // path through only the shared runs of the given lines
  function sharedPath(lines, counts) {
    let d = "";
    for (const [pts, closed] of lines) {
      const n = pts.length;
      let open = false;
      for (let i = 1; i < n + (closed ? 1 : 0); i++) {
        const a = pts[i - 1], b = pts[i % n];
        if ((counts.get(segKey(a, b)) || 0) > 1) {
          if (!open) { const [x, y] = project(a[0], a[1]); d += "M" + x.toFixed(2) + "," + y.toFixed(2); open = true; }
          const [x, y] = project(b[0], b[1]); d += "L" + x.toFixed(2) + "," + y.toFixed(2);
        } else open = false;
      }
    }
    return d;
  }
  function innerPath(lines) { return sharedPath(lines, regionSegs); }
  function unitEdges(rid, geo) {
    return sharedPath(geo.units.filter((u) => u.r === rid).flatMap((u) => u.g.map((ring) => [ring, true])), unitSegs);
  }

  // ---------- county / borough names: a finer layer of detail once zoomed in (not clickable) ----------
  const unitLabels = [];
  function addUnitLabel(u) {
    // label the largest ring at its area centroid (projected units)
    let best = null, bestA = 0;
    for (const ring of u.g) {
      const pts = ring.map(([lo, la]) => project(lo, la));
      let a = 0, cx = 0, cy = 0;
      for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) {
        const f = pts[j][0] * pts[i][1] - pts[i][0] * pts[j][1];
        a += f; cx += (pts[j][0] + pts[i][0]) * f; cy += (pts[j][1] + pts[i][1]) * f;
      }
      if (Math.abs(a) > bestA) {
        bestA = Math.abs(a);
        const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]);
        best = { x: cx / (3 * a), y: cy / (3 * a), w: Math.max(...xs) - Math.min(...xs), h: Math.max(...ys) - Math.min(...ys) };
      }
    }
    if (!best || !u.n) return;
    const text = el("text", { class: "unit-label", x: best.x, y: best.y }, gUnitLabels);
    text.textContent = u.n.replace(/^(City of |London Borough of |Royal Borough of )/, "");
    unitLabels.push({ node: text, ...best, area: bestA, ll: unproject(best.x, best.y) });
  }
  // greedy placement in screen space, biggest areas first; a name shows only if it fits inside its area
  // screen boxes of the map furniture (title block, legend, buttons, compass, credits), in map coordinates
  // The title block, legend, zoom buttons, compass and credits, as boxes on the map. They move only when the window
  // is resized, the panel opens or closes, or the title or language changes, so they are measured then and not
  // on every zoom step (each measurement made the browser restyle the whole map first).
  let chromeCache = null;
  const dropChrome = () => { chromeCache = null; coverCache = null; };
  window.addEventListener("resize", dropChrome);
  function chromeBoxes() {
    if (!chromeCache) chromeCache = measureChrome();
    return chromeCache;
  }
  function measureChrome() {
    const svgR = svg.getBoundingClientRect(), out = [];
    for (const sel of [".titleblock", ".legend", ".map-controls", ".compass", ".attribution"]) {
      const e = document.querySelector(sel);
      if (!e) continue;
      const r = e.getBoundingClientRect();
      if (r.width && r.height) out.push([r.left - svgR.left - 6, r.top - svgR.top - 6, r.right - svgR.left + 6, r.bottom - svgR.top + 6]);
    }
    return out;
  }
  function placeUnitLabels(z) {
    const show = z >= 7.6 && z < 13;
    gUnitLabels.style.display = show ? "" : "none";
    if (!show) return;
    const [w, hgt] = size();
    const fs = 10.5, placed = markerLabelBoxes.slice().concat(markerDotBoxes, chromeBoxes()); // place names, markers and the map furniture win
    const order = unitLabels.slice().sort((a, b) => b.area - a.area);
    for (const L of order) {
      const sx = view.x + view.k * L.x, sy = view.y + view.k * L.y;
      const tw = L.node.textContent.length * fs * 0.72 + 6;
      const fits = L.w * view.k > tw * 0.9 && L.h * view.k > fs * 2.2;
      const onScreen = sx > -tw && sx < w + tw && sy > -20 && sy < hgt + 20;
      const box = [sx - tw / 2, sy - fs, sx + tw / 2, sy + fs * 0.6];
      const clash = placed.some((b) => box[0] < b[2] && box[2] > b[0] && box[1] < b[3] && box[3] > b[1]);
      const ok = fits && onScreen && !clash;
      L.node.style.display = ok ? "" : "none";
      if (ok) {
        placed.push(box);
        L.node.style.fontSize = fs / view.k + "px";
        L.node.style.strokeWidth = 3 / view.k + "px";
      }
    }
  }

  function unproject(x, y) {
    return [(x / W) * 360 - 180, (Math.atan(Math.sinh(Math.PI - (2 * Math.PI * y) / W)) * 180) / Math.PI];
  }
  let markerLabelBoxes = [], markerDotBoxes = [];
  // search highlight (docs/map-layers.md 3.3): places matching the query, and the result under the cursor
  let searchHitIds = null, searchFocusIds = null;
  // tell the basemap where our own names and markers sit, so its labels keep clear (no second "Whitby")
  let blockerTimer = null, blockerSig = "";
  function scheduleBlockers() {
    if (!basemap) return;
    clearTimeout(blockerTimer);
    blockerTimer = setTimeout(() => {
      const feats = [];
      for (const g of markerNodes.values()) {
        if (markerOff(g)) continue;
        const p = places.get(g.dataset.id);
        const label = g.querySelector(".marker-label");
        const shown = label.style.display !== "none" && label.textContent;
        feats.push({ type: "Feature", properties: { kind: shown ? "marker" : "dot", t: shown ? label.textContent : "", side: g.dataset.side || "right" },
          geometry: { type: "Point", coordinates: [p.lon, p.lat] } });
      }
      if (gUnitLabels.style.display !== "none") {
        for (const L of unitLabels) {
          if (L.node.style.display === "none") continue;
          feats.push({ type: "Feature", properties: { kind: "unit", t: L.node.textContent }, geometry: { type: "Point", coordinates: L.ll } });
        }
      }
      const sig = feats.map((f) => f.properties.kind + f.properties.t + (f.properties.side || "") + f.geometry.coordinates.join()).join("|");
      if (sig === blockerSig) return;
      blockerSig = sig;
      basemap.setBlockers({ type: "FeatureCollection", features: feats });
    }, 120);
  }

  // ---------- draw map ----------
  const worldNodes = new Map(); // iso -> outline path
  for (const c of WORLD) {
    const p = el("path", { class: "country", d: c.g.map((r) => ringPath(r, true)).join("") }, gWorld);
    p.dataset.name = c.name;
    p.dataset.nameZh = c.name_zh || c.name;
    p.dataset.iso = c.id;
    if (OPEN_BY_ISO.has(c.id)) {
      p.classList.add("is-open");
      const tint = OPEN_BY_ISO.get(c.id).tint; // its wash at country level: neighbours differ (tools/build_countries.py)
      if (tint) p.style.setProperty("--country-wash", `var(${tint})`);
    }
    worldNodes.set(c.id, p);
  }
  // the South China Sea dashed line (China view, decision A-22), one path per dash
  for (const l of window.RA_WORLD_LINES || []) el("path", { class: "sea-claim", d: ringPath(l, false) }, gWorld);
  // China's land border as China sees it (tools/cn_admin1.py), shown once the street basemap replaces our outlines,
  // in place of the basemap's own national borders there (js/basemap.js OWN_AREAS)
  for (const o of window.RA_WORLD_OWN || []) el("path", { class: "land-border", d: o.land_border.map((l) => ringPath(l, false)).join("") }, gWorld);
  // ---------- levels of detail ----------
  // The map has three levels, by the map's own zoom (z = log2 of the world's width in 512 px tiles), the same for every
  // country, so that neighbours never show different depths side by side:
  //   1 country level, z < REGIONS_FROM: every country is one shape (its world outline) with its name and its counts;
  //   2 region level, from REGIONS_FROM: first-level regions, their names, the places;
  //   3 detail, from 6.6: counties and the street basemap (applyView, is-detail).
  // A country changes level in one step (setLod), so the map never rests half-way between two.
  // That is the world page. Once the reader has opened a country (wantLod):
  //   - that country shows its regions from REGIONS_FROM, or, if it fills the window before that (Russia, Canada, the
  //     United States, China, Brazil, Australia…), from a little before the zoom at which it fits the window;
  //   - the countries around it stay whole, each with its name and counts, so that opening Germany shows Germany's
  //     regions and not Poland's as well; they show theirs once the reader has zoomed in NEIGHBOURS_AFTER levels past
  //     the zoom at which the open country fits the window (looking at a part of it, or at a border), and never
  //     before REGIONS_FROM.
  // A country's regions are only drawn (drawCountry) the first time they are needed.
  const REGIONS_FROM = 4.5, PREDRAW = 1.2, LOD_SLACK = 0.1, NEIGHBOURS_AFTER = 1;
  const drawn = new Set(); // country codes whose regions are in the document
  const washColours = new Map(); // wash variable -> its colour, read from the stylesheet once
  const countryGroups = new Map(); // country code -> the <g> holding its regions
  const lod = new Map(); // country code -> 0: one shape (its outline), 1: its regions
  // The change is a plain swap. (A fade was tried, 11-30: any animation inside the map repaints the whole map on every
  // frame, which made the moment forty countries change level the slowest of the zoom.)
  function setLod(cfg, o) {
    if (lod.get(cfg.code) === o) return;
    lod.set(cfg.code, o);
    const g = countryGroups.get(cfg.code), outline = worldNodes.get(cfg.iso);
    if (g) g.style.display = o ? "" : "none";
    if (outline) outline.style.display = o && g ? "none" : "";
    scheduleWashes();
  }
  // Region washes for the basemap (drawn under its water so the coast is OpenStreetMap's): only of the countries
  // showing their regions, so a country kept whole is not tinted region by region once the street map takes over.
  // Once for a run of countries changing together, and only when the set of countries has changed.
  let washTimer = null, washSig = null;
  function scheduleWashes() {
    if (!basemap) return;
    clearTimeout(washTimer);
    washTimer = setTimeout(() => {
      const sig = [...lod].filter(([, o]) => o === 1).map(([code]) => code).sort().join(" ");
      if (sig === washSig) return;
      washSig = sig;
      basemap.setRegions({
        type: "FeatureCollection",
        features: allUnits.filter((u) => lod.get(regionCountry.get(u.r)) === 1).map((u) => ({
          type: "Feature",
          properties: { r: u.r, wash: cssVar(WASH.get(u.r)) },
          geometry: { type: "MultiPolygon", coordinates: u.g.map((ring) => [ring.concat([ring[0]])]) },
        })),
      });
    }, 200);
  }
  function inView(b, margin) {
    const [w, hgt] = size(), [x0, y0] = project(b[0], b[3]), [x1, y1] = project(b[2], b[1]), M = margin || 40;
    return view.x + view.k * x1 > -M && view.x + view.k * x0 < w + M && view.y + view.k * y1 > -M && view.y + view.k * y0 < hgt + M;
  }
  function ensureDrawn(code) {
    const m = mounted.get(code);
    if (m && !drawn.has(code)) drawCountry(m.cfg, m.geo);
  }
  // Regions that should be on screen but are not drawn yet come in a country a frame, nearest the middle first, so a
  // zoom into Europe never stops to draw forty countries at once; countries about to be needed are drawn while the
  // browser is idle.
  let drawQueue = [], drawRaf = null, predrawJob = null;
  function byCentre(list) {
    const [w, hgt] = size(), cx = (w / 2 - view.x) / view.k, cy = (hgt / 2 - view.y) / view.k;
    const d = (c) => { const [x0, y0] = project(c.bounds[0], c.bounds[3]), [x1, y1] = project(c.bounds[2], c.bounds[1]); return Math.hypot((x0 + x1) / 2 - cx, (y0 + y1) / 2 - cy); };
    return list.sort((a, b) => d(a) - d(b));
  }
  function queueDraws(list) {
    drawQueue = byCentre(list);
    if (!drawRaf && drawQueue.length) drawRaf = requestAnimationFrame(drawStep);
  }
  let lastFull = 0;
  function drawStep() {
    drawRaf = null;
    const t0 = performance.now(), z = Math.log2((view.k * W) / 512), entered = state.world ? null : cur().code;
    let n = 0;
    while (drawQueue.length && (n === 0 || performance.now() - t0 < 8)) {
      const cfg = drawQueue.shift();
      if (drawn.has(cfg.code) || !mounted.has(cfg.code)) continue;
      ensureDrawn(cfg.code); prepareNames(cfg.code); n++;
      setLod(cfg, wantLod(cfg, z, entered)); // the regions show at once; their markers and names follow with the next full update
    }
    cullRegions();
    // markers and names are placed for the whole view (applyView): once the last country is in, and a few times a
    // second on the way, not after every country
    if (!drawQueue.length || t0 - lastFull > 250) { lastFull = t0; applyView(); }
    else drawRaf = requestAnimationFrame(drawStep);
  }
  const relZoom = (cfg, z) => z + Math.log2((cfg.bounds[2] - cfg.bounds[0]) / UK_WIDTH); // country-relative zoom: 4 = about as wide as the UK at 240 px
  // a country already at a level stays there within LOD_SLACK of the threshold, so resting on it does not flicker
  function wantLod(cfg, z, entered) {
    const slack = lod.get(cfg.code) === 1 ? LOD_SLACK : 0;
    const open = entered && COUNTRIES.find((c) => c.code === entered);
    if (!open) return z >= REGIONS_FROM - slack ? 1 : 0; // the world page: by the map's zoom alone
    const fit = Math.log2((boundsView(...open.bounds, 30).k * W) / 512); // the zoom goCountry lands on
    if (cfg.code === entered) return z >= Math.min(REGIONS_FROM, fit - 0.3) - slack ? 1 : 0;
    return z >= Math.max(REGIONS_FROM, fit + NEIGHBOURS_AFTER) - slack ? 1 : 0;
  }
  // the raster that places a country's region names (buildRegionMask) takes a moment: made with the drawing, a
  // country at a time, not for forty countries in the frame their names first show
  function prepareNames(code) { const m = mounted.get(code); if (m && !masks.has(code)) masks.set(code, buildRegionMask(m.geo)); }
  function predraw() {
    predrawJob = null;
    const z = Math.log2((view.k * W) / 512);
    if (z < REGIONS_FROM - PREDRAW || drawQueue.length) return;
    const next = byCentre([...mounted.values()].map((m) => m.cfg).filter((c) => !drawn.has(c.code) && inView(c.bounds, 200)))[0];
    if (!next) return;
    ensureDrawn(next.code);
    prepareNames(next.code);
    setLod(next, 0);
    predrawJob = idle(predraw);
  }

  // ---------- country level: name and counts ----------
  // One label per open country, at the roomiest spot of its largest landmass: the name, and under it how many books
  // and places it holds (cfg.stats, counted by tools/build_index.js). Shown while the country is one shape.
  const countryLabels = new Map(); // country code -> { node, name, counts, x, y, cfg }
  function labelPoint(rings) {
    // the largest ring by true area (longitude shrunk by the latitude), then the grid point inside it farthest from its edge
    let best = null, bestA = 0;
    for (const ring of rings) {
      let a = 0, lat = 0;
      for (const p of ring) lat += p[1];
      const c = Math.cos((lat / ring.length) * Math.PI / 180);
      for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) a += ring[j][0] * c * ring[i][1] - ring[i][0] * c * ring[j][1];
      if (Math.abs(a) > bestA) { bestA = Math.abs(a); best = ring; }
    }
    if (!best) return null;
    const pts = best.map(([lo, la]) => project(lo, la));
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (const [x, y] of pts) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    const inside = (x, y) => { let on = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, yi] = pts[i], [xj, yj] = pts[j]; if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) on = !on; } return on; };
    const step = Math.max(1, Math.floor(pts.length / 240)); // enough of the outline to judge the distance to it
    let spot = [(x0 + x1) / 2, (y0 + y1) / 2], far = -1;
    const N = 16;
    for (let iy = 1; iy < N; iy++) for (let ix = 1; ix < N; ix++) {
      const x = x0 + ((x1 - x0) * ix) / N, y = y0 + ((y1 - y0) * iy) / N;
      if (!inside(x, y)) continue;
      let d = Infinity;
      for (let i = 0; i < pts.length; i += step) { const dx = (pts[i][0] - x) * 0.6, dy = pts[i][1] - y; const q = dx * dx + dy * dy; if (q < d) d = q; } // a name is wider than tall: room sideways counts for less
      if (d > far) { far = d; spot = [x, y]; }
    }
    return spot;
  }
  for (const c of OPEN) {
    const w = WORLD.find((x) => x.id === c.iso);
    const pt = w && labelPoint(w.g);
    if (!pt) continue;
    const node = el("text", { class: "country-label", x: pt[0], y: pt[1] }, gCountryLabels);
    node.style.display = "none";
    const name = el("tspan", { class: "cl-name", x: pt[0] }, node), counts = el("tspan", { class: "cl-counts", x: pt[0], dy: "1.35em" }, node);
    countryLabels.set(c.code, { node, name, counts, x: pt[0], y: pt[1], cfg: c });
  }
  function nameCountryLabels() {
    for (const L of countryLabels.values()) {
      L.name.textContent = countryLabel(L.cfg);
      const st = statsOf(L.cfg.stats);
      L.counts.textContent = st && (st.books || !filtering()) ? T().countryCounts(st.books, st.places) : "";
    }
  }
  // the cover title sits over the middle of the world page: labels keep clear of it (measured like the map furniture)
  let coverCache = null;
  function coverBoxes() {
    if (!coverOn) return [];
    if (!coverCache) {
      const svgR = svg.getBoundingClientRect();
      const textBox = (e) => { const r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); }; // the words, not the full-width block
      coverCache = [...document.querySelectorAll(".cover-name, .cover-tagline, .cover-hint")].map(textBox).filter((r) => r.width && r.height)
        .map((r) => [r.left - svgR.left - 10, r.top - svgR.top - 6, r.right - svgR.left + 10, r.bottom - svgR.top + 6]);
    }
    return coverCache;
  }
  const textWidth = (s, latin, cjk) => { let w = 0; for (const ch of s) w += ch.charCodeAt(0) > 0x2e80 ? cjk : latin; return w; };
  function placeCountryLabels() {
    const [w, hgt] = size(), right = w - panelOffset(), k = view.k;
    const todo = [];
    for (const L of countryLabels.values()) {
      const o = lod.get(L.cfg.code) || 0;
      if (o >= 1) { L.node.style.display = "none"; continue; }
      const [x0, y0] = project(L.cfg.bounds[0], L.cfg.bounds[3]), [x1, y1] = project(L.cfg.bounds[2], L.cfg.bounds[1]);
      todo.push({ L, o, bw: (x1 - x0) * k, bh: (y1 - y0) * k });
    }
    const placed = chromeBoxes().concat(coverBoxes());
    const hitAny = (b) => placed.some((p) => b[0] < p[2] && b[2] > p[0] && b[1] < p[3] && b[3] > p[1]);
    todo.sort((a, b) => b.bw * b.bh - a.bw * a.bh); // the countries largest on screen first
    for (const { L, o, bw, bh } of todo) {
      const sx = view.x + k * L.x, sy = view.y + k * L.y;
      const nw = textWidth(L.name.textContent, 9.8, 14), cw = textWidth(L.counts.textContent, 5.6, 11);
      let ok = bw >= nw * 1.15 && bh >= 22 && sx > 0 && sx < right && sy > 0 && sy < hgt; // a country narrower than its own name stays unnamed until the map is closer
      const two = ok && !!L.counts.textContent && bw >= cw * 1.15 && bh >= 44;
      const width = Math.max(nw, two ? cw : 0);
      let box = [sx - width / 2 - 4, sy - 13, sx + width / 2 + 4, sy + (two ? 20 : 5)];
      let lines = two;
      if (ok && hitAny(box) && two) { box = [sx - nw / 2 - 4, sy - 13, sx + nw / 2 + 4, sy + 5]; lines = false; } // no room for the counts: the name alone
      if (!ok || hitAny(box)) { L.node.style.display = "none"; continue; }
      L.counts.style.display = lines ? "" : "none";
      placed.push(box);
      L.node.style.display = "";
      L.node.style.fontSize = 12 / k + "px";
      L.node.style.strokeWidth = 3 / k + "px";
    }
  }

  const regionNodes = new Map();
  // The inland-only borders (shown instead of the full outlines once the street map supplies the coast) take a
  // few hundred milliseconds per country to work out. With every country open that froze the first seconds of the
  // page, so they are done one country at a time while the browser is idle, or at once when the street map comes on.
  const pendingInner = [];
  let innerJob = null;
  const idle = window.requestIdleCallback ? (f) => window.requestIdleCallback(f, { timeout: 4000 }) : (f) => setTimeout(f, 300);
  function fillInnerPaths(all) {
    innerJob = null;
    while (pendingInner.length) {
      const { cfg, geo, nodes } = pendingInner.shift();
      addCounts(regionSegs, countSegments(geo.regions.map((r) => [r.id, r.outline.map((l) => [l, false])])));
      addCounts(unitSegs, countSegments(geo.units.map((u, i) => [cfg.code + i, u.g.map((ring) => [ring, true])])));
      for (const r of geo.regions) {
        const [band, edges, line] = nodes.get(r.id), d = innerPath(r.outline.map((l) => [l, false]));
        if (d) { band.setAttribute("d", d); line.setAttribute("d", d); }
        const e = unitEdges(r.id, geo);
        if (e) edges.setAttribute("d", e);
      }
      if (!all) break;
    }
    if (pendingInner.length) scheduleInnerPaths();
  }
  function scheduleInnerPaths() { if (!innerJob && pendingInner.length) innerJob = idle(() => fillInnerPaths(false)); }
  const regionBoxes = new Map(); // region id -> [x0, y0, x1, y1] in world units
  const regionLabels = new Map();
  const allUnits = []; // every mounted country's units, for the basemap washes
  // what the rest of the app needs to know about a country's regions as soon as its data is there (mountCountry);
  // drawing them waits until they are needed (drawCountry)
  function registerCountry(cfg, geo) {
    // region ids are shared across countries (routes, masks, data), so they must be unique: China's carry "CN-" (Hainan vs Hawaii)
    for (const r of geo.regions) if (regionCountry.has(r.id) && regionCountry.get(r.id) !== cfg.code) console.error(`region id ${r.id} of ${cfg.code} is already used by ${regionCountry.get(r.id)}`);
    geo.regions.forEach((r, i) => { WASH.set(r.id, (cfg.wash || {})[r.id] || WASH_CYCLE[i % WASH_CYCLE.length]); regionCountry.set(r.id, cfg.code); });
    for (const id of cfg.small_regions || []) SMALL.add(id);
  }
  function drawCountry(cfg, geo) {
    if (drawn.has(cfg.code)) return;
    drawn.add(cfg.code);
    const washOf = (v) => washColours.get(v) || (washColours.set(v, cssVar(v)), washColours.get(v));
    const gC = el("g", { class: "country-regions-of", "data-code": cfg.code });
    gC.style.display = "none"; // setLod brings it in
    countryGroups.set(cfg.code, gC);
    lod.delete(cfg.code);
    const innerNodes = new Map();
    const unitsOf = new Map();
    for (const u of geo.units) push(unitsOf, u.r, u);
    for (const r of geo.regions) {
      const g = el("g", { class: "region", "data-id": r.id }, gC);
      const wash = washOf(WASH.get(r.id));
      regionNodes.set(r.id, g);
      let lo0 = Infinity, la0 = Infinity, lo1 = -Infinity, la1 = -Infinity, d = "";
      // one path for all the region's units (counties): they share a fill, and the outline between them is the same line either way
      for (const u of unitsOf.get(r.id) || []) {
        d += u.g.map((ring) => ringPath(ring, true)).join("");
        addUnitLabel(u);
        for (const ring of u.g) for (const [lo, la] of ring) { if (lo < lo0) lo0 = lo; if (lo > lo1) lo1 = lo; if (la < la0) la0 = la; if (la > la1) la1 = la; }
      }
      if (d) el("path", { class: "unit", d, fill: wash, stroke: wash }, g);
      if (lo0 <= lo1) { const [x0, y0] = project(lo0, la1), [x1, y1] = project(lo1, la0); regionBoxes.set(r.id, [x0, y0, x1, y1]); } // for cullRegions()
      const outline = r.outline.map((l) => ringPath(l, false)).join("");
      el("path", { class: "region-band", d: outline, stroke: darken(wash, 0.78) }, g);
      el("path", { class: "region-line", d: outline }, g);
      // inland-only versions, used when the street basemap supplies the real coastline
      // (their shapes are worked out later, see fillInnerPaths: they are only shown once the street map is on)
      innerNodes.set(r.id, [el("path", { class: "region-band inner", stroke: darken(wash, 0.78) }, g), el("path", { class: "unit-edges" }, g), el("path", { class: "region-line inner" }, g)]);
      const [x, y] = project(...r.centroid); // provisional; layoutRegionLabels() finds the real spot
      const label = el("text", { class: "region-label", x, y }, gLabels);
      label.style.display = "none"; // until layoutRegionLabels has found its spot
      if (farNameCountries.get(cfg.code)) label.classList.add("is-far");
      regionLabels.set(r.id, label);
    }
    gUK.append(gC);
    if (state.region && regionNodes.has(state.region)) regionNodes.get(state.region).classList.add("is-active");
    for (const u of geo.units) allUnits.push(u);
    pendingInner.push({ cfg, geo, nodes: innerNodes });
    scheduleInnerPaths();
    // its washes reach the basemap when the country shows its regions (setLod, scheduleWashes)
  }

  // ---------- region names: automatic placement (UK scale) ----------
  // Each name tries spots inside its own region, most open first, and keeps clear of other region
  // names, markers, the active place name and the map chrome; long names may wrap onto two lines.
  // A raster mask of the regions answers "which region is this point in?" in constant time.
  const MASK_S = 16; // mask pixels per world unit (≈ 1 px at UK scale)
  const masks = new Map(); // country code -> mask; a point is looked up in each (a few at most)
  function buildRegionMask(geo) {
    try {
      const ids = geo.regions.map((r) => r.id); // region number n (1-based) -> ids[n - 1]
      const regionNo = new Map(ids.map((id, i) => [id, i + 1]));
      const proj = geo.units.map((u) => ({ r: u.r, rings: u.g.map((ring) => ring.map(([lo, la]) => project(lo, la))) }));
      let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
      for (const u of proj) for (const ring of u.rings) for (const [x, y] of ring) {
        if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
      }
      x0 -= 0.5; y0 -= 0.5; x1 += 0.5; y1 += 0.5;
      // big countries get a coarser mask so the canvas stays around 1200 px wide (the UK keeps MASK_S)
      const S = Math.min(MASK_S, 1200 / (x1 - x0));
      const w = Math.ceil((x1 - x0) * S), h = Math.ceil((y1 - y0) * S);
      const c = document.createElement("canvas");
      c.width = w; c.height = h;
      const ctx = c.getContext("2d", { willReadFrequently: true });
      // one path per region, so the seams between its own counties are not anti-aliased
      for (const r of geo.regions) {
        ctx.beginPath();
        for (const u of proj) {
          if (u.r !== r.id) continue;
          for (const ring of u.rings) {
            ring.forEach(([x, y], i) => (i ? ctx.lineTo : ctx.moveTo).call(ctx, (x - x0) * S, (y - y0) * S));
            ctx.closePath();
          }
        }
        // region number in steps of 20 on two channels (12 per channel: up to 144 regions); a blended edge pixel
        // lands between the steps and counts as border
        const n = regionNo.get(r.id) - 1;
        ctx.fillStyle = `rgb(${(n % 12 + 1) * 20},${Math.floor(n / 12) * 20},0)`;
        ctx.fill("nonzero");
      }
      const px = ctx.getImageData(0, 0, w, h).data;
      const data = new Uint16Array(w * h);
      for (let i = 0; i < w * h; i++) {
        const v = px[i * 4], g = px[i * 4 + 1], a = px[i * 4 + 3];
        data[i] = a === 255 && v % 20 === 0 && g % 20 === 0 && v > 0 && v <= 240 ? (v / 20 - 1) + 12 * (g / 20) + 1 : 0;
      }
      // chamfer distance (in mask px) to the nearest pixel of another region or the sea
      const INF = 1e9, dist = new Float32Array(w * h);
      for (let i = 0; i < w * h; i++) dist[i] = data[i] ? INF : 0;
      const same = (i, j) => data[i] === data[j];
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const i = y * w + x;
        if (!data[i]) continue;
        let d = dist[i];
        if (x > 0) d = Math.min(d, same(i, i - 1) ? dist[i - 1] + 1 : 1);
        if (y > 0) {
          d = Math.min(d, same(i, i - w) ? dist[i - w] + 1 : 1);
          if (x > 0) d = Math.min(d, same(i, i - w - 1) ? dist[i - w - 1] + 1.414 : 1.414);
          if (x < w - 1) d = Math.min(d, same(i, i - w + 1) ? dist[i - w + 1] + 1.414 : 1.414);
        } else d = Math.min(d, 1);
        if (x === 0 || x === w - 1) d = Math.min(d, 1);
        dist[i] = d;
      }
      for (let y = h - 1; y >= 0; y--) for (let x = w - 1; x >= 0; x--) {
        const i = y * w + x;
        if (!data[i]) continue;
        let d = dist[i];
        if (x < w - 1) d = Math.min(d, same(i, i + 1) ? dist[i + 1] + 1 : 1);
        if (y < h - 1) {
          d = Math.min(d, same(i, i + w) ? dist[i + w] + 1 : 1);
          if (x < w - 1) d = Math.min(d, same(i, i + w + 1) ? dist[i + w + 1] + 1.414 : 1.414);
          if (x > 0) d = Math.min(d, same(i, i + w - 1) ? dist[i + w - 1] + 1.414 : 1.414);
        } else d = Math.min(d, 1);
        dist[i] = d;
      }
      // candidate spots per region: most open first, at least half a world unit apart
      const cands = new Map(), area = new Map();
      const STEP = 4;
      for (let y = 0; y < h; y += STEP) for (let x = 0; x < w; x += STEP) {
        const v = data[y * w + x];
        if (!v) continue;
        if (!cands.has(v)) cands.set(v, []);
        cands.get(v).push({ x: x0 + (x + 0.5) / S, y: y0 + (y + 0.5) / S, d: dist[y * w + x] });
        area.set(v, (area.get(v) || 0) + 1);
      }
      for (const [v, list] of cands) {
        list.sort((a, b) => b.d - a.d);
        const kept = [];
        for (const c of list) {
          if (kept.length >= 80) break;
          if (kept.some((k) => Math.hypot(k.x - c.x, k.y - c.y) < 0.5)) continue;
          kept.push(c);
        }
        cands.set(v, kept);
      }
      // last resort (3.2): spots on the sea just off a region's own coast, nearest the coast first
      const sea = new Map(), R = 12;
      for (let y = 0; y < h; y += STEP) for (let x = 0; x < w; x += STEP) {
        if (data[y * w + x]) continue;
        let best = null;
        for (let dy = -R; dy <= R; dy += 2) for (let dx = -R; dx <= R; dx += 2) {
          const xx = x + dx, yy = y + dy;
          if (xx < 0 || yy < 0 || xx >= w || yy >= h) continue;
          const v = data[yy * w + xx];
          if (!v) continue;
          const dd = Math.hypot(dx, dy);
          if (!best || dd < best.d) best = { v, d: dd };
        }
        if (!best) continue;
        if (!sea.has(best.v)) sea.set(best.v, []);
        sea.get(best.v).push({ x: x0 + (x + 0.5) / S, y: y0 + (y + 0.5) / S, d: best.d });
      }
      for (const [v, list] of sea) {
        list.sort((a, b) => a.d - b.d);
        const kept = [];
        for (const c of list) {
          if (kept.length >= 60) break;
          if (kept.some((k) => Math.hypot(k.x - c.x, k.y - c.y) < 0.4)) continue;
          kept.push(c);
        }
        sea.set(v, kept);
      }
      // keyed by region id from here on
      const byId = (m) => new Map([...m].map(([n, v]) => [ids[n - 1], v]));
      return { x0, y0, w, h, s: S, data, ids, cands: byId(cands), area: byId(area), sea: byId(sea) };
    } catch (e) {
      console.warn("[labels] region mask unavailable:", e);
      return null;
    }
  }
  function regionAtWorld(x, y) {
    for (const mask of masks.values()) {
      if (!mask) continue;
      const i = Math.floor((x - mask.x0) * mask.s), j = Math.floor((y - mask.y0) * mask.s);
      if (i < 0 || j < 0 || i >= mask.w || j >= mask.h) continue;
      const n = mask.data[j * mask.w + i];
      if (n) return mask.ids[n - 1];
    }
    return null;
  }
  // two balanced lines for multi-word names ("Yorkshire and / the Humber"); null if one word
  function twoLines(name) {
    // Chinese names have no spaces: break around 英格兰 ("东南 / 英格兰", "英格兰 / 东部"), else in the middle
    if (/[\u4e00-\u9fff]/.test(name) && !name.includes("-") && name.length >= 4) {
      const i = name.indexOf("英格兰");
      if (i > 0) return [name.slice(0, i), name.slice(i)];
      if (i === 0) return [name.slice(0, 3), name.slice(3)];
      const h = Math.floor(name.length / 2);
      return [name.slice(0, h), name.slice(h)];
    }
    const parts = name.includes(" ") ? name.split(" ") : name.includes("-") ? name.split(/(?<=-)/) : null;
    if (!parts || parts.length < 2) return null;
    let best = null;
    for (let i = 1; i < parts.length; i++) {
      const a = parts.slice(0, i).join(name.includes(" ") ? " " : ""), b = parts.slice(i).join(name.includes(" ") ? " " : "");
      const score = Math.max(a.length, b.length);
      if (!best || score < best.score) best = { a, b, score };
    }
    return [best.a, best.b];
  }
  function setLabelText(node, x, y, lines) {
    node.setAttribute("x", x);
    node.setAttribute("y", y);
    node.replaceChildren();
    if (lines.length === 1) {
      const t = el("tspan", { x, dy: "0.35em" }, node);
      t.textContent = lines[0];
    } else {
      el("tspan", { x, dy: "-0.25em" }, node).textContent = lines[0];
      el("tspan", { x, dy: "1.2em" }, node).textContent = lines[1];
    }
  }
  const REGION_FS = 11.5; // px on screen
  function setLabelScale(node, scale) {
    node.dataset.scale = scale;
    node.style.fontSize = (REGION_FS * scale) / view.k + "px";
  }
  // A name's size on screen depends only on its text and scale (the font size is set against the zoom, the
  // letter spacing is in em), so each text is measured once. With every country open there are some 400 names
  // and getBBox on each one, at up to six sizes, on every zoom step froze the page.
  const labelSizes = new Map();
  function measure(node, lines, scale) {
    const key = lines.join("\n");
    let base = labelSizes.get(key);
    if (!base) {
      setLabelScale(node, 1);
      setLabelText(node, 0, 0, lines);
      const b = node.getBBox();
      base = [b.width * view.k, b.height * view.k];
      if (base[0] > 0 && base[1] > 0) labelSizes.set(key, base);
    }
    return [base[0] * scale, base[1] * scale];
  }
  const regionLabelBoxes = [];
  let regionLayoutTimer = null, regionLayoutDone = false;
  function scheduleRegionLayout() {
    if (!regionLayoutDone) return layoutRegionLabels();
    clearTimeout(regionLayoutTimer);
    regionLayoutTimer = setTimeout(layoutRegionLabels, 90);
  }
  function layoutRegionLabels() {
    regionLabelBoxes.length = 0;
    if (gLabels.style.display === "none") return;
    regionLayoutDone = true;
    const k = view.k, [w, h] = size(), right = w - panelOffset();
    const obstacles = chromeBoxes().slice();
    for (const g of markerNodes.values()) {
      if (markerOff(g)) continue;
      const sx = view.x + k * Number(g.dataset.x), sy = view.y + k * Number(g.dataset.y);
      obstacles.push([sx - 8, sy - 8, sx + 8, sy + 8]);
    }
    obstacles.push(...markerLabelBoxes);
    const hit = (b, list) => list.some((o) => b[0] < o[2] && b[2] > o[0] && b[1] < o[3] && b[3] > o[1]);
    // a country's mask is built the first time one of its regions on screen needs a name (it takes a moment, and
    // with every country open most of them are never looked at in one visit)
    const maskOf = (r) => {
      const code = regionCountry.get(r.id);
      if (!masks.has(code)) { const m = mounted.get(code); masks.set(code, m ? buildRegionMask(m.geo) : null); }
      return masks.get(code) || null;
    };
    const area = (r) => { const m = maskOf(r); return m ? m.area.get(r.id) || 0 : 0; };
    const named = [...regions.values()].filter((r) => regionLabels.has(r.id) && !SMALL.has(r.id) && !farNameCountries.get(regionCountry.get(r.id)));
    for (const r of named) if (regionCulled.get(r.id)) regionLabels.get(r.id).style.display = "none"; // off screen: no name, no work
    const order = named.filter((r) => !regionCulled.get(r.id)).sort((a, b) => area(a) - area(b)); // smallest first
    for (const r of order) {
      const node = regionLabels.get(r.id);
      node.style.display = "";
      const name = regionName(r);
      const one = [name], two = twoLines(name);
      const mask = maskOf(r);
      if (!mask) { const [x, y] = project(...r.centroid); setLabelText(node, x, y, one); continue; }
      const id = r.id;
      const cands = mask.cands.get(id) || [];
      // a region with no spot on screen cannot get a name: skip it before any measuring
      const onScreen = (c) => { const sx = view.x + k * c.x, sy = view.y + k * c.y; return sx > 0 && sx < right && sy > 0 && sy < h; };
      if (!cands.some(onScreen) && !(mask.sea.get(id) || []).some(onScreen)) { node.style.display = "none"; continue; }
      const sized = {};
      const variantsAt = (scale) => sized[scale] || (sized[scale] = [one, two].filter(Boolean).map((lines) => ({ lines, scale, size: measure(node, lines, scale) })));
      let chosen = null;
      // wholly inside its own region comes first, even at a smaller size; only then a name that
      // mostly fits; at each step one line before two
      const TIERS = [[1, 1], [0.85, 1], [0.75, 1], [1, 0.8], [0.85, 0.8], [0.75, 0.8], [0.85, 0.6], [0.75, 0.5], [0.75, 0.3], [0.65, 0.5], [0.65, 0.3], [0.65, 0.2], [0.6, 0.3], [0.6, 0.2], [0.55, 0.3]]; // [0.65, 0.2] and [0.6, 0.3] added 11-05 when new places crowded South East at 1280 px; the last two later on 11-05 after sixteen more writers
      for (const [scale, minInside] of TIERS) {
        for (const v of variantsAt(scale)) {
          const [bw, bh] = v.size;
          for (const c of cands) {
            const sx = view.x + k * c.x, sy = view.y + k * c.y;
            const box = [sx - bw / 2 - 3, sy - bh / 2 - 2, sx + bw / 2 + 3, sy + bh / 2 + 2];
            if (box[0] < 0 || box[1] < 0 || box[2] > right || box[3] > h) continue;
            if (hit(box, regionLabelBoxes) || hit(box, obstacles)) continue;
            let inside = 0, n = 0;
            for (let iy = 0; iy <= 2; iy++) for (let ix = 0; ix <= 4; ix++) {
              const px = box[0] + 3 + ((bw) * ix) / 4, py = box[1] + 2 + ((bh) * iy) / 2;
              n++;
              if (regionAtWorld((px - view.x) / k, (py - view.y) / k) === id) inside++;
            }
            if (inside / n >= minInside) { chosen = { c, v, box }; break; }
          }
          if (chosen) break;
        }
        if (chosen) break;
      }
      // nowhere free inside: try the sea just off its own coast, never over another region (added 11-05)
      if (!chosen) {
        for (const scale of [0.75, 0.65]) {
          for (const v of variantsAt(scale)) {
            const [bw, bh] = v.size;
            for (const c of mask.sea.get(id) || []) {
              const sx = view.x + k * c.x, sy = view.y + k * c.y;
              const box = [sx - bw / 2 - 3, sy - bh / 2 - 2, sx + bw / 2 + 3, sy + bh / 2 + 2];
              if (box[0] < 0 || box[1] < 0 || box[2] > right || box[3] > h) continue;
              if (hit(box, regionLabelBoxes) || hit(box, obstacles)) continue;
              let foreign = false;
              for (let iy = 0; iy <= 2 && !foreign; iy++) for (let ix = 0; ix <= 4; ix++) {
                const px = box[0] + 3 + ((bw) * ix) / 4, py = box[1] + 2 + ((bh) * iy) / 2;
                const r = regionAtWorld((px - view.x) / k, (py - view.y) / k);
                if (r && r !== id) { foreign = true; break; }
              }
              if (!foreign) { chosen = { c, v, box }; break; }
            }
            if (chosen) break;
          }
          if (chosen) break;
        }
      }
      if (chosen) {
        setLabelScale(node, chosen.v.scale);
        setLabelText(node, chosen.c.x, chosen.c.y, chosen.v.lines);
        regionLabelBoxes.push(chosen.box);
      } else {
        node.style.display = "none"; // nowhere free: better absent than overlapping
      }
    }
  }
  // with the fonts in, the title's words take their real width: measure the cover again and re-place the country names
  if (window.RA_FONTS) window.RA_FONTS.then(() => { labelSizes.clear(); coverCache = null; placeCountryLabels(); regionLayoutDone = false; scheduleRegionLayout(); });

  // marker shapes in screen pixels; each marker group is counter-scaled on zoom
  function shape(type) {
    if (type === "pilgrimage") {
      const pts = [];
      for (let i = 0; i < 10; i++) {
        const a = -Math.PI / 2 + i * Math.PI / 5, rad = i % 2 ? 3.2 : 7.5;
        pts.push((Math.cos(a) * rad).toFixed(2) + "," + (Math.sin(a) * rad).toFixed(2));
      }
      return el("polygon", { class: "m-shape", points: pts.join(" ") });
    }
    if (type === "film_location") return el("rect", { class: "m-shape", x: -5, y: -5, width: 10, height: 10, rx: 1.5 });
    return el("circle", { class: "m-shape", r: type === "prototype" ? 5 : 5.5 });
  }
  const markerNodes = new Map();
  function addMarkers(list) {
    for (const p of list) {
      const [x, y] = project(p.lon, p.lat);
      const g = el("g", { class: "marker t-" + p.place_type, tabindex: 0, role: "button" }, gMarkers);
      g.dataset.id = p.id;
      if (farCountries.get(p.country)) g.classList.add("is-far");
      g.dataset.x = x;
      g.dataset.y = y;
      el("circle", { class: "m-hit", r: 11 }, g);
      el("circle", { class: "m-ring", r: 10 }, g);
      g.append(shape(p.place_type));
      el("text", { class: "marker-label", x: 10, y: 4 }, g).textContent = placeName(p);
      g.setAttribute("aria-label", placeName(p));
      markerNodes.set(p.id, g);
    }
  }

  // My travels on the map: a small pennant planted at the marker's upper right, coloured by list
  // (green: Places I've been, red: Upcoming trips, ochre: Wishlist). A place on several lists shows one flag,
  // in that order of priority. The art is in design units (staff foot at 0,0, knob at y -100), scaled to about
  // 24 px; strokes don't scale, so the outline stays a fixed hairline. The staff sits behind the marker shape.
  const FLAG_KINDS = ["been", "trip", "wish"];
  const FLAG_SCALE = 0.235;
  const FLAG_ART = {
    body: "M2.5 -95 C16 -99 33 -94 49 -85 C48 -79 47 -73 46 -67 C33 -64 18 -61 2.5 -62Z",
    fold: "M49 -85 C51.5 -88 55 -89.5 58.5 -88 C57 -82 55.5 -76 54 -71 C51 -70 48.5 -68.5 46 -67 C47 -73 48 -79 49 -85Z",
    tail: "M58.5 -88 C64 -85 69 -85 74 -88 C77 -90 80 -91.5 85 -91 C79 -86 73 -79 65 -75.5 C61 -73.5 57 -72 54 -71 C55.5 -76 57 -82 58.5 -88Z",
    ties: "M-3.4 -93.8 L3.6 -91.6 M-3.4 -64.6 L3.6 -62.4",
  };
  function flagNode(kind) {
    const f = el("g", { class: "m-flag k-" + kind, "data-kind": kind, "aria-hidden": "true" });
    const art = el("g", { transform: `translate(3.5 -1) scale(${FLAG_SCALE})` }, f);
    el("rect", { class: "m-flag-pole", x: -2.1, y: -100, width: 4.2, height: 100, rx: 2.1 }, art);
    const cloth = el("g", { class: "m-flag-cloth" }, art);
    el("path", { class: "m-flag-fold", d: FLAG_ART.fold }, cloth);
    el("path", { class: "m-flag-face", d: FLAG_ART.tail }, cloth);
    el("path", { class: "m-flag-face", d: FLAG_ART.body }, cloth);
    el("path", { class: "m-flag-ties", d: FLAG_ART.ties }, cloth);
    el("circle", { class: "m-flag-finial", cx: 0, cy: -100, r: 6.4 }, art);
    return f;
  }
  // planting: the staff grows up from its foot with the knob on top, then the cloth runs up it and fades in.
  // Done by setting SVG attributes each frame (see the note in css/style.css); the clock starts at the first frame,
  // so work done in the same click does not eat the start of the animation.
  const easeOut = (x) => 1 - Math.pow(1 - x, 3);
  function raiseFlag(f) {
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const pole = f.querySelector(".m-flag-pole"), knob = f.querySelector(".m-flag-finial"), cloth = f.querySelector(".m-flag-cloth");
    const POLE = 260, DELAY = 160, CLOTH = 620;
    const draw = (t) => {
      const h = 100 * easeOut(Math.min(1, t / POLE));
      pole.setAttribute("y", -h);
      pole.setAttribute("height", h);
      knob.setAttribute("cy", -h);
      const c = Math.min(1, Math.max(0, (t - DELAY) / CLOTH));
      cloth.setAttribute("transform", `translate(0 ${(60 * (1 - easeOut(c))).toFixed(2)})`);
      cloth.setAttribute("opacity", Math.min(1, c / 0.6).toFixed(3));
    };
    draw(0);
    let t0 = null;
    const step = (now) => {
      if (!f.isConnected) return;
      if (t0 === null) t0 = now;
      const t = now - t0;
      if (t >= DELAY + CLOTH) {
        draw(DELAY + CLOTH);
        cloth.removeAttribute("transform");
        cloth.removeAttribute("opacity");
        return;
      }
      draw(t);
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
  // For the first-visit tour (js/tour.js): plant a flag of a kind on a place's marker, with the planting animation,
  // without putting the place on any list. Returns a function that takes it down again, or null when the marker is not
  // on the map or already carries the reader's own flag (that one is left alone). The next syncFlags also clears it.
  window.RA_FLAGS = {
    demo(id, kind) {
      const g = markerNodes.get(id);
      if (!g || !FLAG_KINDS.includes(kind)) return null;
      const own = g.querySelector(".m-flag:not(.is-demo)");
      if (own) return null;
      const old = g.querySelector(".m-flag.is-demo");
      if (old) old.remove();
      const n = flagNode(kind);
      n.classList.add("is-demo");
      g.insertBefore(n, g.querySelector(".m-shape"));
      g.classList.add("has-flag");
      raiseFlag(n);
      return () => { n.remove(); if (!g.querySelector(".m-flag")) g.classList.remove("has-flag"); };
    },
  };
  const flagsShown = new Set(FLAG_KINDS); // each kind can be switched off in the legend
  function flagKind(id, trips) {
    const on = { been: me.visited.has(id), trip: trips.has(id), wish: me.wishlist.has(id) };
    return FLAG_KINDS.find((k) => on[k] && flagsShown.has(k)) || null;
  }
  // put up, swap or take down flags to match the three lists; `raised` (a place just added to a list) gets the planting animation
  function syncFlags(raised) {
    const trips = new Set(me.itinerary.map((x) => x.place_id));
    for (const [id, g] of markerNodes) {
      const kind = flagKind(id, trips), f = g.querySelector(".m-flag");
      if (f && f.dataset.kind === kind) continue;
      if (f) f.remove();
      g.classList.toggle("has-flag", !!kind);
      if (!kind) continue;
      const n = flagNode(kind);
      g.insertBefore(n, g.querySelector(".m-shape"));
      if (id === raised) raiseFlag(n);
    }
    updateLegendFlags();
  }

  // legend doubles as the filter
  const filters = new Set(TYPE_KEYS);
  const legendItems = new Map();
  for (const type of TYPE_KEYS) {
    const lab = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = true;
    box.addEventListener("change", () => {
      box.checked ? filters.add(type) : filters.delete(type);
      updateMarkers();
    });
    const icon = el("svg", { width: 18, height: 18, viewBox: "-9 -9 18 18", class: "marker t-" + type, "aria-hidden": "true" });
    icon.append(shape(type));
    const text = document.createElement("span");
    lab.append(box, icon, text);
    legend.append(lab);
    legendItems.set(type, { lab, text });
  }
  // Genre: a filter beside the search box (12-12). A place shows while any of its books is of a form still
  // switched on. Its books are those of its lines and its book_ids and, for a place tied to an author only (a grave,
  // a house), that author's books; a place with no book at all always shows. The map and the lists and counts of
  // the world, country and region pages follow it; an open book, author or place shows whole.
  const formsOn = new Set(FORM_KEYS);
  const filtering = () => formsOn.size < FORM_KEYS.length;
  const bookOn = (id) => { const b = books.get(id); return !!b && (!filtering() || formsOn.has(b.form)); };
  const placeFormsCache = new Map(); // place id -> Set of forms; emptied when a country mounts (books may arrive later)
  function placeForms(p) {
    let f = placeFormsCache.get(p.id);
    if (f) return f;
    f = new Set();
    const add = (b) => { if (b && b.form) f.add(b.form); };
    for (const l of linesByPlace.get(p.id) || []) add(books.get(l.book_id));
    for (const id of p.book_ids || []) add(books.get(id));
    if (!f.size) for (const n of p.authors || []) for (const b of (authors.get(slug(n)) || { books: [] }).books) add(b);
    placeFormsCache.set(p.id, f);
    return f;
  }
  function formShown(p) {
    if (!filtering()) return true;
    const f = placeForms(p);
    if (!f.size) return true;
    for (const k of f) if (formsOn.has(k)) return true;
    return false;
  }
  // a country's counts (or the whole atlas's) for the forms switched on, from the per-form counts the build wrote
  // beside the totals (tools/build_index.js, tools/world_stats.js) as short strings: bf and lf are books and lines
  // by form, in FORM_KEYS order ("188 44 12 25 20 2"); pf counts places by the set of their forms as a bit mask
  // ("1:206 2:48"; mask 0: a place with no book)
  function statsOf(s) {
    if (!filtering() || !s || !s.bf) return s;
    let m = 0;
    FORM_KEYS.forEach((k, i) => { if (formsOn.has(k)) m |= 1 << i; });
    const sum = (a) => a.split(" ").reduce((n, v, i) => n + ((m >> i) & 1 ? +v : 0), 0);
    let n = 0;
    for (const kv of s.pf ? s.pf.split(" ") : []) { const [k, v] = kv.split(":"); if (+k === 0 || (+k & m)) n += +v; }
    return Object.assign({}, s, { books: sum(s.bf), lines: sum(s.lf), places: n });
  }
  // the control: a Filter segment at the end of the search field, and under the field a panel with a line of explanation and one
  // switch per form (as the legend's), each with the number of its books in the atlas
  const formFilter = document.getElementById("form-filter");
  const ffBtn = document.createElement("button");
  ffBtn.type = "button";
  ffBtn.className = "ff-btn";
  ffBtn.setAttribute("aria-haspopup", "true");
  ffBtn.setAttribute("aria-controls", "ff-pop");
  const ffIcon = el("svg", { width: 14, height: 14, viewBox: "0 0 14 14", "aria-hidden": "true" });
  el("path", { d: "M1.5 2.5h11L8.4 7.4v3.9l-2.8 1.2V7.4z" }, ffIcon);
  const ffBtnText = document.createElement("span");
  ffBtn.append(ffIcon, ffBtnText);
  const ffPop = document.createElement("div");
  ffPop.className = "ff-pop";
  ffPop.id = "ff-pop";
  ffPop.setAttribute("role", "group");
  ffPop.hidden = true;
  const ffTop = document.createElement("div");
  ffTop.className = "ff-top";
  const ffTitle = document.createElement("strong");
  const ffReset = document.createElement("button");
  ffReset.type = "button";
  ffReset.className = "ff-reset";
  const ffNone = document.createElement("button"); // switches every form off, so that one can then be picked alone
  ffNone.type = "button";
  ffNone.className = "ff-reset";
  const ffActs = document.createElement("span");
  ffActs.className = "ff-acts";
  ffActs.append(ffReset, ffNone);
  ffTop.append(ffTitle, ffActs);
  const ffHint = document.createElement("p");
  ffHint.className = "ff-hint";
  ffPop.append(ffTop, ffHint);
  const ffRows = new Map();
  const ffCounts = ((window.RA_WORLD_STATS || {}).bf || "").split(" "); // books of each form in the whole atlas
  FORM_KEYS.forEach((key, i) => {
    const lab = document.createElement("label");
    lab.className = "ff-row";
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = true;
    box.addEventListener("change", () => { box.checked ? formsOn.add(key) : formsOn.delete(key); formsChanged(); });
    const text = document.createElement("span"), count = document.createElement("span");
    count.className = "ff-n";
    lab.append(text, count, box);
    ffPop.append(lab);
    ffRows.set(key, { lab, box, text, count, n: +ffCounts[i] || 0 });
  });
  ffReset.addEventListener("click", () => {
    for (const [key, r] of ffRows) { r.box.checked = true; formsOn.add(key); }
    formsChanged();
    ffNone.focus(); // Show all has just hidden itself
  });
  ffNone.addEventListener("click", () => {
    for (const [key, r] of ffRows) { r.box.checked = false; formsOn.delete(key); }
    formsChanged();
    ffReset.focus(); // Clear all has just hidden itself
  });
  formFilter.append(ffBtn, ffPop);
  function setFfOpen(open) {
    ffPop.hidden = !open;
    ffBtn.setAttribute("aria-expanded", String(open));
    formFilter.classList.toggle("is-open", open);
  }
  setFfOpen(false);
  ffBtn.addEventListener("click", () => setFfOpen(ffPop.hidden));
  // the panel closes on a click anywhere else, on Escape, and when the search box is used (its results open in the same place)
  document.addEventListener("pointerdown", (e) => { if (!ffPop.hidden && !formFilter.contains(e.target)) setFfOpen(false); });
  formFilter.addEventListener("keydown", (e) => { if (e.key === "Escape" && !ffPop.hidden) { setFfOpen(false); ffBtn.focus(); } });
  document.getElementById("search-input").addEventListener("focus", () => setFfOpen(false));
  // the button says when something is switched off, so the closed panel still shows that the map and lists are filtered
  function updateFormFilter() {
    const t = T();
    ffBtnText.textContent = t.formsBtn; // the word stays the same length; colour and the filled funnel say it is on
    ffBtn.title = t.formsTip;
    ffBtn.setAttribute("aria-label", filtering() ? `${t.formsTip} (${t.formsBtnOn})` : t.formsTip);
    formFilter.classList.toggle("is-filtering", filtering());
    ffPop.setAttribute("aria-label", t.formsHead);
    ffTitle.textContent = t.formsHead;
    ffHint.textContent = formsOn.size ? t.formsHint : t.formsHintNone;
    ffReset.textContent = t.formsReset;
    ffReset.hidden = !filtering();
    ffNone.textContent = t.formsNone;
    ffNone.hidden = !formsOn.size;
    for (const [key, r] of ffRows) {
      r.text.textContent = t.forms[key].label;
      r.count.textContent = t.formsBooks(r.n.toLocaleString("en-US"));
      r.lab.title = t.forms[key].hint;
    }
  }
  function formsChanged() {
    orderCache = null;
    updateFormFilter();
    updateMarkers();
    nameCountryLabels();
    rerender();
  }
  // My travels in the legend: a header that folds out one row per list (in the order of My travels; a row shows
  // once its list has a place). Closed by default; the choice is remembered. The header shows the flags in use.
  const flagGroup = document.createElement("div");
  flagGroup.className = "legend-flags";
  const flagHead = document.createElement("button");
  flagHead.type = "button";
  flagHead.className = "legend-flags-head";
  flagHead.setAttribute("aria-controls", "legend-flag-rows");
  const flagSwatch = el("svg", { class: "legend-flags-swatch", width: 18, height: 18, "aria-hidden": "true" });
  const flagHeadText = document.createElement("span");
  const chevron = el("svg", { class: "legend-flags-chevron", width: 12, height: 12, viewBox: "0 0 12 12", "aria-hidden": "true" });
  el("path", { d: "M2.5 4.5 L6 8 L9.5 4.5" }, chevron);
  flagHead.append(flagSwatch, flagHeadText, chevron);
  const flagBody = document.createElement("div");
  flagBody.className = "legend-flag-rows";
  flagBody.id = "legend-flag-rows";
  const flagInner = document.createElement("div");
  flagBody.append(flagInner);
  flagGroup.append(flagHead, flagBody);
  const flagRows = new Map();
  for (const kind of ["trip", "wish", "been"]) {
    const lab = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.checked = true;
    box.addEventListener("change", () => {
      box.checked ? flagsShown.add(kind) : flagsShown.delete(kind);
      syncFlags();
      updateMarkers();
    });
    const icon = el("svg", { width: 18, height: 18, viewBox: "0 -27 26 26", "aria-hidden": "true" });
    icon.append(flagNode(kind));
    const text = document.createElement("span");
    lab.append(box, icon, text);
    flagInner.append(lab);
    flagRows.set(kind, { lab, box, text });
  }
  legend.append(flagGroup);
  let flagsOpen = store.get("legendFlagsOpen", false) === true;
  function setFlagsOpen(open) {
    flagsOpen = open;
    flagGroup.classList.toggle("is-open", open);
    flagHead.setAttribute("aria-expanded", String(open));
    flagBody.inert = !open;
  }
  setFlagsOpen(flagsOpen);
  flagHead.addEventListener("click", () => {
    setFlagsOpen(!flagsOpen);
    store.set("legendFlagsOpen", flagsOpen);
    updateMarkers(); // the legend changed size: place names avoid it
  });
  flagBody.addEventListener("transitionend", (e) => { if (e.target === flagBody) updateMarkers(); });
  function updateLegendFlags() {
    const t = T(), n = { been: me.visited.size, trip: me.itinerary.length, wish: me.wishlist.size };
    for (const [kind, r] of flagRows) {
      r.lab.hidden = !n[kind];
      r.text.textContent = t[kind];
      // a list that empties drops its "off" switch, so the next place added to it shows its flag
      if (!n[kind] && !r.box.checked) {
        r.box.checked = true;
        flagsShown.add(kind);
      }
    }
    flagGroup.hidden = !n.been && !n.trip && !n.wish;
    flagHeadText.textContent = t.tabTravel;
    // the header swatch: the flags of the lists in use as a small bundle, fitted to the 18 px icon column
    const kinds = ["trip", "wish", "been"].filter((k) => n[k]);
    const step = Math.max(0, kinds.length - 1) * 4, w = 26 + step;
    flagSwatch.replaceChildren(...kinds.map((k, i) => {
      const back = (kinds.length - 1 - i) * 4; // the first list stands furthest back, up and to the right
      const g = el("g", { transform: `translate(${back} ${-back})` });
      g.append(flagNode(k));
      return g;
    }));
    flagSwatch.setAttribute("viewBox", `0 ${-27 - step} ${w} ${w}`);
  }

  // all language-dependent text outside the reading panel
  function applyLanguage() {
    dropChrome();
    const t = T();
    document.documentElement.lang = t.htmlLang;
    document.title = t.pageTitle;
    const str = (v) => (typeof v === "function" ? v(countryShort(), countryLabel(), OPEN.length > 1, window.innerWidth <= 900) : v); // a few strings name the open country (short form, full name)
    for (const n of document.querySelectorAll("[data-i18n]")) n.textContent = str(t[n.dataset.i18n]);
    for (const n of document.querySelectorAll("[data-i18n-placeholder]")) n.placeholder = t[n.dataset.i18nPlaceholder];
    for (const n of document.querySelectorAll("[data-i18n-aria]")) n.setAttribute("aria-label", str(t[n.dataset.i18nAria]));
    for (const n of document.querySelectorAll("[data-i18n-title]")) n.title = str(t[n.dataset.i18nTitle]);
    document.body.classList.toggle("lang-zh", zh());
    // dialogs get their real titles when they open; until then they carry generic ones, so no heading or button is empty
    applyJournalI18n();
    document.getElementById("trip-title").textContent = t.tripDialogGeneric;
    document.getElementById("j-title").textContent = t.jDialogGeneric;
    document.getElementById("ask-yes").textContent = t.yes;
    document.getElementById("ask-no").textContent = t.cancel;
    updateLegendFlags();
    updateFormFilter();
    if (basemap) basemap.setLanguage(zh());
    regionLayoutDone = false; // names changed length: place them again
    nameCountryLabels();
    for (const [id, g] of markerNodes) {
      const name = placeName(places.get(id));
      g.querySelector(".marker-label").textContent = name;
      g.setAttribute("aria-label", name);
    }
    for (const [type, { lab, text }] of legendItems) {
      text.textContent = t.types[type].label;
      lab.title = t.types[type].hint;
    }
    buildSearchIndex();
    renderFocusChip();
  }
  // "Skip to the panel": the address holds the atlas's own routes, so the link moves the focus itself
  document.querySelector(".skip-link").addEventListener("click", (e) => {
    e.preventDefault();
    setPanel(true);
    const panel = document.getElementById("panel");
    panel.tabIndex = -1;
    panel.focus();
  });
  const smallScreen = window.matchMedia("(max-width: 900px)"); // as in css/style.css: the panel lies under the map
  smallScreen.addEventListener("change", () => applyLanguage());
  document.getElementById("lang-toggle").addEventListener("click", () => {
    lang = zh() ? "en" : "zh";
    store.set("lang", lang);
    applyLanguage();
    renderCrumbs();
    applyView();
    rerender();
  });

  // ---------- view transform ----------
  const view = { k: 1, x: 0, y: 0 };
  // zoom levels that mean "the whole country", "a region", "a place" were tuned on the UK (about 10° across); for a
  // wider country they come that much earlier. zc is the zoom as if the current country were UK-sized.
  const UK_WIDTH = 10.4;
  const MARKERS_FROM = 4.4; // country-relative zoom from which a country's markers show (the UK about 320 px wide)
  const farCountries = new Map(); // country code -> its markers are hidden for now
  const farNameCountries = new Map(); // country code -> its region names are hidden for now
  // switched off in the legend (display), or its country still too small on screen (is-far; a search hit shows anyway)
  const markerOff = (g) => g.style.display === "none" || (g.classList.contains("is-far") && !g.classList.contains("is-hit"));
  // Regions wholly off screen are taken out of the drawing. With every country open the map holds some 3000 outlines,
  // and the browser otherwise works through all of them on every zoom and drag step, also the ones nowhere near the view.
  const regionCulled = new Map();
  function cullRegions() {
    const [w, hgt] = size(), M = 40;
    for (const [id, b] of regionBoxes) {
      const off = view.x + view.k * b[2] < -M || view.x + view.k * b[0] > w + M || view.y + view.k * b[3] < -M || view.y + view.k * b[1] > hgt + M;
      if (regionCulled.get(id) === off) continue;
      regionCulled.set(id, off);
      regionNodes.get(id).style.display = off ? "none" : "";
    }
  }
  function zCountry(z) { const b = cur().bounds; return z + Math.log2((b[2] - b[0]) / UK_WIDTH); }
  function applyView() {
    root.setAttribute("transform", `translate(${view.x},${view.y}) scale(${view.k})`);
    // zooming in, the painted regions turn into a thin wash so the streets underneath show through
    const z = Math.log2((view.k * W) / 512);
    // with street tiles: the SVG washes hand over to the basemap's (which follow the real coast)
    const tiles = !!(basemap && basemap.hasTiles());
    const landO = !tiles || z <= 5.8 ? 1 : Math.max(0, 1 - (z - 5.8) / 1.4);
    svg.style.setProperty("--land-o", landO.toFixed(3));
    svg.classList.toggle("is-detail", z >= 6.6);
    svg.classList.toggle("is-tiles", tiles && z >= 6.6);
    if (tiles && z >= 6.6 && pendingInner.length) fillInnerPaths(true); // needed now
    if (basemap) { const [bw, bh] = size(); basemap.sync(view, bw, bh); }
    // which level each country is at (see "levels of detail"): on the world page by the zoom alone; with a country
    // open, that country first and the ones around it a level further in
    const entered = state.world ? null : cur().code;
    const missing = [];
    let allFar = true, anyNames = false;
    for (const { cfg } of mounted.values()) {
      const rel = relZoom(cfg, z), want = wantLod(cfg, z, entered);
      if (want > 0 && !drawn.has(cfg.code) && inView(cfg.bounds)) { if (cfg.code === entered) ensureDrawn(cfg.code); else missing.push(cfg); }
      const o = drawn.has(cfg.code) ? want : 0;
      setLod(cfg, o);
      // Markers and region names come on once the regions are in, each country as soon as it is large enough to hold
      // them (a small country seen from a wide one's view would be a pile of markers). A book or author view shows
      // only its own places, so they all show, even when the book spans several countries and the view is a continent.
      const far = !state.book && !state.author && (o === 0 || rel < MARKERS_FROM);
      if (!far) allFar = false;
      const farNames = o === 0 || rel < 4; // region names likewise, a little earlier
      if (!farNames) anyNames = true;
      if (farNameCountries.get(cfg.code) !== farNames) {
        farNameCountries.set(cfg.code, farNames);
        for (const [id, t] of regionLabels) if (regionCountry.get(id) === cfg.code) t.classList.toggle("is-far", farNames);
      }
      if (farCountries.get(cfg.code) === far) continue;
      farCountries.set(cfg.code, far);
      for (const [id, g] of markerNodes) if (places.get(id).country === cfg.code) g.classList.toggle("is-far", far);
    }
    if (missing.length) queueDraws(missing);
    else if (z >= REGIONS_FROM - PREDRAW && !predrawJob) predrawJob = idle(predraw);
    cullRegions();
    for (const t of regionLabels.values()) {
      t.style.fontSize = (11.5 * (Number(t.dataset.scale) || 1)) / view.k + "px"; // small uppercase serif, as on a vintage map
      t.style.strokeWidth = 3 / view.k + "px"; // the halo must not grow with the map
    }
    // region names give way to place names once zoomed into a region
    const zoomedIn = state.region != null || view.k > 60;
    gLabels.style.display = zoomedIn || !anyNames ? "none" : ""; // no region names at country level
    gMarkers.style.display = allFar && !searchHitIds ? "none" : "";
    svg.classList.toggle("is-worldscale", allFar); // search hits stay on (CSS hides the rest)
    placeCountryLabels();
    spreadMarkers(zoomedIn);
    placeLabels(zoomedIn);
    placeUnitLabels(z);
    if (gLabels.style.display !== "none") scheduleRegionLayout();
    scheduleBlockers();
  }

  // Markers closer than NEAR px on screen (e.g. Baker Street and the Sherlock Holmes Museum, ~100 m apart)
  // are fanned out on a small circle so each one can be clicked. Only small clusters, and only when
  // zoomed into a region: at UK scale London is one dense knot and the region click is the way in.
  const NEAR = 16;
  function spreadMarkers(zoomedIn) {
    const s = 1 / view.k;
    const nodes = [...markerNodes.values()].filter((g) => !markerOff(g));
    for (const g of markerNodes.values()) { g.dataset.dx = 0; g.dataset.dy = 0; }
    if (zoomedIn) {
      const pos = nodes.map((g) => [view.x + view.k * Number(g.dataset.x), view.y + view.k * Number(g.dataset.y)]);
      const parent = nodes.map((_, i) => i);
      const find = (i) => (parent[i] === i ? i : (parent[i] = find(parent[i])));
      for (let i = 0; i < nodes.length; i++) {
        for (let j = i + 1; j < nodes.length; j++) {
          if (Math.hypot(pos[i][0] - pos[j][0], pos[i][1] - pos[j][1]) < NEAR) parent[find(i)] = find(j);
        }
      }
      const groups = new Map();
      nodes.forEach((_, i) => { const r = find(i); if (!groups.has(r)) groups.set(r, []); groups.get(r).push(i); });
      for (const members of groups.values()) {
        if (members.length < 2 || members.length > 4) continue;
        const cx = members.reduce((a, i) => a + pos[i][0], 0) / members.length;
        const cy = members.reduce((a, i) => a + pos[i][1], 0) / members.length;
        const radius = 9 + 2 * members.length;
        // keep each marker on the side it already lies on, so the fan-out reads as a nudge
        const start = Math.atan2(pos[members[0]][1] - cy, pos[members[0]][0] - cx);
        members.forEach((i, n) => {
          const a = start + (n * 2 * Math.PI) / members.length;
          nodes[i].dataset.dx = cx + radius * Math.cos(a) - pos[i][0];
          nodes[i].dataset.dy = cy + radius * Math.sin(a) - pos[i][1];
        });
      }
    }
    for (const g of markerNodes.values()) {
      g.setAttribute("transform", `translate(${g.dataset.x},${g.dataset.y}) scale(${s}) translate(${g.dataset.dx},${g.dataset.dy})`);
    }
  }

  // greedy label placement in screen space: the active place first, then places with
  // more excerpts; a label that would overlap one already placed is hidden
  function placeLabels(zoomedIn) {
    const placed = [];
    markerLabelBoxes = placed;
    // every visible marker (after the fan-out) is an obstacle for the names of the others
    const dots = [...markerNodes.values()].filter((g) => !markerOff(g)).map((g) => {
      const x = view.x + view.k * Number(g.dataset.x) + Number(g.dataset.dx || 0);
      const y = view.y + view.k * Number(g.dataset.y) + Number(g.dataset.dy || 0);
      return { g, box: [x - 7, y - 7, x + 7, y + 7] };
    });
    markerDotBoxes = dots.map((d) => d.box);
    // a flag is two obstacles: the cloth with the knob, and the thin staff below it (a name may sit beside the staff)
    const flags = dots.filter((d) => d.g.classList.contains("has-flag")).flatMap((d) => {
      const x = d.box[0] + 7, y = d.box[1] + 7;
      return [[x + 2, y - 27, x + 24, y - 14], [x + 2, y - 14, x + 5, y - 1]];
    });
    markerDotBoxes.push(...flags);
    const order = [...markerNodes.values()].sort((a, b) => score(b) - score(a));
    const chrome = chromeBoxes(); // title block (with breadcrumbs), legend, buttons, compass, credits
    const charW = zh() ? 13 : 7.2;
    for (const g of order) {
      const label = g.querySelector(".marker-label");
      const visible = !markerOff(g);
      const faded = searchHitIds && !g.classList.contains("is-hit"); // while searching, only results are named
      const named = zoomedIn || g.classList.contains("is-active") || g.classList.contains("is-focus") || g.classList.contains("is-pointed") || (mapFocus && mapFocus.has(g.dataset.id));
      if (!visible || faded || !named) { label.style.display = "none"; continue; }
      const sx = view.x + view.k * Number(g.dataset.x) + Number(g.dataset.dx || 0);
      const sy = view.y + view.k * Number(g.dataset.y) + Number(g.dataset.dy || 0);
      const w = label.textContent.length * charW + 4;
      // a name may not cover another name or another place's marker: try right, left, above, below
      const spots = {
        right: { box: [sx + 8, sy - 10, sx + 12 + w, sy + 8], x: 10, y: 4, anchor: "start" },
        left: { box: [sx - 12 - w, sy - 10, sx - 8, sy + 8], x: -10, y: 4, anchor: "end" },
        above: { box: [sx - w / 2, sy - 26, sx + w / 2, sy - 8], x: 0, y: -12, anchor: "middle" },
        below: { box: [sx - w / 2, sy + 8, sx + w / 2, sy + 26], x: 0, y: 21, anchor: "middle" },
      };
      const free = (box) => !placed.some((b) => hit(box, b)) && !dots.some((d) => d.g !== g && hit(box, d.box)) && !chrome.some((c) => hit(box, c)) && !flags.some((f) => hit(box, f));
      let side = Object.keys(spots).find((k) => free(spots[k].box)) || null;
      // the selected or pointed place always keeps its name (it is placed first, so no other name is in the way):
      // if no side is free, use the one that covers the fewest markers and flags (its own flag included)
      if (!side && (g.classList.contains("is-active") || g.classList.contains("is-pointed") || g.classList.contains("is-focus"))) {
        const cost = (k) => dots.filter((d) => d.g !== g && hit(spots[k].box, d.box)).length + flags.filter((f) => hit(spots[k].box, f)).length;
        side = Object.keys(spots).reduce((a, k) => (cost(k) < cost(a) ? k : a), "right");
      }
      label.style.display = side ? "" : "none";
      g.dataset.side = side || "";
      if (!side) continue;
      label.setAttribute("x", spots[side].x);
      label.setAttribute("y", spots[side].y);
      label.setAttribute("text-anchor", spots[side].anchor);
      placed.push(spots[side].box);
    }
  }
  const hit = (a, b) => a[0] < b[2] && a[2] > b[0] && a[1] < b[3] && a[3] > b[1];
  function score(g) {
    if (g.classList.contains("is-pointed")) return 3e6;
    if (g.classList.contains("is-focus")) return 2e6;
    if (g.classList.contains("is-active")) return 1e6;
    if (g.classList.contains("is-hit")) return 5e5 + (linesByPlace.get(g.dataset.id) || []).length;
    return (linesByPlace.get(g.dataset.id) || []).length * 10 + (places.get(g.dataset.id).city ? 5 : 0);
  }
  // the map's size, measured once and again only when it changes: reading it after every zoom step forced the
  // browser to restyle thousands of outlines right then, which is what made zooming and dragging stutter
  let svgSize = null;
  function size() { if (!svgSize) { const r = svg.getBoundingClientRect(); svgSize = [r.width, r.height]; } return svgSize; }
  // a page opened in a hidden or zero-width pane has no map size to fit to: fit the view once there is one
  let hadSize = true;
  if (window.ResizeObserver) new ResizeObserver(() => {
    svgSize = null;
    const now = size()[0] > 0 && size()[1] > 0;
    if (now && !hadSize && started && !document.body.classList.contains("intro-running")) refitView();
    hadSize = now;
  }).observe(svg);
  window.addEventListener("resize", () => { svgSize = null; });
  // the reading panel covers the right side of the map; keep fitted content clear of it
  function panelOffset() {
    if (window.innerWidth <= 900 || document.body.classList.contains("intro-running") || !panelOpen) return 0;
    return reader.offsetWidth;
  }
  function boundsView(lonMin, latMin, lonMax, latMax, pad) {
    const [x0, y1] = project(lonMin, latMin);
    const [x1, y0] = project(lonMax, latMax);
    const [w0, hgt] = size();
    const w = w0 - panelOffset();
    const P = typeof pad === "number" ? { t: pad, r: pad, b: pad, l: pad } : pad; // a number, or insets per side
    const iw = Math.max(20, w - P.l - P.r), ih = Math.max(20, hgt - P.t - P.b); // never zero or less: a scale of 0 or NaN would stay in the view for good
    const k = Math.min(iw / (x1 - x0), ih / (y1 - y0));
    return { k, x: P.l + iw / 2 - k * (x0 + x1) / 2, y: P.t + ih / 2 - k * (y0 + y1) / 2 };
  }
  // room for the map furniture when fitting a set of places: title block (with the focus chip) at the
  // top left, legend at the bottom left, zoom buttons at the bottom right
  function chromeInsets() {
    const svgR = svg.getBoundingClientRect(), hgt = svgR.height;
    const tb = document.querySelector(".titleblock").getBoundingClientRect();
    const lg = document.querySelector(".legend").getBoundingClientRect();
    let t = Math.max(60, tb.bottom - svgR.top + 36), b = Math.max(40, lg.height ? svgR.bottom - lg.top + 24 : 40);
    if (t + b > hgt * 0.6) { const f = (hgt * 0.6) / (t + b); t *= f; b *= f; } // small windows: keep the map usable
    return { t, b, l: 50, r: 90 };
  }
  function fitBounds(lonMin, latMin, lonMax, latMax, pad, animate, dur) {
    tween(boundsView(lonMin, latMin, lonMax, latMax, pad), animate, dur);
  }
  let raf = null;
  function tween(target, animate, dur) {
    cancelAnimationFrame(raf);
    if (!animate || reduceMotion) { Object.assign(view, target); applyView(); return; }
    const from = { ...view }, t0 = performance.now();
    dur = dur || 650;
    // interpolate zoom on a log scale and the centre linearly, so the motion feels even
    const step = (now) => {
      const t = Math.min(1, (now - t0) / dur), e = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
      const k = Math.exp(Math.log(from.k) + (Math.log(target.k) - Math.log(from.k)) * e);
      const [w, hgt] = size();
      const cFrom = [(w / 2 - from.x) / from.k, (hgt / 2 - from.y) / from.k];
      const cTo = [(w / 2 - target.x) / target.k, (hgt / 2 - target.y) / target.k];
      const cx = cFrom[0] + (cTo[0] - cFrom[0]) * e, cy = cFrom[1] + (cTo[1] - cFrom[1]) * e;
      view.k = k; view.x = w / 2 - k * cx; view.y = hgt / 2 - k * cy;
      applyView();
      if (t < 1) raf = requestAnimationFrame(step);
    };
    raf = requestAnimationFrame(step);
  }
  function zoomBy(f, cx, cy) {
    const [w, hgt] = size();
    cx = cx == null ? w / 2 : cx; cy = cy == null ? hgt / 2 : cy;
    const k = Math.max(Math.min(1.5, worldView().k), Math.min(60000, view.k * f)); // a phone's world page is smaller than 1.5
    const r = k / view.k;
    view.x = cx - (cx - view.x) * r;
    view.y = cy - (cy - view.y) * r;
    view.k = k;
    if (coverOn) setCover(false);
    // zoomed in by hand on the world page: once the map reaches the region level, the country at the middle of the
    // view is the country being looked at
    const [vw, vh] = size(), [clon, clat] = unproject((vw / 2 - view.x) / k, (vh / 2 - view.y) / k);
    // the country whose box holds the middle of the view, or failing that the nearest one within half a view
    const reach = (vw / k / W) * 180, off = (c) => Math.max(c.bounds[0] - clon, clon - c.bounds[2], c.bounds[1] - clat, clat - c.bounds[3], 0);
    const under = state.world && [...mounted.values()].map((m) => m.cfg).filter((c) => off(c) <= reach).sort((a, b) => off(a) - off(b))[0];
    if (under && Math.log2((k * W) / 512) >= REGIONS_FROM) {
      state.world = false;
      state.country = under.code;
      renderCrumbs();
      renderIntroIfShown(); // the list under the intro: from the countries to the regions of this country
      if (!routing) history.replaceState(null, "", "#/" + cur().code);
    }
    applyView();
  }
  // A country that reaches the foot of the map (Antarctica) and is fitted by its width has room to spare above and below it:
  // centred, half of that room lay under the Pole as bare land. It is set down so that the last line is 56 px from the
  // foot of the window (on a phone, where the legend lies across the foot of the map, clear above the legend), and the room
  // goes to the sea north of it.
  function zoomCountry(cfg, animate, dur) {
    const v = boundsView(...cfg.bounds, 30);
    if (cfg.bounds[1] <= SOUTH) { const low = size()[1] - (window.innerWidth <= 900 ? chromeInsets().b : 56) - v.k * project(0, cfg.bounds[1])[1]; if (low > v.y) v.y = low; }
    tween(v, animate, dur);
  }
  const WORLD_BOUNDS = [-170, -58, 180, 78];
  // the world page: Natural Earth cuts Russia (and Fiji) at the 180° line, so the view is centred on 0° and
  // keeps WORLD_EDGE degrees inside ±180 on both sides; the cut edges stay off screen (12-05). If the window
  // is so tall that more than 360 - 2 * WORLD_EDGE degrees show, the map is simply centred on 0°.
  const WORLD_EDGE = 1.5;
  function worldView() {
    const v = boundsView(-180 + WORLD_EDGE, WORLD_BOUNDS[1], 180 - WORLD_EDGE, WORLD_BOUNDS[3], { t: 10, b: 10, l: 0, r: 0 });
    const w = size()[0] - panelOffset();
    v.x = w / 2 - v.k * project(0, 0)[0];
    return v;
  }
  function zoomRegion(rid, animate) {
    const b = regions.get(rid).bbox;
    fitBounds(b[0], b[1], b[2], b[3], 50, animate);
  }
  function zoomPlace(p, animate) {
    // London is dense: zoom closer there than elsewhere
    let d = SMALL.has(p.region) ? 0.09 : 0.5;
    // and closer still where a neighbour is very near, until it is about 60 px away so both names fit
    // (map-layers.md 3); never closer than about 300 m across
    const [px, py] = project(p.lon, p.lat);
    let near = Infinity;
    for (const q of places.values()) {
      if (q === p) continue;
      const [qx, qy] = project(q.lon, q.lat);
      near = Math.min(near, Math.hypot(qx - px, qy - py));
    }
    while (d > 0.004 && boundsView(p.lon - d, p.lat - d / 2, p.lon + d, p.lat + d / 2, 40).k * near < 60) d *= 0.75;
    fitBounds(p.lon - d, p.lat - d / 2, p.lon + d, p.lat + d / 2, 40, animate);
  }

  // drag + wheel
  // two fingers: pinch to zoom, about the point between them (12-15: the second finger used to pan the map)
  let drag = null, pinch = null;
  const fingers = new Map(); // pointerId -> [x, y]
  const between = () => { const [a, b] = [...fingers.values()]; return { d: Math.max(1, Math.hypot(a[0] - b[0], a[1] - b[1])), x: (a[0] + b[0]) / 2, y: (a[1] + b[1]) / 2 }; };
  svg.addEventListener("pointerdown", (e) => {
    if (e.button !== 0) return;
    autoFit = null; // the reader is moving the map: leave it where they put it
    if (fingers.size >= 2) return; // a third finger changes nothing
    fingers.set(e.pointerId, [e.clientX, e.clientY]);
    svg.setPointerCapture(e.pointerId);
    if (fingers.size === 2) { drag = null; pinch = between(); cancelAnimationFrame(raf); return; }
    drag = { x: e.clientX, y: e.clientY, vx: view.x, vy: view.y, moved: false };
  });
  svg.addEventListener("pointermove", (e) => {
    if (fingers.has(e.pointerId)) fingers.set(e.pointerId, [e.clientX, e.clientY]);
    if (pinch) {
      if (!fingers.has(e.pointerId)) return;
      const now = between(), r = svg.getBoundingClientRect();
      view.x += now.x - pinch.x; view.y += now.y - pinch.y;
      zoomBy(now.d / pinch.d, now.x - r.left, now.y - r.top);
      pinch = now;
      return;
    }
    if (!drag) return;
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.moved && Math.hypot(dx, dy) < 4) return;
    drag.moved = true;
    if (coverOn) setCover(false);
    svg.classList.add("is-dragging");
    view.x = drag.vx + dx; view.y = drag.vy + dy;
    applyView();
  });
  // a finger lifted; true when that ended (part of) a pinch
  function liftFinger(e) {
    fingers.delete(e.pointerId);
    if (!pinch) return false;
    pinch = null;
    const rest = [...fingers.values()][0]; // the finger still down goes on dragging, and is no click when it lifts
    drag = rest ? { x: rest[0], y: rest[1], vx: view.x, vy: view.y, moved: true } : null;
    return true;
  }
  svg.addEventListener("pointerup", (e) => {
    if (!fingers.has(e.pointerId) || liftFinger(e)) return;
    const wasDrag = drag && drag.moved;
    drag = null;
    svg.classList.remove("is-dragging");
    if (wasDrag) return;
    // a click: find what is under the pointer (pointer capture retargets the event to the svg)
    svg.releasePointerCapture(e.pointerId);
    handleMapClick(document.elementFromPoint(e.clientX, e.clientY), e.clientX, e.clientY);
  });
  svg.addEventListener("pointercancel", (e) => { // the browser took the gesture over: no click, nothing left dragging
    if (!fingers.has(e.pointerId) || liftFinger(e)) return;
    drag = null;
    svg.classList.remove("is-dragging");
  });
  svg.addEventListener("wheel", (e) => {
    e.preventDefault();
    autoFit = null;
    if (Math.abs(e.deltaX) >= 2 * Math.abs(e.deltaY)) return; // a sideways swipe moves the panel, not the zoom
    const r = svg.getBoundingClientRect();
    zoomBy(Math.exp(-e.deltaY * 0.0015), e.clientX - r.left, e.clientY - r.top);
  }, { passive: false });
  document.getElementById("zoom-in").addEventListener("click", () => zoomBy(1.6));
  document.getElementById("zoom-out").addEventListener("click", () => zoomBy(1 / 1.6));
  document.getElementById("zoom-uk").addEventListener("click", () => { forget(); goCountry(cur().code, true); }); // like the country breadcrumb

  function countryName(node) { return zh() ? node.dataset.nameZh : node.dataset.name; }
  // An open country only a few pixels across on screen (Hawaii on the world page, 12-05) is hard to hit: a click or
  // hover on the sea within HIT_NEAR px of it counts as on it. Only countries whose whole outline is that small on
  // screen; the boxes are measured once per view.
  const HIT_NEAR = 10, HIT_SMALL = 40;
  let smallBoxes = null, smallKey = "";
  function nearSmallCountry(cx, cy) {
    const key = view.x + "," + view.y + "," + view.k + "," + innerWidth + "," + innerHeight;
    if (!smallBoxes || smallKey !== key) {
      smallKey = key; smallBoxes = [];
      for (const [iso, node] of worldNodes) {
        if (!OPEN_BY_ISO.has(iso)) continue;
        const r = node.getBoundingClientRect();
        if (r.width && r.width * r.height < HIT_SMALL * HIT_SMALL) smallBoxes.push([r, node]);
      }
    }
    let best = null, bd = HIT_NEAR;
    for (const [r, node] of smallBoxes) {
      const d = Math.hypot(Math.max(r.left - cx, 0, cx - r.right), Math.max(r.top - cy, 0, cy - r.bottom));
      if (d <= bd) { bd = d; best = node; }
    }
    return best;
  }
  const onSomething = (t) => !!(t && t.closest && t.closest(".marker, .region, .country"));
  function handleMapClick(target, cx, cy) {
    if (!target) return;
    if (cx !== undefined && !onSomething(target)) target = nearSmallCountry(cx, cy) || target;
    const marker = target.closest(".marker");
    // at world scale the country is a few pixels wide: any click on it opens the country, not one region
    if ((marker || target.closest(".region")) && zCountry(Math.log2((view.k * W) / 512)) < 4) {
      const rid = marker ? places.get(marker.dataset.id).region : target.closest(".region").dataset.id;
      return goCountry(regionCountry.get(rid), true);
    }
    if (marker && marker.dataset.id) { remember(); return openPlace(marker.dataset.id, true); }
    const region = target.closest(".region");
    if (region) { remember(); return openRegion(region.dataset.id, true); }
    if (target.classList.contains("country")) {
      const other = OPEN_BY_ISO.get(target.dataset.iso);
      if (other && mounted.has(other.code)) return goCountry(other.code, true);
      if (other) { // an open country not yet on the map: load it, then go there
        showTip(T().countryOpening(countryName(target)), lastPointer);
        ensureCountry(other.code).then(() => { hideTip(); goCountry(other.code, true); }, () => { hideTip(); loadFailed(other.code); });
        return;
      }
      showTip(T().countrySoon(countryName(target)), lastPointer);
    }
  }

  // hover tooltip
  let lastPointer = [0, 0];
  svg.addEventListener("mousemove", (e) => {
    const r = svg.getBoundingClientRect();
    lastPointer = [e.clientX - r.left, e.clientY - r.top];
    if (drag) return hideTip();
    let t = e.target;
    const near = !onSomething(t) && nearSmallCountry(e.clientX, e.clientY);
    svg.classList.toggle("is-near", !!near);
    if (near) t = near;
    const marker = t.closest(".marker");
    const region = t.closest(".region");
    for (const g of regionNodes.values()) g.classList.toggle("is-hover", g === region && !marker);
    if (basemap) basemap.setHighlight(region && !marker ? region.dataset.id : null, state.region);
    if (marker && marker.dataset.id) {
      const p = places.get(marker.dataset.id);
      const n = (linesByPlace.get(p.id) || []).length;
      showTip((n ? T().tipWithCount(placeName(p), n) : T().tipWithType(placeName(p), typeLabel(p.place_type))) + (me.visited.has(p.id) ? T().tipBeen : "") + (me.itinerary.some((x) => x.place_id === p.id) ? T().tipTrip : "") + (me.wishlist.has(p.id) ? T().tipWish : ""), lastPointer);
    } else if (region) {
      const r0 = regions.get(region.dataset.id);
      showTip(zh() ? `${r0.name_zh} ${r0.name}` : r0.name, lastPointer);
    } else if (t.classList.contains("country")) {
      showTip(countryName(t) + (OPEN_BY_ISO.has(t.dataset.iso) ? "" : T().tipSoon), lastPointer);
    } else hideTip();
  });
  svg.addEventListener("mouseleave", hideTip);
  svg.addEventListener("keydown", (e) => {
    const m = e.target.closest && e.target.closest(".marker");
    if (m && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); remember(); openPlace(m.dataset.id, true); }
  });
  function showTip(text, [x, y]) {
    tooltip.textContent = text;
    tooltip.hidden = false;
    tooltip.style.left = x + 14 + "px";
    tooltip.style.top = y + 14 + "px";
  }
  function hideTip() { tooltip.hidden = true; }
  // a short message over the page (a country that could not be loaded); it goes by itself
  const noticeBox = document.getElementById("notice");
  let noticeTimer = null;
  function notice(text) {
    noticeBox.textContent = text;
    noticeBox.hidden = false;
    clearTimeout(noticeTimer);
    noticeTimer = setTimeout(() => { noticeBox.hidden = true; }, 7000);
  }
  function loadFailed(code) { notice(T().countryFailed(countryLabel(COUNTRIES.find((c) => c.code === code)))); }

  // ---------- app state ----------
  const state = { country: null, region: null, place: null, book: null, author: null, tab: "map", world: false };

  // ---------- world page, cover title and the sliding panel ----------
  // The home page is the whole world, full-bleed, with the title in the middle (the opening
  // animation's last frame). The panel stays tucked away until the reader asks for it: the tab on
  // the right edge, a two-finger swipe, or clicking the UK, a region, a marker or a search result.
  let panelOpen = false, coverOn = false;
  function setPanel(open) {
    if (panelOpen === open) return;
    panelOpen = open;
    dropChrome();
    setTimeout(() => {                                             // after the slide
      dropChrome(); regionLayoutDone = false; if (gLabels.style.display !== "none") scheduleRegionLayout();
      // the cover title sits in the middle of the map, so it has moved with the panel: the country names are set
      // out again around where it is now (12-08: names lay under the title once the panel closed after the tour)
      if (coverOn) placeCountryLabels();
    }, 500);
    // and once more when the title itself has stopped (a busy page can start its slide late)
    const cover = document.querySelector(".cover");
    if (cover && !cover.dataset.watched) {
      cover.dataset.watched = "1";
      cover.addEventListener("transitionend", (e) => { if (e.target === cover && e.propertyName === "right" && coverOn) { coverCache = null; placeCountryLabels(); } });
    }
    document.body.classList.toggle("panel-closed", !open);
    document.getElementById("panel-open").setAttribute("aria-expanded", String(open));
    regionLayoutDone = false; // the free space for region names changed
    if (gLabels.style.display !== "none") scheduleRegionLayout();
  }
  function setCover(on) {
    coverOn = on;
    coverCache = null;
    document.body.classList.toggle("is-cover", on);
  }
  function showMapTab() {
    if (state.tab === "map") return;
    state.tab = "map";
    for (const b of document.querySelectorAll(".tab")) b.classList.toggle("is-active", b.dataset.view === "map");
  }
  function goWorld(animate) {
    state.world = true;
    showMapTab();
    setPanel(false);
    setCover(true);
    select({ region: null, place: null });
    tween(worldView(), animate);
    renderIntro();
  }
  function goCountry(code, animate) {
    const cfg = COUNTRIES.find((c) => c.code === code) || cur();
    state.world = false;
    setCover(false);
    setPanel(true);
    showMapTab();
    select({ country: cfg.code, region: null, place: null });
    zoomCountry(cfg, animate);
    renderIntro();
  }
  // anything that opens content brings the panel out and ends the world page
  function leaveWorld() {
    state.world = false;
    setCover(false);
    setPanel(true);
  }
  function select(next) {
    Object.assign(state, { book: null, author: null }, next);
    // the country the view belongs to, for the breadcrumb and the ⤢ button
    if (state.region) state.country = regionCountry.get(state.region) || state.country;
    else if (state.place && places.get(state.place)) state.country = places.get(state.place).country || state.country;
    else if (state.book || state.author) { const ps = state.book ? bookPlaces(state.book) : authorPlaces(state.author); if (ps[0]) state.country = ps[0].country || state.country; }
    showAllPlaces = false; // every new book or author starts with only its own places on the map
    if (state.region) ensureDrawn(regionCountry.get(state.region));
    for (const [id, g] of regionNodes) g.classList.toggle("is-active", id === state.region);
    if (basemap) basemap.setHighlight(null, state.region);
    for (const [id, g] of markerNodes) g.classList.toggle("is-active", id === state.place);
    updateMarkers();
    renderCrumbs();
    applyView();
    syncRoute();
  }

  // ---------- URL routes (spec F5): #/region/TLI · #/place/baker-street · #/book/persuasion · #/travel · #/reading ----------
  const ROUTE_RE = /^#\/([a-z]{2}|region|place|book|author|travel|reading)(?:\/([\w-]+))?$/; // two letters = a country code
  function currentRoute() {
    if (state.tab === "travel") return "#/travel";
    if (state.tab === "reading") return "#/reading";
    if (state.book) return "#/book/" + state.book;
    if (state.author) return "#/author/" + state.author;
    if (state.place) return "#/place/" + state.place;
    if (state.region) return "#/region/" + state.region;
    return state.world ? "" : "#/" + cur().code; // "" is the world page
  }
  let routing = false, freshTrail = false;
  // the signed-in reader's last view is one of their records (store.js): noted as they move about, read at sign-in
  let whereReady = false; // false from sign-in until their records have arrived, so the page they signed in on does not replace it
  function noteWhere() { if (whereReady && CLOUD && CLOUD.gated && CLOUD.user()) RS.where.set(currentRoute()); }
  function syncRoute() {
    if (routing) return;
    noteWhere();
    const next = currentRoute();
    if ((location.hash || "") === next) { freshTrail = false; return; }
    // each history entry notes the view it was opened from, so the panel's back link can use the browser's Back
    // (or, after a breadcrumb, a tab or ⤢, that it starts a fresh trail)
    const from = freshTrail ? { fresh: true } : { from: location.hash || "" };
    freshTrail = false;
    if (next) history.pushState(from, "", next);
    else history.pushState(from, "", location.pathname + location.search);
  }
  const has = (kind, id) => (kind === "region" ? regions : kind === "place" ? places : kind === "book" ? books : authors).has(id);
  // true when found, false when no country has it, or the code of the country that has it and could not be loaded
  async function loadUntilFound(kind, id) {
    // data/index.js says which countries hold the id: load just those (the one with the record first, then the
    // others with its places and lines). Without the index, or for an id it does not list, look through them all.
    const idx = LOADER.index ? await LOADER.index() : null;
    const codes = idx && idx[kind] && idx[kind].get(id);
    if (codes) {
      for (const code of codes) {
        if (!mounted.has(code) && OPEN.some((c) => c.code === code)) { try { await ensureCountry(code); } catch (e) { /* shown without that country */ } }
      }
      if (has(kind, id)) return true;
      const failed = codes.find((code) => !mounted.has(code));
      if (failed) return failed;
    }
    for (const c of OPEN) {
      if (mounted.has(c.code)) continue;
      try { await ensureCountry(c.code); } catch (e) { continue; }
      if (has(kind, id)) {
        // a book list shared by several countries (South America) arrives with the first of them, but the book's
        // places and lines may be in any of the others: load every country that shares the list before showing it
        if (kind === "book" || kind === "author") {
          const shared = (c.data || []).filter((f) => !f.startsWith(`data/${c.code}/`));
          for (const o of OPEN) {
            if (mounted.has(o.code) || !(o.data || []).some((f) => shared.includes(f))) continue;
            try { await ensureCountry(o.code); } catch (e) { /* shown without that country */ }
          }
        }
        return true;
      }
    }
    return has(kind, id);
  }
  function applyRoute(hash, animate) {
    const m = ROUTE_RE.exec(hash || "");
    routing = true;
    try {
      if (!m) { goWorld(animate); return true; }
      const [, kind, id] = m;
      if (kind.length === 2) { // a country
        const cfg = OPEN.find((c) => c.code === kind);
        if (!cfg) return false;
        if (mounted.has(kind)) goCountry(kind, animate);
        else ensureCountry(kind).then(() => goCountry(kind, animate), () => { routing = true; goWorld(animate); routing = false; loadFailed(kind); });
      }
      else if (!["travel", "reading"].includes(kind) && !has(kind, id)) {
        // an id from a country not loaded yet: load the open countries until one has it, then come back here
        if (!OPEN.some((c) => !mounted.has(c.code))) return false;
        loadUntilFound(kind, id).then((found) => {
          if (found === true) applyRoute(hash, animate);
          else if (found) { routing = true; goWorld(animate); routing = false; loadFailed(found); } // the address stays, so a reload tries again
          else { history.replaceState(null, "", location.pathname + location.search); routing = true; goWorld(animate); routing = false; }
        });
      }
      else if (kind === "region" && regions.has(id)) openRegion(id, animate);
      else if (kind === "place" && places.has(id)) openPlace(id, animate);
      else if (kind === "book" && books.has(id)) openBook(id);
      else if (kind === "author" && authors.has(id)) openAuthor(id);
      else if (kind === "travel" || kind === "reading") setTab(kind);
      else return false;
      return true;
    } finally {
      routing = false;
    }
  }
  window.addEventListener("popstate", () => {
    // the browser's Back button and the panel's back link share one trail
    const top = trail[trail.length - 1];
    const back = top && top.route === (location.hash || "");
    if (back) trail.pop(); // before the view renders, so its back link already shows the step before
    // Forward (or a jump in the history list): the back link points to the view this entry was opened from
    const from = history.state && typeof history.state.from === "string" ? history.state.from : null;
    if (!back && from !== null && (!trail.length || trail[trail.length - 1].route !== from)) {
      trail.push({ route: from, scroll: 0 });
      if (trail.length > 30) trail.shift();
    }
    applyRoute(location.hash, true);
    noteWhere();
    if (back) { restoreScroll(top.scroll); rerender(); }
  });

  // ---------- back link (panel trail) ----------
  // every move to another view remembers the view being left; "‹ <name>" at the top of the panel returns
  // to it with its map focus and scroll position. Breadcrumbs and the top tabs start a fresh trail.
  const trail = [];
  // on a narrow screen the panel lies under the map and the whole page scrolls, not the panel
  const narrow = () => window.innerWidth <= 900;
  const scrollNow = () => (narrow() ? window.scrollY : reader.scrollTop);
  const scrollBackTo = (y) => { if (narrow()) window.scrollTo(0, y); else reader.scrollTop = y; };
  function remember() {
    const route = currentRoute();
    const top = trail[trail.length - 1];
    if (top && top.route === route) { top.scroll = scrollNow(); return; }
    trail.push({ route, scroll: scrollNow() });
    if (trail.length > 30) trail.shift();
  }
  function forget() { trail.length = 0; freshTrail = true; }
  // clicking the view already on screen (its own marker, the region you are in) remembers that same view: drop it
  function prune() {
    const here = currentRoute();
    while (trail.length && trail[trail.length - 1].route === here) trail.pop();
  }
  function labelFor(route) {
    const t = T(), m = ROUTE_RE.exec(route || "");
    if (!m) return t.worldTitle;
    const [, kind, id] = m;
    if (kind === "travel") return t.tabTravel;
    if (kind === "reading") return t.tabReading;
    if (kind === "book" && books.has(id)) return bookTitle(books.get(id));
    if (kind === "author" && authors.has(id)) return authorName(authors.get(id));
    if (kind === "place" && places.has(id)) return placeName(places.get(id));
    if (kind === "region" && regions.has(id)) return regionName(regions.get(id));
    return countryLabel();
  }
  function restoreScroll(y) { requestAnimationFrame(() => requestAnimationFrame(() => scrollBackTo(y))); }
  function goBack() {
    prune();
    const top = trail[trail.length - 1];
    if (!top) return;
    // the page we came from is the previous history entry: use the browser's Back, so both back buttons are one
    // (popstate below pops the trail and restores the view and scroll), and Forward keeps working
    if (history.state && history.state.from === top.route) return history.back();
    const x = trail.pop();
    if (!applyRoute(x.route, true)) return;
    if (state.tab !== "map" && !/^#\/(travel|reading)$/.test(x.route)) setTab("map");
    syncRoute();
    rerender();
    restoreScroll(x.scroll);
  }
  // a country's own page has the world above it: its link is always there, whatever the way in (it does what the
  // breadcrumb's "World" does), where the other pages show the way back to the page before
  function upLink() {
    if (state.world || state.tab !== "map" || state.region || state.place || state.book || state.author) return null;
    const b = document.createElement("button"), name = T().worldTitle;
    b.className = "back-link";
    b.dataset.up = "world";
    b.innerHTML = `<span aria-hidden="true">‹</span> ${esc(name)}`;
    b.setAttribute("aria-label", T().backTo(name));
    return b;
  }
  function backLink() {
    prune();
    const top = trail[trail.length - 1];
    if (!top) return null;
    const b = document.createElement("button");
    b.className = "back-link";
    b.dataset.back = "1";
    b.innerHTML = `<span aria-hidden="true">‹</span> ${esc(labelFor(top.route))}`;
    b.setAttribute("aria-label", T().backTo(labelFor(top.route)));
    return b;
  }
  // with a book or an author open, the map shows only its places (all four kinds); the chip can show all.
  // A search in progress overrides this so its results can be seen wherever they are (map-layers 3.3, 3.4)
  let showAllPlaces = false, mapFocus = null;
  function focusIds() {
    if (showAllPlaces || searchHitIds) return null;
    if (state.book) return new Set(bookPlaces(state.book).map((p) => p.id));
    if (state.author) return new Set(authorPlaces(state.author).map((p) => p.id));
    return null;
  }
  function updateMarkers() {
    mapFocus = focusIds();
    for (const [id, g] of markerNodes) {
      const p = places.get(id);
      // an open book or author shows its own places whatever forms are switched on
      g.style.display = filters.has(p.place_type) && (mapFocus ? mapFocus.has(id) : formShown(p)) ? "" : "none";
    }
    renderFocusChip();
    const zoomedIn = state.region != null || view.k > 60;
    spreadMarkers(zoomedIn);
    placeLabels(zoomedIn);
    placeUnitLabels(Math.log2((view.k * W) / 512));
    scheduleBlockers();
  }
  // the region the map is showing: the selected one, or, on a book page, the one region all its places share
  function titleRegion() {
    if (state.region) return state.region;
    if (!state.book && !state.author) return null;
    const rs = new Set((state.book ? bookPlaces(state.book) : authorPlaces(state.author)).map((p) => p.region));
    return rs.size === 1 ? [...rs][0] : null;
  }
  function renderCrumbs() {
    dropChrome(); // the title block may change size
    const t = T();
    // on the world page the title already says "The World": the line under it describes the atlas
    // instead of repeating it (as on cartogram.earth); breadcrumbs start once you zoom in
    const parts = state.world ? [`<span class="crumb-sub">${t.worldSub}</span>`] : [`<button data-go="world">${t.crumbWorld}</button>`, `<button data-go="uk">${esc(countryLabel())}</button>`];
    // a place that bears its region's name (London in London, Vienna in Vienna): the region's crumb says what it is, in
    // brackets, so the trail does not read "London › London" (12-24)
    const twin = state.region && state.place && regionName(regions.get(state.region)) === placeName(places.get(state.place)), term = twin && (mounted.get(regionCountry.get(state.region)) || {}).cfg;
    if (state.region) parts.push(`<button data-go="region">${esc(regionName(regions.get(state.region)))}${term && term.region_term ? (zh() ? `（${esc(term.region_term.zh)}）` : ` (${esc(term.region_term.en)})`) : ""}</button>`);
    if (state.place) parts.push(`<span>${esc(placeName(places.get(state.place)))}</span>`);
    if (state.book) parts.push(`<span>${esc(bookTitle(books.get(state.book)))}</span>`);
    if (state.author) parts.push(`<span>${esc(authorName(authors.get(state.author)))}</span>`);
    crumbs.innerHTML = parts.join('<span class="sep">›</span>');
    // the map title names the area on screen, like an atlas plate
    mapTitle.textContent = state.world ? t.worldTitle : titleRegion() ? regionName(regions.get(titleRegion())) : countryLabel();
  }
  crumbs.addEventListener("click", (e) => {
    const go = e.target.dataset && e.target.dataset.go;
    if (go) forget();
    if (go === "world") goWorld(true);
    if (go === "uk") goCountry(cur().code, true);
    if (go === "region") openRegion(state.region, true);
  });

  // ---------- reading panel ----------
  function setTab(tab) {
    state.tab = tab;
    if (tab !== "map") setPanel(true);
    for (const b of document.querySelectorAll(".tab")) b.classList.toggle("is-active", b.dataset.view === tab);
    rerender();
    syncRoute();
  }
  // ---------- account gate (js/cloud.js) ----------
  // Looking is free; keeping something (a flag, a trip, a shelf mark, a note, a diary entry) asks the reader to sign
  // in first. After signing in, the control they had pressed is pressed for them. Opened as a local file the app has
  // no account and everything stays in this browser, as before. On the site the records are the signed-in reader's:
  // store.js keeps them apart per reader and cloud.js keeps them with the account.
  const CLOUD = window.RA_CLOUD;
  const locked = () => !!(CLOUD && CLOUD.gated && !CLOUD.user());
  function needSignIn(el) {
    if (!locked()) return false;
    const sel = el.tagName.toLowerCase() + [...el.attributes].filter((a) => a.name.startsWith("data-")).map((a) => `[${a.name}="${a.value.replace(/["\\]/g, "\\$&")}"]`).join("");
    CLOUD.require(el.dataset.note ? T().notesLabel : el.textContent.trim(), () => {
      // their records are on the page now: a control that is already on (the place was in their wishlist all along) is left alone
      const n = document.querySelector(sel);
      if (n && !n.classList.contains("is-on")) n.dataset.note ? n.focus() : n.click();
    });
    return true;
  }
  document.addEventListener("focusin", (e) => { if (e.target.dataset && e.target.dataset.note && needSignIn(e.target)) e.target.blur(); });
  // another reader signed in or out, or their records arrived from the account: redraw the flags, the markers and the panel.
  // Signing out also puts the atlas back at the start (the world, no place or book open, no trail), so whoever uses
  // this browser next does not begin on the page the last reader left open.
  let signedIn = !!(CLOUD && CLOUD.user()), accountWaiting = false;
  if (CLOUD) CLOUD.onChange((u) => {
    const left = signedIn && !u;
    if (signedIn !== !!u) whereReady = false;
    signedIn = !!u;
    if (!started) return;
    // while the opening animation plays, redrawing every flag and marker held the page up for a third of a second,
    // right as the map unfolded (12-06); the page is drawn when the animation hands over, so do it then
    if (document.body.classList.contains("intro-running") && !left) { accountWaiting = true; return; }
    syncFlags(); updateMarkers();
    if (left) { forget(); goWorld(true); } else redrawPanel();
  });
  // A reader has signed in and their records are here.
  // - An account that has been here before goes back to the view it had open last (on this or another device). If
  //   they signed in by pressing a control, that is done first; a control that opens something (the trip dialog, a
  //   note) keeps them where they are.
  // - An account that is new stays where it is, so the control they pressed is pressed on the page they chose.
  if (CLOUD) CLOUD.onArrive(({ fresh, then }) => {
    const last = RS.where.get();
    if (then) then();
    if (fresh && started) {
      const busy = !!document.querySelector("dialog[open]") || /^(TEXTAREA|INPUT)$/.test((document.activeElement || {}).tagName || "");
      if (last !== null && last !== currentRoute() && !busy) {
        forget();
        history.pushState({ fresh: true }, "", last || location.pathname + location.search);
        if (!applyRoute(last, true)) { history.replaceState(null, "", location.pathname + location.search); routing = true; goWorld(true); routing = false; }
      }
    }
    whereReady = true;
    if (fresh) noteWhere();
  });
  function rerender() {
    if (state.tab === "travel") renderTravel();
    else if (state.tab === "reading") renderReading();
    else if (state.book) renderBook(state.book);
    else if (state.author) renderAuthor(state.author);
    else if (state.place) renderPlace(state.place);
    else if (state.region) renderRegion(state.region);
    else renderIntro();
  }
  document.querySelector(".tabs").addEventListener("click", (e) => {
    const b = e.target.closest(".tab");
    if (b) { forget(); setTab(b.dataset.view); }
  });

  // the same control on a page drawn anew: by its id, or by its data attributes
  function controlKey(n) {
    if (n.id) return "#" + CSS.escape(n.id);
    const at = [...n.attributes].filter((a) => a.name.startsWith("data-"));
    return at.length ? n.tagName.toLowerCase() + at.map((a) => `[${a.name}="${CSS.escape(a.value)}"]`).join("") : null;
  }
  // a list's "n more" button: the rest of the list, just above it, open or shut
  function setMore(btn, open) {
    btn.previousElementSibling.hidden = !open; btn.setAttribute("aria-expanded", String(open)); btn.textContent = open ? btn.dataset.less : btn.dataset.more;
  }
  function show(fragment, keepScroll) {
    // the same page drawn again: the lists the reader has opened stay open (12-31: they shut whenever a country arrived)
    const lists = () => [...reader.querySelectorAll("[data-gz-toggle]")], opened = keepScroll ? lists().map((b) => b.getAttribute("aria-expanded") === "true") : [];
    const top = scrollNow(), small = narrow(), start = small ? reader.getBoundingClientRect().top + window.scrollY : 0;
    // the control that had the focus goes with the old page: its successor takes it over (a note box with its
    // cursor), or on another page the heading does, so that the keyboard goes on from here and not from the page's top
    const act = document.activeElement, had = act && act !== reader && reader.contains(act) ? act : null;
    const key = had && controlKey(had), caret = had && had.tagName === "TEXTAREA" ? [had.selectionStart, had.selectionEnd, had.scrollTop] : null;
    panelOwed = false;
    reader.replaceChildren(fragment);
    if (opened.includes(true)) { const now = lists(); if (now.length === opened.length) now.forEach((b, i) => { if (opened[i]) setMore(b, true); }); }
    if (window.RA_SHELF) RA_SHELF.fit(reader);
    if (window.RA_BOOKOPEN) RA_BOOKOPEN.hideSpine(reader);
    const back = upLink() || backLink();
    if (back) reader.prepend(back);
    if (had) {
      const same = key && reader.querySelector(key), to = same || reader.querySelector("h2") || reader;
      if (!same) to.tabIndex = -1;
      to.focus({ preventScroll: true });
      if (same && caret) { same.setSelectionRange(caret[0], caret[1]); same.scrollTop = caret[2]; }
    }
    if (keepScroll) scrollBackTo(top);
    else if (!small) reader.scrollTop = 0;
    else if (top > start) window.scrollTo(0, start); // tapped far down a list: the new page is read from its top
  }
  // Redrawing that the reader did not ask for (a country arrived, records came from the account) waits while they
  // write a note: a new text box in the middle of a word breaks off what an input method is composing. It is done
  // when they leave the box. Only when the note itself changed elsewhere is the box brought up to date at once.
  let panelOwed = false;
  const noteBox = () => { const a = document.activeElement; return a && a.dataset && a.dataset.note && reader.contains(a) ? a : null; };
  function redrawPanel() {
    const n = noteBox();
    if (n && n.value === (me.notes[n.dataset.note] || "")) { panelOwed = true; return; }
    refresh();
  }
  reader.addEventListener("focusout", (e) => {
    if (panelOwed && e.target.dataset && e.target.dataset.note) setTimeout(() => { if (panelOwed && !noteBox()) refresh(); }, 300); // after the click that took the focus
  });
  // the books of a set of places: the ones a place names, and the ones with a line at one of them
  function uniqueBookCount(ps) {
    return new Set(ps.flatMap((p) => [...(p.book_ids || []), ...(linesByPlace.get(p.id) || []).map((l) => l.book_id)]).filter(bookOn)).size;
  }
  // a place's lines of the forms switched on (all of them while nothing is switched off)
  function shownLines(p) {
    const ls = linesByPlace.get(p.id) || [];
    return filtering() ? ls.filter((l) => bookOn(l.book_id)) : ls;
  }
  function uniqueLineCount(ps) {
    return new Set(ps.flatMap((p) => shownLines(p).map((l) => l.id))).size;
  }

  // which nation each ITL1 region belongs to (eyebrow on the region cards)
  // the kicker above a region's name: the country's own grouping if its config has one (England / Wales / …)
  function regionKicker(r) {
    const cfg = COUNTRIES.find((c) => c.code === regionCountry.get(r.id));
    const g = cfg && cfg.groups && cfg.groups[r.id];
    return g ? (T().nations[g] || g) : "";
  }
  // a country's flag as a small picture after its name (images/flags: country-flag-icons, MIT)
  function flagImg(code) { return `<img class="flag" src="images/flags/${code}.svg" alt="" width="21" height="14" loading="lazy" decoding="async">`; }
  // A country's literary portrait (data/portraits.js): its four writers and its signature book, each a link that opens
  // the writer's or the book's own page, and what its literature is known for, on a sheet of parchment in the country's own wash (over its emblem, when it has one). A country
  // without an entry has none.
  // a country's emblem is kept in its own file (data/emblems/<code>.js, tools/split_emblems.py) and fetched the first
  // time its page is shown; once it arrives it is painted into the portrait if that is still on the page
  const emblemLoads = new Map();
  function loadEmblem(code, v) {
    if ((window.RA_EMBLEMS || {})[code] || emblemLoads.has(code)) return;
    const s = document.createElement("script");
    s.src = `data/emblems/${code}.js?v=${encodeURIComponent(v)}`; s.async = true;
    s.onload = () => document.querySelectorAll(`svg.portrait-emblem[data-emblem="${code}"]`).forEach((g) => { g.innerHTML = (window.RA_EMBLEMS || {})[code] || ""; });
    s.onerror = () => emblemLoads.delete(code);
    emblemLoads.set(code, s); document.head.appendChild(s);
  }
  function introPortrait(t) {
    const c = cur(), p = (window.RA_PORTRAITS || {})[c.code];
    if (!mounted.has(c.code)) return "";
    if (!p) return introPortraitPlain(t, c);
    if (p.emblem) loadEmblem(c.code, p.emblem);
    // each name keeps its dot after it, so a line never starts with a dot
    const ws = (p.writers || []).map((name) => authors.get(slug(name))).filter(Boolean);
    const writers = ws.map((a, i) => `<span class="portrait-w"><button class="portrait-link" data-author="${a.id}">${esc(authorName(a))}</button>${i < ws.length - 1 ? `<span class="portrait-sep" aria-hidden="true">&nbsp;·</span>` : ""}</span>`).join(" ");
    const b = books.get(p.book);
    // every writer with a book on this country's map, counted as the count line counts its books
    const m = mounted.get(c.code);
    const all = new Set([...m.data.lines.map((l) => l.book_id), ...m.data.places.flatMap((x) => x.book_ids || [])].map((id) => books.get(id)).filter(Boolean).map((x) => slug(x.author))).size;
    return `<section class="portrait"${sheetWash(c) ? ` style="--portrait-wash: var(${sheetWash(c)})"` : ""}>
          <div class="portrait-sheet">${p.emblem ? `<svg class="portrait-emblem" viewBox="0 0 200 230" aria-hidden="true" data-emblem="${c.code}">${(window.RA_EMBLEMS || {})[c.code] || ""}</svg>` : ""}</div>
          <p class="eyebrow">${flagImg(c.code)}${t.portraitTitle}</p>
          <dl>
            ${writers ? `<div><dt>${t.portraitWriters}<span class="portrait-count">${t.portraitWritersAll(all)}</span></dt><dd>${writers}</dd></div>` : ""}
            ${b ? `<div><dt>${t.portraitBook}</dt><dd><button class="portrait-link portrait-book" data-book="${b.id}">${esc(p.title ? (zh() ? p.title.zh : p.title.en) : bookTitle(b))}</button></dd></div>` : ""}
            <div><dt>${t.portraitStyle}</dt><dd>${esc(zh() ? p.style.zh : p.style.en)}</dd></div>
          </dl>
        </section>`;
  }
  // A country or territory without a portrait in data/portraits.js (no writers and signature book chosen for it yet)
  // still gets the sheet on its page, so that every country's page is laid out alike (12-06): the same parchment and
  // landmark, and what the map itself says: the writers on its map (most excerpts first) and the book most quoted here.
  function introPortraitPlain(t, c) {
    const m = mounted.get(c.code), v = (window.RA_SHEET_EMBLEMS || {})[c.code];
    if (v) loadEmblem(c.code, v);
    const n = new Map();     // book id -> lines at this country's places
    for (const l of m.data.lines) n.set(l.book_id, (n.get(l.book_id) || 0) + 1);
    for (const x of m.data.places) for (const id of x.book_ids || []) if (!n.has(id)) n.set(id, 0);
    const bs = [...n.keys()].map((id) => books.get(id)).filter(Boolean).sort((a, b) => n.get(b.id) - n.get(a.id) || bookTitle(a).localeCompare(bookTitle(b)));
    if (!bs.length) return "";
    const seen = new Set(), ws = [];
    for (const b of bs) { const a = authors.get(slug(b.author)); if (a && !seen.has(a.id)) { seen.add(a.id); ws.push(a); } }
    const writers = ws.slice(0, 4).map((a, i, l) => `<span class="portrait-w"><button class="portrait-link" data-author="${a.id}">${esc(authorName(a))}</button>${i < l.length - 1 ? `<span class="portrait-sep" aria-hidden="true">&nbsp;·</span>` : ""}</span>`).join(" ");
    return `<section class="portrait"${sheetWash(c) ? ` style="--portrait-wash: var(${sheetWash(c)})"` : ""}>
          <div class="portrait-sheet">${v ? `<svg class="portrait-emblem" viewBox="0 0 200 230" aria-hidden="true" data-emblem="${c.code}">${(window.RA_EMBLEMS || {})[c.code] || ""}</svg>` : ""}</div>
          <p class="eyebrow">${flagImg(c.code)}${t.portraitTitle}</p>
          <dl>
            <div><dt>${t.portraitVisitors}<span class="portrait-count">${t.portraitWritersAll(ws.length)}</span></dt><dd>${writers}</dd></div>
            <div><dt>${t.portraitBookHere}</dt><dd><button class="portrait-link portrait-book" data-book="${bs[0].id}">${esc(bookTitle(bs[0]))}</button></dd></div>
          </dl>
        </section>`;
  }
  function renderIntro(keepScroll) {
    const t = T(), world = state.world;
    const shelf = Object.values(me.shelf);
    const read = shelf.filter((v) => v === "read").length, want = shelf.filter((v) => v === "want").length;
    // the world page: the count line, then the two cards; a country's page: the cards (compact) first, so that the
    // count line sits on top of the country's portrait
    // the world page (12-06): the "Getting started" card is gone. What the atlas holds is set as a sentence with its
    // figures picked out; then the reader's two cards; then every country as a small sheet (introCountries)
    // with some forms switched off: the counts for the rest, and the countries that have a book of them
    const w0 = window.RA_WORLD_STATS && Object.assign({}, statsOf(window.RA_WORLD_STATS), filtering() ? { countries: countryOrder().length } : null);
    const num = (n) => `<b>${Number(n).toLocaleString("en-US")}</b>`;
    const colophon = world && w0 ? `<p class="colophon">${t.introColophon(num(w0.books), num(w0.lines), num(w0.places), num(w0.countries))}</p>` : "";
    const sub = `<p class="sub">${(() => { const w = w0; if (state.world && w) return t.introWorld(w.countries, w.books, w.lines, w.places); const m = mounted.get(cur().code); if (!m) return ""; const f = filtering(), ls = f ? m.data.lines.filter((l) => bookOn(l.book_id)) : m.data.lines, ps = m.data.places.filter(formShown), ids = new Set([...ls.map((l) => l.book_id), ...ps.flatMap((p) => p.book_ids || [])]); return t.introSub(countryShort(), f ? [...ids].filter(bookOn).length : ids.size, ls.length, ps.length); })()}</p>`;
    // the world page (12-23): the reader's two ways in are a pair of bookplates (bookplates(), below); on a country's page they
    // are the same tickets made small and plain, side by side (miniPlates(), 12-24)
    const cards = world ? bookplates(t, read, want) : miniPlates(t);
    show(h(`
      <div class="intro">
        ${world ? `<h2>${t.introTitle}</h2>` : ""}
        ${world ? (colophon || sub) : cards}
        ${world ? cards : sub + introPortrait(t)}
        ${world ? introCountries(t) : introRegions(t)}
      </div>`), keepScroll === true);

  }
  // The list under the intro follows the map. On the world page: the open countries, the ones with most books
  // first (then most places, then most excerpts), counted when the site is built (data/countries.js "stats"), so the list is whole
  // before any country has loaded. Inside a country: that country's regions, ordered the same way (most books first, regions
  // with none last, then by name), counted from the places loaded for that country.
  // The open countries in the world page's order: most books first, then most places, then most excerpts, then by name.
  // Each one's sheet takes its wash from its place in that order, like a chessboard two to a row (yellowish, greenish;
  // the next row the other way round), and its page's sheet takes the same wash, so the two always match whatever
  // the order becomes (12-09). Worked out once per language (the names break ties), then looked up.
  let orderCache = null;
  function countryOrder() {
    const lang = zh() ? "zh" : "en";
    if (orderCache && orderCache.lang === lang) return orderCache.list;
    // with some forms switched off: counted for the rest, and only the countries that have a book of them
    const st = new Map(OPEN.filter((c) => c.stats).map((c) => [c, statsOf(c.stats)]));
    const list = [...st.keys()].filter((c) => !filtering() || st.get(c).books).sort((a, b) => st.get(b).books - st.get(a).books || st.get(b).places - st.get(a).places || st.get(b).lines - st.get(a).lines || countryLabel(a).localeCompare(countryLabel(b)));
    const wash = new Map(list.map((c, i) => [c.code, i % 4 === 0 || i % 4 === 3 ? "--wash-rose" : "--wash-aqua"]));
    orderCache = { lang, list, wash };
    return list;
  }
  function sheetWash(c) { countryOrder(); return orderCache.wash.get(c.code) || c.tint; }
  function introCountries(t) {
    const list = countryOrder();
    // each country is a small sheet of parchment in its own wash, two to a row: flag, name, books and places, with the
    // landmark from its literary portrait behind it. On these sheets the landmark is a small picture painted once from
    // the drawing (images/emblems/<code>.webp, tools/emblems/thumbs.py): two hundred filtered drawings on one page were
    // slow to fetch and slow to paint (12-06). The browser fetches each picture as its sheet nears the screen.
    const P0 = window.RA_PORTRAITS || {}, S0 = window.RA_SHEET_EMBLEMS || {};   // S0: a drawing for the sheet only, where there is no portrait yet (data/sheet-emblems.js)
    return `<h3 class="count-head">${t.introCountries}<span>${list.length}</span></h3>
        <ul class="country-sheets">${list.map((c) => { const v = (P0[c.code] && P0[c.code].emblem) || S0[c.code]; return `<li><button class="country-sheet" data-country="${c.code}"${v ? ` data-emblem-v="${esc(v)}"` : ""}${sheetWash(c) ? ` style="--portrait-wash: var(${sheetWash(c)})"` : ""}>
            <span class="portrait-sheet">${v ? `<img class="cs-emblem" src="images/emblems/${c.code}.webp?v=${encodeURIComponent(v)}" alt="" width="145" height="128" loading="lazy" decoding="async">` : ""}</span>
            <span class="cs-flag">${flagImg(c.code)}</span><span class="cs-name">${esc(countryLabel(c))}</span>${t.countryCounts(statsOf(c.stats).books, statsOf(c.stats).places).split(" · ").map((x) => `<span class="cs-n">${x}</span>`).join("")}</button></li>`; }).join("")}</ul>`;
  }
  // ---------- a country's regions as a small map, and the reader's books there (12-24) ----------
  // The country's page used to end in a column of rounded boxes, one to a region. It is now a small map drawn from the same
  // outlines as the large one: every place the atlas has there as a faint dot, the places the reader has been to as red dots,
  // the regions they have been in washed; a leader runs from each region to its name, and under the name "been / places".
  // A click on a region or its name opens it, as the boxes did.
  //   Far-off parts: a region (or a group of them) that does not touch the rest and would shrink the rest if it shared its frame
  //   (Alaska, Hawaii, the Canaries, the Azores) is drawn in a small box of its own under the map, at its own scale.
  //   Many regions: names for at most 16 (10 when the country is wide and the names go above and below it): the ones the reader
  //   has been in first, then the ones with most places. The rest follow as an index in two columns, each still a button.
  const rmapGeoCache = new Map();
  function rmapGeo(m) {
    const code = m.cfg.code; if (rmapGeoCache.has(code)) return rmapGeoCache.get(code);
    const regs = m.geo.regions, raw = regs.reduce((b, r) => [Math.min(b[0], r.bbox[0]), Math.max(b[1], r.bbox[2])], [1e9, -1e9]);
    const wrap = raw[1] - raw[0] > 180, lon = (x) => (wrap && x < 0 ? x + 360 : x); // a country across the antimeridian: its far side joins on
    const box = new Map(regs.map((r) => { const whole = wrap && r.bbox[0] < 0 && r.bbox[2] > 0; return [r.id, whole ? [0, r.bbox[1], 360, r.bbox[3]] : [lon(r.bbox[0]), r.bbox[1], lon(r.bbox[2]), r.bbox[3]]]; }));
    if (wrap) for (const r of regs) { const b = box.get(r.id); if (b[2] - b[0] >= 359) { let lo = 1e9, hi = -1e9; for (const ring of r.outline) for (const p of ring) { const x = lon(p[0]); if (x < lo) lo = x; if (x > hi) hi = x; } b[0] = lo; b[2] = hi; } }
    const union = (rs) => rs.reduce((b, r) => { const x = box.get(r.id); return [Math.min(b[0], x[0]), Math.min(b[1], x[1]), Math.max(b[2], x[2]), Math.max(b[3], x[3])]; }, [1e9, 1e9, -1e9, -1e9]);
    const kOf = (b) => Math.cos(((b[1] + b[3]) / 2) * Math.PI / 180), area = (b) => (b[2] - b[0]) * kOf(b) * (b[3] - b[1]);
    const all = union(regs), k0 = kOf(all), near = Math.max(0.3, 0.03 * Math.hypot((all[2] - all[0]) * k0, all[3] - all[1]));
    const gap = (a, b) => Math.hypot(Math.max(0, a[0] - b[2], b[0] - a[2]) * k0, Math.max(0, a[1] - b[3], b[1] - a[3]));
    // groups of regions that touch (or nearly): the largest is the country proper
    const group = new Map(regs.map((r, i) => [r.id, i]));
    for (let again = true; again;) { again = false; for (const a of regs) for (const b of regs) { const ga = group.get(a.id), gb = group.get(b.id); if (ga !== gb && gap(box.get(a.id), box.get(b.id)) < near) { for (const r of regs) if (group.get(r.id) === gb) group.set(r.id, ga); again = true; } } }
    const groups = [...new Set(group.values())].map((g) => regs.filter((r) => group.get(r.id) === g)).sort((a, b) => b.length - a.length || area(union(b)) - area(union(a)));
    let main = groups[0]; const far = [];
    for (const g of groups.slice(1)) { if (area(union([...main, ...g])) > 1.6 * area(union(main))) far.push(g); else main = [...main, ...g]; }
    const out = far.length && far.length <= 4 ? { lon, main: { regs: main, box: union(main) }, insets: far.map((g) => ({ regs: g, box: union(g) })) } : { lon, main: { regs, box: all }, insets: [] };
    rmapGeoCache.set(code, out); return out;
  }
  const rmapPathCache = new Map(); // "key|area|scale|x|y" -> path
  const rmapWide = (b) => ((b[2] - b[0]) * Math.cos(((b[1] + b[3]) / 2) * Math.PI / 180)) / Math.max(b[3] - b[1], 1e-6) > 1.6;
  // The drawing itself, shared by a country's map of its regions and a region's map of its places (below). It is given:
  //   key (for the cache of outlines), lon (a longitude as drawn), aria (what the drawing is)
  //   main { box } and insets [{ box, ids (of areas), name, sub, attr, aria }]: the frame of the map proper and the boxed far-off parts
  //   areas [{ id, rings, on, attr, title }]: the outlines; "on" washes one; attr makes it something to click
  //   labels [{ name, lon, lat, sub, attr, aria }]: the names, each with a leader to its point and a small line under it
  //   dots [{ lon, lat, on, area, attr, title }]: the places; attr makes one something to click, title names it on hover
  // A map that is not wide has its names in a column each side; a wide one takes the whole width, names in a row above and below.
  function leaderMap(spec) {
    const W = 299, z = zh(), num = (v) => (Math.round(v * 10) / 10).toString();
    // spec.polar { box }: the land about the South Pole, seen from above it, box being what it takes up so drawn (in degrees
    // from the Pole, right and down): the Pole where the meridians meet,
    // 0 deg of longitude up the page and 90 deg E to the right, a degree of latitude the same length everywhere (12-26,
    // Antarctica: drawn like the rest it was a band as wide as the world, its coast a wavy line and the Pole a whole edge)
    const frame = (part, x, y, w, h) => { const ids = new Set(part.ids || []);
      if (spec.polar && part === spec.main) { const q = spec.polar.box, rad = Math.PI / 180, gw = q[2] - q[0], gh = q[3] - q[1], s = Math.min(w / gw, h / gh), ox = x + (w - gw * s) / 2, oy = y + (h - gh * s) / 2;
        return { part, s, w: gw * s, h: gh * s, X: (lo, la) => ox + ((90 + la) * Math.sin(lo * rad) - q[0]) * s, Y: (la, lo) => oy + (-(90 + la) * Math.cos(lo * rad) - q[1]) * s, ids, polar: true }; }
      const b = part.box, k = Math.cos(((b[1] + b[3]) / 2) * Math.PI / 180), gw = Math.max((b[2] - b[0]) * k, 1e-6), gh = Math.max(b[3] - b[1], 1e-6), s = Math.min(w / gw, h / gh), ox = x + (w - gw * s) / 2, oy = y + (h - gh * s) / 2;
      return { part, s, w: gw * s, h: gh * s, X: (lo) => ox + (spec.lon(lo) - b[0]) * k * s, Y: (la) => oy + (b[3] - la) * s, ids }; };
    const pathOf = (f, a) => { const key = `${spec.key}|${a.id}|${f.s.toFixed(4)}|${num(f.X(0, 0))}|${num(f.Y(0, 0))}`; if (rmapPathCache.has(key)) return rmapPathCache.get(key);
      const d = a.rings.map((ring) => { let s = "", lx = null, ly = null, n = 0; for (const p of ring) { if (f.polar && (p[1] <= -89.9 || Math.abs(p[0]) >= 179.99)) continue; /* the edge the outline was cut along, and its run to the Pole */ const x = Math.round(f.X(p[0], p[1]) * 4) / 4, y = Math.round(f.Y(p[1], p[0]) * 4) / 4; if (x === lx && y === ly) continue; s += (s ? "L" : "M") + x + "," + y; lx = x; ly = y; n++; } return n > 2 ? s + "Z" : ""; }).join("");
      rmapPathCache.set(key, d); return d; };
    // a region's border is a set of lines that do not each come back to where they began (tools/build_geo.py chains the edges
    // one region alone has): closed as rings they cut across the land (12-26, Western Australia). So an area that has `lines`
    // is filled from its closed rings and its border is drawn from the lines, left open.
    const edgeOf = (f, a) => { const key = `${spec.key}|${a.id}|e|${f.s.toFixed(4)}|${num(f.X(0, 0))}|${num(f.Y(0, 0))}`; if (rmapPathCache.has(key)) return rmapPathCache.get(key);
      const d = a.lines.map((line) => { let s = "", lx = null, ly = null, n = 0; for (const p of line) { const x = Math.round(f.X(p[0], p[1]) * 4) / 4, y = Math.round(f.Y(p[1], p[0]) * 4) / 4; if (x === lx && y === ly) continue; s += (s ? "L" : "M") + x + "," + y; lx = x; ly = y; n++; } return n > 1 ? s : ""; }).join("");
      rmapPathCache.set(key, d); return d; };
    // a name on at most two lines of about `room` px
    const lines = (str, room) => { const per = Math.max(3, Math.floor(room / (/[\u3000-\u9fff]/.test(str) ? 10.8 : 5.7))); if (str.length <= per + (str.includes(" ") ? 0 : 1)) return [str]; // (a single word one letter over is not cut in two: "Antar / ctica")
      let a = "", b = ""; if (!str.includes(" ")) { const cut = Math.min(per, Math.ceil(str.length / 2)); a = str.slice(0, cut); b = str.slice(cut); } else { for (const w of str.split(" ")) { if (!b && (a + " " + w).trim().length <= per) a = (a + " " + w).trim(); else b = (b + " " + w).trim(); } if (!a) { const cut = b.indexOf(" "); a = cut < 0 ? b : b.slice(0, cut); b = cut < 0 ? "" : b.slice(cut + 1); } }
      // a first word too long for the line used to take the whole name with it, off the page (12-26, "Craigenputtock,
      // Dumfriesshire"): it stands alone on the first line, without the comma after it if that is what is over, cut if it must be
      if (a.length > per + 1) a = a.replace(/[,，、;:]$/, ""); if (a.length > per + 1) a = a.slice(0, per) + "…";
      if (b.length > per + 1) b = b.slice(0, per) + "…"; return b ? [a, b] : [a]; };
    const cross = (a, b, c, d) => { const o = (p, q, r) => (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]); return o(a, b, c) * o(a, b, d) < 0 && o(c, d, a) * o(c, d, b) < 0; };
    const wide = !spec.polar && rmapWide(spec.main.box), named = spec.labels;
    let main, labels = [], top = 0, H = 0;
    if (!wide) {
      const COL = z ? 74 : 88, mw = W - COL * 2; main = frame(spec.main, COL, 0, mw, 330);
      const half = Math.ceil(named.length / 2), byX = [...named].sort((a, b) => main.X(a.lon, a.lat) - main.X(b.lon, b.lat));
      const sides = [byX.slice(0, half), byX.slice(half)].map((l) => l.sort((a, b) => main.Y(a.lat, a.lon) - main.Y(b.lat, b.lon)).map((r) => ({ r, tx: lines(r.name, COL - 12) })));
      const tall = (l) => l.tx.length * 11 + 15, need = Math.max(...sides.map((s) => s.reduce((n, l) => n + tall(l), 0)), 0);
      H = Math.max(main.h, need) + 8; main = frame(spec.main, COL, 0, mw, H); // the map centred in the height the names need
      sides.forEach((list, si) => { const side = si ? 1 : -1, ex = side < 0 ? COL - 5 : W - COL + 5;
        const lay = () => { const free = (H - list.reduce((n, l) => n + tall(l), 0)) / (list.length + 1); let y = free; for (const l of list) { l.y = y + tall(l) / 2 - 2; y += tall(l) + free; } };
        const seg = (l) => { const px = main.X(l.r.lon, l.r.lat), mx = side < 0 ? Math.min(ex + 9, px) : Math.max(ex - 9, px); return [[mx, l.y], [px, main.Y(l.r.lat, l.r.lon)]]; };
        lay(); for (let pass = 0, moved = true; moved && pass < 40; pass++) { moved = false; for (let i = 0; i + 1 < list.length; i++) { const a = seg(list[i]), b = seg(list[i + 1]); if (cross(a[0], a[1], b[0], b[1])) { [list[i], list[i + 1]] = [list[i + 1], list[i]]; lay(); moved = true; } } }
        for (const l of list) { const s = seg(l), tx = side < 0 ? COL - 9 : W - COL + 9; labels.push({ r: l.r, tx: l.tx, x: tx, y: l.y - (l.tx.length - 1) * 5.5 - 3, anchor: side < 0 ? "end" : "start", lead: `M${ex},${num(l.y)} H${num(s[0][0])} L${num(s[1][0])},${num(s[1][1])}`, dot: s[1] }); } });
    } else {
      const LH = 36, probe = frame(spec.main, 4, 0, W - 8, 210);
      const byY = [...named].sort((a, b) => b.lat - a.lat), half = Math.ceil(named.length / 2), rows = [byY.slice(0, half), byY.slice(half)];
      top = rows[0].length ? LH + 12 : 0; main = frame(spec.main, 4, top, W - 8, probe.h); H = top + main.h + (rows[1].length ? LH + 12 : 4);
      rows.forEach((row, ri) => { const up = ri === 0, slot = W / Math.max(row.length, 1), ey = up ? LH + 3 : top + main.h + 9;
        const list = row.sort((a, b) => main.X(a.lon, a.lat) - main.X(b.lon, b.lat)).map((r) => ({ r, tx: lines(r.name, slot - 6) }));
        const xs = () => list.forEach((l, i) => { l.x = slot * (i + 0.5); });
        const seg = (l) => { const py = main.Y(l.r.lat, l.r.lon), my = up ? Math.min(ey + 7, py) : Math.max(ey - 7, py); return [[l.x, my], [main.X(l.r.lon, l.r.lat), py]]; };
        xs(); for (let pass = 0, moved = true; moved && pass < 40; pass++) { moved = false; for (let i = 0; i + 1 < list.length; i++) { const a = seg(list[i]), b = seg(list[i + 1]); if (cross(a[0], a[1], b[0], b[1])) { [list[i], list[i + 1]] = [list[i + 1], list[i]]; xs(); moved = true; } } }
        for (const l of list) { const s = seg(l), y0 = up ? (l.tx.length === 1 ? 20 : 9) : top + main.h + 21; labels.push({ r: l.r, tx: l.tx, x: l.x, y: y0, anchor: "middle", lead: `M${num(l.x)},${num(ey)} V${num(s[0][1])} L${num(s[1][0])},${num(s[1][1])}`, dot: s[1] }); } });
    }
    // the far-off parts, each in a box of its own under the map
    const ins = spec.insets || [], BW = ins.length ? Math.min(92, (W - 8 * (ins.length - 1)) / ins.length) : 0, BH = 54, bx0 = (W - (BW * ins.length + 8 * (ins.length - 1))) / 2, by = H + 10;
    const boxes = ins.map((part, i) => { const x = bx0 + i * (BW + 8); return { f: frame(part, x + 6, by + 5, BW - 12, BH - 10), x, part, tx: lines(part.name, BW) }; });
    if (boxes.length) H = by + BH + 6 + Math.max(...boxes.map((b) => b.tx.length)) * 11 + 12;
    const frames = [main, ...boxes.map((b) => b.f)], frameOf = (id) => frames.find((f) => f.ids.has(id)) || main;
    const edge = (a) => (a.lines ? `<path class="rm-edge" d="${edgeOf(frameOf(a.id), a)}"/>` : "");
    const land = (a) => `<path class="rm-land${a.lines ? " rm-fill" : ""}${a.on ? " is-been" : ""}" ${a.attr || ""} d="${pathOf(frameOf(a.id), a)}">${a.title ? `<title>${esc(a.title)}</title>` : ""}</path>`;
    const dot = (p) => { const f = frameOf(p.area); return `<circle class="${p.on ? "rm-been" : "rm-pt"}" cx="${num(f.X(p.lon, p.lat))}" cy="${num(f.Y(p.lat, p.lon))}" r="${p.on ? 2.6 : 0.9}"/>`; };
    // a place's dot is too small to click, so a place that can be opened (attr) has a ring of clear ground about it that can (12-26)
    const hit = (p) => { const f = frameOf(p.area); return `<circle class="rm-hit" ${p.attr} cx="${num(f.X(p.lon, p.lat))}" cy="${num(f.Y(p.lat, p.lon))}" r="4.5">${p.title ? `<title>${esc(p.title)}</title>` : ""}</circle>`; };
    const sub = (html, x, y, anchor) => `<text class="rm-n" x="${num(x)}" y="${num(y)}" text-anchor="${anchor}">${html}</text>`;
    const name = (tx, x, y, anchor) => `<text class="rm-name" x="${num(x)}" y="${num(y)}" text-anchor="${anchor}">${tx.map((l, i) => `<tspan x="${num(x)}" dy="${i ? 11 : 0}">${esc(l)}</tspan>`).join("")}</text>`;
    return `<svg class="rmap" viewBox="0 0 ${W} ${Math.ceil(H)}" role="group" aria-label="${esc(spec.aria)}">
      <g>${spec.areas.filter((a) => frameOf(a.id) === main).map(land).join("")}</g><g pointer-events="none">${spec.areas.filter((a) => frameOf(a.id) === main).map(edge).join("")}</g>
      ${boxes.map((b) => `<rect class="rm-box" x="${num(b.x)}" y="${num(by)}" width="${num(BW)}" height="${BH}"/><g>${spec.areas.filter((a) => frameOf(a.id) === b.f).map(land).join("")}</g><g pointer-events="none">${spec.areas.filter((a) => frameOf(a.id) === b.f).map(edge).join("")}</g>`).join("")}
      <g pointer-events="none">${spec.dots.filter((p) => !p.on).map(dot).join("")}${spec.dots.filter((p) => p.on).map(dot).join("")}</g>
      ${labels.map((l) => `<g class="rm-label" ${l.r.attr} tabindex="0" role="button" aria-label="${esc(l.r.aria)}"><path class="rm-lead" d="${l.lead}"/><circle class="rm-end" cx="${num(l.dot[0])}" cy="${num(l.dot[1])}" r="1.3"/>${name(l.tx, l.x, l.y, l.anchor)}${sub(l.r.sub, l.x, l.y + (l.tx.length - 1) * 11 + 10, l.anchor)}</g>`).join("")}
      <g>${spec.dots.filter((p) => p.attr).map(hit).join("")}</g>
      ${boxes.map((b) => `<g class="rm-label" ${b.part.attr} tabindex="0" role="button" aria-label="${esc(b.part.aria)}">${name(b.tx, b.x + BW / 2, by + BH + 13, "middle")}${sub(b.part.sub, b.x + BW / 2, by + BH + 13 + (b.tx.length - 1) * 11 + 10, "middle")}</g>`).join("")}
    </svg>`;
  }
  // Lands that have an entry of their own in the atlas but belong with another country (their own names say whose they are):
  // on that country's small map each gets a box under the map, beside its far-off parts, drawn from the world's outline; a
  // click opens the land's own page. (The Isle of Man is a Crown Dependency, not part of the United Kingdom: it stays out.)
  const DEPENDENTS = { us: ["hi", "pr"], dk: ["gl", "fo"], fr: ["pf"] };
  const rmapOf = (been, n) => `<tspan${been ? ' class="is-on"' : ""}>${been}</tspan> / ${n}`;
  function regionsMap(t, m) {
    const z = zh(), g = rmapGeo(m), code = m.cfg.code;
    const stat = new Map(m.geo.regions.map((r) => [r.id, { n: 0, been: 0 }])), mine = [];
    for (const p of places.values()) { if (p.country !== code || !formShown(p)) continue; const s = stat.get(p.region); if (!s) continue; s.n++; mine.push(p); if (me.visited.has(p.id)) s.been++; }
    const order = (a, b) => stat.get(b.id).been - stat.get(a.id).been || stat.get(b.id).n - stat.get(a.id).n || regionName(a).localeCompare(regionName(b));
    const named = [...g.main.regs].sort(order).slice(0, rmapWide(g.main.box) ? 10 : 16);
    const rest = g.main.regs.filter((r) => !named.includes(r)).sort((a, b) => stat.get(b.id).n - stat.get(a.id).n || regionName(a).localeCompare(regionName(b)));
    const say = (r) => `${regionName(r)}: ${t.hereOfPlain(stat.get(r.id).been, stat.get(r.id).n)}`, title = t.introRegions(countryShort(m.cfg), z ? m.cfg.region_term.zh : m.cfg.region_term.en, m.geo.regions.length);
    const deps = (DEPENDENTS[code] || []).map((dc) => { const cfg = COUNTRIES.find((c) => c.code === dc), w = cfg && WORLD.find((x) => x.id === cfg.iso); if (!w) return null;
      let box = [1e9, 1e9, -1e9, -1e9]; for (const ring of w.g) for (const p of ring) { const x = g.lon(p[0]); box = [Math.min(box[0], x), Math.min(box[1], p[1]), Math.max(box[2], x), Math.max(box[3], p[1])]; }
      const name = countryShort(cfg).replace(/\s*[（(].*$/, ""), n = (cfg.stats && cfg.stats.places) || 0, there = mounted.has(dc), been = there ? [...places.values()].filter((p) => p.country === dc && me.visited.has(p.id)).length : 0;
      return { area: { id: `dep:${dc}`, rings: w.g, on: been > 0, attr: `data-country="${dc}"`, title: countryShort(cfg) }, inset: { box, ids: [`dep:${dc}`], name, sub: there ? rmapOf(been, n) : String(n), attr: `data-country="${dc}"`, aria: `${countryShort(cfg)}: ${t.placesN ? t.placesN(n) : n}` } }; }).filter(Boolean);
    const svg = leaderMap({ key: code, lon: g.lon, aria: title, main: { box: g.main.box, ids: g.main.regs.map((r) => r.id) },
      insets: deps.map((d) => d.inset).concat(g.insets.map((part) => ({ box: part.box, ids: part.regs.map((r) => r.id), name: part.regs.map(regionName).join(z ? "、" : ", "), sub: rmapOf(part.regs.reduce((n, r) => n + stat.get(r.id).been, 0), part.regs.reduce((n, r) => n + stat.get(r.id).n, 0)), attr: `data-region="${part.regs[0].id}"`, aria: part.regs.map(say).join("; ") }))).sort((a, b) => a.box[0] - b.box[0]),
      areas: m.geo.regions.map((r) => { const closed = m.geo.units.filter((u) => u.r === r.id).flatMap((u) => u.g); return closed.length ? { id: r.id, rings: closed, lines: r.outline } : { id: r.id, rings: r.outline }; }).map((a, i) => ({ ...a, on: stat.get(a.id).been > 0, attr: `data-region="${a.id}"`, title: say(m.geo.regions[i]) })).concat(deps.map((d) => d.area)),
      labels: named.map((r) => ({ name: regionName(r), lon: r.centroid[0], lat: r.centroid[1], sub: rmapOf(stat.get(r.id).been, stat.get(r.id).n), attr: `data-region="${r.id}"`, aria: say(r) })),
      dots: mine.map((p) => ({ lon: p.lon, lat: p.lat, on: me.visited.has(p.id), area: p.region })) });
    const beenAll = mine.filter((p) => me.visited.has(p.id)).length;
    return `<h3 class="rmap-head" data-jump-to="regions"><span>${title}</span><b>${beenAll} / ${mine.length}</b></h3>
      ${svg}
      <p class="rmap-key"><span><i class="k-been"></i>${t.rmapBeen}</span><span><i class="k-pt"></i>${t.rmapPlaces}</span><span><i class="k-land"></i>${t.rmapRegions}</span></p>
      ${rest.length ? `<ol class="rmap-index">${rest.map((r) => `<li><button data-region="${r.id}"><span>${esc(regionName(r))}</span><b${stat.get(r.id).been ? ' class="is-on"' : ""}>${stat.get(r.id).been ? `${stat.get(r.id).been} / ` : ""}${stat.get(r.id).n}</b></button></li>`).join("")}</ol>` : ""}`;
  }
  // A region's own map (12-24), in the same hand: the region with the lines of its smaller divisions where the map has them
  // (a division the reader has been in is washed; its name, which the data has in English only, shows on hover), every place
  // as a dot, and names with leaders for the places themselves: the ones the reader has been to first, then the ones with
  // most excerpts, 14 at most (10 when the region is wide). A click on a name opens the place. The full list follows as before.
  function regionMap(t, r, ps) {
    const m = mounted.get(regionCountry.get(r.id)); if (!m || !ps.length) return "";
    const units = m.geo.units.filter((u) => u.r === r.id), parts = units.length > 1 ? units.map((u, i) => ({ id: `${r.id}:${i}`, rings: u.g, n: u.n })) : units.length ? [{ id: r.id, rings: units[0].g, lines: r.outline, n: "" }] : [{ id: r.id, rings: r.outline, n: "" }];
    const g = rmapGeo(m), b = r.bbox, whole = b[0] < 0 && b[2] > 0 && g.lon(-1) > 0; // (a region lying across the antimeridian is drawn in its eastern frame)
    const box = whole ? [Math.min(...r.outline.flat().map((p) => g.lon(p[0]))), b[1], Math.max(...r.outline.flat().map((p) => g.lon(p[0]))), b[3]] : [g.lon(b[0]), b[1], g.lon(b[2]), b[3]];
    // a land that reaches the South Pole is drawn from above it, in a frame that just holds its coast and its places
    let polar = null;
    if (b[1] <= -89) { const q = [1e9, 1e9, -1e9, -1e9], see = (lo, la) => { const d = 90 + la, x = d * Math.sin(lo * Math.PI / 180), y = -d * Math.cos(lo * Math.PI / 180); q[0] = Math.min(q[0], x); q[1] = Math.min(q[1], y); q[2] = Math.max(q[2], x); q[3] = Math.max(q[3], y); };
      for (const a of parts) for (const ring of a.rings) for (const pt of ring) see(pt[0], pt[1]); for (const pl of ps) see(pl.lon, pl.lat);
      polar = { box: [q[0] - 0.5, q[1] - 0.5, q[2] + 0.5, q[3] + 0.5] }; }
    const been = ps.filter((p) => me.visited.has(p.id));
    for (const a of parts) a.on = units.length > 1 ? been.some((p) => inRings(p.lon, p.lat, a.rings)) : false;
    const count = (p) => shownLines(p).length;
    const named = [...ps].sort((a, c) => me.visited.has(c.id) - me.visited.has(a.id) || count(c) - count(a) || placeName(a).localeCompare(placeName(c))).slice(0, !polar && rmapWide(box) ? 10 : 14);
    const under = (p) => (me.visited.has(p.id) ? `<tspan class="is-on">${t.rmapBeen}</tspan>` : esc(count(p) ? t.excerpts(count(p)) : typeLabel(p.place_type)));
    const svg = leaderMap({ key: `r:${r.id}`, lon: g.lon, aria: regionName(r), polar, main: { box, ids: parts.map((a) => a.id) }, insets: [],
      areas: parts.map((a) => ({ id: a.id, rings: a.rings, lines: a.lines, on: a.on, attr: "", title: a.n })),
      labels: named.map((p) => ({ name: placeName(p), lon: p.lon, lat: p.lat, sub: under(p), attr: `data-place="${p.id}"`, aria: placeName(p) })),
      dots: ps.map((p) => ({ lon: p.lon, lat: p.lat, on: me.visited.has(p.id), area: parts[0].id, attr: `data-place="${p.id}"`, title: placeName(p) })) });
    return `<h3 class="rmap-head"><span>${t.herePlaces}</span><b>${been.length} / ${ps.length}</b></h3>
      ${svg}
      <p class="rmap-key"><span><i class="k-been"></i>${t.rmapBeen}</span><span><i class="k-pt"></i>${t.rmapPlaces}</span>${units.length > 1 ? `<span><i class="k-land"></i>${t.rmapRegions}</span>` : ""}</p>`;
  }
  // the books of this country the reader has marked as read, as a library card: number, title, author and year, one to a ruled line
  function hereReadList(t, ids) {
    const list = ids.filter((id) => me.shelf[id] === "read").map((id) => books.get(id)).filter(Boolean);
    const rows = list.map((b) => `<li><button data-book="${b.id}"><span class="rl-title">${esc(zh() ? b.title_zh || b.title : b.title)}</span><span class="rl-by">${esc(bookAuthor(b) || "")}${b.year ? ` · ${esc(b.year)}` : ""}</span></button></li>`).join("");
    return `<section class="rlist" data-jump-to="books"><h3><span>${t.readHere(countryShort())}</span><b>${list.length} / ${ids.length}</b></h3>${list.length ? `<ol>${rows}</ol>` : `<p class="rl-empty">${t.readHereEmpty}</p><div class="rl-blank"></div><div class="rl-blank"></div>`}</section>`;
  }
  // what a country's page counts: its places and its books, with the forms that are switched on (the same sums as the line under the tickets)
  function countryTally(m) {
    const f = filtering(), ls = m ? (f ? m.data.lines.filter((l) => bookOn(l.book_id)) : m.data.lines) : [], ps = m ? m.data.places.filter(formShown) : [];
    let ids = [...new Set([...ls.map((l) => l.book_id), ...ps.flatMap((p) => p.book_ids || [])])]; if (f) ids = ids.filter(bookOn);
    return { ps, ids };
  }
  function introRegions(t) {
    const m = mounted.get(cur().code);
    if (!m) return "";
    // a country that is all one region (Antarctica, Monaco, an island territory) has nothing to choose between: its page
    // goes straight to the places, as that region's own page would, instead of a list with a single entry (12-06)
    if (m.geo.regions.length === 1) {
      const rid = m.geo.regions[0].id;
      const ps = [...places.values()].filter((p) => p.region === rid && formShown(p));
      // with that region's own small map above them (12-26: Antarctica had none, where every region's page has one)
      return `<span data-jump-to="regions"></span>` + regionMap(t, m.geo.regions[0], ps) + (placeGroups(ps) || `<p class="empty-note">${filtering() ? t.formsEmpty : t.regionEmpty}</p>`) + hereReadList(t, countryTally(m).ids);
    }
    return regionsMap(t, m) + hereReadList(t, countryTally(m).ids);
  }
  // a country picked from the list: as a click on its outline, loading it first if it is not on the map yet
  function openCountry(code, button) {
    if (mounted.has(code)) return goCountry(code, true);
    if (button) button.disabled = true;
    ensureCountry(code).then(() => goCountry(code, true), () => { if (button) button.disabled = false; loadFailed(code); });
  }

  function openRegion(rid, animate) {
    leaveWorld();
    if (!rid) return;
    select({ region: rid, place: null });
    zoomRegion(rid, animate);
    if (state.tab !== "map") setTab("map"); else renderRegion(rid);
  }
  function renderRegion(rid, keepScroll) {
    const t = T();
    const r = regions.get(rid);
    const ps = [...places.values()].filter((p) => p.region === rid && formShown(p));
    const groups = placeGroups(ps);
    show(h(`
      <h2>${esc(regionName(r))}</h2>
      <p class="sub">${t.regionSub(esc(r.name), ps.length, uniqueLineCount(ps))}</p>
      ${regionMap(t, r, ps)}
      ${groups || `<p class="empty-note">${filtering() ? t.formsEmpty : t.regionEmpty}</p>`}`), keepScroll);
  }
  // A set of places as a region's page lists them: by kind, each kind under its heading. Set as a gazetteer (12-24), not a column
  // of rounded boxes, and kept short so the page can be taken in at a glance: under each heading (the kind and how many; at the
  // right, once, the word "excerpts" for the column of figures) one ruled line to a place: the kind's mark, the name, and at
  // the end a bare figure, its excerpts; a film location has the film's title under its name instead. A place the reader has
  // been to carries a small red "been here". Only the first five of a kind show, the ones the reader has been to first and then
  // the ones with most excerpts; the rest wait behind "n more", which opens them in place and then stands under them as "show fewer".
  function placeGroups(ps) {
    const count = (p) => shownLines(p).length;
    return TYPE_KEYS.map((type) => gazList(typeLabel(type), ps.filter((p) => p.place_type === type).sort((a, b) => me.visited.has(b.id) - me.visited.has(a.id) || count(b) - count(a)), count)).join("");
  }
  // one such list: a heading and its places, the first five showing. The places come in the order given; count says how many
  // excerpts a place is credited with here. A book's page and an author's page list their places this way too (12-24).
  // Only for lists the map at the left answers to (12-24): an author's books are not one, see authorBookList.
  function gazList(label, items, count) {
    if (!items.length) return "";
    const t = T(), SHOW = 5;
    const row = (p) => { const n = count(p), film = !n && p.place_type === "film_location", been = me.visited.has(p.id);
      return `<li><button data-place="${p.id}">${typeIcon(p.place_type)}<span class="gz-name">${esc(placeName(p))}</span>${been ? `<span class="gz-been">${t.rmapBeen}</span>` : ""}${n ? `<span class="gz-n" aria-label="${esc(t.excerpts(n))}">${n}</span>` : ""}${film ? `<span class="gz-film">${esc(p.adaptation.title)}</span>` : ""}</button></li>`; };
    const first = items.length > SHOW + 1 ? items.slice(0, SHOW) : items, rest = items.slice(first.length);
    return `<h3 class="gz-head"><span>${label}<b>${items.length}</b></span>${items.some(count) ? `<i>${t.gzExcerpts}</i>` : ""}</h3><ul class="gazetteer">${first.map(row).join("")}</ul>${rest.length ? `<ul class="gazetteer gz-rest" hidden>${rest.map(row).join("")}</ul><button class="gz-toggle" data-gz-toggle aria-expanded="false" data-more="${esc(t.gzMore(rest.length))}" data-less="${esc(t.gzLess)}">${t.gzMore(rest.length)}</button>` : ""}`;
  }
  // filtered: in a list that follows the kind-of-writing filter, the excerpts counted are those of the forms switched on
  function placeRow(p, filtered) {
    const n = (filtered === true ? shownLines(p) : linesByPlace.get(p.id) || []).length;
    const right = n ? T().excerpts(n) : p.place_type === "film_location" ? esc(p.adaptation.title) : "";
    return `<li><button data-place="${p.id}">${typeIcon(p.place_type)}<span>${esc(placeName(p))}</span><span class="count">${right}</span></button></li>`;
  }
  // The reader's two tickets on the world page (12-23 and 12-24, after many previews with Ayla): half ticket, half bookplate. Each
  // is a paper label lying on its side, the width of the panel, one above the other, its corners scooped out, with a stub at
  // the left torn off by a line of perforation. On the stub: a block printed solid in a middle tone of the paper's own colour
  // (an oval on its side with a bite at each end) with the drawing cut out of it in the paper's colour. Travel is a compass
  // rose (a long north-south axis, sixteen points in three lengths, a graduated rim); books are an open book in a ring of
  // beads, lines fanning out from the ring on either side and a few small stars between them. On the face: a line of Latin
  // with the reader's name after it, the title, and the reader's figures as one line of inscription.
  const PLATE_ART = (() => {
    const P = "var(--plate-paper)";
    const dash = (r, n, on) => `${on} ${(2 * Math.PI * r / n - on).toFixed(3)}`;
    // the block: an oval lying on its side with a small bite taken out of each end and a bead set in the bite; a hairline oval
    // outside it and a white one inside
    const SHAPE = "M-61.5,-5 A62,40 0 0 1 61.5,-5 A5,5 0 0 0 61.5,5 A62,40 0 0 1 -61.5,5 A5,5 0 0 0 -61.5,-5 Z";
    const seal = (inner) => `<svg class="bp-seal" viewBox="-67 -45 134 90" fill="none" aria-hidden="true"><ellipse rx="65.6" ry="43.6" stroke="currentColor" stroke-width=".85"/><path d="${SHAPE}" fill="currentColor"/><circle cx="-62.6" r="1.7" fill="currentColor"/><circle cx="62.6" r="1.7" fill="currentColor"/><g stroke="${P}" stroke-linejoin="round" stroke-linecap="round"><ellipse rx="57" ry="35.6" stroke-width=".65"/>${inner}</g></svg>`;
    const flank = [-1, 1].map((x) => `<path d="M${x * 37.5},0 H${x * 41.5} M${x * 48.5},0 H${x * 52.5}" stroke-width=".7"/><path d="M${x * 45},-2.6 l2.6,2.6 l-2.6,2.6 l-2.6,-2.6 Z" fill="${P}" stroke="none"/>`).join("");
    const pt = (len, w, a) => `<g transform="rotate(${a})"><polygon points="0,${-len} ${w},${-w} 0,0" fill="${P}"/><polygon points="0,${-len} ${-w},${-w} 0,0" fill="currentColor"/></g>`;
    const compass = seal(`${flank}<g transform="scale(.74)"><circle r="44.4" stroke-width=".6"/>
      <circle r="41.4" stroke-width="3.4" stroke-dasharray="${dash(41.4, 72, .5)}" stroke-linecap="butt"/>
      <circle r="41.4" stroke-width="5" stroke-dasharray="${dash(41.4, 8, 1)}" stroke-linecap="butt" transform="rotate(-.7)"/>
      <circle r="38" stroke-width=".6"/><circle r="22" stroke-width=".5"/><circle r="19.6" stroke-width=".5" stroke-dasharray=".1 2.2"/>
      <g stroke-width=".7">${[22.5, 67.5, 112.5, 157.5, 202.5, 247.5, 292.5, 337.5].map((a) => pt(21, 1.6, a)).join("")}${[45, 135, 225, 315].map((a) => pt(27, 3.6, a)).join("")}${[90, 270].map((a) => pt(31, 5, a)).join("")}${[0, 180].map((a) => pt(36.5, 5, a)).join("")}</g>
      <circle r="2.4" fill="currentColor" stroke-width="1"/><circle r=".7" fill="${P}" stroke="none"/></g>`);
    // books: an open book, seen a little from
    // above: two curling leaves, the thickness of the pages under them, the boards under those, a short ribbon out of the right-hand pages
    const leafEdge = (d) => `M-32,${7 + d} C-22,${3.4 + d} -9,${4.6 + d} 0,${11.6 + d} C9,${4.6 + d} 22,${3.4 + d} 32,${7 + d}`;
    const pageLines = [0, 4.2, 8.4, 12.6].map((d) => `<path d="M-26.5,${-13 + d} C-20,${-15.6 + d} -11,${-14.6 + d} -5.6,${-9.6 + d}"/>`).join("");
    const openBook = `<path d="M-35.5,-17 V13.4 C-23,9.6 -9,11 0,18.8 C9,11 23,9.6 35.5,13.4 V-17" fill="currentColor" stroke-width="1.2"/>
      <path d="M20.5,6 V20.4 L22.1,18.6 L23.7,20.4 V6 Z" fill="${P}" stroke="none"/>
      <path d="${leafEdge(4.4)}" stroke-width=".8"/><path d="${leafEdge(2.2)}" stroke-width=".8"/>
      <path d="M0,-12.4 C-8,-20.6 -22,-21.6 -32,-18 V7 C-22,3.4 -9,4.6 0,11.6 C9,4.6 22,3.4 32,7 V-18 C22,-21.6 8,-20.6 0,-12.4 Z" fill="${P}" stroke="none"/>
      <g stroke="currentColor"><path d="M0,-12.4 V11.6" stroke-width="1.1"/><g stroke-width=".75">${pageLines}<g transform="scale(-1,1)">${pageLines}</g></g></g>`;
    // the book sits inside a ring of beads, as the compass sits in its rings; what differs is outside the ring: where the compass
    // has a diamond on a rule, lines fan out from the ring to the rim of the oval on either side, long and short by turns
    const fan = [1, -1].map((k) => Array.from({ length: 11 }, (_, i) => { const a = (-45 + i * 9) * Math.PI / 180, c = Math.cos(a), n = Math.sin(a), lim = .93 / Math.sqrt((c / 57) ** 2 + (n / 35.6) ** 2), r0 = 35.6, r1 = i % 2 ? r0 + (lim - r0) * .58 : lim;
      return `<path d="M${(k * r0 * c).toFixed(1)},${(r0 * n).toFixed(1)} L${(k * r1 * c).toFixed(1)},${(r1 * n).toFixed(1)}"/>`; }).join("")).join("");
    // a few small four-pointed stars in the gaps between the lines, not on them: four of different sizes on the left, two on the
    // right, so the two sides do not mirror each other. Each is [side, degrees from the horizontal, distance from the centre, size]
    const star = (x, y, r) => `<path d="M${x},${y - r} Q${x + r * .17},${y - r * .17} ${x + r},${y} Q${x + r * .17},${y + r * .17} ${x},${y + r} Q${x - r * .17},${y + r * .17} ${x - r},${y} Q${x - r * .17},${y - r * .17} ${x},${y - r} Z"/>`;
    const stars = [[-1, -13.5, 47, 2.8], [-1, 4.5, 42.4, 1.6], [-1, 22.5, 42, 2.2], [-1, -31.5, 39.6, 1.3], [1, 13.5, 47.6, 2.6], [1, -22.5, 41.2, 1.5]]
      .map(([k, d, r, z]) => star(+(k * r * Math.cos(d * Math.PI / 180)).toFixed(1), +(r * Math.sin(d * Math.PI / 180)).toFixed(1), z)).join("");
    const shelf = seal(`<g stroke-width=".7" stroke-linecap="butt">${fan}</g><g fill="${P}" stroke="none">${stars}</g><g transform="scale(.74)"><circle r="44.4" stroke-width=".6"/><circle r="41.3" stroke-width="1.5" stroke-dasharray="${dash(41.3, 48, .01)}"/><circle r="38" stroke-width=".6"/>
      <g transform="translate(0,1.5) scale(.88)">${openBook}</g></g>`);
    // and one in the middle of each long side: a diamond between two short rules
    const mids = [1, 2].map((k) => `<svg class="bp-mid m${k}" viewBox="0 0 34 6" fill="none" stroke="currentColor" aria-hidden="true"><path d="M0,3 H11 M23,3 H34" stroke-width="1"/><path d="M17,.4 L19.6,3 L17,5.6 L14.4,3 Z" fill="currentColor" stroke="none"/><circle cx="12.6" cy="3" r=".8" fill="currentColor" stroke="none"/><circle cx="21.4" cy="3" r=".8" fill="currentColor" stroke="none"/></svg>`).join("");
    return { compass, shelf, mids };
  })();
  // What makes them tickets and bookplates (12-24): the reader's own name after the Latin, as a bookplate carries its owner's
  // (a blank rule to sign on when nobody is signed in or no name is set); a number on the stub, which is the reader's own:
  // which reader they were to join (CLOUD.number, the same on both tickets), and a blank rule until the account answers or
  // when there is no answer; and the four corners of the paper scooped out, as on an old ticket.
  let plateNo = null; // { uid, n }: the number once the account has answered, for the redraws that follow
  const plateNoText = (n) => String(n).padStart(4, "0");
  function askPlateNo() {
    const u = CLOUD && CLOUD.number && CLOUD.user && CLOUD.user();
    if (!u || (plateNo && plateNo.uid === u.id)) return;
    CLOUD.number().then((n) => {
      const now = CLOUD.user();
      if (!n || !now || now.id !== u.id) return;
      plateNo = { uid: u.id, n };
      reader.querySelectorAll("[data-plate-no]").forEach((el) => { el.textContent = plateNoText(n); el.classList.remove("is-blank"); });
    });
  }
  function bookplates(t, read, want) {
    const owner = esc(CLOUD && CLOUD.name ? CLOUD.name() || "" : "");
    const u = CLOUD && CLOUD.user && CLOUD.user(), known = u && plateNo && plateNo.uid === u.id ? plateNo.n : 0;
    const no = () => `<i>No.</i><span data-plate-no${known ? "" : ' class="is-blank"'}>${known ? plateNoText(known) : ""}</span>`;
    askPlateNo();
    // the stub is a small page of its own, dressed with ornament and no more words: the number under the block, centred, and a
    // small ornament in each corner (12-24: the larger corner-pieces took the eye from the block)
    const PATH = { diamond: "M0,-2.8 L2.8,0 L0,2.8 L-2.8,0 Z", star: "M0,-3 Q.5,-.5 3,0 Q.5,.5 0,3 Q-.5,.5 -3,0 Q-.5,-.5 0,-3 Z" };
    // each corner of the stub's border: two quarter rings round the corner, four short rays beyond them, and on the diagonal
    // the block's own small mark (the compass's diamond, the book's four-pointed star)
    const fans = (mark) => [1, 2, 3, 4].map((k) => `<svg class="bp-fan f${k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width=".8" stroke-linecap="round" aria-hidden="true"><path d="M8.6,0 A8.6,8.6 0 0 1 0,8.6 M11.6,0 A11.6,11.6 0 0 1 0,11.6"/>${[9, 27, 63, 81].map((d, i) => { const a = d * Math.PI / 180, r0 = 13.6, r1 = i === 0 || i === 3 ? 21 : 17.6; return `<path d="M${(r0 * Math.cos(a)).toFixed(1)},${(r0 * Math.sin(a)).toFixed(1)} L${(r1 * Math.cos(a)).toFixed(1)},${(r1 * Math.sin(a)).toFixed(1)}"/>`; }).join("")}<path transform="translate(11.9,11.9) scale(.86)" d="${PATH[mark]}" fill="currentColor" stroke="none"/></svg>`).join("");
    const plate = (cls, tab, latin, art, mark, title, line) => `<button class="bookplate ${cls}" data-tab="${tab}"><i class="bp-frame is-stub"></i><i class="bp-frame is-face"></i>${PLATE_ART.mids}${fans(mark)}<span class="bp-face"><span class="bp-stub" aria-hidden="true">${art}<span class="bp-no">${no()}</span></span><span class="bp-latin"><span aria-hidden="true">${latin}</span><span class="bp-owner">${owner}</span></span><span class="bp-title">${title}</span><span class="bp-line">${line}</span></span></button>`;
    return `<div class="play-cards is-plates">${plate("is-warm", "travel", "EX ITINERIBUS", PLATE_ART.compass, "diamond", t.tabTravel, t.plateTravel(me.visited.size, me.itinerary.length))}${plate("is-cool", "reading", "EX LIBRIS", PLATE_ART.shelf, "star", t.tabReading, t.plateBooks(read, want, me.faves.size))}</div>`;
  }
  // The two tickets on a country's page (12-24): the same paper, scooped corners, stub and perforation as on the world page, but
  // small and plain, side by side: on the stub the badge reduced to a solid oval with its one mark (a compass star, an open
  // book), on the face a title and a figure, centred. Each part keeps its printed border, drawn finer; no corner ornaments, Latin, name or number.
  // What they say is this country's, not the reader's whole record: how many of its places the reader has been to and how many
  // of its books they have read, out of what the page counts just below (same forms switched on). The tabs above already lead
  // to My travels and My books, so these do not: a click moves down the page, the first to the map of the country's regions
  // and the second to the card of the books read there.
  function miniPlates(t) {
    const { ps, ids } = countryTally(mounted.get(cur().code));
    const been = ps.filter((p) => me.visited.has(p.id)).length, read = ids.filter((id) => me.shelf[id] === "read").length;
    const P = "var(--plate-paper)", STAR = "M0,-3 Q.5,-.5 3,0 Q.5,.5 0,3 Q-.5,.5 -3,0 Q-.5,-.5 0,-3 Z";
    const seal = (inner) => `<svg class="bp-seal" viewBox="-13 -9 26 18" fill="none" aria-hidden="true"><ellipse rx="12.5" ry="8.5" fill="currentColor"/><ellipse rx="10.7" ry="6.7" stroke="${P}" stroke-width=".45"/>${inner}</svg>`;
    const compass = seal(`<path transform="rotate(45) scale(.95)" d="${STAR}" fill="${P}" opacity=".75"/><path transform="scale(1.75)" d="${STAR}" fill="${P}"/>`);
    const book = seal(`<path d="M0,-2.5 C-1.5,-3.5 -3.8,-3.5 -5.4,-2.7 V2.7 C-3.8,1.9 -1.5,1.9 0,2.9 C1.5,1.9 3.8,1.9 5.4,2.7 V-2.7 C3.8,-3.5 1.5,-3.5 0,-2.5 Z M0,-2.5 V2.9" stroke="${P}" stroke-width=".75" stroke-linejoin="round"/>`);
    const plate = (cls, to, art, title, line) => `<button class="bookplate is-mini ${cls}" data-jump="${to}"><i class="bp-frame is-stub"></i><i class="bp-frame is-face"></i><span class="bp-face"><span class="bp-stub" aria-hidden="true">${art}</span><span class="bp-title">${title}</span><span class="bp-line">${line}</span></span></button>`;
    return `<div class="play-cards is-compact">${plate("is-warm", "regions", compass, t.herePlaces, t.hereOf(been, ps.length))}${plate("is-cool", "books", book, t.hereBooks, t.hereOf(read, ids.length))}</div>`;
  }
  // a row of the wish list (a notebook leaf, 12-23): the place's name alone on the first line, and under it the kind's mark with
  // what the place has: its excerpts, the film shot there, or failing both the kind's name, so every row is two lines high
  function wishRow(p) {
    const n = (linesByPlace.get(p.id) || []).length;
    const film = !n && p.place_type === "film_location";
    const why = n ? T().excerpts(n) : film ? esc(p.adaptation.title) : typeLabel(p.place_type);
    return `<li><button data-place="${p.id}"><span class="wl-name">${esc(placeName(p))}</span><span class="wl-why${film ? " is-title" : ""}">${typeIcon(p.place_type)}${why}</span></button></li>`;
  }
  function typeIcon(type) {
    const tmp = el("svg", { width: 16, height: 16, viewBox: "-9 -9 18 18", class: "marker t-" + type, "aria-hidden": "true" });
    tmp.append(shape(type));
    return tmp.outerHTML;
  }

  function openPlace(pid, animate) {
    leaveWorld();
    const p = places.get(pid);
    loadBooksOf(p);
    select({ region: p.region, place: pid });
    zoomPlace(p, animate);
    if (state.tab !== "map") setTab("map"); else renderPlace(pid);
  }
  // A place may have excerpts from books that are in another country's files (London has some from American and French
  // books). The first country is shown before the countries it needs (see ensureNeeds), so the books a place still
  // lacks are fetched as it opens, and the page is drawn again when they arrive (refreshAfterMount).
  const missingBooks = (p) => [...new Set([...(linesByPlace.get(p.id) || []).map((l) => l.book_id), ...(p.book_ids || [])])].filter((id) => !books.has(id));
  function loadBooksOf(p) {
    const ids = missingBooks(p);
    if (!ids.length || !LOADER.index) return;
    LOADER.index().then((idx) => {
      const codes = new Set(ids.map((id) => ((idx && idx.book && idx.book.get(id)) || [])[0]).filter((c) => c && !mounted.has(c)));
      for (const c of codes) ensureCountry(c, true).catch(() => { if (state.place === p.id) loadFailed(c); });
    });
  }
  function renderPlace(pid, keepScroll) {
    const t = T();
    const p = places.get(pid);
    const r = regions.get(p.region);
    const lines = (linesByPlace.get(pid) || []).filter((l) => books.has(l.book_id)), waiting = missingBooks(p).length;
    const linked = (p.book_ids || []).map((id) => books.get(id)).filter(Boolean);
    const placeTrips = me.itinerary.map((x, i) => ({ ...x, i })).filter((x) => x.place_id === pid).sort((a, b) => a.date.localeCompare(b.date));
    let context = "";
    const stop = zh() ? "。" : ".";
    if (p.place_type === "prototype") context = `<p>${esc(zh() ? p.prototype_of : p.prototype_of_en)}${stop}</p>`;
    if (p.place_type === "pilgrimage" || (p.place_type === "original" && p.note_en)) context = `<p>${esc(zh() ? p.note : p.note_en)}${stop}</p>`;
    if (p.place_type === "film_location") {
      const a = p.adaptation;
      context = `<p>${esc(t.filmContext(t.adaptationKind[a.kind] || a.kind, a.title, a.year, zh() ? p.scene : p.scene_en))}</p>`;
    }
    // a place shared by many writers (Poets' Corner) lists the writers; other places list the books
    const writers = (p.authors || []).map((n) => authors.get(slug(n))).filter(Boolean);
    const related = writers.length ? `<h3>${t.relatedWriters}</h3><ul class="place-list">${writers.map(authorRow).join("")}</ul>`
      : linked.length ? `<h3>${t.relatedBooks}</h3><ul class="place-list">${linked.map(bookRow).join("")}</ul>` : "";
    const quotes = lines.length
      ? `<h3>${t.linesHere}</h3>${lines.map((l) => quoteHTML(l, "book")).join("")}`
      : (p.place_type === "film_location" || p.place_type === "pilgrimage" || waiting) ? "" : `<p class="empty-note">${t.noLines}</p>`;
    show(h(`
      <div class="type-badge">${typeIcon(p.place_type)}${typeLabel(p.place_type)}</div>
      <h2>${esc(placeName(p))}</h2>
      <p class="sub">${zh() ? `${esc(p.name)}，` : ""}${esc(r ? regionName(r) : "")}</p>
      ${context}
      ${photoHTML(p)}
      <div class="actions">
        <button class="btn ${me.wishlist.has(pid) ? "is-on" : ""}" data-toggle="wishlist" data-id="${pid}">${me.wishlist.has(pid) ? t.saved : t.save}</button>
        <button class="btn ${placeTrips.length ? "is-on" : ""}" data-trip="${pid}">${placeTrips.length ? t.tripPlanned : t.addTrip}</button>
        <button class="btn ${me.visited.has(pid) ? "is-on" : ""}" data-toggle="visited" data-id="${pid}">${me.visited.has(pid) ? t.visited : t.visit}</button>
      </div>
      ${tripsHere(placeTrips)}
      ${journalSection(pid)}
      ${quotes}
      ${waiting ? `<p class="empty-note">${t.linesComing}</p>` : ""}
      ${related}`), keepScroll);
    hydratePhotos(reader);
  }
  // a freely licensed photo after the place's introduction; the credit line is a licence requirement.
  // A busy place (a cemetery with many writers' graves) may carry more photos in photos_more, each with its own caption.
  function photoHTML(p) {
    if (!p.photo) return "";
    return [p.photo, ...(p.photos_more || [])].map(figureHTML).join("");
  }
  function figureHTML(ph) {
    const alt = zh() ? ph.alt_zh : ph.alt_en, cap = zh() ? ph.caption_zh : ph.caption_en;
    return `<figure class="place-photo">
        <img src="${esc(ph.file)}" alt="${esc(alt)}" width="${ph.width}" height="${ph.height}" loading="lazy" decoding="async">
        <figcaption>${cap ? `<span class="place-photo-cap">${esc(cap)}</span>` : ""}${T().photoCredit} <a href="${esc(ph.source)}" target="_blank" rel="noopener">${esc(ph.author)}</a> · <a href="${esc(ph.license_url)}" target="_blank" rel="noopener">${esc(ph.license)}</a>${ph.cropped ? ` · ${T().photoCropped}` : ""}</figcaption>
      </figure>`;
  }
  function authorRow(a) {
    return `<li><button data-author="${a.id}"><span>${esc(authorName(a))}</span><span class="count">${T().bookCount(a.books.length)}</span></button></li>`;
  }
  function bookRow(b) {
    const n = (linesByBook.get(b.id) || []).length;
    return `<li><button data-book="${b.id}"><span>${esc(bookLabel(b))}</span><span class="count">${n ? T().excerpts(n) : T().excerptsToCome}</span></button></li>`;
  }

  function highlight(text, terms) {
    let out = esc(text);
    for (const t of (terms || []).filter(Boolean).sort((a, b) => b.length - a.length)) {
      const e = esc(t).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
      out = out.replace(new RegExp(e, "g"), "<mark>$&</mark>");
    }
    return out;
  }
  function quoteHTML(l, citeMode) {
    const t = T();
    const b = books.get(l.book_id);
    const hasOrig = l.text_orig && b.orig_lang !== "en";
    const sep = zh() ? "，" : ", ";
    const citeTarget = citeMode === "book"
      ? `<button data-book="${b.id}">${esc(bookTitle(b))}</button>${sep}${esc(bookAuthor(b))}${sep}${esc(b.year)}`
      : l.place_ids.map((id) => `<button data-place="${id}">${esc(placeName(places.get(id)))}</button>`).join(zh() ? "、" : ", ");
    const note = l.translation !== "own" ? ""
      : l.status === "reviewed" ? `<span class="draft is-done" title="${esc(t.ownTranslationDoneLong)}">${t.ownTranslationDone}</span>`
      : `<span class="draft" title="${esc(t.ownTranslationLong)}">${t.ownTranslation}</span>`;
    // a scene note (kind: "scene") is our own summary of a book still in copyright: shown in the page's
    // language, in plain upright type so it never reads as a quotation, and with no tag on the page
    const scene = l.kind === "scene";
    // a Chinese original on the Chinese page is shown in Chinese first (our text_zh: the original in simplified
    // characters), with the English one click away; everywhere else the quotation opens in English
    const zhFirst = !scene && hasOrig && zh() && b.orig_lang === "zh";
    const body = scene
      ? `<blockquote class="is-scene" lang="${zh() ? "zh" : "en"}">${highlight(zh() ? l.text_zh : l.text_en, zh() ? l.highlight_zh : l.highlight_en)}</blockquote>`
      : zhFirst ? `<blockquote lang="zh">${highlight(l.text_zh, l.highlight_zh)}</blockquote>`
      : `<blockquote lang="en">${highlight(l.text_en, l.highlight_en)}</blockquote>`;
    return `
      <figure class="quote" data-line="${l.id}">
        ${body}
        <figcaption class="cite">${citeTarget}${sep}${esc(lineLocation(l))}${note}</figcaption>
        ${hasOrig ? `<button class="orig-toggle" data-orig="${l.id}">${zhFirst ? t.showEnglish : t.showOriginal(langName(b.orig_lang))}</button>` : ""}
      </figure>`;
  }
  let shelfPage = 0; // which page of the favourites shelf is showing
  reader.addEventListener("click", (e) => {
    const bk = e.target.closest("[data-shelf-book]");
    if (bk) return pullBook(bk);
    const inPile = e.target.closest && e.target.closest("[data-pile-book]"); // a book in the pile on an author's page
    if (inPile) { remember(); return openBook(inPile.dataset.pileBook); }
    const onMap = e.target.closest && e.target.closest(".rmap [data-region]"); // a region or its name on a country's small map
    if (onMap) { remember(); return openRegion(onMap.dataset.region, true); }
    const onMapPlace = e.target.closest && e.target.closest(".rmap [data-place]"); // a place's name on a region's small map
    if (onMapPlace) { remember(); return openPlace(onMapPlace.dataset.place, true); }
    const onMapLand = e.target.closest && e.target.closest(".rmap [data-country]"); // a land with its own entry (Hawaii on the United States' map)
    if (onMapLand) return openCountry(onMapLand.dataset.country);
    const t = e.target.closest("button");
    if (!t) return;
    if (t.dataset.gzToggle !== undefined) { // the rest of a kind in a region's gazetteer: open or shut, the button always under the list
      const rest = t.previousElementSibling, open = rest.hidden; setMore(t, open);
      if (open && window.RA_SHELF && rest.classList.contains("book-pile")) RA_SHELF.fit(rest); // titles in a pile can only be fitted once it shows
      if (!open) t.scrollIntoView({ block: "nearest" }); // shut again: the button has moved up the page, keep it in sight
      return;
    }
    if (t.dataset.shelfPage) { shelfPage += Number(t.dataset.shelfPage); return refresh(); }
    if (t.dataset.jump) { const to = reader.querySelector(`[data-jump-to="${t.dataset.jump}"]`); if (to) to.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" }); return; } // a country's small tickets: down the page
    if (t.dataset.back) return goBack();
    if (t.dataset.up) { forget(); goWorld(true); return setPanel(true); } // back among the countries: the list stays open
    if (t.dataset.tab || t.dataset.region || t.dataset.place || t.dataset.book || t.dataset.author) remember();
    if (t.dataset.country) return openCountry(t.dataset.country, t);
    if (t.dataset.tab) return setTab(t.dataset.tab);
    if (t.dataset.region) return openRegion(t.dataset.region, true);
    if (t.dataset.place) return openPlace(t.dataset.place, true);
    if (t.dataset.book) return openBook(t.dataset.book);
    if (t.dataset.author) return openAuthor(t.dataset.author);
    if (t.dataset.orig) return toggleOriginal(t);
    if ((t.dataset.toggle || t.dataset.fave || t.dataset.shelf || t.dataset.trip || t.dataset.removeTrip != null) && needSignIn(t)) return;
    if (t.dataset.toggle) {
      const set = me[t.dataset.toggle];
      const n = t.dataset.toggle === "visited" && set.has(t.dataset.id) ? J.count(t.dataset.id) : 0;
      if (n) {
        const id = t.dataset.id;
        ask(T().jUnvisitAsk(n), T().jUnvisitYes).then((yes) => { if (yes) { set.delete(id); RS.save(); syncFlags(); updateMarkers(); refresh(); } });
        return;
      }
      const added = !set.has(t.dataset.id);
      added ? set.add(t.dataset.id) : set.delete(t.dataset.id);
      RS.save();
      syncFlags(added ? t.dataset.id : null);
      updateMarkers();
      return refresh();
    }
    if (t.dataset.fave) {
      if (me.faves.has(t.dataset.fave)) me.faves.delete(t.dataset.fave); else me.faves.add(t.dataset.fave);
      RS.save();
      return refresh();
    }
    if (t.dataset.shelf) {
      const cur = me.shelf[t.dataset.id];
      if (cur === t.dataset.shelf) delete me.shelf[t.dataset.id]; else me.shelf[t.dataset.id] = t.dataset.shelf;
      RS.save();
      return refresh();
    }
    if (t.dataset.trip) {
      // a place with a visit planned: the same button cancels it (one dated visit can still be removed from the list below)
      const pid = t.dataset.trip, dates = me.itinerary.filter((x) => x.place_id === pid).map((x) => x.date).sort();
      if (!dates.length) return openTripDialog(pid);
      ask(T().tripUnplanAsk(dates), T().tripUnplanYes, T().tripKeep).then((yes) => {
        if (!yes) return;
        for (let i = me.itinerary.length - 1; i >= 0; i--) if (me.itinerary[i].place_id === pid) me.itinerary.splice(i, 1);
        RS.save();
        syncFlags();
        updateMarkers();
        refresh();
      });
      return;
    }
    if (t.dataset.removeTrip != null) {
      me.itinerary.splice(Number(t.dataset.removeTrip), 1);
      RS.save();
      syncFlags();
      updateMarkers();
      return refresh();
    }
  });
  // after toggling a button, redraw the same view without jumping to the top
  function refresh() {
    if (state.tab === "travel") renderTravel(true);
    else if (state.tab === "reading") renderReading(true);
    else if (state.book) renderBook(state.book, true);
    else if (state.author) renderAuthor(state.author, true);
    else if (state.place) renderPlace(state.place, true);
    else if (state.region) renderRegion(state.region, true);
    else renderIntro(true);
  }
  function toggleOriginal(btn) {
    const t = T();
    const l = allLines.find((x) => x.id === btn.dataset.orig);
    const b = books.get(l.book_id);
    const q = btn.closest(".quote").querySelector("blockquote");
    if (q.getAttribute("lang") !== "en") {
      q.setAttribute("lang", "en");
      q.innerHTML = highlight(l.text_en, l.highlight_en);
      btn.textContent = t.showOriginal(langName(b.orig_lang));
    } else if (zh() && b.orig_lang === "zh") {
      q.setAttribute("lang", "zh"); // back to the Chinese, in the simplified characters the page opened with
      q.innerHTML = highlight(l.text_zh, l.highlight_zh);
      btn.textContent = t.showEnglish;
    } else {
      q.setAttribute("lang", b.orig_lang);
      q.innerHTML = highlight(l.text_orig, l.highlight_orig);
      btn.textContent = t.showEnglish;
    }
  }

  function bookPlaces(bid) {
    const ids = new Set((linesByBook.get(bid) || []).flatMap((l) => l.place_ids));
    for (const p of places.values()) if ((p.book_ids || []).includes(bid)) ids.add(p.id);
    return [...ids].map((id) => places.get(id));
  }
  function authorPlaces(aid) {
    const seen = new Map();
    for (const b of authors.get(aid).books) for (const p of bookPlaces(b.id)) seen.set(p.id, p);
    for (const p of places.values()) if ((p.authors || []).some((n) => slug(n) === aid)) seen.set(p.id, p);
    return [...seen.values()];
  }
  // a book or an author already on the page may have places in countries still to come (Dracula: Whitby is here,
  // Bistritz arrives with Romania). The index names those countries, so they are fetched now instead of whenever the
  // background loading reaches them; each one redraws the open page as it mounts (mountCountry).
  function loadRestOf(kind, id) {
    if (!LOADER.index || !OPEN.some((c) => !mounted.has(c.code))) return;
    LOADER.index().then((idx) => {
      for (const code of (idx && idx[kind] && idx[kind].get(id)) || []) if (!mounted.has(code)) ensureCountry(code).catch(() => {});
    });
  }
  function openAuthor(aid) {
    leaveWorld();
    loadRestOf("author", aid);
    select({ region: null, place: null, author: aid });
    const aps = authorPlaces(aid);
    fitPlaces(aps);
    autoFit = { key: "a:" + aid, n: aps.length };
    showMapTab();
    syncRoute();
    renderAuthor(aid);
  }
  // An author's books are not an index (Ayla, 12-24: the ruled index is for lists the map at the left answers to; a writer's
  // books have nothing there, and matter more than a key to the map). They are the books themselves, lying in a pile with
  // their spines out, drawn by the pen of the shelf on My books (js/shelf.js, pile): a framed list with the years at the
  // right "read like a menu", a typed catalogue card "like a student's". The author's name stands once, in the heading. In
  // order of year when every book has a plain year (or "c. 1600"), else as the data has them. A book's thickness follows its
  // length when its record has one (b.words; none has yet). More than twelve: the first ten, the rest a second pile behind "n more".
  function authorBookList(t, a) {
    if (!window.RA_SHELF || !RA_SHELF.pile) return `<h3>${t.authorBooksBy(esc(authorName(a)))}</h3><ul class="place-list">${a.books.map(bookRow).join("")}</ul>`;
    const yr = (b) => { const m = /^(?:c\. ?)?(\d{3,4})(?![\d ]*(?:BC|s\b|th|st|nd|rd))/.exec(String(b.year || "")); return m ? Number(m[1]) : null; }; // 1949, c. 1600, 1934–1935; not 405 BC, 700s, 13th century
    const list = a.books.every((b) => yr(b) !== null) ? [...a.books].sort((x, y) => yr(x) - yr(y)) : a.books, SHOW = 10;
    const item = (b) => ({ id: b.id, title: (zh() ? b.title_zh || b.title : b.title) + (b.author !== a.name ? ` · ${zh() ? b.author_zh || b.author : b.author}` : ""), author: authorName(a), year: b.year, words: b.words, short: b.short });
    const first = list.length > SHOW + 2 ? list.slice(0, SHOW) : list, rest = list.slice(first.length);
    return `<h3>${t.authorBooksBy(esc(authorName(a)))}</h3><div class="book-pile">${RA_SHELF.pile(first.map(item))}</div>${rest.length ? `<div class="book-pile" hidden>${RA_SHELF.pile(rest.map(item))}</div><button class="gz-toggle" data-gz-toggle aria-expanded="false" data-more="${esc(t.blMore(rest.length))}" data-less="${esc(t.gzLess)}">${t.blMore(rest.length)}</button>` : ""}`;
  }
  function renderAuthor(aid, keepScroll) {
    const t = T();
    const a = authors.get(aid);
    const ps = authorPlaces(aid);
    show(h(`
      <h2>${esc(authorName(a))}</h2>
      <p class="sub">${zh() ? `${esc(a.name)}，` : ""}${t.authorSub(a.books.length, ps.length)}</p>
      ${authorBookList(t, a)}
      ${gazList(t.placesOnMap, ps, (p) => (linesByPlace.get(p.id) || []).length)}`), keepScroll);
  }
  function openBook(bid) {
    leaveWorld();
    loadRestOf("book", bid);
    select({ region: null, place: null, book: bid });
    const bps = bookPlaces(bid);
    fitPlaces(bps);
    autoFit = { key: "b:" + bid, n: bps.length };
    showMapTab();
    syncRoute();   // select() ran while My books was still the tab, so the address still says #/reading
    renderBook(bid);
  }
  // A book or author opened before every country has loaded (a shared link, or soon after the page opens) is fitted
  // to the places known so far; when another country brings more of them, the map widens to take them in, as long
  // as the reader has not moved the map in the meantime. (Mark Twain stayed on the US, without Genoa or Heidelberg.)
  let autoFit = null;
  function refitIfMore() {
    if (!autoFit || autoFit.key !== (state.book ? "b:" + state.book : state.author ? "a:" + state.author : "")) return;
    const ps = state.book ? bookPlaces(state.book) : authorPlaces(state.author);
    if (ps.length > autoFit.n) { const key = autoFit.key; fitPlaces(ps); autoFit = { key, n: ps.length }; }
  }
  function fitPlaces(ps) {
    autoFit = null;
    if (ps.length) {
      const lons = ps.map((p) => p.lon), lats = ps.map((p) => p.lat);
      // never zoom in further than about a city's width
      const cx = (Math.min(...lons) + Math.max(...lons)) / 2, cy = (Math.min(...lats) + Math.max(...lats)) / 2;
      const dx = Math.max(0.35, (Math.max(...lons) - Math.min(...lons)) / 2 + 0.15);
      const dy = Math.max(0.18, (Math.max(...lats) - Math.min(...lats)) / 2 + 0.08);
      fitBounds(cx - dx, cy - dy, cx + dx, cy + dy, chromeInsets(), true);
    }
  }
  // A comic may carry one picture (b.image, same shape as a place photo): words alone say little about a drawn work.
  function renderBook(bid, keepScroll) {
    const t = T();
    const b = books.get(bid);
    const lines = linesByBook.get(bid) || [];
    const uniq = bookPlaces(bid);
    const shelf = me.shelf[bid];
    const src = b.source_url ? `<a href="${esc(b.source_url)}" target="_blank" rel="noopener">${t.findText}</a>` : t.noText;
    const who = `<button class="author-link" data-author="${slug(b.author)}">${esc(bookAuthor(b))}</button>`;
    const form = b.form && t.forms[b.form] ? ` · ${esc(t.forms[b.form].label)}` : "";
    const sub = (zh() ? `${esc(b.title)}，${who}，${esc(b.year)}` : `${who}, ${esc(b.year)}`) + form;
    show(h(`
      <h2>${esc(bookTitle(b))}</h2>
      <p class="sub">${sub}</p>
      <p>${src}</p>
      <div class="actions">
        <button class="btn ${shelf === "want" ? "is-on" : ""}" data-shelf="want" data-id="${bid}">${t.want}</button>
        <button class="btn ${shelf === "read" ? "is-on" : ""}" data-shelf="read" data-id="${bid}">${t.read}</button>
        <button class="btn ${me.faves.has(bid) ? "is-on" : ""}" data-fave="${bid}">${me.faves.has(bid) ? t.faved : t.fave}</button>
      </div>
      ${b.image ? figureHTML(b.image) : ""}
      ${gazList(t.placesOnMap, uniq, (p) => (linesByPlace.get(p.id) || []).length)}
      ${lines.length ? `<h3>${t.bookExcerpts}</h3>${lines.map((l) => quoteHTML(l, "place")).join("")}` : `<p class="empty-note">${t.bookEmpty}</p>`}
      <h3>${t.myNotes}</h3>
      <label class="visually-hidden" for="note-${bid}">${t.notesLabel}</label>
      <textarea class="note-box" id="note-${bid}" data-note="${bid}" placeholder="${esc(t.notesPlaceholder)}">${esc(me.notes[bid] || "")}</textarea>`), keepScroll);
  }
  reader.addEventListener("input", (e) => {
    const id = e.target.dataset && e.target.dataset.note;
    if (!id) return;
    me.notes[id] = e.target.value;
    if (!e.target.value) delete me.notes[id];
    RS.save();
  });

  // Where the reader stands among readers, by places visited (My travels) and by books read (My books). The numbers
  // come from the account's saved row (CLOUD.rank); the line stays hidden until they arrive, and whenever there is
  // no answer. Fewer than RANK_PCT_FROM readers: the real rank and count only; from there on, the share behind too
  // (left out for a reader with nobody behind them).
  const RANK_PCT_FROM = 20;
  let rankKept = null, rankAsk = 0;
  function rankText(kind, r) {
    const t = T(), mine = r[kind], readers = r[kind + "_readers"], rank = r[kind + "_rank"], behind = r[kind + "_behind"];
    if (!mine) return t.rankNone(kind);
    if (readers <= 1) return t.rankOnly(kind);
    return t.rankLine(kind, rank, readers, readers >= RANK_PCT_FROM && behind > 0 ? Math.round((behind / (readers - 1)) * 100) : null);
  }
  function paintRank() {
    if (!CLOUD || !CLOUD.gated || !reader.querySelector("[data-rank]")) return;
    const put = (r) => { const el = reader.querySelector("[data-rank]"); if (el && r) { el.textContent = rankText(el.dataset.rank, r); el.hidden = false; paintBoard(r); } };
    put(rankKept);
    const ask = ++rankAsk;
    CLOUD.rank().then((r) => { if (ask !== rankAsk || !r) return; rankKept = r; put(r); });
    if (CLOUD.board && reader.querySelector("[data-board]")) CLOUD.board().then((rows) => { if (ask !== rankAsk || !Array.isArray(rows)) return; boardKept = rows; if (rankKept) paintBoard(rankKept); });
  }
  // The readers' board on My travels (12-06): the readers with the most visited places, five at most, and the reader's
  // own row whatever their place. A row is a rank, a portrait and a count; no name, id or place of anyone else leaves
  // the database (docs/cloud-sync.sql, reader_board). With few readers it is simply a short list; a reader on their own
  // sees their own row and a line saying so. Until reader_board exists in the database the reader's own row is shown.
  let boardKept = null;
  function paintBoard(r) {
    const el = reader.querySelector("[data-board]");
    if (!el) return;
    el.hidden = false;
    const list = el.querySelector(".board-list"), t = T(), P = window.RA_PORTRAIT, u = CLOUD.user();
    if (!r.places || !P) { list.innerHTML = ""; el.querySelector(".b-stand").innerHTML = ""; return; }
    const own = u ? ((RS.prefs.get("portrait", {}) || {})[u.id]) : null, mine = P.keys.includes(own) ? own : P.pick(u ? u.id : "");
    const me0 = CLOUD.name ? CLOUD.name() : "";
    let rows = (boardKept || []).filter((x) => x && x.places > 0);
    if (!rows.some((x) => x.me)) rows = rows.filter((x) => x.rank < r.places_rank || x.places > r.places).concat([{ rank: r.places_rank, places: r.places, me: true }]);
    const top = rows.filter((x, k) => k < 5 || x.me);
    // Set close, as portraits and one narrow block (12-31, Ayla: no long rules, nothing scattered): the first three stand side
    // by side, the first in the middle and larger with a ring round it, under each its rank and its figure; any after them
    // are close lines in a narrow block in the middle. The line under the heading says what is counted, so the figures stand
    // bare. The reader's own name and figures are in the red-brown, and where they stand is at the right of the heading,
    // which leaves the line under the board only for a reader on their own. Two readers leave the third stand empty, so
    // that the first stays in the middle.
    const who = (x) => (x.me ? me0 ? esc(me0) : t.boardYou : typeof x.name === "string" && x.name.trim() ? esc(x.name.trim().slice(0, 24)) : t.boardReader);
    const face = (x, k, size) => `<span class="b-face">${P(x.me ? mine : P.keys.includes(x.portrait) ? x.portrait : P.pick("reader " + k), size)}</span>`;
    const pod = top.slice(0, 3), rest = top.slice(3), cls = (x) => (x.me ? ` class="is-me"` : "");
    list.innerHTML = `<ol class="bd-pod">${pod.map((x, k) => `<li${cls(x)}>${face(x, k, k ? 44 : 58)}<span class="b-name" title="${who(x)}">${who(x)}</span><span class="b-n" title="${esc(t.boardPlaces(x.places))}">${x.rank} · ${x.places}</span></li>`).join("")}${pod.length === 2 ? `<li aria-hidden="true"></li>` : ""}</ol>`
      + (rest.length ? `<ol class="bd-rest">${rest.map((x, k) => `<li${cls(x)}><span class="b-rank">${x.rank}</span>${face(x, k + 3, 22)}<span class="b-name" title="${who(x)}">${who(x)}</span><span class="b-n" title="${esc(t.boardPlaces(x.places))}">${x.places}</span></li>`).join("")}</ol>` : "");
    const many = r.places_readers > 1;
    el.querySelector(".b-stand").innerHTML = many ? t.boardStand(r.places_rank, r.places_readers) : "";
    el.querySelector(".rank-line").hidden = many;
  }
  if (CLOUD) CLOUD.onChange((u) => { if (!u) { rankKept = null; boardKept = null; rankAsk++; } });
  RS.onChange((k) => { if ((k === "prefs:name" || k === "prefs:portrait") && rankKept && reader.querySelector("[data-board]")) paintBoard(rankKept); });   // the reader's own row follows the account dialog

  // The reader's own records name books and places by id, and a country's books and places are only here once that
  // country has been fetched. My reading and My travels used to show just the ones already fetched, so after a reload a
  // shelf of seven favourites could show one until the background loading got round to the rest (12-06). Now the
  // countries holding a saved book or place are fetched at once (the index says which), and the page is drawn again
  // as they arrive. Nothing is removed from the records either way: they keep every id.
  function savedMissing() {
    const b = [...new Set([...me.faves, ...Object.keys(me.shelf), ...Object.keys(me.notes)])].filter((id) => !books.has(id));
    const p = [...new Set([...me.wishlist, ...me.visited, ...me.itinerary.map((x) => x.place_id)])].filter((id) => !places.has(id));
    return { book: b, place: p };
  }
  let savedAsked = false, quietUntil = 0;
  const savedTried = new Set(); // "book:<id>" / "place:<id>" already asked for
  function loadSaved() {
    if (!LOADER.index || !OPEN.some((c) => !mounted.has(c.code))) return 0;
    const miss = savedMissing(), n = miss.book.length + miss.place.length;
    // an id is asked for once: one the atlas no longer has (a book or place taken out or renamed since the reader kept it)
    // is still missing after the fetch, and asking again on every redraw drew the page over and over, some hundred times
    // in three seconds: a list opened under "more" shut again at once and the page would not scroll (12-28)
    for (const kind of ["book", "place"]) miss[kind] = miss[kind].filter((id) => !savedTried.has(kind + ":" + id));
    if (savedAsked) return n;
    if (!(miss.book.length + miss.place.length)) return 0; // only ids the atlas no longer has: nothing is on its way
    savedAsked = true;
    for (const kind of ["book", "place"]) for (const id of miss[kind]) savedTried.add(kind + ":" + id);
    // Only the country that holds the record is fetched, the first the index names, and it goes before the background
    // loading (12-31: every country with a place or an excerpt of the book was fetched, and all that those needed, one file
    // after another: eleven favourites took 28 countries and 19 seconds). What these countries need in turn comes after.
    let cfgs = [];
    LOADER.index().then((idx) => {
      const codes = new Set();
      for (const kind of ["book", "place"]) for (const id of miss[kind]) { const at = idx && idx[kind] && idx[kind].get(id); if (at) codes.add(at[0]); }
      cfgs = OPEN.filter((c) => codes.has(c.code) && !mounted.has(c.code));
      LOADER.warm(cfgs);
      // mounting a country holds the page up for a moment: not while the opening animation is still fading out
      return new Promise((go) => setTimeout(go, Math.max(0, quietUntil - performance.now())));
    }).then(() => Promise.all(cfgs.map((c) => ensureCountry(c.code, true, true, true).catch(() => {})))).then(() => {
      savedAsked = false; redrawSaved();
      for (const c of cfgs) ensureNeeds(c, true);
    }, () => { savedAsked = false; });
    return n;
  }
  function redrawSaved() {
    if (window.RA_BOOKOPEN && RA_BOOKOPEN.isOpen()) return;   // the open book's own close redraws the page
    if (state.tab === "reading") renderReading(true); else if (state.tab === "travel") renderTravel(true);
  }
  function renderTravel(keepScroll) {
    const t = T();
    if (locked()) return show(h(`<h2>${t.travelTitle}</h2>${CLOUD.promptHTML(t.acctTravelPrompt)}`));
    loadSaved();
    const visited = [...me.visited].map((id) => places.get(id)).filter(Boolean);
    // (a trip to a place whose country has not arrived yet waits with it: loadSaved fetches it and redraws; before
    // 12-06 such a trip stopped the whole page from being drawn)
    const trips = me.itinerary.map((x, i) => ({ ...x, i })).filter((x) => places.has(x.place_id)).sort((a, b) => a.date.localeCompare(b.date));
    const wish = [...me.wishlist].map((id) => places.get(id)).filter(Boolean);
    // regions covered, only for the countries the reader has been to: with 18 countries open a number for each no longer fits
    const beenIn = mountedList().map(({ cfg, geo }) => ({ cfg, n: new Set(visited.filter((p) => p.country === cfg.code).map((p) => p.region)).size, of: geo.regions.length })).filter((x) => x.n > 0);
    show(h(`
      <h2>${t.travelTitle}</h2>
      <p class="sub">${CLOUD && CLOUD.gated ? t.storedAccount : t.storedLocal}</p>
      <div class="tstats">
        <div><strong>${visited.length}</strong><span>${t.statVisited}</span></div>
        <div><strong>${beenIn.length}<small>/${OPEN.length}</small></strong><span>${t.statCountries}</span></div>
        <div><strong>${trips.length}</strong><span>${t.statStops}</span></div>
      </div>
      ${beenIn.length ? `<ul class="tregions">${beenIn.map(({ cfg, n, of }) => `<li>${flagImg(cfg.code)}<span class="tr-name">${esc(countryShort(cfg))}</span><span class="tr-bar" aria-hidden="true"><i style="width:${Math.round((n / of) * 100)}%"></i></span><span class="tr-n">${t.statRegions(n, of, zh() ? cfg.region_term.zh : cfg.region_term.en)}</span></li>`).join("")}</ul>` : ""}
      <section class="board" data-board hidden>
        <h3 class="board-head"><span>${t.boardTitle}</span><b class="b-stand"></b></h3>
        <p class="list-sub">${t.boardSub}</p>
        <div class="board-list"></div>
        <p class="rank-line" data-rank="places" role="status" hidden></p>
      </section>
      <h3>${t.trip}</h3>
      <p class="list-sub">${t.tripSub}</p>
      ${trips.length ? `<ul class="trip-list">${trips.map((x) => {
        const p = places.get(x.place_id);
        return `<li><time datetime="${esc(x.date)}">${esc(x.date)}</time><span><button class="link-btn" data-place="${p.id}">${esc(placeName(p))}</button>${x.note ? `<br><span class="empty-note">${esc(x.note)}</span>` : ""}</span><button class="remove" data-remove-trip="${x.i}">${t.remove}</button></li>`;
      }).join("")}</ul>` : `<p class="empty-note">${t.tripEmpty}</p>`}
      <section class="wish-leaf"><i class="wish-ribbon" aria-hidden="true"></i>
        <h3>${t.wish}</h3>
        <p class="list-sub">${t.wishSub}</p>
        ${wish.length ? `<ol>${wish.map(wishRow).join("")}</ol>` : `<p class="empty-note">${t.wishEmpty}</p>`}
      </section>
      ${visited.length ? beenMap(t, visited) + beenList(t, visited) : `<h3>${t.been}</h3><p class="empty-note">${t.beenEmpty}</p>`}
      ${diarySection()}`), keepScroll);
    hydratePhotos(reader);
    paintRank();
  }
  // R-7: personal data in and out as one JSON file (the shape the cloud backend will sync)
  function exportData() {
    const data = RS.exportData();
    const blob = new Blob([JSON.stringify(data, null, 1)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `readers-atlas-${data.exported_at.slice(0, 10)}.json`;
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  }
  async function importDataFile(file) {
    const t = T(), msg = document.getElementById("data-msg");
    try {
      const n = RS.importData(JSON.parse(await file.text()));
      refresh();
      const m = document.getElementById("data-msg"); if (m) m.textContent = t.dataImported(n);
    } catch (e) {
      if (msg) msg.textContent = t.dataImportBad;
    }
  }
  reader.addEventListener("change", (e) => {
    const inp = e.target.closest("[data-import-data]");
    if (inp && inp.files[0]) { importDataFile(inp.files[0]); inp.value = ""; }
  });
  // a place I've been, with its diary cover and entry count
  // The places the reader has been to, on a small map of the world (12-26), in the hand of the small maps of a country and
  // a region: every country's outline, the ones the reader has been in washed, each place a red dot that opens it; names
  // with leaders for the countries been in, ten at most (the ones with most places), and under each "been / places there".
  // A country the atlas has opens on a click. The world is drawn flat, a degree the same length each way, the Pole a line.
  function beenMap(t, visited) {
    const z = zh(), by = new Map();
    for (const p of visited) { if (!by.has(p.country)) by.set(p.country, []); by.get(p.country).push(p); }
    const cfgOf = (code) => COUNTRIES.find((c) => c.code === code), isoBeen = new Set([...by.keys()].map((code) => (cfgOf(code) || {}).iso));
    const plain = (cfg) => countryShort(cfg).replace(/\s*[（(].*$/, "");
    const named = [...by.entries()].map(([code, ps]) => ({ cfg: cfgOf(code), ps })).filter((x) => x.cfg).sort((a, b) => b.ps.length - a.ps.length || plain(a.cfg).localeCompare(plain(b.cfg))).slice(0, 10);
    const svg = leaderMap({ key: "been", lon: (x) => x, aria: t.been, main: { box: [-180, -90, 180, 84], ids: WORLD.map((w) => w.id) }, insets: [],
      areas: WORLD.map((w) => { const cfg = OPEN.find((c) => c.iso === w.id); return { id: w.id, rings: w.g, on: isoBeen.has(w.id), attr: cfg ? `data-country="${cfg.code}"` : "", title: z ? w.name_zh || w.name : w.name }; }),
      labels: named.map(({ cfg, ps }) => ({ name: plain(cfg), lon: ps.reduce((n, p) => n + p.lon, 0) / ps.length, lat: ps.reduce((n, p) => n + p.lat, 0) / ps.length, sub: rmapOf(ps.length, (cfg.stats && cfg.stats.places) || ps.length), attr: `data-country="${cfg.code}"`, aria: `${plain(cfg)}: ${t.hereOfPlain(ps.length, (cfg.stats && cfg.stats.places) || ps.length)}` })),
      dots: visited.map((p) => ({ lon: p.lon, lat: p.lat, on: true, area: WORLD[0].id, attr: `data-place="${p.id}"`, title: placeName(p) })) });
    return `<h3 class="rmap-head"><span>${t.been}</span><b>${visited.length}</b></h3>
      <div class="been-map">${svg}
      <p class="rmap-key"><span><i class="k-been"></i>${t.rmapBeen}</span><span><i class="k-land"></i>${t.rmapCountries}</span></p></div>`;
  }
  // and as a list under it, the first five showing when there are more than six, as a gazetteer's is (12-26: it ran the length of the page)
  function beenList(t, visited) {
    const SHOW = 5, first = visited.length > SHOW + 1 ? visited.slice(0, SHOW) : visited, rest = visited.slice(first.length);
    return `<ul class="place-list">${first.map(beenRow).join("")}</ul>${rest.length ? `<ul class="place-list" hidden>${rest.map(beenRow).join("")}</ul><button class="gz-toggle" data-gz-toggle aria-expanded="false" data-more="${esc(t.gzMore(rest.length))}" data-less="${esc(t.gzLess)}">${t.gzMore(rest.length)}</button>` : ""}`;
  }
  function beenRow(p) {
    const list = J.forPlace(p.id), cover = list.find((e) => e.photos.length)?.photos[0];
    const right = list.length ? T().jEntries(list.length) : "";
    return `<li><button data-place="${p.id}" class="${cover ? "has-cover" : ""}">${typeIcon(p.place_type)}<span>${esc(placeName(p))}</span>${cover ? `<img class="row-cover" alt="" data-photo="${cover.id}" data-size="thumb">` : ""}<span class="count">${right}</span></button></li>`;
  }
  // a favourite pulled off the shelf opens as a two-page spread (js/bookopen.js)
  function spreadPages(bid) {
    const t = T(), b = books.get(bid), shelf = me.shelf[bid], ps = bookPlaces(bid), n = (linesByBook.get(bid) || []).length;
    const src = b.source_url ? `<a href="${esc(b.source_url)}" target="_blank" rel="noopener">${t.findText}</a>` : t.noText;
    const left = `
      <h2>${esc(bookTitle(b))}</h2>
      ${zh() ? `<p class="ob-orig">${esc(b.title)}</p>` : ""}
      <p class="ob-by"><button class="author-link" data-author="${slug(b.author)}">${esc(bookAuthor(b))}</button>, ${esc(b.year)}</p>
      <div class="actions">
        <button class="btn ${shelf === "want" ? "is-on" : ""}" data-shelf="want" data-id="${bid}">${t.want}</button>
        <button class="btn ${shelf === "read" ? "is-on" : ""}" data-shelf="read" data-id="${bid}">${t.read}</button>
        <button class="btn ${me.faves.has(bid) ? "is-on" : ""}" data-fave="${bid}">${me.faves.has(bid) ? t.faved : t.fave}</button>
      </div>
      <p class="ob-count">${t.obCount(n, ps.length)}</p>
      <p class="ob-src">${src}</p>
      <button class="ghost ob-full" data-ob-full="${bid}">${t.obFull} ›</button>
      ${epigraph(bid)}`;
    const right = `
      <h3>${t.placesOnMap}</h3>
      ${ps.length ? `<ul class="place-list">${ps.map(placeRow).join("")}</ul>` : `<p class="empty-note">${t.obNoPlaces}</p>`}
      <h3>${t.myNotes}</h3>
      <label class="visually-hidden" for="ob-note-${bid}">${t.notesLabel}</label>
      <textarea class="note-box" id="ob-note-${bid}" data-note="${bid}" placeholder="${esc(t.notesPlaceholder)}">${esc(me.notes[bid] || "")}</textarea>`;
    return [left, right];
  }
  // the foot of the left page: the book's first excerpt, cut short, like an epigraph (a scene note stays upright: it is our own words)
  function epigraph(bid) {
    const ls = linesByBook.get(bid) || [];
    const l = ls.find((x) => x.kind !== "scene") || ls[0];
    if (!l) return "";
    const scene = l.kind === "scene", text = scene && zh() ? l.text_zh : l.text_en;
    const max = scene && zh() ? 70 : 170;
    let cut = text.length > max ? text.slice(0, max) : text;
    if (cut.length < text.length) cut = (zh() ? cut : cut.replace(/\s+\S*$/, "")).replace(/[\s,;:.，。；：、]+$/, "") + "…";
    return `<figure class="ob-epigraph${scene ? " is-scene" : ""}"><blockquote lang="${scene && zh() ? "zh" : "en"}">${esc(cut)}</blockquote><figcaption>${esc(lineLocation(l))}</figcaption></figure>`;
  }
  function pullBook(g) {
    if (!window.RA_BOOKOPEN || RA_BOOKOPEN.isOpen()) return;
    const bid = g.dataset.shelfBook, b = books.get(bid), t = T();
    const [left, right] = spreadPages(bid);
    RA_BOOKOPEN.open(g, {
      id: bid, left, right,
      cover: { title: zh() ? b.title_zh : b.title, author: bookAuthor(b) },
      labels: { close: t.obClose, soundOn: t.obSoundOn, soundOff: t.obSoundOff },
      onClick(e, api) {
        const btn = e.target.closest("button");
        if (!btn) return;
        // leaving for another view: put the book down quickly, then go
        const go = btn.dataset.place ? () => openPlace(btn.dataset.place, true) : btn.dataset.author ? () => openAuthor(btn.dataset.author)
          : btn.dataset.obFull ? () => openBook(btn.dataset.obFull) : null;
        if (go) { api.close(true).then(() => { remember(); go(); }); return; }
        if ((btn.dataset.fave || btn.dataset.shelf) && needSignIn(btn)) return;
        if (btn.dataset.fave) { if (me.faves.has(bid)) me.faves.delete(bid); else me.faves.add(bid); }
        else if (btn.dataset.shelf) { if (me.shelf[bid] === btn.dataset.shelf) delete me.shelf[bid]; else me.shelf[bid] = btn.dataset.shelf; }
        else return;
        RS.save();
        api.update(...spreadPages(bid));
        refresh();
      },
      onInput(e) {
        const id = e.target.dataset && e.target.dataset.note;
        if (!id) return;
        me.notes[id] = e.target.value;
        if (!e.target.value) delete me.notes[id];
        RS.save();
      },
      onClose() { if (state.tab === "reading") refresh(); },
    });
  }
  reader.addEventListener("keydown", (e) => {
    const bk = e.target.closest && e.target.closest("[data-shelf-book]");
    if (bk && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); pullBook(bk); }
    const inPile = e.target.closest && e.target.closest("[data-pile-book]");
    if (inPile && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); remember(); openBook(inPile.dataset.pileBook); }
    const onMap = e.target.closest && e.target.closest(".rmap [data-region]");
    if (onMap && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); remember(); openRegion(onMap.dataset.region, true); }
    const onMapPlace = e.target.closest && e.target.closest(".rmap [data-place]");
    if (onMapPlace && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); remember(); openPlace(onMapPlace.dataset.place, true); }
    const onMapLand = e.target.closest && e.target.closest(".rmap [data-country]");
    if (onMapLand && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); openCountry(onMapLand.dataset.country); }
  });
  // on a country's small map a region and its name light together
  const rmapHot = (e) => { const svg = e.target.closest && e.target.closest(".rmap"); reader.querySelectorAll(".rmap .is-hot").forEach((x) => x.classList.remove("is-hot")); const on = svg && e.type !== "mouseout" && e.type !== "focusout" && e.target.closest("[data-region],[data-place]"); if (on) svg.querySelectorAll(on.dataset.region ? `[data-region="${on.dataset.region}"]` : `[data-place="${on.dataset.place}"]`).forEach((x) => x.classList.add("is-hot")); };
  ["mouseover", "mouseout", "focusin", "focusout"].forEach((ev) => reader.addEventListener(ev, rmapHot));
  // the favourites bookshelf (js/shelf.js); newest favourite first
  function shelfHTML(faves) {
    const items = faves.map((b) => ({ id: b.id, title: zh() ? b.title_zh : b.title, author: b.author }));
    const r = RA_SHELF.html(items, shelfPage);
    shelfPage = r.page;
    const pager = r.pages > 1 ? `<div class="shelf-pager">
        <button class="shelf-pg" data-shelf-page="-1" ${r.page === 0 ? "disabled" : ""} aria-label="${T().shelfPrev}">‹</button>
        <span>${r.page + 1} / ${r.pages}</span>
        <button class="shelf-pg" data-shelf-page="1" ${r.page === r.pages - 1 ? "disabled" : ""} aria-label="${T().shelfNext}">›</button>
      </div>` : "";
    return `<div class="shelf-wrap">${r.svg}${pager}</div>`;
  }
  function renderReading(keepScroll) {
    const t = T();
    if (locked()) return show(h(`<h2>${t.readingTitle}</h2>${CLOUD.promptHTML(t.acctReadingPrompt)}`));
    const coming = loadSaved() ? savedMissing().book.filter((id) => me.faves.has(id)).length : 0;   // favourites still on their way
    const list = (kind) => Object.entries(me.shelf).filter(([, v]) => v === kind).map(([id]) => books.get(id)).filter(Boolean);
    const read = list("read"), want = list("want");
    const faves = [...me.faves].map((id) => books.get(id)).filter(Boolean);
    const noted = Object.keys(me.notes).map((id) => books.get(id)).filter(Boolean);
    show(h(`
      <h2>${t.readingTitle}</h2>
      <p class="sub">${CLOUD && CLOUD.gated ? t.storedAccount : t.storedLocal}</p>
      <p class="rank-line" data-rank="books" role="status" hidden></p>
      <h3>${t.faveN(faves.length + coming)}</h3>
      ${shelfHTML(faves)}${coming ? `<p class="empty-note shelf-empty-note" role="status">${t.faveComing(coming)}</p>` : faves.length ? "" : `<p class="empty-note shelf-empty-note">${t.faveEmpty}</p>`}
      <h3>${t.readN(read.length)}</h3>
      ${read.length ? `<ul class="place-list">${read.map(bookRow).join("")}</ul>` : `<p class="empty-note">${t.readEmpty}</p>`}
      <h3>${t.wantN(want.length)}</h3>
      ${want.length ? `<ul class="place-list">${want.map(bookRow).join("")}</ul>` : `<p class="empty-note">${t.wantEmpty}</p>`}
      <h3>${t.notedN(noted.length)}</h3>
      ${noted.length ? `<ul class="place-list">${noted.map(bookRow).join("")}</ul>` : `<p class="empty-note">${t.notedEmpty}</p>`}`), keepScroll);
    paintRank();
  }

  // ---------- itinerary dialog ----------
  const dialog = document.getElementById("trip-dialog");
  const form = document.getElementById("trip-form");
  // Cancel is a plain button: as the form's first submit button it used to catch Enter, so pressing Enter in the
  // note field threw the planned visit away instead of saving it
  document.getElementById("trip-cancel").addEventListener("click", () => dialog.close("cancel"));
  let tripPlace = null;
  function openTripDialog(pid) {
    tripPlace = pid;
    document.getElementById("trip-title").textContent = T().tripDialogTitle(placeName(places.get(pid)));
    form.reset();
    const now = new Date(), pad = (n) => String(n).padStart(2, "0");
    form.date.value = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`; // today on the user's own clock, not UTC
    dialog.showModal();
  }
  dialog.addEventListener("close", () => {
    if (dialog.returnValue !== "ok" || !tripPlace) return;
    me.itinerary.push({ place_id: tripPlace, date: form.date.value, note: form.note.value.trim() });
    RS.save();
    syncFlags(tripPlace);
    updateMarkers();
    tripPlace = null;
    refresh(); // the place page shows the new trip under its buttons
  });

  // ---------- travel journal (docs/travel-journal-spec.md; storage in js/journal-store.js) ----------
  const J = window.RA_JOURNAL;
  const jDialog = document.getElementById("journal-dialog");
  const jForm = document.getElementById("journal-form");
  const askDialog = document.getElementById("ask-dialog");
  const lightbox = document.getElementById("lightbox");
  const jOpen = new Set(); // entry ids shown in full
  let jState = null;        // the entry being edited: { id, place_id, photos: [...], dirty }
  let diaryFilter = { year: "", region: "" };

  // visit_date: "" (not recorded), "YYYY", "YYYY-MM" or "YYYY-MM-DD"
  function fmtVisit(d) {
    if (!d) return T().jNoDate;
    const [y, m, day] = d.split("-").map(Number);
    if (!m) return zh() ? `${y} 年` : String(y);
    if (zh()) return day ? `${y} 年 ${m} 月 ${day} 日` : `${y} 年 ${m} 月`;
    const mon = new Date(Date.UTC(y, m - 1, day || 1)).toLocaleDateString("en-GB", { month: "long", timeZone: "UTC" });
    return day ? `${day} ${mon} ${y}` : `${mon} ${y}`;
  }
  function jBooksFor(pid) {
    const p = places.get(pid);
    const ids = new Set([...(linesByPlace.get(pid) || []).map((l) => l.book_id), ...(p.book_ids || [])]);
    for (const id of Object.keys(me.shelf)) ids.add(id);
    for (const id of me.faves) ids.add(id);
    return [...ids].map((id) => books.get(id)).filter(Boolean);
  }
  // one diary entry card; `withPlace` adds the place name (diary list)
  function journalCard(e, withPlace) {
    const t = T(), p = places.get(e.place_id), open = jOpen.has(e.id);
    const cover = e.photos[0];
    const bookChips = e.book_ids.map((id) => books.get(id)).filter(Boolean)
      .map((b) => `<button class="j-book" data-book="${b.id}">${esc(bookTitle(b))}</button>`).join("");
    const photos = open && e.photos.length
      ? `<div class="j-photos">${e.photos.map((ph, i) => `<button class="j-thumb" data-photo-entry="${e.id}" data-photo-i="${i}" aria-label="${esc(ph.caption || t.jPhotoN(i + 1))}"><img alt="${esc(ph.caption)}" data-photo="${ph.id}" data-size="thumb"></button>`).join("")}</div>` : "";
    return `<article class="j-card ${open ? "is-open" : ""}" data-entry="${e.id}">
      ${withPlace && p ? `<button class="j-place" data-place="${p.id}">${typeIcon(p.place_type)}<span>${esc(placeName(p))}</span><span class="j-region">${esc(regionName(regions.get(p.region)))}</span></button>` : ""}
      <button class="j-head" data-journal-open="${e.id}" aria-expanded="${open}">
        ${cover && !open ? `<img class="j-cover" alt="" data-photo="${cover.id}" data-size="thumb">` : ""}
        <span class="j-date">${esc(fmtVisit(e.visit_date))}${e.photos.length ? ` · ${t.jPhotos(e.photos.length)}` : ""}</span>
        ${e.text ? `<span class="j-text">${esc(e.text)}</span>` : ""}
      </button>
      ${photos}
      ${bookChips ? `<div class="j-books"><span>${t.jBooksShort}</span>${bookChips}</div>` : ""}
      ${open ? `<div class="j-tools"><button class="link-btn" data-journal-edit="${e.id}">${t.jEdit}</button><button class="link-btn danger" data-journal-del="${e.id}">${t.jDelete}</button></div>` : ""}
    </article>`;
  }
  // the trips planned for this place, under the buttons, each with its own Remove (same as in My travels)
  function tripsHere(list) {
    if (!list.length) return "";
    const t = T();
    return `<ul class="trip-list place-trips">${list.map((x) => `<li><time datetime="${esc(x.date)}">${esc(x.date)}</time><span>${t.tripHere}${x.note ? `<br><span class="empty-note">${esc(x.note)}</span>` : ""}</span><button class="remove" data-remove-trip="${x.i}">${t.remove}</button></li>`).join("")}</ul>`;
  }
  function journalSection(pid) {
    const t = T(), list = J.forPlace(pid), been = me.visited.has(pid);
    if (!been && !list.length) return "";
    return `<section class="j-section">
      <h3>${t.jTitle}</h3>
      ${list.length ? list.map((e) => journalCard(e, false)).join("") : `<p class="list-sub">${t.jEmptyPlace}</p>`}
      ${been ? `<button class="btn j-new" data-journal-new="${pid}">${t.jWrite}</button>` : `<p class="list-sub">${t.jNotBeen}</p>`}
    </section>`;
  }
  function diarySection() {
    const t = T(), all = J.all();
    if (!all.length) return `<h3>${t.jDiary}</h3><p class="list-sub">${t.jDiarySub}</p><p class="empty-note">${t.jDiaryEmpty}</p>`;
    const years = [...new Set(all.map((e) => e.visit_date.slice(0, 4)).filter(Boolean))].sort().reverse();
    const regs = [...new Set(all.map((e) => places.get(e.place_id)?.region).filter(Boolean))];
    const shown = all.filter((e) => (!diaryFilter.year || e.visit_date.startsWith(diaryFilter.year)) && (!diaryFilter.region || places.get(e.place_id)?.region === diaryFilter.region));
    const opt = (v, label, cur) => `<option value="${v}" ${v === cur ? "selected" : ""}>${esc(label)}</option>`;
    return `<h3 id="diary">${t.jDiary}</h3><p class="list-sub">${t.jDiarySub}</p>
      <div class="j-filters">
        <label><span class="sr-only">${t.jYear}</span><select data-diary="year">${opt("", t.jAllYears, diaryFilter.year)}${years.map((y) => opt(y, y, diaryFilter.year)).join("")}</select></label>
        <label><span class="sr-only">${t.jRegion}</span><select data-diary="region">${opt("", t.jAllRegions, diaryFilter.region)}${regs.map((r) => opt(r, regionName(regions.get(r)), diaryFilter.region)).join("")}</select></label>
      </div>
      ${shown.length ? shown.map((e) => journalCard(e, true)).join("") : `<p class="empty-note">${t.jNoMatch}</p>`}`;
  }
  // fill <img data-photo> once the blobs are read
  function hydratePhotos(root) {
    for (const img of root.querySelectorAll("img[data-photo]:not([src])")) {
      J.photoURL(img.dataset.photo, img.dataset.size || "thumb").then((u) => { if (u) img.src = u; else img.classList.add("is-missing"); }).catch(() => img.classList.add("is-missing"));
    }
  }

  // ----- editor -----
  const jEl = (id) => document.getElementById(id);
  function openJournal(pid, entryId) {
    const t = T(), e = entryId ? J.get(entryId) : null;
    jState = { id: e ? e.id : null, place_id: pid, photos: e ? e.photos.map((p) => ({ ...p })) : [], dirty: false, busy: 0 };
    jEl("j-title").textContent = t.jDialogTitle(placeName(places.get(pid)));
    const d = e ? e.visit_date : "";
    const mode = d.length === 4 ? "year" : d.length === 7 ? "month" : "day";
    jEl("j-date-mode").value = mode;
    setDateMode(mode, d);
    jEl("j-text").value = e ? e.text : "";
    const chosen = new Set(e ? e.book_ids : []);
    const bs = jBooksFor(pid);
    jEl("j-books").innerHTML = bs.length
      ? bs.map((b) => `<label class="j-check"><input type="checkbox" value="${b.id}" ${chosen.has(b.id) ? "checked" : ""}><span>${esc(bookTitle(b))}</span></label>`).join("")
      : `<p class="list-sub">${t.jNoBooks}</p>`;
    jEl("j-error").textContent = "";
    jEl("j-discard").hidden = true;
    renderDraftPhotos();
    applyJournalI18n();
    jDialog.showModal();
    jEl("j-text").focus();
  }
  // the date is optional; switching precision keeps whatever part of it was already filled in
  function setDateMode(mode, value) {
    const inp = jEl("j-date");
    const v = value != null ? value : inp.value;
    const y = v.slice(0, 4), ym = v.slice(0, 7);
    if (mode === "year") {
      inp.type = "number"; inp.min = "1900"; inp.max = String(new Date().getFullYear() + 1); inp.step = "1";
      inp.placeholder = T().jYearPlaceholder; inp.value = y;
    } else {
      inp.removeAttribute("min"); inp.removeAttribute("max"); inp.removeAttribute("step"); inp.placeholder = "";
      inp.type = mode === "month" ? "month" : "date";
      inp.value = mode === "month" ? (ym.length === 7 ? ym : "") : (v.length === 10 ? v : "");
    }
  }
  function renderDraftPhotos() {
    const t = T(), list = jEl("j-photo-list");
    list.innerHTML = jState.photos.map((p, i) => `<li class="j-draft">
      <img alt="" ${p.preview ? `src="${p.preview}"` : `data-photo="${p.id}" data-size="thumb"`}>
      <div class="j-draft-body">
        ${i === 0 ? `<span class="j-cover-tag">${t.jCover}</span>` : ""}
        <input type="text" maxlength="200" data-caption="${i}" value="${esc(p.caption)}" placeholder="${esc(t.jCaption)}" aria-label="${esc(t.jCaption)}">
        <div class="j-draft-tools">
          <button type="button" data-move="${i}" data-dir="-1" ${i === 0 ? "disabled" : ""} aria-label="${esc(t.jMoveUp)}">↑</button>
          <button type="button" data-move="${i}" data-dir="1" ${i === jState.photos.length - 1 ? "disabled" : ""} aria-label="${esc(t.jMoveDown)}">↓</button>
          <button type="button" data-drop="${i}" class="danger">${t.jRemovePhoto}</button>
        </div>
      </div></li>`).join("") + (jState.busy ? `<li class="j-busy">${t.jProcessing(jState.busy)}</li>` : "");
    hydratePhotos(list);
  }
  async function addFiles(files) {
    const t = T(), imgs = [...files].filter((f) => f.type.startsWith("image/") || /\.(heic|heif)$/i.test(f.name));
    const room = 20 - jState.photos.length;
    if (imgs.length > room) jEl("j-error").textContent = t.jTooMany;
    const take = imgs.slice(0, Math.max(0, room));
    if (imgs.length <= room) jEl("j-error").textContent = "";
    jState.busy += take.length;
    renderDraftPhotos();
    const failed = [];
    for (const f of take) {
      try { jState.photos.push(await J.preparePhoto(f)); jState.dirty = true; }
      catch (err) { failed.push(f.name); }
      jState.busy--;
      renderDraftPhotos();
    }
    if (failed.length) jEl("j-error").textContent = t.jBadPhoto(failed.join(", "));
  }
  function applyJournalI18n() {
    const t = T();
    for (const [id, key] of [["j-l-date", "jDate"], ["j-l-mode", "jDateMode"], ["j-o-day", "jExactDate"], ["j-o-month", "jMonthOnly"], ["j-o-year", "jYearOnly"], ["j-l-text", "jText"], ["j-l-photos", "jAddPhotos"], ["j-l-books", "jBooks"], ["j-drop-hint", "jDropHint"], ["j-cancel", "cancel"], ["j-save", "jSave"], ["j-discard-msg", "jDiscardMsg"], ["j-discard-yes", "jDiscardYes"], ["j-discard-no", "jDiscardNo"]]) jEl(id).textContent = t[key];
    jEl("j-text").placeholder = t.jTextPlaceholder;
  }
  function closeJournal(force) {
    if (!force && jState && jState.dirty) { jEl("j-discard").hidden = false; jEl("j-discard-no").focus(); return; }
    for (const p of jState ? jState.photos : []) if (p.preview) URL.revokeObjectURL(p.preview);
    jState = null;
    jDialog.close();
  }
  jForm.addEventListener("input", (e) => {
    if (!jState) return;
    jState.dirty = true;
    if (e.target.id === "j-text" || e.target.id === "j-date") jEl("j-error").textContent = "";
    if (e.target.dataset.caption != null) jState.photos[Number(e.target.dataset.caption)].caption = e.target.value;
  });
  jEl("j-date-mode").addEventListener("change", (e) => setDateMode(e.target.value));
  jEl("j-file").addEventListener("change", (e) => { addFiles(e.target.files); e.target.value = ""; });
  const drop = jEl("j-drop");
  drop.addEventListener("dragover", (e) => { e.preventDefault(); drop.classList.add("is-over"); });
  drop.addEventListener("dragleave", () => drop.classList.remove("is-over"));
  drop.addEventListener("drop", (e) => { e.preventDefault(); drop.classList.remove("is-over"); addFiles(e.dataTransfer.files); });
  jDialog.addEventListener("cancel", (e) => { e.preventDefault(); closeJournal(false); }); // Esc
  jForm.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b || !jState) return;
    if (b.dataset.move != null) {
      const i = Number(b.dataset.move), j = i + Number(b.dataset.dir);
      [jState.photos[i], jState.photos[j]] = [jState.photos[j], jState.photos[i]];
      jState.dirty = true; return renderDraftPhotos();
    }
    if (b.dataset.drop != null) {
      const [p] = jState.photos.splice(Number(b.dataset.drop), 1);
      if (p.preview) URL.revokeObjectURL(p.preview);
      jState.dirty = true; return renderDraftPhotos();
    }
    if (b.id === "j-cancel") return closeJournal(false);
    if (b.id === "j-discard-yes") return closeJournal(true);
    if (b.id === "j-discard-no") { jEl("j-discard").hidden = true; return; }
  });
  jForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const t = T();
    if (!jState || jState.busy) return;
    const text = jEl("j-text").value.trim();
    const date = jEl("j-date").value.trim();
    if (jEl("j-date-mode").value === "year" && date && !(/^\d{4}$/.test(date) && +date >= 1900 && +date <= new Date().getFullYear() + 1)) { jEl("j-error").textContent = t.jBadYear; return; }
    if (!text && !jState.photos.length) { jEl("j-error").textContent = t.jNeedSomething; return; }
    const book_ids = [...jEl("j-books").querySelectorAll("input:checked")].map((i) => i.value);
    jEl("j-save").disabled = true;
    try {
      const saved = await J.save({ id: jState.id, place_id: jState.place_id, visit_date: date, text, book_ids }, jState.photos);
      jOpen.add(saved.id);
      closeJournal(true);
      refresh();
    } catch (err) {
      jEl("j-error").textContent = err && err.message === "storage_full" ? t.jStorageFull : t.jSaveFailed;
    } finally { jEl("j-save").disabled = false; }
  });

  // ----- confirm (in-page, no browser dialogs) -----
  let askResolve = null;
  function ask(message, yesLabel, noLabel) {
    const t = T();
    document.getElementById("ask-msg").textContent = message;
    document.getElementById("ask-yes").textContent = yesLabel;
    document.getElementById("ask-no").textContent = noLabel || t.cancel;
    askDialog.showModal();
    return new Promise((r) => { askResolve = r; });
  }
  askDialog.addEventListener("close", () => { if (askResolve) askResolve(askDialog.returnValue === "yes"); askResolve = null; });

  // ----- photo viewer -----
  let lb = null; // { entry, i }
  function openLightbox(entryId, i) {
    const e = J.get(entryId);
    if (!e) return;
    lb = { e, i };
    showLightbox();
    lightbox.showModal();
  }
  function showLightbox() {
    const t = T(), ph = lb.e.photos[lb.i], img = document.getElementById("lb-img");
    img.removeAttribute("src");
    img.alt = ph.caption || t.jPhotoN(lb.i + 1);
    J.photoURL(ph.id, "full").then((u) => { if (u && lb && lb.e.photos[lb.i] === ph) img.src = u; });
    document.getElementById("lb-caption").textContent = ph.caption;
    document.getElementById("lb-count").textContent = `${lb.i + 1} / ${lb.e.photos.length}`;
    document.getElementById("lb-prev").disabled = lb.i === 0;
    document.getElementById("lb-next").disabled = lb.i === lb.e.photos.length - 1;
    document.getElementById("lb-prev").setAttribute("aria-label", t.jPrev);
    document.getElementById("lb-next").setAttribute("aria-label", t.jNext);
    document.getElementById("lb-close").setAttribute("aria-label", t.jClose);
  }
  function lbStep(d) {
    if (!lb) return;
    const j = lb.i + d;
    if (j < 0 || j >= lb.e.photos.length) return;
    lb.i = j; showLightbox();
  }
  lightbox.addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (b && b.id === "lb-prev") return lbStep(-1);
    if (b && b.id === "lb-next") return lbStep(1);
    if ((b && b.id === "lb-close") || e.target === lightbox) lightbox.close();
  });
  lightbox.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") lbStep(-1);
    if (e.key === "ArrowRight") lbStep(1);
  });
  let swipeX = null;
  lightbox.addEventListener("pointerdown", (e) => { swipeX = e.clientX; });
  lightbox.addEventListener("pointerup", (e) => {
    if (swipeX == null) return;
    const dx = e.clientX - swipeX; swipeX = null;
    if (Math.abs(dx) > 50) lbStep(dx < 0 ? 1 : -1);
  });
  lightbox.addEventListener("close", () => { lb = null; });

  // ----- clicks and filters in the reading panel -----
  reader.addEventListener("click", async (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    const t = T();
    if (b.hasAttribute("data-export-data")) return exportData();
    if (b.dataset.journalNew && needSignIn(b)) return;
    if (b.dataset.journalNew) return openJournal(b.dataset.journalNew);
    if (b.dataset.journalOpen) {
      const id = b.dataset.journalOpen;
      jOpen.has(id) ? jOpen.delete(id) : jOpen.add(id);
      return refresh();
    }
    if (b.dataset.journalEdit) { const en = J.get(b.dataset.journalEdit); if (en) openJournal(en.place_id, en.id); return; }
    if (b.dataset.journalDel) {
      const en = J.get(b.dataset.journalDel);
      if (en && await ask(t.jDeleteAsk(en.visit_date ? fmtVisit(en.visit_date) : "", en.photos.length), t.jDelete)) { await J.remove(en.id); jOpen.delete(en.id); refresh(); }
      return;
    }
    if (b.dataset.photoEntry) return openLightbox(b.dataset.photoEntry, Number(b.dataset.photoI));
  });
  reader.addEventListener("change", (e) => {
    const k = e.target.dataset && e.target.dataset.diary;
    if (!k) return;
    diaryFilter[k] = e.target.value;
    refresh();
  });

  // ---------- the map follows the panel (docs/map-layers.md 3.4) ----------
  // a chip under the map title says what the map is limited to, with a switch to show everything
  const chip = document.getElementById("focus-chip");
  function renderFocusChip() {
    const t = T();
    const subject = state.book ? { kind: "book", name: bookTitle(books.get(state.book)), n: bookPlaces(state.book).length }
      : state.author ? { kind: "author", name: authorName(authors.get(state.author)), n: authorPlaces(state.author).length } : null;
    chip.hidden = !subject || !subject.n || state.world;
    if (chip.hidden) return;
    chip.innerHTML = showAllPlaces
      ? `<span>${esc(t.focusAll)}</span><button data-focus="only">${esc(subject.kind === "book" ? t.focusOnlyBook : t.focusOnlyAuthor)}</button>`
      : `<span>${esc(t.focusSome(subject.kind, subject.n, subject.name))}</span><button data-focus="all">${esc(t.focusShowAll)}</button>`;
  }
  chip.addEventListener("click", (e) => {
    const b = e.target.closest("button[data-focus]");
    if (!b) return;
    showAllPlaces = b.dataset.focus === "all";
    regionLayoutDone = false;
    updateMarkers();
    applyView();
  });
  // pointing at a place (or a book) in the panel rings its marker(s) on the map and names them
  let pointed = "";
  function pointAt(ids) {
    const key = ids.join();
    if (key === pointed) return;
    pointed = key;
    for (const [id, g] of markerNodes) {
      const on = ids.includes(id);
      g.classList.toggle("is-pointed", on);
      if (on) gMarkers.append(g); // on top of its neighbours
    }
    regionLayoutDone = false;
    applyView();
  }
  function pointedIds(target) {
    const b = target && target.closest && target.closest("#reader button[data-place], #reader button[data-book], #reader button[data-author]");
    if (!b) return [];
    if (b.dataset.place) return [b.dataset.place];
    if (b.dataset.book) return bookPlaces(b.dataset.book).map((p) => p.id);
    return authorPlaces(b.dataset.author).map((p) => p.id);
  }
  reader.addEventListener("mouseover", (e) => pointAt(pointedIds(e.target)));
  reader.addEventListener("mouseleave", () => pointAt([]));
  reader.addEventListener("focusin", (e) => pointAt(pointedIds(e.target)));
  reader.addEventListener("focusout", () => pointAt([]));
  reader.addEventListener("click", () => pointAt([])); // the view is about to change

  // ---------- search (matches both languages whichever is showing) ----------
  const input = document.getElementById("search-input");
  const results = document.getElementById("search-results");
  // Letters are compared without accents, in simplified characters, and without dots and quotation marks, so that
  // "marquez", "pere lachaise" and 托爾斯泰 find what they mean (js/hant.js: traditional -> simplified).
  const HANT = new Map((window.RA_HANT || ["", ""])[0] ? [...window.RA_HANT[0]].map((c, i) => [c, [...window.RA_HANT[1]][i]]) : []);
  const LETTERS = { "ø": "o", "ł": "l", "đ": "d", "ð": "d", "þ": "th", "ı": "i", "æ": "ae", "œ": "oe", "ß": "ss" };
  const fold = (x) => String(x || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase()
    .replace(/[øłđðþıæœß]/g, (c) => LETTERS[c]).replace(/[\u4e00-\u9fff]/g, (c) => HANT.get(c) || c)
    .replace(/['’‘ʼʻʿʾ`´.·・‧•《》“”"()（）]/g, "").replace(/[-‐‑–—,:;!?/，、：；！？\s]+/g, " ").trim();
  // other names people type for a country
  const COUNTRY_ALSO = { uk: ["Great Britain", "Britain", "England", "GB", "英格兰"], us: ["USA", "America", "United States of America"], nl: ["Holland"], cz: ["Czech Republic"], mm: ["Burma"], ci: ["Ivory Coast"], tr: ["Türkiye", "Turkey"], sz: ["Swaziland"], tl: ["East Timor"], ae: ["UAE", "阿联酋"], cd: ["DRC", "Congo"], mk: ["Macedonia"] };
  let index = [], indexStale = true; // stale after a country arrives: rebuilt at the next search, not once per country
  // names: what the entry is called; also: what it can be found by besides (a book's author)
  function buildSearchIndex() {
    indexStale = false;
    const entry = (x, names, also, n) => Object.assign(x, { names: [...new Set(names.map(fold))].filter(Boolean), also: [...new Set((also || []).map(fold))].filter(Boolean), n });
    index = [
      ...OPEN.map((c) => entry({ kind: T().kindCountry, rank: 0, id: c.code, country: true, label: countryLabel(c) }, [c.name, c.name_zh, c.short, c.short_zh, ...(COUNTRY_ALSO[c.code] || [])], null, 0)),
      ...[...authors.values()].map((a) => entry({ kind: T().kindAuthor, rank: 1, id: a.id, author: true, label: authorName(a) }, [a.name, a.name_zh, a.orig], null, a.books.length)),
      ...[...books.values()].map((b) => entry({ kind: T().kindBook, rank: 2, id: b.id, label: bookLabel(b) }, [b.title, b.title_zh, b.title_orig, ...(b.aliases || [])], [b.author, b.author_zh, b.author_orig], (linesByBook.get(b.id) || []).length)),
      ...[...places.values()].map((p) => entry({ kind: typeLabel(p.place_type), rank: 3, id: p.id, place: true, label: placeName(p) }, [p.name, p.name_zh], null, (linesByPlace.get(p.id) || []).length)),
    ];
  }
  // how well an entry answers the search, 0 best: the whole name; its first words, or an author's last name; the start
  // of the name; the start of a word in it; anywhere in it; the same for a book's author; all the words, in any order
  function nearness(x, q, words) {
    const one = (f) => f === q ? 0 : f.startsWith(q + " ") || (x.author && f.endsWith(q) && (f.endsWith(" " + q) || q > "\u2fff")) ? 1 : f.startsWith(q) ? 2 : f.includes(" " + q) ? 3 : f.includes(q) ? 4 : 99;
    const best = Math.min(99, ...x.names.map(one), ...x.also.map((f) => one(f) + 5));
    if (best < 99) return best;
    if (words.length < 2) return 99;
    const all = " " + [...x.names, ...x.also].join(" ");
    return words.every((w) => all.includes(w)) ? 10 : 99;
  }
  let hits = [], cursor = -1;
  function runSearch(again) {
    const q = fold(input.value);
    if (!q) return hideResults();
    if (indexStale) buildSearchIndex();
    const words = q.split(" "), at = again === true && hits[cursor];
    hits = index.map((x) => [nearness(x, q, words), x]).filter((h) => h[0] < 99)
      .sort((a, b) => a[0] - b[0] || a[1].rank - b[1].rank || b[1].n - a[1].n || a[1].label.length - b[1].label.length)
      .slice(0, 12).map((h) => h[1]);
    cursor = hits.length ? Math.max(0, at ? hits.findIndex((x) => x.id === at.id && x.kind === at.kind) : 0) : -1;
    drawHits(input.value.trim());
    setSearchHighlight(hits, hits[cursor]);
  }
  input.addEventListener("input", () => runSearch());
  input.addEventListener("focus", () => { if (input.value.trim()) runSearch(); });
  function hideResults() {
    input.setAttribute("aria-expanded", "false"); input.removeAttribute("aria-activedescendant");
    results.hidden = true;
    setSearchHighlight(null);
  }
  // the map follows the list: every result's places are ringed, the one under the cursor pulses and is named
  function placesOf(x) { return x.country ? [] : x.place ? [x.id] : (x.author ? authorPlaces(x.id) : bookPlaces(x.id)).map((p) => p.id); }
  function setSearchHighlight(list, focus) {
    const found = new Set((list || []).flatMap(placesOf)), next = found.size ? found : null; // countries alone mark no places
    const nextFocus = next && focus ? new Set(placesOf(focus)) : null;
    const key = (s) => (s ? [...s].sort().join() : "");
    if (key(next) === key(searchHitIds) && key(nextFocus) === key(searchFocusIds)) return;
    searchHitIds = next;
    searchFocusIds = nextFocus;
    svg.classList.toggle("is-searching", !!next);
    for (const [id, g] of markerNodes) {
      g.classList.toggle("is-hit", !!next && next.has(id));
      g.classList.toggle("is-focus", !!nextFocus && nextFocus.has(id));
      if (nextFocus && nextFocus.has(id)) gMarkers.append(g); // draw on top of its neighbours
    }
    regionLayoutDone = false; // the focused name may now sit where a region name was
    updateMarkers(); // a search shows every marker; clearing it brings back the open book's focus
    applyView();
  }
  function drawHits(q) {
    results.hidden = false;
    input.setAttribute("aria-expanded", "true");
    results.innerHTML = hits.length
      ? hits.map((x, i) => `<li role="option" id="search-opt-${i}" aria-selected="${i === cursor}" data-i="${i}"><span>${esc(x.label)}</span><span class="kind">${esc(x.kind)}</span></li>`).join("")
      : `<li class="empty" role="option" aria-selected="false">${esc(OPEN.some((c) => !mounted.has(c.code)) ? T().searchEmptyYet(q) : T().searchEmpty(q))}</li>`;
    if (cursor >= 0 && hits.length) input.setAttribute("aria-activedescendant", `search-opt-${cursor}`); else input.removeAttribute("aria-activedescendant");
  }
  input.addEventListener("keydown", (e) => {
    if (results.hidden || !hits.length) return;
    if (e.key === "ArrowDown") { cursor = (cursor + 1) % hits.length; drawHits(input.value); setSearchHighlight(hits, hits[cursor]); e.preventDefault(); }
    if (e.key === "ArrowUp") { cursor = (cursor - 1 + hits.length) % hits.length; drawHits(input.value); setSearchHighlight(hits, hits[cursor]); e.preventDefault(); }
    if (e.key === "Enter" && cursor >= 0) { choose(hits[cursor]); e.preventDefault(); }
    if (e.key === "Escape") hideResults();
  });
  results.addEventListener("mouseover", (e) => {
    const li = e.target.closest("li[data-i]");
    if (!li || Number(li.dataset.i) === cursor) return;
    cursor = Number(li.dataset.i);
    for (const o of results.querySelectorAll("li[data-i]")) o.setAttribute("aria-selected", String(o === li));
    setSearchHighlight(hits, hits[cursor]);
  });
  results.addEventListener("mousedown", (e) => {
    const li = e.target.closest("li[data-i]");
    if (li) { e.preventDefault(); choose(hits[Number(li.dataset.i)]); }
  });
  input.addEventListener("blur", () => setTimeout(hideResults, 100));
  function choose(x) {
    hideResults();
    input.value = "";
    if (x.country) { forget(); return openCountry(x.id); }
    remember();
    if (x.place) openPlace(x.id, true); else if (x.author) openAuthor(x.id); else openBook(x.id);
  }

  // ---------- start ----------
  let fittedFor = "";
  requestAnimationFrame(() => { fittedFor = size().join(); });
  window.addEventListener("resize", () => {
    if (document.body.classList.contains("intro-running")) return;
    // a phone's address bar sliding away also counts as a resize: the map has not changed, so it stays where it is
    const was = fittedFor, now = size().join();
    fittedFor = now;
    if (was === now) return;
    if (state.world) tween(worldView(), false);
    else if (!state.region && !state.place && !state.book && !state.author) zoomCountry(cur(), false);
  });
  // the whole view set again, for a map that had no size when it was first set
  function refitView() {
    if (state.world) tween(worldView(), false);
    else if (state.place) zoomPlace(places.get(state.place), false);
    else if (state.region) zoomRegion(state.region, false);
    else if (state.book || state.author) { const ps = state.book ? bookPlaces(state.book) : authorPlaces(state.author); if (ps.length) fitPlaces(ps); }
    else zoomCountry(cur(), false);
  }
  // panel controls: the tab on the right edge, the close button, and a two-finger sideways swipe
  document.getElementById("panel-open").addEventListener("click", () => setPanel(true));
  document.getElementById("panel-close").addEventListener("click", () => setPanel(false));
  let swipe = { sum: 0, t: 0, lock: 0 };
  document.querySelector(".layout").addEventListener("wheel", (e) => {
    if (Math.abs(e.deltaX) < 2 * Math.abs(e.deltaY) || window.innerWidth <= 900) return; // not sideways
    e.preventDefault(); // no browser back / forward on a sideways swipe over the atlas
    const now = performance.now();
    if (now < swipe.lock) return;
    if (now - swipe.t > 250) swipe.sum = 0;
    swipe.t = now;
    swipe.sum += e.deltaX;
    if (swipe.sum > 60 && !panelOpen) { setPanel(true); swipe = { sum: 0, t: now, lock: now + 700 }; }
    else if (swipe.sum < -60 && panelOpen) { setPanel(false); swipe = { sum: 0, t: now, lock: now + 700 }; }
  }, { passive: false });
  // ---------- countries: load on demand, mount once, keep ----------
  // What the page shows is brought up to date after a country arrives: markers, view, the open panel. A country the
  // reader asked for does that at once. Countries arriving with the background loading (prefetchOthers) share one
  // update: it waits until none has arrived for a moment, and never longer than REFRESH_MAX after the first, so the
  // work is done a few times instead of once per country.
  const REFRESH_WAIT = 200, REFRESH_MAX = 700;
  let refreshTimer = null, refreshSince = 0;
  const arrived = new Set(); // the countries mounted since the last update
  // My travels shows the reader's own places only: the other countries, some two hundred, leave the page alone (12-31)
  function keptArrived() {
    const ids = [...me.visited, ...me.wishlist, ...me.itinerary.map((x) => x.place_id), ...J.all().map((e) => e.place_id)];
    for (const code of new Set(ids.map((id) => places.get(id)).filter(Boolean).map((p) => p.country)))
      if (arrived.has(code) || ((OPEN.find((c) => c.code === code) || {}).needs || []).some((n) => arrived.has(n))) return true;
    return false;
  }
  function refreshAfterMount() {
    const needs = cur().needs || [], mine = needs.some((n) => arrived.has(n)); // the country in view uses their books
    const kept = state.tab === "travel" && keptArrived();
    arrived.clear();
    clearTimeout(refreshTimer); refreshTimer = null; refreshSince = 0;
    updateMarkers(); applyView(); // the intro needs no redrawing: its list of countries is counted at build time
    if (kept) redrawPanel(); // a country with a place of the reader's has come, or one whose books such a country uses
    else if (state.tab === "map" && (state.book || state.author)) { redrawPanel(); refitIfMore(); } // this country may hold more of its places
    else if (state.tab === "map" && !state.world && mine) redrawPanel(); // a place, a region or the country itself: books it uses have come
    if (!results.hidden) runSearch(true); // a search in progress looks through the new country too
  }
  function refreshSoon() {
    const now = performance.now();
    if (!refreshSince) refreshSince = now;
    clearTimeout(refreshTimer);
    refreshTimer = setTimeout(refreshAfterMount, Math.max(0, Math.min(REFRESH_WAIT, refreshSince + REFRESH_MAX - now)));
  }
  function mountCountry(cfg, geo, data, quiet) {
    if (mounted.has(cfg.code)) return;
    indexCountry(geo, data);
    placeFormsCache.clear();
    assignRegions(data.places, geo);
    registerCountry(cfg, geo);
    addMarkers(data.places);
    farCountries.delete(cfg.code); farNameCountries.delete(cfg.code); // the next applyView decides for the new markers and names
    mounted.set(cfg.code, { cfg, geo, data }); arrived.add(cfg.code);
    syncFlags();
    indexStale = true;
    regionLayoutDone = false;
    if (started) { if (quiet) refreshSoon(); else refreshAfterMount(); }
  }
  // cfg.needs (written by tools/build_countries.py): the countries whose books this one's places and lines use, e.g.
  // Chekhov's Yalta is in Ukraine's files and his books in Russia's. They are mounted first, so that a place of this
  // country never shows a line whose book is not there yet. Only one step: what the needed countries need in turn
  // comes with the background loading (prefetchOthers).
  // quiet: asked for by the background loading, not by the reader (see refreshSoon)
  function ensureNeeds(cfg, quiet) {
    const first = (cfg.needs || []).filter((n) => !mounted.has(n) && OPEN.some((c) => c.code === n));
    return Promise.all(first.map((n) => ensureCountry(n, true, quiet).catch(() => {})));
  }
  // soon: before what else is waiting to be loaded (what the reader asks for always is)
  function ensureCountry(code, alone, quiet, soon) {
    // the reader's own request for a country the background loading has just mounted: show it now, not in a moment
    if (mounted.has(code)) { if (!quiet && refreshTimer) refreshAfterMount(); return Promise.resolve(); }
    const cfg = OPEN.find((c) => c.code === code);
    if (!cfg) return Promise.reject(new Error("no such country: " + code));
    return (alone ? Promise.resolve() : ensureNeeds(cfg, quiet)).then(() => LOADER.load(cfg, soon || !quiet)).then(({ geo, data }) => {
      mountCountry(cfg, geo, data, quiet);
      if (!quiet && refreshTimer) refreshAfterMount(); // mounted a moment ago by the background loading, with its update still waiting
    });
  }
  function renderIntroIfShown() { if (state.tab === "map" && !state.region && !state.place && !state.book && !state.author) renderIntro(); }
  // after the first country is on screen, fetch the other open ones quietly so that clicking them is instant
  function prefetchOthers() {
    const opened = OPEN.find((c) => c.code === firstCode);
    (opened ? ensureNeeds(opened, true) : Promise.resolve()).then(() => {
      const rest = OPEN.filter((c) => !mounted.has(c.code));
      (function next(i) { if (i < rest.length) ensureCountry(rest[i].code, false, true).catch(() => {}).then(() => next(i + 1)); })(0);
    });
  }
  let started = false;
  function start() {
  started = true;
  syncFlags();
  applyLanguage();
  routing = true; // build the initial state without touching the URL a shared link may carry
  select({});
  renderIntro();
  routing = false;

  // The opening animation (js/intro.js) draws on its own canvas and hands over to this map.
  // It needs the same projection and the exact world view it will land on.
  const intro = window.RA_INTRO;
  if (intro && intro.shouldRun()) {
    document.body.classList.add("intro-running");
    gUK.style.opacity = "0";
    const introView = worldView();
    Object.assign(view, introView);
    // the animation ends on the world page with its title in the middle: country names keep clear of the title from
    // the first frame, not only once the page takes over (12-05: names showed under the title, then vanished). The
    // page's own title stays hidden (no is-cover) until then; its place is measured all the same.
    state.world = true;
    coverOn = true; coverCache = null;
    applyView();
    intro.run({
      project,
      worldView: introView,
      t: () => T(),
      revealRegions() { gUK.style.transition = "opacity 600ms ease-out"; gUK.style.opacity = "1"; },
      // the animation ends on the world page: same view, same title in the same place. A refreshed or shared
      // link then flies on to its own view (11-06).
      finish() {
        gUK.style.opacity = "1";
        document.body.classList.remove("intro-running");
        quietUntil = performance.now() + 900;   // the overlay is still fading: nothing heavy until it has gone
        if (accountWaiting) { accountWaiting = false; syncFlags(); updateMarkers(); }
        setTimeout(prefetchOthers, 1500);
        routing = true;
        goWorld(false);
        routing = false;
        if (ROUTE_RE.test(location.hash)) {
          if (!applyRoute(location.hash, true)) history.replaceState(null, "", location.pathname + location.search);
        }
      },
    });
  } else if (!(ROUTE_RE.test(location.hash) && applyRoute(location.hash, false))) {
    if (location.hash) history.replaceState(null, "", location.pathname + location.search); // unknown link
    routing = true;
    goWorld(false);
    routing = false;
  }
  // no slide-in on first paint; transitions only answer the reader
  requestAnimationFrame(() => requestAnimationFrame(() => document.body.classList.remove("is-loading")));
  // the background loading waits until the opening animation is over: each country it mounts holds the page up
  // for a moment, which made the globe stutter (12-05); finish() below starts it then
  if (!document.body.classList.contains("intro-running")) setTimeout(prefetchOthers, 1500);
  } // start()

  // the country the page opens on: the one in the URL, else the first open one; it loads before anything is shown,
  // the others follow in the background (see prefetchOthers)
  const startCode = (() => { const m = /^#\/([a-z]{2})(?:\/|$)/.exec(location.hash || ""); return (m && OPEN.some((c) => c.code === m[1])) ? m[1] : OPEN[0] && OPEN[0].code; })();
  if (!startCode) console.error("no open country in data/countries.js");
  else {
    firstCode = startCode;
    // the opening country is shown at once, on its own; the countries it needs come first in the background loading
    ensureCountry(startCode, true).then(start, (e) => { console.error(e); start(); });
  }
})();
