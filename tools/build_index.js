// node tools/build_index.js <app dir> [--check]: writes data/index.js, the table that tells the app which countries
// to load for a linked place, book, author or region (js/app.js loadUntilFound), so that a shared link does not have
// to load every country in turn. Called by build_countries.py; --check only compares (tools/validate.js).
//   window.RA_INDEX = { place: { "<codes>": "<ids>" }, book: {…}, author: {…}, region: {…} }
// and prints, for build_countries.py, which other countries each country needs loaded first ("needs"), and each
// country's counts for its label on the map and its row in the intro's list ("stats": its places, the books with a
// place or a line there, and the lines with a place there).
// <codes>: the countries to load, space-separated, the one holding the record first; <ids>: space-separated.
const fs = require("fs"), vm = require("vm"), path = require("path");
const app = process.argv[2], check = process.argv.includes("--check");
const slug = (s) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, ""); // as in js/app.js
const ctx = { window: {} }; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(app, "data/countries.js"), "utf8"), ctx);
const open = ctx.window.RA_COUNTRIES.filter((c) => c.open);
const add = (map, id, code, first) => { if (!map.has(id)) map.set(id, []); const a = map.get(id); if (!a.includes(code)) first ? a.unshift(code) : a.push(code); };
const place = new Map(), region = new Map(), bookHome = new Map(), bookUse = new Map(), bookAuthor = new Map();
const lines = []; // every line the app shows
// a book's form (book.form), in the order js/app.js lists them (FORM_KEYS)
const FORMS = ["Fiction", "Poetry", "Drama", "Essays & Ideas", "Life Writing", "Comics"];
const bookForm = new Map(), authorForms = new Map(), placeRec = new Map();
const own = new Map(); // country -> ids of the books its own files hold
for (const c of open) {
  const w = { window: { RA_DATA: {}, RA_GEO: null } }; vm.createContext(w);
  for (const f of c.data || []) vm.runInContext(fs.readFileSync(path.join(app, f), "utf8"), w);
  const d = w.window.RA_DATA, geo = w.window.RA_GEO;
  for (const r of (geo && geo.regions) || []) add(region, r.id, c.code);
  for (const p of d.places || []) { add(place, p.id, c.code); placeRec.set(p.id, p); for (const b of p.book_ids || []) add(bookUse, b, c.code); }
  for (const l of d.lines || []) if (l.status !== "rejected") { add(bookUse, l.book_id, c.code); lines.push(l); }
  for (const b of d.books || []) {
    if (!bookHome.has(b.id)) bookHome.set(b.id, c.code); bookAuthor.set(b.id, slug(b.author));
    const f = FORMS.indexOf(b.form);
    if (f >= 0) { bookForm.set(b.id, f); authorForms.set(slug(b.author), (authorForms.get(slug(b.author)) || 0) | (1 << f)); }
  }
  own.set(c.code, new Set((d.books || []).map((b) => b.id)));
}
// a region id belongs to one country: the app finds a region's country by its id alone (js/app.js regionCountry)
const shared = [...region].filter(([, codes]) => codes.length > 1).map(([id, codes]) => `${id} (${codes.join(", ")})`);
if (shared.length) { console.error("region id used by more than one country: " + shared.join("; ")); process.exit(1); }
// an excerpt id belongs to one excerpt: the app finds an excerpt by its id alone (js/app.js toggleOriginal), and two
// countries that shared one had their counts and "Show original" mixed up (12-15: bh-1 was in both ru and uk)
const lineOnce = new Map();
for (const l of lines) lineOnce.set(l.id, (lineOnce.get(l.id) || []).concat(l.book_id));
const twice = [...lineOnce].filter(([, bs]) => bs.length > 1).map(([id, bs]) => `${id} (${bs.join(", ")})`);
if (twice.length) { console.error("excerpt id used more than once: " + twice.join("; ")); process.exit(1); }
// a book: the first country whose files hold its record, then every country with a place or a line of it
const book = new Map(), author = new Map();
for (const [id, home] of bookHome) {
  const use = bookUse.get(id) || [];
  const codes = use.includes(home) ? [home, ...use.filter((x) => x !== home)] : [home, ...use];
  book.set(id, codes);
  for (const code of codes) add(author, bookAuthor.get(id), code);
}
// a country "needs" another when one of its places or lines belongs to a book whose record is only in the other's
// files (Yalta's Chekhov is a Russian book): the app loads those first (data/countries.js, "needs")
const needs = {};
for (const c of open) needs[c.code] = [];
for (const [id, codes] of bookUse) for (const code of codes) {
  if (own.get(code).has(id) || !bookHome.has(id)) continue;
  needs[code].includes(bookHome.get(id)) || needs[code].push(bookHome.get(id));
}
for (const k of Object.keys(needs)) if (!needs[k].length) delete needs[k];
// what a country's label on the map says: its places, and the books that have a place or a line in it; and for
// its row in the intro's list, the lines that have a place in it (counted as the app counts a region's)
const stats = {};
for (const c of open) stats[c.code] = { books: 0, places: 0, lines: 0 };
const lineIn = new Map(); // country -> ids of the lines with a place there
for (const l of lines) for (const p of l.place_ids || []) for (const code of place.get(p) || []) add(lineIn, code, l.id);
for (const [code, ids] of lineIn) stats[code].lines = ids.length;
for (const codes of place.values()) for (const code of codes) stats[code].places++;
for (const [id, codes] of bookUse) if (bookHome.has(id)) for (const code of codes) stats[code].books++;
// the same counts by the books' form, for the app's kind-of-writing filter (js/app.js statsOf): bf and lf are the
// books and the lines by form, in FORMS order; pf counts the places by the set of their forms as a bit mask
// ("mask:count"). A
// place's forms are those of the books of its lines and its book_ids or, if it has neither, of the books of the
// authors it names (js/app.js placeForms); mask 0 is a place with no book, which the filter always shows.
for (const c of open) Object.assign(stats[c.code], { bf: FORMS.map(() => 0), lf: FORMS.map(() => 0), pf: {} });
for (const [id, codes] of bookUse) if (bookForm.has(id)) for (const code of codes) stats[code].bf[bookForm.get(id)]++;
const lineById = new Map(lines.map((l) => [l.id, l]));
for (const [code, ids] of lineIn) for (const id of ids) { const f = bookForm.get(lineById.get(id).book_id); if (f !== undefined) stats[code].lf[f]++; }
const placeMask = new Map();
const bit = (id) => (bookForm.has(id) ? 1 << bookForm.get(id) : 0);
for (const l of lines) for (const p of l.place_ids || []) placeMask.set(p, (placeMask.get(p) || 0) | bit(l.book_id));
for (const [id, codes] of place) {
  const p = placeRec.get(id);
  let m = placeMask.get(id) || 0;
  for (const b of p.book_ids || []) m |= bit(b);
  if (!m) for (const n of p.authors || []) m |= authorForms.get(slug(n)) || 0;
  for (const code of codes) stats[code].pf[m] = (stats[code].pf[m] || 0) + 1;
}
// written as short strings ("188 44 12 25 20 2", "1:206 2:48"), so that the country list stays small
for (const st of Object.values(stats)) { st.bf = st.bf.join(" "); st.lf = st.lf.join(" "); st.pf = Object.entries(st.pf).map(([k, v]) => k + ":" + v).join(" "); }
// A country's literary portrait (data/portraits.js) names writers and a book that the app turns into links: each
// must be on the map of that country, or the link would be missing or lead to an empty page.
const portraits = path.join(app, "data/portraits.js");
if (fs.existsSync(portraits)) {
  const w = { window: {} }; vm.createContext(w); vm.runInContext(fs.readFileSync(portraits, "utf8"), w);
  const bad = [];
  for (const [code, p] of Object.entries(w.window.RA_PORTRAITS || {})) {
    if (!stats[code]) { bad.push(`${code} is not an open country`); continue; }
    for (const name of p.writers || []) if (!(author.get(slug(name)) || []).includes(code)) bad.push(`${code}: no book by ${name} on its map`);
    if (!(book.get(p.book) || []).includes(code)) bad.push(`${code}: book ${p.book} is not on its map`);
    if (!p.style || !p.style.en || !p.style.zh || !(p.writers || []).length) bad.push(`${code}: writers or style missing`);
  }
  if (bad.length) { console.error("data/portraits.js: " + bad.join("; ")); process.exit(1); }
}
const pack = (map) => { const out = {}; for (const [id, codes] of map) { const k = codes.join(" "); out[k] = out[k] ? out[k] + " " + id : id; } return out; };
for (const m of [place, book, author, region]) for (const id of m.keys()) if (/\s/.test(id)) throw new Error("id with a space: " + id);
const text = "// Generated by tools/build_index.js (run by tools/build_countries.py). Do not edit by hand.\n"
  + "window.RA_INDEX = " + JSON.stringify({ place: pack(place), book: pack(book), author: pack(author), region: pack(region) }) + ";\n";
const out = path.join(app, "data/index.js");
if (check) {
  const cur = fs.existsSync(out) ? fs.readFileSync(out, "utf8") : "";
  if (cur !== text) { console.log("data/index.js is out of date: run python3 -I tools/build_countries.py"); process.exit(1); }
  const have = {}; for (const c of open) if (c.needs) have[c.code] = c.needs;
  if (JSON.stringify(have) !== JSON.stringify(needs)) { console.log('data/countries.js "needs" is out of date: run python3 -I tools/build_countries.py'); process.exit(1); }
  const haveStats = {}; for (const c of open) haveStats[c.code] = c.stats || null;
  if (JSON.stringify(haveStats) !== JSON.stringify(stats)) { console.log('data/countries.js "stats" is out of date: run python3 -I tools/build_countries.py'); process.exit(1); }
} else {
  fs.writeFileSync(out, text);
  console.log(JSON.stringify({ places: place.size, books: book.size, authors: author.size, regions: region.size, bytes: Buffer.byteLength(text), needs, stats }));
}
