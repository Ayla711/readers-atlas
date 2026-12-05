"""12-05: Grenada (tools/selection/gd.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Paule Marshall's Praisesong for the Widow is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Carriacou: the island of the excursion and the Big Drum (in the book).
The map (data/gd/geo.js) is Natural Earth admin-1: six parishes and the dependency of Carriacou and Petite Martinique.
Usage: python3 -I tools/content/batches/add_gd1.py <app_dir> tools/content/batches/coords/add_gd1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "gd", DATE)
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
    BK("praisesong-for-the-widow", "Praisesong for the Widow", "寡妇颂歌", None, "Paule Marshall", "葆拉·马歇尔", "1983", "en", False),
]
OLD = []

places = [
    b.ORIG("gd-carriacou", "Carriacou", "卡里亚库岛", *C("gd-carriacou"),
        "Largest of the Grenadines belonging to Grenada, north-east of the main island, its chief town Hillsborough. The island is known for the Big Drum, or Nation, dance, in which families honour the African peoples their ancestors came from. Paule Marshall (1929–2019), born in Brooklyn to parents from Barbados, made an excursion to Carriacou the turning point of Praisesong for the Widow (1983), which won the American Book Award. Grenada has no national list that can be used, so it is taken as a recognised classic. The photo shows a boat in a bay of Carriacou. The pin is the island",
        "格林纳达所属格林纳丁斯群岛中最大的一座，在主岛东北方，主要城镇是希尔斯伯勒。岛上以“大鼓舞”（又称“民族舞”）闻名，各家各户借这种舞蹈纪念祖先所来自的非洲民族。葆拉·马歇尔（1929–2019）生在布鲁克林，父母来自巴巴多斯；她在《寡妇颂歌》（1983）中，把一次去卡里亚库的出游写成全书的转折点。这部小说获得美国图书奖。格林纳达没有可用的本国名单，所以作为公认的经典破例收入。照片是卡里亚库岛一处海湾里的小船。图钉标在岛上"),
]

lines = [
    b.S("gd-praisesong-1", "praisesong-for-the-widow", "gd-carriacou", "Lave Tete and The Beg Pardon", "《洗头》与《求恕》",
        "Avey Johnson, a sixty-four-year-old widow from North White Plains, New York, walks off a Caribbean cruise after a troubling dream about her great-aunt Cuney and finds herself in Grenada, where people are leaving for the yearly excursion to Carriacou. At her hotel she breaks down and at last mourns her husband Jay, dead four years. An old rum-shop keeper, Lebert Joseph, persuades her to make the crossing; on the island she watches the Big Drum dances, first as an onlooker, then joins them. She resolves to sell her house and move to her great-aunt's Tatem, in South Carolina, to tell her grandchildren their history.",
        "纽约北怀特普莱恩斯六十四岁的寡妇埃维·约翰逊，在一个关于姑婆库尼的不安的梦之后，提前离开了加勒比海游轮，来到格林纳达；这里的人们正要动身去卡里亚库，参加一年一度的出游。她在旅馆里崩溃了，终于为去世四年的丈夫杰伊痛哭一场。开朗姆酒铺的老人勒伯特·约瑟夫劝她一同渡海；在岛上，她看大鼓舞，起初只是旁观，后来也加入了舞者。她决定卖掉房子，搬到姑婆住过的南卡罗来纳州塔特姆，把家族的历史讲给孙辈听。",
        ["Carriacou"], ["卡里亚库"], W + "Praisesong_for_the_Widow ; " + W + "Paule_Marshall ; " + W + "Carriacou"),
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

HEAD = "// Grenada, hand-written content (tools/content/batches/add_gd1.py, 2026-12-05).\n"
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
