"""12-01: Life Is a Dream, 6 on Spain's list on thegreatestbooks.org (read 12-01 in the live site,
tools/selection/verify/src_1201/portraits_batch1_1201.txt), was not on the atlas. The reader's rule: a book found
missing is added at once.

The play is set in an imagined Poland, with no real place in it, so it is put where Madrid keeps Calderón: the Plaza
de Santa Ana, with his statue (1880) in front of the Teatro Español, the old Corral del Príncipe where the plays of
the Golden Age were staged. The Mayor of Zalamea, his other play on the map, is listed there too.
The note is in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_es_1201.json.

Usage: python3 -I add_es_1201.py <app_dir> <coords.json>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
ONLY = sys.argv[3:]
DATE = "2026-12-01"
W, PLW = b.W, "https://pl.wikipedia.org/wiki/"

ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))

def BK(id, title, zh, orig, author, year, lang, pd, aliases=(), author_zh=None, author_orig=None):
    """a book record; an author the atlas already has keeps the spelling and the Chinese name it has there"""
    a = ALL.get(author) or (author, author_zh, author_orig)
    assert a[1], author
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2] or author_orig: d["author_orig"] = a[2] or author_orig
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=None)
    if aliases: d["aliases"] = list(aliases)
    return d

def C(pid):
    c = CO[pid]
    return c["lat"], c["lon"], c["st"], c["su"]
def ORIG(pid, name, zh, en, zhn, ids, src): return b.ORIG(pid, name, zh, *C(pid), en, zhn, book_ids=ids, fact_source=src)
def PROTO(pid, name, zh, en, zhn, ids, src): return b.PROTO(pid, name, zh, *C(pid), en, zhn, book_ids=ids, fact_source=src)
def PIL(pid, name, zh, en, zhn, ids, src): return b.PIL(pid, name, zh, *C(pid), en, zhn, ids, fact_source=src)

def es():
    books = [BK("vida-es-sueno", "Life Is a Dream", "人生如梦", "La vida es sueño", "Pedro Calderón de la Barca", "1635", "es", True, ["La vida es sueno", "Segismundo", "King Basilio", "Rosaura", "塞希斯蒙多"])]
    places = [
        PIL("es-plaza-santa-ana", "Plaza de Santa Ana and Teatro Español, Madrid", "马德里圣安娜广场与西班牙剧院",
            "The square at the heart of Madrid's Barrio de las Letras. On its east side stands the Teatro Español, the city's oldest theatre, which began as the Corral del Príncipe, one of the open-air playhouses of the Golden Age; in front of it sits a statue of Calderón, unveiled in 1880. In his Life Is a Dream, Segismundo, prince of Poland, has been kept in a tower since birth because of a prophecy, is brought to court for one day, and is told afterwards that it was all a dream",
            "马德里“文学区”中心的广场。东边是马德里最老的剧院西班牙剧院，它的前身是黄金世纪的露天剧场“王子剧场”；剧院门前坐着卡尔德隆的雕像，1880 年落成。他的《人生如梦》里，波兰王子塞希斯蒙多因为一个预言从小被关在塔里，被带到宫中做了一天王子，事后人们告诉他，那不过是一场梦",
            ["vida-es-sueno", "alcalde-de-zalamea"], W + "Plaza_de_Santa_Ana ; https://es.wikipedia.org/wiki/Teatro_Espa%C3%B1ol ; " + W + "Life_Is_a_Dream"),
    ]
    return books, places, [], {}

def ids(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))

def attach_data(path, pid, new):
    """add book ids to the book_ids of one existing place record (one record per line)"""
    out, hit = [], False
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.lstrip().startswith('{ id: "%s",' % pid):
            hit = True
            m = re.search(r'book_ids: (\[[^\]]*\])', line)
            if m:
                cur = json.loads(m.group(1))
                line = line[:m.start(1)] + json.dumps(cur + [i for i in new if i not in cur], ensure_ascii=False) + line[m.end(1):]
            else:
                k = line.rstrip().rstrip(",")
                assert k.endswith(" }"), pid
                line = k[:-2] + ", book_ids: " + json.dumps(new, ensure_ascii=False) + " }" + ("," if line.rstrip().endswith(",") else "")
        out.append(line)
    assert hit, pid
    open(path + ".new", "w", encoding="utf-8").write("\n".join(out)); os.replace(path + ".new", path)

if __name__ == "__main__":
    known = set()
    for f in glob.glob(f"{APP}/data/*/books.js"): known |= ids(f)
    for code, fn in (("es", es),):
        if ONLY and code not in ONLY: continue
        b.init(APP, "", code, DATE)
        books, places, lines, attach = fn()
        ob, op, ol = ids(b.data("books.js")), ids(b.data("places.js")), ids(b.data("lines.js"))
        nb, np_, nl = {x["id"] for x in books}, {x["id"] for x in places}, {x["id"] for x in lines}
        assert not nb & known and not np_ & op and not nl & ol, (code, nb & known, np_ & op, nl & ol)
        bids, pids = nb | known, np_ | op
        for l in lines: assert l["book_id"] in bids and all(p in pids for p in l["place_ids"]), l["id"]
        for p in places: assert all(i in bids for i in p["book_ids"]), p["id"]
        for pid, new in attach.items(): assert pid in op and all(i in bids for i in new), pid
        covered = {l["book_id"] for l in lines} | {i for p in places for i in p["book_ids"]} | {i for v in attach.values() for i in v}
        assert not nb - covered, (code, nb - covered)
        M = "12-01: books found missing against Spain's list on thegreatestbooks.org (tools/content/batches/add_es_1201.py)"
        if books: b.append(b.data("books.js"), books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
