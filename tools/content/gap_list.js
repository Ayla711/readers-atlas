// node tools/content/gap_list.js <cc> : books pinned to <cc> places (not film locations) that have no excerpt anywhere
const fs = require("fs");
const ld = f => { try { global.window = {}; eval(fs.readFileSync(f, "utf8")); return global.window.RA_DATA || {}; } catch (e) { return {}; } };
const cc = process.argv[2];
const dirs = fs.readdirSync("data").filter(d => fs.statSync("data/" + d).isDirectory());
const allL = new Set(), books = {};
for (const d of dirs) { (ld(`data/${d}/lines.js`).lines || []).forEach(l => allL.add(l.book_id)); (ld(`data/${d}/books.js`).books || []).forEach(b => books[b.id] = Object.assign(b, { _file: d })); }
const PL = ld(`data/${cc}/places.js`).places || [];
const ids = [...new Set(PL.filter(p => p.place_type !== "film_location").flatMap(p => p.book_ids || []))].filter(b => !allL.has(b));
for (const id of ids) {
  const b = books[id] || {};
  console.log(`${id} | ${b.title} | ${b.author} | ${b.year} | ${b.orig_lang} | ${b.public_domain ? "PD" : "©"} | books:${b._file} | ${b.source_url || "-"}`);
  for (const p of PL.filter(p => (p.book_ids || []).includes(id) && p.place_type !== "film_location"))
    console.log(`    ${p.id} (${p.place_type}): ${(p.note_en || p.prototype_of_en || p.original_of_en || "").slice(0, 260)}`);
}
console.log(ids.length);
