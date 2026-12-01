"""11-30: China: take Quotations from Chairman Mao out again (user, the same evening: 「可把这个毛主席语录给撤了吧」).
It had come in with add_gaps_1130.py as the 10th book of thegreatestbooks.org's list of Chinese books; the rule
"a book found missing is added at once" does not cover it.

Removes the book record, the one place only it used (cn-shaoshan), that place's photo (moved to _to_delete/) and its
row in docs/photo-credits.md, in data/cn and in packs/cn alike. It had no lines.

Usage (repo root): python3 -I tools/content/batches/del_1130_cn.py . [--apply]; then build_countries.py and validate"""
import json, os, re, shutil, sys
APP, APPLY = sys.argv[1], "--apply" in sys.argv
BOOK, PLACE, NAME = "quotations-from-chairman-mao", "cn-shaoshan", "Mao Zedong's Former Residence, Shaoshan"

def write(p, s):
    if APPLY:
        open(p + ".new", "w", encoding="utf-8").write(s); os.replace(p + ".new", p)

def drop_line(p, start):
    lines = open(p, encoding="utf-8").read().split("\n")
    keep = [l for l in lines if not l.lstrip().startswith(start)]
    assert len(lines) - len(keep) == 1, (p, start, len(lines) - len(keep))
    s = "\n".join(keep)
    s = re.sub(r",\n\];\n$", "\n];\n", s)          # the record was the last one: no comma before the bracket
    write(p, s); print("-", p, start)

def pack(name, change):
    p = f"{APP}/packs/cn/{name}"
    s = open(p, encoding="utf-8").read(); d = json.loads(s)
    assert json.dumps(d, ensure_ascii=False, indent=2) + "\n" == s, p
    d = change(d)
    write(p, json.dumps(d, ensure_ascii=False, indent=2) + "\n"); print("-", p)

for f in ("lines.js",):
    assert BOOK not in open(f"{APP}/data/cn/{f}", encoding="utf-8").read()
places = open(f"{APP}/data/cn/places.js", encoding="utf-8").read()
assert places.count(BOOK) == 1 and places.count(f'"{PLACE}"') == 1, "another place uses the book"
drop_line(f"{APP}/data/cn/books.js", '{ id: "%s",' % BOOK)
drop_line(f"{APP}/data/cn/places.js", '{ id: "%s",' % PLACE)
drop_line(f"{APP}/docs/photo-credits.md", "| %s |" % NAME)
pack("books.json", lambda d: [x for x in d if x["id"] != BOOK])
pack("places.json", lambda d: [x for x in d if x["id"] != PLACE])
pack("photos.json", lambda d: {k: v for k, v in d.items() if k != PLACE})
img = f"{APP}/images/places/{PLACE}.jpg"
if APPLY and os.path.exists(img):
    os.makedirs(f"{APP}/_to_delete", exist_ok=True); shutil.move(img, f"{APP}/_to_delete/{PLACE}.jpg")
print("applied" if APPLY else "dry run")
