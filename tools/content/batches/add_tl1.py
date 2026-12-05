"""12-05: Timor-Leste (tools/selection/tl.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Luís Cardoso's The Crossing is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Atauro: the island of Cardoso's childhood (memoir).
The map (data/tl/geo.js) is Natural Earth admin-1: thirteen municipalities, Oecusse included.
Usage: python3 -I tools/content/batches/add_tl1.py <app_dir> tools/content/batches/coords/add_tl1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "tl", DATE)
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
    BK("the-crossing-cardoso", "The Crossing", "穿越", "Crónica de uma Travessia", "Luís Cardoso", "路易斯·卡多佐", "1997", "pt", False, ["The Crossing: A Story of East Timor"]),
]
OLD = []

places = [
    b.ORIG("tl-atauro", "Atauro", "阿陶罗岛", *C("tl-atauro"),
        "Island north of Dili, across the strait. Luís Cardoso, born in Cailaco in 1958, spent his childhood here, then went to the mission schools of Soibada and Fuiloro, the seminary at Dare and the liceu in Dili before leaving for Lisbon. His memoir The Crossing (Crónica de uma Travessia, 1997) was hailed in Europe as the first book by a Timorese writer and translated into half a dozen languages; in 2021 his novel The Pumpkin Planter won the Oceanos Prize. Timor-Leste has no national list that can be used, so it is taken as a recognised classic. The photo shows Atauro seen across the strait. The pin uses Wikipedia's coordinates for Atauro",
        "帝力以北、隔海峡相望的一座岛。1958 年生于凯拉科的路易斯·卡多佐在这里度过童年，后来先后就读于索伊巴达和富伊洛罗的教会学校、达雷修道院和帝力的中学，然后去了里斯本。他的回忆录《穿越》（1997）在欧洲被誉为第一本出自东帝汶作家之手的书，译成了五六种语言；2021 年他的小说《种南瓜的人》获海洋文学奖。东帝汶没有可用的本国名单，所以作为公认的经典破例收入。照片是隔着海峡望见的阿陶罗岛。图钉用的是维基百科给阿陶罗岛的坐标"),
]

lines = [
    b.S("tl-crossing-1", "the-crossing-cardoso", "tl-atauro", "The book as a whole", "全书",
        "Cardoso recalls a childhood on the island of Atauro, surrounded by folk stories and the scent of the ai-dik-funam, his adolescence at mission schools and in the seminary, and his departure to join other Timorese students in Lisbon. Running through it are memories of his father, a male nurse under Portuguese rule, who after the Indonesian invasion reaches Portugal with the second wave of Timorese exiles; from him the son learns the first news of what has happened to his people, and in the present of the book the old man is losing his memory.",
        "卡多佐回忆在阿陶罗岛上的童年，那里满是民间故事和“艾迪克富南”花的香气；回忆在教会学校和修道院度过的少年时代，以及他如何离开故乡，到里斯本和其他东帝汶学生会合。贯穿全书的是对父亲的回忆：父亲在葡萄牙统治时期当男护士，印度尼西亚入侵后随第二波流亡潮来到葡萄牙，儿子从他那里第一次听到同胞们的遭遇；而在写这本书的时候，老人的记忆正在衰退。",
        ["Atauro"], ["阿陶罗岛"], W + "Lu%C3%ADs_Cardoso ; https://granta.com/?p=67881 ; https://www.goodreads.com/book/show/868194 ; https://www.themodernnovel.org/?p=2718 ; https://ojs.lib.umassd.edu/index.php/plcs/article/download/PLCS17_18_Moutinho_page357/1015/3767"),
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

HEAD = "// Timor-Leste, hand-written content (tools/content/batches/add_tl1.py, 2026-12-05).\n"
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
