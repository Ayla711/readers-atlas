"""12-07: the authors the coverage audit (docs/coverage-audit-1207.md) found missing, with their books, places and scene
notes, all status draft. The content was drafted in six regional groups, checked claim by claim against fetched pages by
independent reviewers, corrected, and collected in missing_authors_1207.json next to this script
(docs/additions-proposal-1207.md has the review table). Owner's rules applied: no school pins (hometown, house, grave or
memorial instead), no quotation from in-copyright books, Chinese titles from a mainland edition or marked unpublished.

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
SRC = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "missing_authors_1207.json"), encoding="utf-8"))
M = "12-07: missing authors from the coverage audit (tools/content/batches/add_missing_authors_1207.py)"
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
                p["note_en"].rstrip().rstrip("."), p["note_zh"].rstrip().rstrip("。"))
        t = p["place_type"]
        if t == "original":
            recs.append(b.ORIG(*args, **kw))
        elif t == "prototype":
            recs.append(b.PROTO(*args, **kw))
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

# ---- exact edits to existing records
for rel, old, new in SRC["existing_edits"]:
    path = f"{APP}/{rel}"
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, (rel, old[:80], s.count(old))
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

print(len(SRC["books"]), "books,", len(SRC["places"]), "places,", len(SRC["lines"]), "scene notes,",
      len(SRC["existing_book_ids"]), "existing places extended,", len(SRC["existing_edits"]), "edits")
