"""12-05: Maldives (tools/selection/mv.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Ibn Battuta's The Travels of Ibn Battuta is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Malé: the court where Ibn Battuta served as qadi (travel book).
The map (data/mv/geo.js) is Natural Earth admin-1: twenty atolls and the city of Malé (Natural Earth gives Malé and Meemu the same code, MV-12; Malé is split out as MV-MLE by name).
Usage: python3 -I tools/content/batches/add_mv1.py <app_dir> tools/content/batches/coords/add_mv1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mv", DATE)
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
    BK("the-rihla", "The Travels of Ibn Battuta", "伊本·白图泰游记", "Tuḥfat an-Nuẓẓār fī Gharāʾib al-Amṣār wa ʿAjāʾib al-Asfār", "Ibn Battuta", "伊本·白图泰", "1355", "ar", True, ["Rihla", "The Rihla"]),
]
OLD = []

places = [
    b.ORIG("mv-male", "Malé", "马累", *C("mv-male"),
        "Capital of the Maldives, a city that covers a small coral island. The Moroccan traveller Ibn Battuta reached the islands around 1343, fleeing the wrath of the Sultan of Delhi, and stayed for many months: the court, short of trained jurists, made him chief qadi, he married into the ruling family and, it seems, even aspired to become sultan. The chapter of his Rihla, dictated after his return to Morocco and finished in 1355, is the first long description of the islands, whose chief town he calls Mahal. Classics written before modern national lists are taken as recognised classics. The photo shows Malé from the air. The pin is the city",
        "马尔代夫首都，整座城市占满了一座珊瑚小岛。1343 年前后，摩洛哥旅行家伊本·白图泰为躲避德里苏丹的怒火来到这片群岛，在这里住了好几个月：朝廷缺少受过训练的法官，便任命他为首席法官；他娶了王室的女子，似乎还动过当苏丹的念头。他回到摩洛哥后口述、1355 年完成的《游记》中写马尔代夫的一章，是对这片群岛最早的长篇描述，他把首府称作“马哈尔”。没有本国名单可依的古典名著，作为公认的经典破例收入。照片是从空中俯瞰的马累。图钉标在城里"),
]

lines = [
    b.S("mv-rihla-1", "the-rihla", "mv-male", "The Maldives chapter", "马尔代夫一章",
        "Ibn Battuta describes the islands as countless, their people all Muslims, pious and upright, with weak bodies and prayer for armour, and their chief town as Mahal. He is struck that the ruler is a woman, Khadija, who inherited the sovereignty from her grandfather, father and brother. He writes of the coconut palms whose fibre is made into rope and of the cowrie shells shipped abroad as money, and of how easy it is to marry on the islands. Taken up by the court, which fears the Sultan of Delhi, he is made qadi, marries into the ruling family and becomes caught up in its politics before sailing on to Ceylon and the sacred mountain of Adam's Peak.",
        "伊本·白图泰写道，这里的岛屿多得数不清，岛民都是穆斯林，虔诚而正直，身体孱弱，以祈祷为铠甲；首府名叫“马哈尔”。让他惊讶的是，统治者是一位女子——哈迪佳，她的王位先后传自祖父、父亲和兄长。他写椰子树，椰壳纤维被搓成绳索；写当作货币运往海外的宝贝壳；还写在岛上娶妻是多么容易。朝廷因为畏惧德里苏丹而把他留下，任命他为法官；他娶了王室的女子，卷进宫廷政治，之后才扬帆前往锡兰，去朝拜圣山亚当峰。",
        ["Mahal"], ["马哈尔"], W + "Ibn_Battuta ; https://www.britannica.com/biography/Ibn-Battuta/Time-in-India-and-later-journeys ; https://orias.berkeley.edu/node/172 ; https://rolfgross.dreamhosters.com/Battuta-Web/Rihla-8-9/Rihla-8-9.html ; https://time.graphics/period/60687"),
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

HEAD = "// Maldives, hand-written content (tools/content/batches/add_mv1.py, 2026-12-05).\n"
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
