"""12-05: Mauritania (tools/selection/mr.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Mbarek Ould Beyrouk's The Desert and the Drum is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Atar: the camp of the Oulad Mahmoud is near the town (in the book).
The map (data/mr/geo.js) is Natural Earth admin-1: twelve regions and Nouakchott.
Usage: python3 -I tools/content/batches/add_mr1.py <app_dir> tools/content/batches/coords/add_mr1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mr", DATE)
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
    BK("the-desert-and-the-drum", "The Desert and the Drum", "沙漠与鼓", "Le Tambour des larmes", "Mbarek Ould Beyrouk", "姆巴雷克·乌尔德·贝鲁克", "2015", "fr", False),
]
OLD = []

places = [
    b.ORIG("mr-atar", "Atar", "阿塔尔", *C("mr-atar"),
        "Small city of the Adrar in north-western Mauritania. Mbarek Ould Beyrouk, born here in 1957, a journalist who founded the country's first independent newspaper, Mauritanie Demain, in 1988, set The Desert and the Drum (Le Tambour des larmes, 2015) in a Bedouin camp near Atar, a city its heroine has never even visited. The novel won the Ahmadou Kourouma Prize in 2016 and in 2018 became the first Mauritanian novel translated into English. Mauritania has no national list that can be used, so it is taken as a recognised classic. The photo, taken from the air in 1967, shows the flat roofs of Atar. The pin is the town",
        "毛里塔尼亚西北部阿德拉尔地区的一座小城。1957 年生于此地的姆巴雷克·乌尔德·贝鲁克是记者，1988 年创办了该国第一份独立报纸《明日毛里塔尼亚》；他把《沙漠与鼓》（2015）放在阿塔尔附近的一个贝都因营地——女主人公甚至从没进过这座城。这部小说 2016 年获阿马杜·库鲁马奖，2018 年成为第一部译成英文的毛里塔尼亚小说。毛里塔尼亚没有可用的本国名单，所以作为公认的经典破例收入。照片是 1967 年从空中拍的阿塔尔，一片平顶房屋。图钉标在城里"),
]

lines = [
    b.S("mr-desert-drum-1", "the-desert-and-the-drum", "mr-atar", "The novel as a whole", "全书",
        "Rayhana, a young Bedouin woman of high caste, has grown up in the camp of the proud Oulad Mahmoud near Atar, with almost no schooling and far from the modern world. When foreign engineers arrive with their \"monsters of steel and iron\" and set up a mining site a mile from the camp, she gives in to one of them, believing she will soon be his wife; then one morning the whole camp finds that the workers and their machines have gone. Rayhana flees, taking with her the tribe's sacred drum to avenge herself, and so binds her fate to the men's fury. The story moves back and forth between her escape and the years before it, between the desert and the city.",
        "出身高贵种姓的贝都因姑娘蕾哈娜，在阿塔尔附近骄傲的乌拉德·马哈茂德部落营地长大，几乎没上过学，远离现代世界。外国工程师带着“钢铁怪物”来到离营地一英里的地方开矿，她委身于其中一人，以为不久就会成为他的妻子；可是一天早晨，整个营地发现工人和机器都不见了。蕾哈娜出逃，为了报复，她带走了部落的圣鼓，从此把自己的命运和男人们的怒火绑在了一起。小说在她的逃亡和多年前的往事之间来回切换，也在沙漠和城市之间来回切换。",
        ["Atar"], ["阿塔尔"], "https://www.goodreads.com/book/show/31148874 ; https://complete-review.com/reviews/frafrica/beyrouk.htm ; https://qantara.de/en/article/book-review-mbarek-ould-beyrouk%CA%B9s-desert-and-drum-one-kind ; https://arablit.org/2019/01/08/the-desert-and-the-drum-ethnography-and-the-mauritanian-novel/ ; https://search.worldcat.org/title/The-desert-and-the-drum/oclc/1006466804"),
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

HEAD = "// Mauritania, hand-written content (tools/content/batches/add_mr1.py, 2026-12-05).\n"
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
