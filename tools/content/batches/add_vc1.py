"""12-05: Saint Vincent and the Grenadines (tools/selection/vc.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so H. Nigel Thomas's Spirits in the Dark is taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- Kingstown: capital of the island that the novel's Isabella Island stands for (real-life model).
The map (data/vc/geo.js) is Natural Earth admin-1: six parishes.
Usage: python3 -I tools/content/batches/add_vc1.py <app_dir> tools/content/batches/coords/add_vc1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "vc", DATE)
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
    BK("spirits-in-the-dark", "Spirits in the Dark", "黑暗中的灵", None, "H. Nigel Thomas", "H. 奈杰尔·托马斯", "1993", "en", False),
]
OLD = []

places = [
    b.PROTO("vc-kingstown", "Kingstown: the island of Spirits in the Dark", "金斯敦：《黑暗中的灵》的岛", *C("vc-kingstown"),
        "Capital of Saint Vincent and the Grenadines, on a bay at the southwest end of Saint Vincent. H. Nigel Thomas was born on Saint Vincent in 1947 and left for Montreal at twenty-one, where he became a professor of literature. His first novel, Spirits in the Dark (1993), a finalist for the Hugh MacLennan Prize for Fiction and later published in Heinemann's Caribbean Writers Series, is set on Isabella Island, an invented island that readers take as a stand-in for Saint Vincent. The pin is the capital of the island the novel draws on. Saint Vincent and the Grenadines has no national list that can be used, so it is taken under the rule for countries with few books. The photo shows Kingstown climbing the hills above its harbour. The pin is the town",
        "圣文森特和格林纳丁斯首都，位于圣文森特岛西南端的海湾边。H. 奈杰尔·托马斯 1947 年生在圣文森特，二十一岁去了蒙特利尔，后来成为文学教授。他的第一部小说《黑暗中的灵》（1993）入围休·麦克伦南小说奖决选，后来收入海涅曼“加勒比作家丛书”；故事发生在虚构的“伊莎贝拉岛”，读者认为它就是圣文森特的化身。图钉标在小说所依托的这座岛的首府。圣文森特和格林纳丁斯没有可用的本国名单，按“书少的国家”的办法破例收入。照片是从港口向山坡上延伸的金斯敦。图钉标在镇上"),
]

lines = [
    b.S("vc-spirits-1", "spirits-in-the-dark", "vc-kingstown", "The novel as a whole", "全书",
        "Jerome Quashee grows up poor, clever and Black on Isabella Island, a society sharply divided by colour and class. He wins a place at the island's elite school, is expelled, and sees his hopes of university vanish; he settles into a modest post in the civil service. All the while he hides, even from himself, that he is drawn to men, and the strain breaks him more than once. The novel is framed by a ritual: under the guidance of a spiritual leader, Pointer Francis, Jerome is shut away from the outside world so that he can look clearly into his past and at last accept who he is.",
        "杰罗姆·夸希在伊莎贝拉岛长大，贫穷、聪明，是个黑人孩子；这个社会被肤色和阶层割裂得泾渭分明。他考进岛上的精英学校，又被开除，上大学的希望化为泡影，后来在政府里谋了个不起眼的职位。这些年里，他一直隐瞒自己喜欢男人——甚至对自己也隐瞒——这种压力不止一次把他压垮。小说以一场仪式为框架：在精神导师“引路人”弗朗西斯的指引下，杰罗姆与外界隔绝，好看清自己的过去，最终接受自己是谁。",
        ["Isabella Island"], ["伊莎贝拉岛"], "https://www.themodernnovel.org/?p=5997 ; https://quebecbooks.qwf.org/?p=6713 ; https://wom.de/books/detail/-/art/h-nigel-thomas-spirits-in-the-dark/hnum/11757402 ; https://vehiculepress.com/?p=2038 ; https://www.cbc.ca/1.7474043 ; https://quebecbooks.qwf.org/authors/thomas-h-nigel/"),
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

HEAD = "// Saint Vincent and the Grenadines, hand-written content (tools/content/batches/add_vc1.py, 2026-12-05).\n"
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
