"""12-05: Saint Kitts and Nevis (tools/selection/kn.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Caryl Phillips's A State of Independence is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Basseterre: capital of the island the novel's unnamed island is modelled on (real-life model).
The map (data/kn/geo.js) is Natural Earth admin-1: fourteen parishes.
Usage: python3 -I tools/content/batches/add_kn1.py <app_dir> tools/content/batches/coords/add_kn1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "kn", DATE)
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
    BK("a-state-of-independence", "A State of Independence", "独立之邦", None, "Caryl Phillips", "卡里尔·菲利普斯", "1986", "en", False),
]
OLD = []

places = [
    b.PROTO("kn-basseterre", "Basseterre: the island of A State of Independence", "巴斯特尔：《独立之邦》的岛", *C("kn-basseterre"),
        "Capital of Saint Kitts and Nevis, on the southwest coast of Saint Kitts. Caryl Phillips was born on Saint Kitts in 1958 and taken to England as a baby; he grew up in Leeds. His second novel, A State of Independence (1986), is set on a Caribbean island that it never names, on the eve of its independence from Britain; critics read the island as closely modelled on Saint Kitts, which became independent in 1983. The pin is the capital of the island the novel draws on. Saint Kitts and Nevis has no national list that can be used, so it is taken as a recognised classic. The photo shows Basseterre from the water. The pin is the town",
        "圣基茨和尼维斯首都，位于圣基茨岛西南岸。卡里尔·菲利普斯 1958 年生在圣基茨，襁褓中就被带到英国，在利兹长大。他的第二部小说《独立之邦》（1986）写的是一座始终没有点名的加勒比海岛屿，时间正是它脱离英国独立的前夕；评论家认为这座岛的原型就是 1983 年独立的圣基茨。图钉标在小说所依托的这座岛的首府。圣基茨和尼维斯没有可用的本国名单，所以作为公认的经典破例收入。照片是从海上望见的巴斯特尔。图钉标在镇上"),
]

lines = [
    b.S("kn-independence-1", "a-state-of-independence", "kn-basseterre", "The novel as a whole", "全书",
        "Bertram Francis left the island at nineteen on a scholarship to study law in England; he never finished his degree and spent twenty aimless years in London. He comes home in the days before independence, hoping to start a business that will not make him dependent on the white man. Over his first three days back he finds himself a stranger to his family and to the people he left behind, whose resentment is matched only by the cynicism of old friends who have prospered under the new regime, while the island prepares to celebrate its freedom.",
        "伯特伦·弗朗西斯十九岁时拿着奖学金离开这座岛，去英国学法律；他始终没拿到学位，在伦敦漫无目的地过了二十年。独立前夕，他回到家乡，希望做点“不必依赖白人”的生意。回来的头三天里，他发现自己在家人和当年被他撇下的人们面前成了陌生人；这些人心怀怨恨，而在新政权下发达起来的老朋友们则对他冷嘲热讽，与此同时，岛上正准备庆祝自己的自由。",
        ["Bertram Francis"], ["伯特伦·弗朗西斯"], "https://www.kirkusreviews.com/book-reviews/a/caryl-phillips-4/a-state-of-independence/ ; https://publishersweekly.com/9780020150800 ; https://journalhosting.ucalgary.ca/index.php/ariel/article/view/35425/29098 ; https://english.yale.edu/publications/state-independence ; https://www.penguinrandomhouse.com/books/130560/a-state-of-independence-by-caryl-phillips/ ; " + W + "Caryl_Phillips"),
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

HEAD = "// Saint Kitts and Nevis, hand-written content (tools/content/batches/add_kn1.py, 2026-12-05).\n"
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
