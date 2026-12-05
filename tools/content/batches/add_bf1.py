"""12-05: Burkina Faso (tools/selection/bf.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Nazi Boni's Crépuscule des temps anciens is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Dédougou: the monument to Nazi Boni, in the heart of the Bwa country the novel chronicles (pilgrimage; the novel has no single real-life town).
Monique Ilboudo's Le Mal de peau (1992) is not added: its setting could not be verified.
The map (data/bf/geo.js) is Natural Earth admin-1: thirteen regions, built from the 45 provinces of Natural Earth admin-1 by their region field.
Usage: python3 -I tools/content/batches/add_bf1.py <app_dir> tools/content/batches/coords/add_bf1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bf", DATE)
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
    BK("crepuscule-des-temps-anciens", "Crépuscule des temps anciens", "远古的黄昏", "Crépuscule des temps anciens", "Nazi Boni", "纳齐·博尼", "1962", "fr", False, ["Twilight of Ancient Times"]),
]
OLD = []

places = [
    b.PIL("bf-dedougou", "Dédougou: Nazi Boni monument", "德杜古：纳齐·博尼纪念碑", *C("bf-dedougou"),
        "Capital of the Boucle du Mouhoun region in western Burkina Faso, a town of the Marka and the Bwa, where a monument to Nazi Boni stands. Boni, a teacher and from 1948 a deputy in the French National Assembly, was born between 1909 and 1912 in Bouan, a village of the Bwa about sixty kilometres from Dédougou. His Crépuscule des temps anciens (1962), the first novel published by a writer from Burkina Faso, is a chronicle of the Bwamu, the Bwa country, and is read in the seconde class of the country's lycées. The novel is set across a whole country rather than one town, so the atlas places it at its author's monument in the heart of that country. Burkina Faso has no national list that can be used, so it is taken as a recognised classic. The photo shows the Mouhoun river near Dédougou. The pin is the town",
        "布基纳法索西部穆翁河湾大区的首府，是马尔卡人和布瓦人的城镇，城里立着纳齐·博尼的纪念碑。博尼当过教师，1948 年起当选法国国民议会议员；他 1909 至 1912 年间生于离德杜古约六十公里的布瓦人村子布安。他的《远古的黄昏》（1962）是布基纳法索作家出版的第一部小说，写的是布瓦人的家园“布瓦穆”的编年史，如今是该国高中一年级的读物。小说写的是一整片土地而不是某一座城，所以地图把它放在这片土地中心的作者纪念碑处。布基纳法索没有可用的本国名单，所以作为公认的经典破例收入。照片是德杜古附近的穆翁河。图钉标在城里",
        ["crepuscule-des-temps-anciens"]),
]

lines = [
    b.S("bf-crepuscule-1", "crepuscule-des-temps-anciens", "bf-dedougou", "The novel as a whole", "全书",
        "A chronicle of the Bwamu, the country of the Bwa in the bend of the Mouhoun, across nearly three centuries full of tragic events, ending with the arrival of the first white men. Through figures such as Térhé, the novel sets out the beliefs, proverbs, rites and daily life of the Bwa, writing words and turns of phrase from their language into its French, so that the whole of an old world is recorded at the moment it comes to an end.",
        "这是一部布瓦穆——穆翁河湾一带布瓦人的家园——的编年史，跨越近三个世纪、充满悲剧的岁月，一直写到第一批白人到来。小说借泰尔赫等人物，铺陈布瓦人的信仰、谚语、仪式和日常生活，又把布瓦语的词语和说法写进法语里，在一个古老世界走到尽头的时刻，把它整个记录了下来。",
        ["Bwamu"], ["布瓦穆"], W + "Nazi_Boni ; https://www.nomadeducation.fr/revisions/terminale-bac-sciences-afrique-lb0a4226/les-romans-historiques-cy714f53 ; https://journals.ku.edu/chimeres/article/download/6128/5545 ; https://revues.acaref.net/wp-content/uploads/sites/3/2023/03/19-Tilado-Jerome-NATAMA.pdf ; https://www.sidwaya.info/?p=27692"),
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

HEAD = "// Burkina Faso, hand-written content (tools/content/batches/add_bf1.py, 2026-12-05).\n"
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
