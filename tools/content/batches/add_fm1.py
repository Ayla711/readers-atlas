"""12-05: Micronesia (tools/selection/fm.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Oliver Sacks's The Island of the Colorblind is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Pohnpei (Kolonia): Sacks's stop after Pingelap, which is too small for the map (travel book).
The map (data/fm/geo.js) is Natural Earth admin-1: four states (the map is framed on Pohnpei island, since the four states spread over 2,700 kilometres of ocean).
Usage: python3 -I tools/content/batches/add_fm1.py <app_dir> tools/content/batches/coords/add_fm1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "fm", DATE)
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
    BK("island-of-the-colorblind", "The Island of the Colorblind", "色盲岛", None, "Oliver Sacks", "奥利弗·萨克斯", "1996", "en", False, ["The Island of the Colour-blind"]),
]
OLD = []

places = [
    b.ORIG("fm-pohnpei", "Pohnpei", "波纳佩岛", *C("fm-pohnpei"),
        "Main island of Pohnpei State, a high volcanic island ringed by a reef, with the state capital, Kolonia, on its north coast. The neurologist Oliver Sacks came to Micronesia with the ophthalmologist Robert Wasserman and the Norwegian scientist Knut Nordby, himself born without colour vision, to visit Pingelap, a small atoll about 290 kilometres to the east, where after a typhoon around 1775 left only about twenty survivors, total colour blindness, called maskun, 'not see', became common. They went on to Pohnpei, where Pingelapese families live in a village of their own. Pingelap is too small to appear on the atlas map, so the pin is Kolonia on Pohnpei, which the book also describes. Micronesia has no national list that can be used, so the book, a travel account, is taken as a recognised classic. The photo shows Pohnpei seen across the water from Ant Atoll. The pin is Kolonia",
        "波纳佩州的主岛，一座四周环礁的火山高岛，州首府科洛尼亚在岛的北岸。神经科医生奥利弗·萨克斯和眼科医生罗伯特·瓦瑟曼，以及本人天生全色盲的挪威科学家克努特·诺德比一同来到密克罗尼西亚，去看往东约 290 公里的小环礁平格拉普——大约 1775 年一场台风过后，那里只剩二十来人活下来，此后全色盲在岛民中变得常见，他们称之为 maskun，意思是“看不见”。之后他们去了波纳佩岛，那里有平格拉普人自己的村子。平格拉普太小，地图上画不出来，所以图钉标在书中同样写到的波纳佩岛科洛尼亚。密克罗尼西亚没有可用的本国名单，所以这部游记作为公认的经典破例收入。照片是从安特环礁隔海望见的波纳佩岛。图钉标在科洛尼亚"),
]

lines = [
    b.S("fm-colorblind-1", "island-of-the-colorblind", "fm-pohnpei", "Book One: The Island of the Colorblind", "第一部：色盲岛",
        "Sacks flies in to the little atoll with Knut Nordby, who sees the world only in shades of grey, and the two meet islanders who share Nordby's condition: dazzled by daylight, they squint in the sun but see well at dusk. Sacks retells the story of the typhoon and the few survivors from whom the trait spread, and wonders what an island where colour blindness is ordinary would be like. They go on to Pohnpei, where Pingelapese families live in a village of their own. The second part of the book moves to Guam and Rota and to the neurological disease known there as lytico-bodig, and to the islands' ancient cycads.",
        "萨克斯和克努特·诺德比一起飞到这座小环礁——诺德比眼中的世界只有深浅不同的灰色。他们见到了和诺德比一样患病的岛民：白天的光线让他们目眩，在阳光下总得眯着眼，到了黄昏反而看得清楚。萨克斯重述了那场台风的故事，讲这种特征如何从少数幸存者那里传开，并设想一个色盲稀松平常的岛会是什么样子。之后他们去了波纳佩岛，那里有平格拉普人自己的村子。书的第二部转到关岛和罗塔岛，写当地叫作“lytico-bodig”的神经疾病，也写岛上古老的苏铁。",
        ["Pingelap"], ["平格拉普"], W + "The_Island_of_the_Colorblind ; " + W + "Pingelap ; https://medhum.med.nyu.edu/view/1138 ; https://www.nybooks.com/articles/1997/03/06/outcasts-of-the-islands/ ; https://www.webofstories.com/play/54433 ; https://www.nature.com/articles/385034b0.pdf"),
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

HEAD = "// Micronesia, hand-written content (tools/content/batches/add_fm1.py, 2026-12-05).\n"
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
