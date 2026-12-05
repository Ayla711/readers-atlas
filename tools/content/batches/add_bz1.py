"""12-05: Belize (tools/selection/bz.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Zee Edgell's Beka Lamb is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Belize City: Beka's home town (in the book).
The map (data/bz/geo.js) is Natural Earth admin-1: six districts.
Usage: python3 -I tools/content/batches/add_bz1.py <app_dir> tools/content/batches/coords/add_bz1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bz", DATE)
ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def BK(id, title, zh, orig, author, author_zh, year, lang, pd, aliases=()):
    a = ALL.get(author) or (author, author_zh, None)
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2]: d["author_orig"] = a[2]
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=None)
    if aliases: d["aliases"] = list(aliases)
    return d


books = [
    BK("beka-lamb", "Beka Lamb", "贝卡·兰姆", None, "Zee Edgell", "齐·埃杰尔", "1982", "en", False),
]
OLD = []

places = [
    b.ORIG("bz-belize-city", "Belize City", "伯利兹城", *C("bz-belize-city"),
        "Largest city of Belize, on the coast at the mouth of Haulover Creek, the capital of British Honduras. Zee Edgell (1940–2020) was born here and went to St Catherine Academy, a girls' school in the city. Her first novel, Beka Lamb (1982), published the year after independence, was the first novel to come out in the new nation; it won the Fawcett Society Book Prize and in 2022 was chosen for the Big Jubilee Read of seventy books by Commonwealth writers. Belize has no national list that can be used, so it is taken as a recognised classic. The photo shows the harbour of Belize City. The pin is the city",
        "伯利兹最大的城市，位于霍洛弗河入海口的海岸边，曾是英属洪都拉斯的首府。齐·埃杰尔（1940–2020）生在这里，在城里的女子学校圣凯瑟琳学院读书。她的第一部小说《贝卡·兰姆》（1982）在伯利兹独立后第二年出版，是这个新国家出版的第一部小说；它获福塞特协会图书奖，2022 年入选英联邦作家七十部作品的“女王登基七十周年书单”。伯利兹没有可用的本国名单，所以作为公认的经典破例收入。照片是伯利兹城的港湾。图钉标在城里"),
]

lines = [
    b.S("bz-beka-lamb-1", "beka-lamb", "bz-belize-city", "The novel as a whole", "全书",
        "Belize City, in the early 1950s: fourteen-year-old Beka Lamb has to tell her parents that she has failed to pass to the next grade at her Catholic high school. Told largely in one long flashback, the novel follows a year in the life of Beka and her family, her friendship with Toycie Qualo, seventeen, whose tragedy Beka is spared, the stirrings of the nationalist movement and the weight of the Catholic Church and of colour and class in a small colonial town. Beka overcomes her habit of lying and in the end wins the essay prize, knowing that Toycie would have won it had she lived.",
        "20 世纪 50 年代初的伯利兹城：十四岁的贝卡·兰姆得告诉父母，她没能在天主教中学升级。小说大部分用一段长长的倒叙写成，记录贝卡和她一家一年间的生活，写她和十七岁的托伊茜·夸洛的友谊——托伊茜遭遇了不幸，贝卡则幸免于难——也写民族主义运动的萌动，以及天主教会、肤色和阶层在这个殖民地小城里的分量。贝卡改掉了撒谎的毛病，最后赢得了征文奖，她知道，如果托伊茜还活着，这个奖本该是她的。",
        ["Belize City"], ["伯利兹城"], W + "Beka_Lamb ; " + W + "Zee_Edgell ; https://www.librarything.com/work/960895 ; https://www.goshen.edu/academics/?p=18716 ; https://www.hachette.co.uk/titles/zee-edgell/beka-lamb/9781398340473"),
]


def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
new_b, new_p = {x["id"] for x in books}, {x["id"] for x in places}
assert not new_b & all_books, new_b & all_books
assert all(o in all_books for o in OLD)
assert new_p == set(CO), new_p ^ set(CO)
for l in lines: assert l["book_id"] in new_b | set(OLD) and l["place_ids"][0] in new_p, l["id"]
assert {l["book_id"] for l in lines} == new_b | set(OLD)

HEAD = "// Belize, hand-written content (tools/content/batches/add_bz1.py, 2026-12-05).\n"
def write(name, key, entries, extra=""):
    os.makedirs(os.path.dirname(b.data(name)), exist_ok=True)
    with open(b.data(name) + ".new", "w", encoding="utf-8") as fh:
        fh.write(HEAD + extra + "window.RA_DATA = window.RA_DATA || {};\nwindow.RA_DATA." + key + " = [\n"
                 + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n")
    os.replace(b.data(name) + ".new", b.data(name))
if __name__ == "__main__":
    for f in ("books.js", "places.js", "lines.js"):
        assert not os.path.exists(b.data(f)), ("already there", f)
    write("books.js", "books", books)
    write("places.js", "places", places, "// Each place's admin-1 region is worked out from its coordinates by app.js.\n")
    write("lines.js", "lines", lines)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
