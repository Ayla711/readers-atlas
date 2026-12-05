"""12-05: San Marino (tools/selection/sm.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Joseph Addison's Remarks on Several Parts of Italy is taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- Monte Titano: the mountain Addison climbed and described (travel book).
The map (data/sm/geo.js) is Natural Earth admin-1: nine castelli (Natural Earth's simplified borders put the hilltop capital inside Borgo Maggiore, so the pin's region is set by hand to the City of San Marino).
Usage: python3 -I tools/content/batches/add_sm1.py <app_dir> tools/content/batches/coords/add_sm1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sm", DATE)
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
    BK("remarks-on-several-parts-of-italy", "Remarks on Several Parts of Italy", "意大利若干地方见闻", None, "Joseph Addison", "约瑟夫·艾迪生", "1705", "en", True),
]
OLD = []

places = [
    b.ORIG("sm-titano", "Monte Titano", "蒂塔诺山", *C("sm-titano"),
        "Limestone ridge on which the City of San Marino stands, crowned by the three towers of the republic, about twenty kilometres inland from Rimini. Tradition says the state began in 301, when Marinus, a Christian stonemason from Dalmatia, withdrew to the mountain as a hermit. Joseph Addison, travelling through Italy in 1701 before he became famous as an essayist, turned aside from the Adriatic coast road to climb it, and gave the little republic a chapter of its own in his Remarks on Several Parts of Italy (1705), one of the most widely read guides of the Grand Tour. San Marino has no national list that can be used, so the book, a travel account long in the public domain, is taken as a recognised classic. The photo shows the Guaita tower and the old town on the ridge. The pin is the mountain",
        "圣马力诺市所在的石灰岩山脊，山顶上立着共和国的三座塔楼，从里米尼往内陆约二十公里。相传这个国家始于 301 年：来自达尔马提亚的基督徒石匠马力诺隐居到这座山上修行。约瑟夫·艾迪生 1701 年游历意大利，那时他还没有以随笔成名；他特地离开亚得里亚海岸的大路上山，并在《意大利若干地方见闻》（1705）里为这个小共和国单写了一章——这本书是“壮游”时代读者最多的指南之一。圣马力诺没有可用的本国名单，所以这部早已进入公版的游记作为公认的经典破例收入。照片是山脊上的瓜伊塔塔楼和老城。图钉标在山上", region="SM-07"),
]

lines = [
    b.S("sm-addison-1", "remarks-on-several-parts-of-italy", "sm-titano", "The Republick of St. Marino", "圣马力诺共和国一章",
        "Addison finds that the whole dominion is one mountain and a few hillocks scattered about its foot, with three castles, three convents and five churches and about five thousand souls. He repeats the inhabitants' account of their founder, St Marino, a Dalmatian mason who worked on the rebuilding of Rimini some thirteen hundred years before and then retired to the mountain as a hermit. He notes the cool vapour that breathes out of holes in the hillside and keeps the wine cellars cold in summer, and describes the government: a council that keeps the name of sixty, two capitaneos chosen every six months, and a judge who must be a foreigner. A rough mountain crowded with people, he reflects, shows what men will endure to live free.",
        "艾迪生发现，这个国家的全部领土就是一座山，加上山脚下散落的几个小丘，有三座城堡、三座修道院、五座教堂，大约五千人。他转述了居民们讲的建国故事：圣马力诺是达尔马提亚的石匠，约一千三百年前参加重修里米尼的工程，之后隐居到这座山上修行。他注意到山坡上的洞穴里不断冒出阴凉的气息，让酒窖在夏天也保持寒冷；他还描述了这里的政府：名义上的“六十人议会”，每六个月选出的两位执政官，以及必须由外邦人担任的法官。他感叹，一座挤满了人的荒山，正说明人们为了自由地生活愿意忍受什么。",
        ["mountain"], ["一座山"], "https://digi.ub.uni-heidelberg.de/diglit/addison1718/0128 ; https://digi.ub.uni-heidelberg.de/diglit/addison1718/0133 ; https://quod.lib.umich.edu/e/ecco/004846589.0001.000?view=toc ; https://www.grandtour.amdigital.co.uk/Documents/Detail/addison-joseph/22268250 ; https://jimclifford.ca/early_encyclopedia_britannica/articles/1823/eb_6th_1823_013632.html ; " + W + "History_of_San_Marino"),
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

HEAD = "// San Marino, hand-written content (tools/content/batches/add_sm1.py, 2026-12-05).\n"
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
