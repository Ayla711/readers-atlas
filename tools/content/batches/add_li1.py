"""12-05: Liechtenstein (tools/selection/li.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Benjamin Quaderer's Für immer die Alpen is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Vaduz: Johann Kaiser's birthplace (in the book).
The map (data/li/geo.js) is Natural Earth admin-1: eleven municipalities.
Usage: python3 -I tools/content/batches/add_li1.py <app_dir> tools/content/batches/coords/add_li1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "li", DATE)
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
    BK("fur-immer-die-alpen", "Für immer die Alpen", "永远的阿尔卑斯", None, "Benjamin Quaderer", "本雅明·夸德雷尔", "2020", "de", False, ["Forever the Alps"]),
]
OLD = []

places = [
    b.ORIG("li-vaduz", "Vaduz", "瓦杜兹", *C("li-vaduz"),
        "Capital of Liechtenstein, on the Rhine plain below the prince's castle. Benjamin Quaderer, born in 1989 in Feldkirch, Austria, and brought up in Liechtenstein, made a man born in Vaduz the narrator of his first novel, Für immer die Alpen (2020), which won the Rauriser Literaturpreis, the debut prize of lit.Cologne and the Uwe Johnson Förderpreis. His hero is modelled on Heinrich Kieber, who stole client data from a Liechtenstein bank owned by the princely house and in 2008 sold it to foreign tax authorities, above all Germany's. Liechtenstein has no national list that can be used, so it is taken as a recognised classic. The photo shows Vaduz Castle on the hillside above the town. The pin is the town",
        "列支敦士登首都，位于亲王城堡下方的莱茵河平原上。本雅明·夸德雷尔 1989 年生于奥地利费尔德基希，在列支敦士登长大；他的第一部小说《永远的阿尔卑斯》（2020）以一个生在瓦杜兹的男人为叙述者，获得了劳里斯文学奖、科隆文学节处女作奖和乌韦·约翰逊促进奖。主人公的原型是海因里希·基伯——他从亲王家族名下的一家列支敦士登银行窃取客户资料，2008 年卖给外国税务机关，主要是德国。列支敦士登没有可用的本国名单，所以作为公认的经典破例收入。照片是镇子上方山坡上的瓦杜兹城堡。图钉标在镇上"),
]

lines = [
    b.S("li-alpen-1", "fur-immer-die-alpen", "li-vaduz", "The novel as a whole", "全书",
        "Johann Kaiser, born in Vaduz on 31 March 1965, the son of an amateur photographer and a Spanish mother, writes down his own life in an attempt to take back control of how it is told: having stolen data from a bank in the principality, he has become the little country's public enemy number one. He begins with an unhappy childhood, when his mother leaves the family, and follows his career as a confidence trickster across the world up to the theft and its aftermath. Reviewers read the long picaresque novel as a sharp portrait of Liechtenstein and of the power of money and of storytelling.",
        "约翰·凯泽 1965 年 3 月 31 日生在瓦杜兹，父亲是业余摄影师，母亲是西班牙人。他偷了公国一家银行的数据，成了这个小国的“头号公敌”，于是提笔写下自己的一生，想夺回讲述这段人生的权力。他从不幸的童年写起——母亲离开了这个家——一路写到自己在世界各地当骗子的经历，直到那次窃取数据和之后的风波。评论家把这部长篇流浪汉小说读作一幅犀利的列支敦士登肖像，也是一部关于金钱和讲故事的力量的小说。",
        ["Vaduz"], ["瓦杜兹"], "https://www.lesejury.de/benjamin-quaderer/buecher/fuer-immer-die-alpen/9783630876139 ; https://www.goethe.de/ins/bg/de/kul/bib/ro/21978283.html ; https://perlentaucher.de/buch/benjamin-quaderer/fuer-immer-die-alpen.html ; https://literaryreview.co.uk/?p=14616 ; https://www.derstandard.at/story/2000124255582/rauriser-literaturpreis-2021-geht-an-benjamin-quaderer ; https://www.penguin.de/autoren/benjamin-quaderer/676292"),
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

HEAD = "// Liechtenstein, hand-written content (tools/content/batches/add_li1.py, 2026-12-05).\n"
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
