"""12-05: Equatorial Guinea (tools/selection/gq.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Juan Tomás Ávila Laurel's By Night the Mountain Burns is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Annobón: the island of the narrator's childhood (in the book).
The map (data/gq/geo.js) is Natural Earth admin-1: seven provinces.
Usage: python3 -I tools/content/batches/add_gq1.py <app_dir> tools/content/batches/coords/add_gq1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "gq", DATE)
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
    BK("by-night-the-mountain-burns", "By Night the Mountain Burns", "夜里山在燃烧", "Arde el monte de noche", "Juan Tomás Ávila Laurel", "胡安·托马斯·阿维拉·劳雷尔", "2009", "es", False),
]
OLD = []

places = [
    b.ORIG("gq-annobon", "Annobón", "安诺本岛", *C("gq-annobon"),
        "Small volcanic island in the Gulf of Guinea, far to the south-west of the rest of Equatorial Guinea. Juan Tomás Ávila Laurel, born in 1966 to parents from Annobón, grew up there and based his novel By Night the Mountain Burns (Arde el monte de noche, 2009) on his memories of the island; in English it was shortlisted for the Independent Foreign Fiction Prize in 2015. A critic of his country's government, he went on hunger strike in 2011 and now lives in exile in Barcelona. Equatorial Guinea has no national list that can be used, so it is taken as a recognised classic. The photo shows the green cliffs of the Annobón coast. The pin uses Wikipedia's coordinates for Annobón",
        "几内亚湾里的一座火山小岛，远在赤道几内亚其他国土的西南方。1966 年出生、父母都来自安诺本岛的胡安·托马斯·阿维拉·劳雷尔在岛上长大，他根据对这座岛的记忆写成小说《夜里山在燃烧》（2009）；英译本入围 2015 年英国独立报外国小说奖短名单。他批评本国政府，2011 年曾绝食抗议，如今流亡巴塞罗那。赤道几内亚没有可用的本国名单，所以作为公认的经典破例收入。照片是安诺本岛海岸青翠的悬崖。图钉用的是维基百科给安诺本岛的坐标"),
]

lines = [
    b.S("gq-mountain-burns-1", "by-night-the-mountain-burns", "gq-annobon", "The novel as a whole", "全书",
        "A nameless narrator looks back on his childhood on Annobón, a remote island off the West African coast, where he lived with his mysterious grandfather, several mothers and no fathers. The book opens with a detailed account of the building of a canoe, a task that draws on the resources of the whole community, and follows a poor island facing one natural disaster after another, its struggles, setbacks and occasional triumphs told in a candid, unhurried voice that mixes everyday life with mystery and magic.",
        "一位无名的叙述者回忆他在安诺本岛——西非海岸外一座偏远小岛——上的童年：他和神秘的祖父、好几位母亲一起生活，却没有父亲。全书以一段造独木舟的详细描写开篇，这件事要动用整个村社的力量；接着写这座贫穷的小岛如何面对一场又一场天灾，它的挣扎、挫折和偶尔的胜利，都用一种坦率、从容的声音讲出来，日常生活里交织着神秘和魔力。",
        ["Annobón"], ["安诺本岛"], W + "Juan_Tom%C3%A1s_%C3%81vila_Laurel ; https://ayearofreadingtheworld.com/2014/12/30/book-of-the-month-juan-tomas-avila-laurel/ ; https://www.schweitzer-online.de/en/buch/Laurel/Night-Mountain-Burns/9781908276407/A23240607/ ; https://roughghosts.com/tag/annobon/ ; https://www.cbsd.com/9781908276407/by-night-the-mountain-burns"),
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

HEAD = "// Equatorial Guinea, hand-written content (tools/content/batches/add_gq1.py, 2026-12-05).\n"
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
