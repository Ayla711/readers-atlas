"""12-05: Niger (tools/selection/ne.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Abdoulaye Mamani's Sarraounia is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Lougou: the village of the Azna queen and the battle of 1899 (in the book).
The map (data/ne/geo.js) is Natural Earth admin-1: eight regions (seven regions and the capital district of Niamey).
Usage: python3 -I tools/content/batches/add_ne1.py <app_dir> tools/content/batches/coords/add_ne1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ne", DATE)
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
    BK("sarraounia", "Sarraounia", "萨拉乌妮娅", "Sarraounia : le drame de la reine magicienne", "Abdoulaye Mamani", "阿卜杜拉耶·马马尼", "1980", "fr", False),
]
OLD = []

places = [
    b.ORIG("ne-lougou", "Lougou", "卢古", *C("ne-lougou"),
        "Village near Dogondoutchi in south-western Niger, seat of the Azna queens, whose title, sarraounia, is Hausa for queen or female chief. In April 1899, while most chiefs submitted to the French, Sarraounia Mangou fought the Voulet–Chanoine column here at the Battle of Lougou. Abdoulaye Mamani (1932–1993), a poet and trade unionist born in Zinder, used written archives and the oral traditions of the area for his novel Sarraounia (1980), which Med Hondo made into a film in 1986. Niger has no national list that can be used, so it is taken as a recognised classic. The photo shows the dirt road and open country at Lougou. The pin uses the Wikidata coordinates of Lougou",
        "尼日尔西南部多贡杜奇附近的一个村子，是阿兹纳人女王的驻地；女王的称号“萨拉乌妮娅”在豪萨语里就是“女王、女首领”的意思。1899 年 4 月，多数首领都向法国人屈服，萨拉乌妮娅·曼古却在这里的卢古之战中迎击武莱–沙努安远征队。生于津德尔的诗人、工会活动家阿卜杜拉耶·马马尼（1932–1993）利用文献档案和当地的口头传说写成小说《萨拉乌妮娅》（1980），1986 年梅德·翁多把它拍成了电影。尼日尔没有可用的本国名单，所以作为公认的经典破例收入。照片是卢古的土路和旷野。图钉用的是维基数据给卢古的坐标"),
]

lines = [
    b.S("ne-sarraounia-1", "sarraounia", "ne-lougou", "The novel as a whole", "全书",
        "Sarraounia, queen and priestess of the Azna of Lougou, skilled in both war and magic, hears of the atrocities committed by the French column of Captains Voulet and Chanoine as it marches east in 1899, and decides to resist rather than submit as other chiefs have done. The column's African soldiers are afraid of her and her magic. The French win the battle at Lougou, but the novel gives the victory to her: Voulet and his officers come out of the story badly, while Sarraounia passes into legend.",
        "1899 年，阿兹纳人的女王兼女祭司萨拉乌妮娅既善用兵、又通法术。她听说武莱和沙努安两位上尉率领的法国远征队一路东进、暴行累累，决定抵抗，而不像别的首领那样屈服。远征队里的非洲士兵都害怕她和她的法术。卢古一战法国人打赢了，小说却把胜利留给了她：武莱和他的军官们在故事里形象很糟，萨拉乌妮娅则成了传奇。",
        ["Lougou"], ["卢古"], W + "Abdoulaye_Mamani ; " + W + "Battle_of_Lougou ; https://www.themodernnovel.org/?p=5558 ; https://library.kab.ac.ug/Record/doaj-art-b2e4247f1b714043ba2ee919b54d096c"),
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

HEAD = "// Niger, hand-written content (tools/content/batches/add_ne1.py, 2026-12-05).\n"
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
