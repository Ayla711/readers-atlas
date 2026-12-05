"""12-05: Kiribati (tools/selection/ki.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Arthur Grimble's A Pattern of Islands is taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- Tarawa: one of the atolls where Grimble served, and the group's old and present capital (memoir).
The map (data/ki/geo.js) is Natural Earth admin-1: two island groups as Natural Earth draws them, the Gilbert and Phoenix Islands together and the Line Islands (the map is framed on Tarawa; islands east of the date line are shifted by 360 degrees so the country stays in one piece).
Usage: python3 -I tools/content/batches/add_ki1.py <app_dir> tools/content/batches/coords/add_ki1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ki", DATE)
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
    BK("a-pattern-of-islands", "A Pattern of Islands", "岛屿的图案", None, "Arthur Grimble", "阿瑟·格林布尔", "1952", "en", False, ["We Chose the Islands"]),
]
OLD = []

places = [
    b.ORIG("ki-tarawa", "Tarawa", "塔拉瓦", *C("ki-tarawa"),
        "Atoll in the Gilbert Islands and the capital of Kiribati, a chain of narrow islets around a wide lagoon. Before 1900 it had been the official headquarters of the Gilbert group, and it became the capital again after the Second World War. Arthur Grimble (1888-1956) came out in 1914 as a cadet in the colonial service of the Gilbert and Ellice Islands, spent his first two years on Ocean Island (Banaba) and then served on the atolls of the Gilberts, Tarawa among them, rising to Resident Commissioner in 1926. His memoir A Pattern of Islands (1952), which grew out of his radio talks, sold about a million copies. Kiribati has no national list that can be used, so it is taken as a recognised classic. The photo shows South Tarawa and its lagoon from the air. The pin is South Tarawa",
        "吉尔伯特群岛中的一座环礁，基里巴斯的首都所在地：一串狭长的小岛围着一片宽阔的潟湖。1900 年以前，这里是吉尔伯特群岛的官方驻地，第二次世界大战后又重新成为首府。阿瑟·格林布尔（1888-1956）1914 年以见习官员的身份来到吉尔伯特和埃利斯群岛殖民政府，头两年待在大洋岛（巴纳巴岛），之后在吉尔伯特各环礁任职，塔拉瓦是其中之一，1926 年升任驻地专员。他的回忆录《岛屿的图案》（1952）脱胎于他的电台讲话，卖出了大约一百万册。基里巴斯没有可用的本国名单，所以作为公认的经典破例收入。照片是从空中看到的南塔拉瓦和潟湖。图钉标在南塔拉瓦"),
]

lines = [
    b.S("ki-pattern-1", "a-pattern-of-islands", "ki-tarawa", "The memoir as a whole", "全书",
        "Grimble sails from England in March 1914 with his new wife Olivia, and is dismayed by his first sight of Ocean Island, where he is set to work as a clerk and to learn Gilbertese. Sent on to the Gilbert atolls as a district officer, he tells with self-mockery of his blunders as a young official, of the speech he makes to the people of Tarawa on first seeing their island, and of what the islanders teach him: their dances, legends, spells and courtesies. The tone is humorous, but the book is also a record of a way of life, written by a man who spent nearly twenty years among the islanders and supported the colonial order he served.",
        "1914 年 3 月，格林布尔带着新婚妻子奥利维娅从英国启航；第一眼看到大洋岛，他大失所望，在那里先当文书，同时学吉尔伯特语。后来他被派往吉尔伯特各环礁当地区官员；他用自嘲的笔调写自己这个年轻官员闹的笑话，写他第一次见到塔拉瓦时对岛民发表的那篇讲话，也写岛民教给他的东西：舞蹈、传说、咒语和礼节。全书笔调诙谐，却也是一种生活方式的记录——写书的人在岛民中间生活了将近二十年，并且拥护他所效力的殖民秩序。",
        ["Tarawa"], ["塔拉瓦"], W + "A_Pattern_of_Islands ; " + W + "Arthur_Grimble ; https://archive.spectator.co.uk/article/24th-october-1952/24/a-colonial-officer-in-the-pacific ; https://archive.spectator.co.uk/article/27th-august-1983/9/a-bit-of-a-myth ; https://nzetc.victoria.ac.nz/tm/scholarly/tei-GriPatt-t1-body1-d4-d2.html ; https://sietarusa.org/blog/BookMarks%20Nov%202019 ; https://travelbooks.co.uk/shop-online-books/a-pattern-of-islands"),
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

HEAD = "// Kiribati, hand-written content (tools/content/batches/add_ki1.py, 2026-12-05).\n"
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
