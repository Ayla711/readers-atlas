"""12-05: Marshall Islands (tools/selection/mh.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Robert Barclay's Melal is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Ebeye: Rujen Keju's home islet (in the book).
The map (data/mh/geo.js) is Natural Earth admin-1: the Ralik and Ratak chains (the map is framed on Kwajalein Atoll).
Usage: python3 -I tools/content/batches/add_mh1.py <app_dir> tools/content/batches/coords/add_mh1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mh", DATE)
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
    BK("melal", "Melal", "梅拉尔", None, "Robert Barclay", "罗伯特·巴克利", "2002", "en", False, ["Melal: A Novel of the Pacific", "Meļaļ"]),
]
OLD = []

places = [
    b.ORIG("mh-ebeye", "Ebeye", "埃贝耶", *C("mh-ebeye"),
        "Small islet of Kwajalein Atoll, a few kilometres north of Kwajalein Island, home of the United States Army's missile-testing range. Marshall Islanders who work on the base live crowded together on Ebeye, while the American community lives on Kwajalein. Robert Barclay, who spent much of his childhood on Kwajalein, set his first novel, Melal (2002), on Ebeye; it was a finalist for the Kiriyama Prize. Its title is a Marshallese word for a playground of demons, a place not fit for people to live. The Marshall Islands have no national list that can be used, so it is taken as a recognised classic. A satellite image shows the crowded islet of Ebeye. The pin is the islet",
        "夸贾林环礁上的一座小岛，在夸贾林岛以北几公里——夸贾林岛上是美国陆军的导弹试验场。在基地工作的马绍尔人挤住在埃贝耶，美国人则住在夸贾林岛上。罗伯特·巴克利童年大半在夸贾林度过，他把第一部小说《梅拉尔》（2002）放在埃贝耶；这部小说入围了清山奖决选。书名是一个马绍尔词语，意思是魔鬼的游乐场、人不能住的地方。马绍尔群岛没有可用的本国名单，所以作为公认的经典破例收入。卫星照片上是房屋密集的埃贝耶岛。图钉标在小岛上", offshore_island=True),
]

lines = [
    b.S("mh-melal-1", "melal", "mh-ebeye", "The novel as a whole", "全书",
        "The novel takes place over a single day, Good Friday 1981. Rujen Keju lives on crowded Ebeye and works at the sewage plant on Kwajalein, cleaning up after the Americans who now hold his people's land; his day begins with his own toilet backing up. His sons, Jebro and the younger Nuke, named after the bomb, borrow his skiff and set out across the lagoon to fish and to land on their family's ancestral island, which the army has put off-limits. Above them the old trickster demigod Etao and his companion are pursued by demons, and the story of the islands' gods runs alongside that of the father and his sons.",
        "小说的故事发生在一天之内：1981 年的耶稣受难日。鲁真·克朱住在拥挤的埃贝耶，在夸贾林岛的污水处理厂上班，替如今占着他族人土地的美国人收拾污物；他这一天是从自家马桶倒灌开始的。他的两个儿子——杰布罗和名字取自核弹的弟弟努克——借了父亲的小船，穿过潟湖去钓鱼，还要登上被军方列为禁区的祖传小岛。与此同时，古老的捣蛋半神埃陶和他的同伴正被魔鬼追赶；群岛众神的故事和父子三人的故事并行展开。",
        ["Ebeye"], ["埃贝耶"], "https://muse.jhu.edu/article/51204 ; https://uhpress.hawaii.edu/title/melal-a-novel-of-the-pacific ; https://www.mvariety.com/?p=46831 ; https://www.themodernnovel.org/oceania/marshall-islands/barclay/melal/ ; https://paperbackswap.com/Melal-Novel-Pacific-Robert-Barclay/book/0824825918 ; " + W + "Ebeye"),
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

HEAD = "// Marshall Islands, hand-written content (tools/content/batches/add_mh1.py, 2026-12-05).\n"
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
