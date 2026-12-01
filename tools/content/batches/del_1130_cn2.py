"""11-30: China: take Wild Swans out (user, the same evening, after Quotations from Chairman Mao: 「这本也删掉」).
It had come in with add_gaps_1130.py (9th on thegreatestbooks.org's list of Chinese books).

Removes the book record, its one scene note (cn-ws-s1), the one place only it used (cn-jinzhou), that place's photo
(moved to _to_delete/) and its row in docs/photo-credits.md, in data/cn and in packs/cn alike.

Usage (repo root): python3 -I tools/content/batches/del_1130_cn2.py . [--apply]; then build_countries.py and validate"""
import json, os, shutil, sys
APP, APPLY = sys.argv[1], "--apply" in sys.argv
BOOK, LINE, PLACE, NAME = "wild-swans", "cn-ws-s1", "cn-jinzhou", "Jinzhou"

def write(p, s):
    if APPLY:
        open(p + ".new", "w", encoding="utf-8").write(s); os.replace(p + ".new", p)

def drop_line(p, start):
    lines = open(p, encoding="utf-8").read().split("\n")
    keep = [l for l in lines if not l.lstrip().startswith(start)]
    assert len(lines) - len(keep) == 1, (p, start, len(lines) - len(keep))
    s = "\n".join(keep)
    if s.endswith(",\n];\n"): s = s[:-5] + "\n];\n"
    write(p, s); print("-", p, start)

def pack(name, change):
    p = f"{APP}/packs/cn/{name}"
    s = open(p, encoding="utf-8").read(); d = json.loads(s)
    assert json.dumps(d, ensure_ascii=False, indent=2) + "\n" == s, p
    write(p, json.dumps(change(d), ensure_ascii=False, indent=2) + "\n"); print("-", p)

places = open(f"{APP}/data/cn/places.js", encoding="utf-8").read()
lines = open(f"{APP}/data/cn/lines.js", encoding="utf-8").read()
assert places.count(f'"{BOOK}"') == 1 and lines.count(f'"{BOOK}"') == 1 and lines.count(f'"{PLACE}"') == 1, "the book or the place is used elsewhere"
drop_line(f"{APP}/data/cn/books.js", '{ id: "%s",' % BOOK)
drop_line(f"{APP}/data/cn/lines.js", '{ id: "%s",' % LINE)
drop_line(f"{APP}/data/cn/places.js", '{ id: "%s",' % PLACE)
drop_line(f"{APP}/docs/photo-credits.md", "| %s |" % NAME)
pack("books.json", lambda d: [x for x in d if x["id"] != BOOK])
pack("lines.json", lambda d: [x for x in d if x["id"] != LINE])
pack("places.json", lambda d: [x for x in d if x["id"] != PLACE])
pack("photos.json", lambda d: {k: v for k, v in d.items() if k != PLACE})
img = f"{APP}/images/places/{PLACE}.jpg"
if APPLY and os.path.exists(img):
    os.makedirs(f"{APP}/_to_delete", exist_ok=True); shutil.move(img, f"{APP}/_to_delete/{PLACE}.jpg")
print("applied" if APPLY else "dry run")
