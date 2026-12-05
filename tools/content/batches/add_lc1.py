"""12-05: Saint Lucia (tools/selection/lc.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Derek Walcott's Omeros is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Gros Islet: the fishing village of Achille and Hector (in the book).
The map (data/lc/geo.js) is Natural Earth admin-1: eleven quarters.
Usage: python3 -I tools/content/batches/add_lc1.py <app_dir> tools/content/batches/coords/add_lc1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "lc", DATE)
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
    BK("omeros", "Omeros", "奥美罗斯", None, "Derek Walcott", "德里克·沃尔科特", "1990", "en", False),
]
OLD = []

places = [
    b.ORIG("lc-gros-islet", "Gros Islet", "格罗斯伊斯勒", *C("lc-gros-islet"),
        "Fishing village at the northern tip of Saint Lucia, beside Rodney Bay, known for its Friday-night street party. Derek Walcott (1930–2017), born in Castries, set his book-length poem Omeros (1990) among the fishermen of Gros Islet, giving them the names of Homer's heroes; when he received the Nobel Prize in Literature in 1992, the Swedish Academy singled the poem out as his major work. Saint Lucia has no national list that can be used, so it is taken as a recognised classic. The photo shows Rodney Bay, beside Gros Islet, from the top of Pigeon Island. The pin is the village",
        "圣卢西亚北端的渔村，紧挨着罗德尼湾，以每周五晚上的街头派对出名。生于卡斯特里的德里克·沃尔科特（1930–2017）把长诗《奥美罗斯》（1990）安放在格罗斯伊斯勒的渔民中间，给他们起了荷马史诗里英雄的名字；1992 年他获得诺贝尔文学奖时，瑞典学院特别点出这部长诗是他的重要作品。圣卢西亚没有可用的本国名单，所以作为公认的经典破例收入。照片是从鸽子岛山顶望见的格罗斯伊斯勒旁的罗德尼湾。图钉标在村里"),
]

lines = [
    b.S("lc-omeros-1", "omeros", "lc-gros-islet", "The poem as a whole", "全诗",
        "Written in seven books in a loose three-line stanza that recalls Dante's terza rima, the poem follows two fishermen of the village, Achille and Hector, who quarrel over Helen, a beautiful housemaid; Hector gives up the sea to drive a passenger van for tourists. Around them move Philoctete, a fisherman with a wound that will not heal, the blind Seven Seas, who stands for Homer, and Major Plunkett, a retired English officer, and his wife Maud. In a sunstroke vision Achille travels back to the African village of his ancestors, and the poet himself enters the poem, journeying to Massachusetts and to Europe and back to the island.",
        "全诗分七卷，用一种松散的三行诗节写成，让人想起但丁的三韵句。诗中写村里的两个渔民阿基尔和赫克托耳，为美丽的女佣海伦争风吃醋；赫克托耳后来离开大海，开起了给游客坐的面包车。他们身边还有伤口始终不愈的渔民菲罗克泰特、代表荷马的盲人“七海”，以及退役的英国军官普伦基特少校和妻子莫德。阿基尔中暑后在幻觉中回到祖先的非洲村庄；诗人自己也走进诗里，去了美国马萨诸塞州和欧洲，又回到岛上。",
        ["Achille", "Hector"], ["阿基尔", "赫克托耳"], W + "Omeros ; https://literariness.org/2025/06/28/analysis-of-derek-walcotts-omeros/ ; https://www.nybooks.com/articles/1991/03/07/achilles-in-the-caribbean/ ; https://www.ebsco.com/research-starters/literature-and-writing/omeros-derek-walcott"),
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

HEAD = "// Saint Lucia, hand-written content (tools/content/batches/add_lc1.py, 2026-12-05).\n"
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
