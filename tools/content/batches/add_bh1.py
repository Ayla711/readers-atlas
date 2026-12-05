"""12-05: Bahrain (tools/selection/bh.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Lucy Caldwell's The Meeting Point is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Tree of Life: the scene of the novel's first real crisis (in the book).
The map (data/bh/geo.js) is Natural Earth admin-1: five governorates (Natural Earth still draws the Central governorate abolished in 2014).
Usage: python3 -I tools/content/batches/add_bh1.py <app_dir> tools/content/batches/coords/add_bh1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bh", DATE)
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
    BK("the-meeting-point", "The Meeting Point", "交汇点", None, "Lucy Caldwell", "露西·考德威尔", "2011", "en", False),
]
OLD = []

places = [
    b.ORIG("bh-tree-of-life", "Tree of Life", "生命之树", *C("bh-tree-of-life"),
        "A mesquite tree more than 400 years old and nearly ten metres high, standing alone on a hill in the desert about 40 km from Manama; no one is quite sure how it survives, and it draws tens of thousands of visitors a year as the supposed site of the Garden of Eden. Lucy Caldwell, born in Belfast in 1981, spent part of her childhood in Bahrain and went back there to research her second novel, The Meeting Point (2011), which won the Dylan Thomas Prize for young writers and the Rooney Prize for Irish Literature; its first real crisis comes at the Tree of Life. Bahrain has no national list that can be used, so it is taken as a recognised classic. The photo shows the tree alone in the sand. The pin uses Wikipedia's coordinates for the tree",
        "离麦纳麦约 40 公里的沙漠里，一座小丘上孤零零地长着一棵四百多年的牧豆树，高近十米；谁也说不清它是怎么活下来的。传说这里就是伊甸园的所在，每年吸引数万游客。1981 年生于贝尔法斯特的露西·考德威尔小时候在巴林住过，后来又回到那里为第二部小说《交汇点》（2011）做调查；这部小说获迪伦·托马斯青年作家奖和鲁尼爱尔兰文学奖，书中第一次真正的危机就发生在生命之树。巴林没有可用的本国名单，所以作为公认的经典破例收入。照片是沙地上孤零零的这棵树。图钉用的是维基百科给这棵树的坐标"),
]

lines = [
    b.S("bh-meeting-point-1", "the-meeting-point", "bh-tree-of-life", "The novel as a whole", "全书",
        "Euan, an Anglican minister, and his wife Ruth leave County Down with their young daughter for Bahrain, expecting an adventure they will cherish; on the night they arrive Euan reveals that he is really there to smuggle Bibles into Saudi Arabia and preach there, a calling that could mean prison or worse. With Euan often away and the war in Iraq declared, Ruth is left alone in their guarded compound and turns to her neighbours, among them Noor, a troubled teenager who has come back to Bahrain to live with her father. A visit with Noor and her handsome cousin Fahid to the Tree of Life brings the first real crisis, as Ruth's faith and her marriage begin to give way.",
        "英国圣公会牧师尤恩和妻子露丝带着年幼的女儿离开唐郡前往巴林，以为这会是一段值得珍藏的冒险；可就在到达的当晚，尤恩透露他真正的目的是把《圣经》偷运进沙特阿拉伯并在那里传教——这可能招来牢狱之灾，甚至更糟。尤恩常常不在家，伊拉克战争又已打响，露丝独自待在戒备森严的住宅区里，只能和邻居们来往，其中有回巴林跟父亲生活的问题少女努尔。露丝和努尔、努尔英俊的表哥法希德一起去看生命之树，引出了第一次真正的危机，露丝的信仰和婚姻都开始动摇。",
        ["Tree of Life"], ["生命之树"], "https://www.goodreads.com/book/show/8611256 ; https://muse.jhu.edu/article/660977 ; https://www.thenationalnews.com/arts-culture/books/a-young-author-talks-about-her-award-winning-novel-set-in-bahrain-1.410779 ; https://www.pw.org/content/irish_novelist_takes_prize_for_young_writers ; https://www.theportobellobookshop.com/9780571270538"),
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

HEAD = "// Bahrain, hand-written content (tools/content/batches/add_bh1.py, 2026-12-05).\n"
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
