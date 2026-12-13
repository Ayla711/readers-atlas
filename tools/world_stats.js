// node tools/world_stats.js <app dir>: totals over every open country (books, excerpts, places), counted the way the
// intro counts one country; a place, excerpt or book that two countries share is counted once. Called by build_countries.py.
const fs = require("fs"), vm = require("vm"), path = require("path");
const app = process.argv[2];
const ctx = { window: {} }; vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(app, "data/countries.js"), "utf8"), ctx);
const slug = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, ""); // as in js/app.js
// a book's form (book.form), in the order js/app.js lists them (FORM_KEYS)
const FORMS = ["Fiction", "Poetry", "Drama", "Essays & Ideas", "Life Writing", "Comics"];
const books = new Set(), lines = new Map(), places = new Map(); let n = 0;
const bookForm = new Map(), authorForms = new Map(), allLines = [];
for (const c of ctx.window.RA_COUNTRIES.filter((c) => c.open)) {
  const w = { window: { RA_DATA: {} } }; vm.createContext(w);
  for (const f of c.data || []) if (!f.endsWith("geo.js")) vm.runInContext(fs.readFileSync(path.join(app, f), "utf8"), w);
  const d = w.window.RA_DATA;
  const ls = (d.lines || []).filter((l) => (l.place_ids || []).some((p) => (d.places || []).some((x) => x.id === p && (x.country || c.code) === c.code)));
  const ps = (d.places || []).filter((p) => (p.country || c.code) === c.code);
  n++;
  ls.forEach((l) => { lines.set(l.id, l); books.add(l.book_id); });
  ps.forEach((p) => { places.set(p.id, p); (p.book_ids || []).forEach((b) => books.add(b)); });
  for (const l of d.lines || []) if (l.status !== "rejected") allLines.push(l);
  for (const b of d.books || []) {
    const f = FORMS.indexOf(b.form);
    if (f >= 0) { bookForm.set(b.id, f); authorForms.set(slug(b.author), (authorForms.get(slug(b.author)) || 0) | (1 << f)); }
  }
}
// the same totals by the books' form, for the app's kind-of-writing filter (js/app.js statsOf; counted as
// tools/build_index.js counts a country's): bf and lf are the books and the lines by form, in FORMS order; pf
// counts the places by the set of their forms as a bit mask (0: a place with no book)
const bf = FORMS.map(() => 0), lf = FORMS.map(() => 0), pf = {};
const bit = (id) => (bookForm.has(id) ? 1 << bookForm.get(id) : 0);
for (const id of books) if (bookForm.has(id)) bf[bookForm.get(id)]++;
for (const l of lines.values()) if (bookForm.has(l.book_id)) lf[bookForm.get(l.book_id)]++;
const placeMask = new Map();
for (const l of allLines) for (const p of l.place_ids || []) placeMask.set(p, (placeMask.get(p) || 0) | bit(l.book_id));
for (const [id, p] of places) {
  let m = placeMask.get(id) || 0;
  for (const b of p.book_ids || []) m |= bit(b);
  if (!m) for (const a of p.authors || []) m |= authorForms.get(slug(a)) || 0;
  pf[m] = (pf[m] || 0) + 1;
}
console.log(JSON.stringify({ countries: n, books: books.size, lines: lines.size, places: places.size,
  bf: bf.join(" "), lf: lf.join(" "), pf: Object.entries(pf).map(([k, v]) => k + ":" + v).join(" ") })); // short strings, as build_index.js writes a country's
