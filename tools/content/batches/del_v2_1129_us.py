"""11-29: United States (selection rule v2, tools/selection/us.md): remove from the app the 7 books that were in books.js but had
no place and no line (invisible in the app), and for which no real place was found: The Secret Life of Bees, A Visit from the Goon
Squad, The Known World, Arctic Dreams, The Snowy Day, The Westing Game, Holes. User 11-29: look for a place for each, decide on the
rest later; then agreed not to take them. Rows of tools/selection/us.json whose decision is DEL below.
These books have no lines and no places, so only their book records go; the script asserts that nothing else points at them.

Usage (repo root): python3 -I tools/content/batches/del_v2_1129_us.py .            dry run
                   python3 -I tools/content/batches/del_v2_1129_us.py . --apply    writes; then build_countries.py and validate"""
import glob, json, os, re, sys

APP = sys.argv[1]
APPLY = "--apply" in sys.argv
DEL = "用户定不收：没有真实地点可挂（11-29 逐本看后定），数据里删除"
rows = json.load(open(os.path.join(APP, "tools", "selection", "us.json"), encoding="utf-8"))["rows"]
drop = set()
for r in rows:
    if r["decision"] == DEL:
        assert r["in_app"], r["title"]
        drop.update(r["in_app"].split(", "))
assert len(drop) == 7, drop

for f in glob.glob(os.path.join(APP, "data", "*", "*.js")):
    if os.path.basename(f) in ("lines.js", "places.js"):
        s = open(f, encoding="utf-8").read()
        for b in drop:
            assert f'"{b}"' not in s, (f, b, "still referenced")

RID = re.compile(r'^\s*\{ id: "([^"]+)"')
gone = []
for f in sorted(glob.glob(os.path.join(APP, "data", "*", "books.js"))):
    rows_ = open(f, encoding="utf-8").read().split("\n")
    keep = []
    for line in rows_:
        m = RID.match(line)
        if m and m.group(1) in drop:
            gone.append(m.group(1)); continue
        keep.append(line)
    if APPLY and keep != rows_:
        open(f + ".new", "w", encoding="utf-8").write("\n".join(keep)); os.replace(f + ".new", f)
assert sorted(gone) == sorted(drop), (gone, drop)
print(json.dumps({"apply": APPLY, "books_removed": sorted(gone)}, ensure_ascii=False))
