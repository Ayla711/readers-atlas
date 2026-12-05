"""12-05: Togo (tools/selection/tg.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so George Packer's The Village of Waiting is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Lavié: the village where Packer taught (memoir).
Sami Tchak's Hermina is not added: its story is not set in Togo.
The map (data/tg/geo.js) is Natural Earth admin-1: five regions.
Usage: python3 -I tools/content/batches/add_tg1.py <app_dir> tools/content/batches/coords/add_tg1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "tg", DATE)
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
    BK("the-village-of-waiting", "The Village of Waiting", "等待之村", None, "George Packer", "乔治·帕克", "1984", "en", False),
]
OLD = []

places = [
    b.ORIG("tg-lavie", "Lavié", "拉维耶", *C("tg-lavie"),
        "Village in the Plateaux region of south-western Togo, home of the football club Kotoko FC. In 1982–83 George Packer, later a staff writer at The Atlantic, taught English here as a Peace Corps volunteer, and his memoir The Village of Waiting (1984) takes its title from the village's name, which means \"wait a little more\". The New York Times Book Review called it masterful. Togo has no national list that can be used, so it is taken as a recognised classic. The photo shows the wooded hills around Kpalimé, in the same Plateaux region. The pin uses Wikipedia's coordinates for Lavié-Agoviépé",
        "多哥西南部高原区的一个村子，是足球俱乐部科托科队的主场所在地。1982—1983 年，后来成为《大西洋月刊》专职撰稿人的乔治·帕克作为和平队志愿者在这里教英语；他的回忆录《等待之村》（1984）的书名就来自村名，意思是“再等一等”。《纽约时报书评》称它“出色”。多哥没有可用的本国名单，所以作为公认的经典破例收入。照片是同在高原区的帕利梅周围林木葱郁的山丘。图钉用的是维基百科给拉维耶–阿戈维埃佩的坐标"),
]

lines = [
    b.S("tg-village-of-waiting-1", "the-village-of-waiting", "tg-lavie", "The book as a whole", "全书",
        "Packer arrives in Lavié to teach English and finds a village coping with dust, boredom, hard work and shortages under the long rule of President Gnassingbé Eyadéma. He is the lone yovo, the white man, in a place where few people have ever left the village. He is dismayed by the beatings teachers give their pupils, gets to know chiefs, peasants and townspeople, and mixes their stories with harsh observations on the regime, while his doubts grow about what an outsider can change.",
        "帕克来到拉维耶教英语，发现这个村子在埃亚德马总统的长期统治下，与尘土、无聊、繁重的劳作和物资短缺为伴。在这个很少有人离开过村子的地方，他是唯一的“约沃”——白人。教师们体罚学生让他震惊；他结识了酋长、农民和镇上的各色人等，把他们的故事和对这个政权的尖锐批评交织在一起，同时越来越怀疑一个外来者到底能改变什么。",
        ["Lavié"], ["拉维耶"], W + "The_Village_of_Waiting ; https://us.macmillan.com/books/9780374527808/thevillageofwaiting ; https://www.kirkusreviews.com/book-reviews/a/george-packer-2/the-village-of-waiting ; https://www.ghanaweb.com/GhanaHomePage/features/artikel.php?ID=198557 ; https://www.librarything.com/work/385804"),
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

HEAD = "// Togo, hand-written content (tools/content/batches/add_tg1.py, 2026-12-05).\n"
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
