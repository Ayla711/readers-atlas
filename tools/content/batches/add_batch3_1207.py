"""12-07, batch 3: the rest of docs/genre-audit-1207.md (sections A, 3, 5) and the science-fiction additions (section 6),
researched in eight groups against fetched pages, all status draft. Records in batch3_1207.json next to this script.
Besides the keys below, places may be place_type "film_location" (adaptation, scene_en, scene_zh, book_ids), and
place_note_updates {"<existing place id>": {"add_en", "add_zh"}} appends a sentence to an existing place note.

The JSON holds
  books:   records with a `country` key (ar/pe books go to data/sa/books.js, which has no country field)
  places:  new places, place_type original / prototype / pilgrimage
  lines:   scene notes, one place each
  existing_book_ids: {"<existing place id>": [book ids to add]}   (pilgrimage places that get new books)
  existing_edits:    [[file, old, new], ...]  exact one-occurrence replacements in existing data
Photos are attached afterwards with tools/content/photos/attach_photos.py.
Usage: python3 -I add_missing_authors_1207.py <app_dir>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP = sys.argv[1]
SRC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "batch3_1207.json"), encoding="utf-8"))
M = "12-07: remaining type gaps and science fiction (tools/content/batches/add_batch3_1207.py)"
SA = {"ar", "pe", "bo", "br", "cl", "co", "ec", "gy", "py", "sr", "uy", "ve"}

def ids(path):
    return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read())) if os.path.exists(path) else set()

def by(items, key):
    out = {}
    for x in items:
        out.setdefault(key(x), []).append(x)
    return out

# ---- books
BOOK_KEYS = ["id", "title", "title_zh", "title_orig", "author", "author_zh", "author_orig", "year", "orig_lang", "public_domain", "source_url"]
for cc, bs in sorted(by(SRC["books"], lambda x: "sa" if x["country"] in SA else x["country"]).items()):
    path = f"{APP}/data/{cc}/books.js"
    have = ids(path)
    recs = []
    for x in bs:
        assert x["id"] not in have, x["id"]
        recs.append({k: x[k] for k in BOOK_KEYS if x.get(k) not in (None, "") or k == "source_url"})
    b.append(path, recs, M)

# ---- places
for cc, ps in sorted(by(SRC["places"], lambda x: x["country"]).items()):
    b.init(APP, "", cc, "2026-12-07")
    have = ids(b.data("places.js"))
    recs = []
    for p in ps:
        assert p["id"] not in have, p["id"]
        kw = {"fact_source": p["fact_source"]}
        if p.get("city"):
            kw["city"] = True
        # place notes are stored without a closing full stop: the app adds one
        args = (p["id"], p["name"], p["name_zh"], p["lat"], p["lon"], p.get("coord_label") or p["name"], p["coord_source"],
                p.get("note_en", "").rstrip().rstrip("."), p.get("note_zh", "").rstrip().rstrip("。"))
        t = p["place_type"]
        if t == "original":
            recs.append(b.ORIG(*args, **kw))
        elif t == "prototype":
            recs.append(b.PROTO(*args, **kw))
        elif t == "film_location":
            recs.append(b.P(p["id"], p["name"], p["name_zh"], p["lat"], p["lon"], p.get("coord_label") or p["name"], p["coord_source"],
                            "film_location", adaptation=p["adaptation"], scene=p["scene_zh"].rstrip().rstrip("。"),
                            scene_en=p["scene_en"].rstrip().rstrip("."), book_ids=p["book_ids"], **kw))
        else:
            recs.append(b.PIL(*args, p["book_ids"], **kw))
    b.append(b.data("places.js"), recs, M)

# ---- scene notes
for cc, ls in sorted(by(SRC["lines"], lambda x: x["id"].split("-")[0]).items()):
    b.init(APP, "", cc, "2026-12-07")
    have = ids(b.data("lines.js"))
    recs = []
    for l in ls:
        assert l["id"] not in have, l["id"]
        recs.append(b.S(l["id"], l["book_id"], l["place_id"], l["location"], l["location_zh"], l["text_en"], l["text_zh"],
                        l["highlight_en"], l["highlight_zh"], l["fact_source"]))
    b.append(b.data("lines.js"), recs, M)

# ---- existing pilgrimage places that take new books
for pid, add in SRC["existing_book_ids"].items():
    hits = [f for f in os.listdir(f"{APP}/data") if os.path.exists(f"{APP}/data/{f}/places.js")
            and f'{{ id: "{pid}"' in open(f"{APP}/data/{f}/places.js", encoding="utf-8").read()]
    assert len(hits) == 1, (pid, hits)
    path = f"{APP}/data/{hits[0]}/places.js"
    s = open(path, encoding="utf-8").read()
    m = re.search(r'(\{ id: "' + re.escape(pid) + r'"[^\n]*?book_ids: )(\[[^\]]*\])', s)
    assert m, pid
    cur = json.loads(m.group(2))
    new = cur + [x for x in add if x not in cur]
    s = s[:m.start(2)] + json.dumps(new, ensure_ascii=False).replace('","', '", "') + s[m.end(2):]
    open(path, "w", encoding="utf-8").write(s)

# ---- sentences appended to existing place notes
for pid, u in SRC.get("place_note_updates", {}).items():
    hits = [f for f in os.listdir(f"{APP}/data") if os.path.exists(f"{APP}/data/{f}/places.js")
            and f'{{ id: "{pid}"' in open(f"{APP}/data/{f}/places.js", encoding="utf-8").read()]
    assert len(hits) == 1, (pid, hits)
    path = f"{APP}/data/{hits[0]}/places.js"
    s = open(path, encoding="utf-8").read()
    m = re.search(r'^  \{ id: "' + re.escape(pid) + r'".*$', s, re.M)
    rec = m.group(0)
    zk, ek = ("note", "note_en") if re.search(r'\bnote: "', rec) else ("prototype_of", "prototype_of_en")
    def add(rec, k, sent, sep, stop):
        mm = re.search(r'\b' + k + r': "((?:[^"\\]|\\.)*)"', rec); assert mm, (pid, k)
        cur = json.loads('"' + mm.group(1) + '"').rstrip().rstrip(stop)
        return rec[:mm.start(1)] + json.dumps(cur + sep + sent.rstrip().rstrip(stop), ensure_ascii=False)[1:-1] + rec[mm.end(1):]
    rec = add(rec, zk, u["add_zh"], "。", "。")
    rec = add(rec, ek, u["add_en"], ". ", ".")
    open(path, "w", encoding="utf-8").write(s[:m.start()] + rec + s[m.end():])

# ---- exact edits to existing records
for rel, old, new in SRC.get("existing_edits", []):
    path = f"{APP}/{rel}"
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, (rel, old[:80], s.count(old))
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

print(len(SRC["books"]), "books,", len(SRC["places"]), "places,", len(SRC["lines"]), "scene notes,",
      len(SRC["existing_book_ids"]), "existing places extended,", len(SRC.get("existing_edits", [])), "edits,", len(SRC.get("place_note_updates", {})), "notes extended")
