"""12-05: Djibouti (tools/selection/dj.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Henry de Monfreid's Les Secrets de la mer Rouge is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Obock: Monfreid's home port on the Gulf of Tadjoura (in the book).
The map (data/dj/geo.js) is Natural Earth admin-1: five regions and the city of Djibouti.
Usage: python3 -I tools/content/batches/add_dj1.py <app_dir> tools/content/batches/coords/add_dj1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "dj", DATE)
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
    BK("les-secrets-de-la-mer-rouge", "Secrets of the Red Sea", "红海的秘密", "Les Secrets de la mer Rouge", "Henry de Monfreid", "亨利·德·蒙弗雷", "1931", "fr", False),
]
OLD = []

places = [
    b.ORIG("dj-obock", "Obock", "奥博克", *C("dj-obock"),
        "Small port on the northern shore of the Gulf of Tadjoura, the first French foothold on this coast. Henry de Monfreid (1879–1974) came to Djibouti in 1911 to trade in coffee and hides, soon bought a boat and spent years sailing the Red Sea, often outside the law; towards the end of the First World War he settled with his family at Obock, away from the eyes of the governors in Djibouti. His first book, Secrets of the Red Sea (Les Secrets de la mer Rouge, 1931), published when he was 52, was an immediate success and was later made into a film and a television series. Djibouti has no national list that can be used, so it is taken as a recognised classic. The photo shows the coast road at Obock. The pin uses French Wikipedia's coordinates for Obock",
        "塔朱拉湾北岸的一座小港，是法国在这片海岸最早的落脚点。亨利·德·蒙弗雷（1879–1974）1911 年来到吉布提做咖啡和皮革生意，不久就买了一条船，此后多年在红海上航行，常常游走在法律之外；一战快结束时，他带着家人在奥博克定居，躲开吉布提总督们的视线。他的第一本书《红海的秘密》（1931）出版时他已 52 岁，一问世就大获成功，后来还被拍成电影和电视剧。吉布提没有可用的本国名单，所以作为公认的经典破例收入。照片是奥博克的海滨公路。图钉用的是法语维基百科给奥博克的坐标"),
]

lines = [
    b.S("dj-secrets-mer-rouge-1", "les-secrets-de-la-mer-rouge", "dj-obock", "The book as a whole", "全书",
        "Monfreid tells how, arriving in Djibouti at 32 to trade in coffee and hides, he soon grew bored with the small colonial trading posts, bought a boat and took to the Red Sea. Following in the footsteps of Rimbaud between Harar, Djibouti and Aden, he sails with local crews out of Djibouti and Obock among the coasts and islands, diving for pearls and running cargoes the authorities would rather not see, and turns his adventures at sea into a story of freedom.",
        "蒙弗雷讲述自己 32 岁来到吉布提做咖啡和皮革生意，很快就厌倦了殖民地的小商站，于是买了一条船，驶向红海。他追随兰波的足迹，往来于哈勒尔、吉布提和亚丁之间，和当地水手一起从吉布提和奥博克出发，在海岸与岛屿之间航行，潜水采珍珠，运送官方不愿看到的货物，把海上的冒险写成了一个关于自由的故事。",
        ["Obock"], ["奥博克"], W + "Henry_de_Monfreid ; https://actualitte.com/livres/309499/extraits/les-secrets-de-la-mer-rouge-henry-de-monfreid-9782246000044 ; https://www.laprocure.com/product/1764223/monfreid-henry-de-les-secrets-de-la-mer-rouge ; https://www.academieoutremer.fr/images/files/En-mer-rouge-%2860_202%29%281%29.pdf"),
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

HEAD = "// Djibouti, hand-written content (tools/content/batches/add_dj1.py, 2026-12-05).\n"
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
