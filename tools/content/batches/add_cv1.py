"""12-05: Cabo Verde (tools/selection/cv.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Germano Almeida's The Last Will and Testament of Senhor da Silva Araújo and Baltasar Lopes's Chiquinho are taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Mindelo: the merchant's city (in the book).
- Caleijão, São Nicolau: where Chiquinho was born (in the book).
The map (data/cv/geo.js) is Natural Earth admin-1: nine inhabited islands, built from the 22 municipalities of Natural Earth admin-1.
Usage: python3 -I tools/content/batches/add_cv1.py <app_dir> tools/content/batches/coords/add_cv1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "cv", DATE)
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
    BK("the-last-will-and-testament-of-senhor-da-silva-araujo", "The Last Will and Testament of Senhor da Silva Araújo", "席尔瓦·阿劳若先生的遗嘱", "O Testamento do Sr. Napumoceno da Silva Araújo", "Germano Almeida", "热尔马诺·阿尔梅达", "1989", "pt", False),
    BK("chiquinho", "Chiquinho", "希基尼奥", "Chiquinho", "Baltasar Lopes", "巴尔塔萨·洛佩斯", "1947", "pt", False),
]
OLD = []

places = [
    b.ORIG("cv-mindelo", "Mindelo", "明德卢", *C("cv-mindelo"),
        "Port city on the island of São Vicente. Germano Almeida, born on Boa Vista in 1945, practises as a lawyer in Mindelo, the main setting of The Last Will and Testament of Senhor da Silva Araújo (1989), a comic novel that Portuguese critics hailed as a great moment for Cape Verdean literature and that was later filmed. In 2018 Almeida won the Camões Prize, the highest award for writing in Portuguese. Cabo Verde has no national list that can be used, so it is taken as a recognised classic. The photo shows Mindelo and its bay. The pin is the city",
        "圣维森特岛上的港口城市。1945 年生于博阿维斯塔岛的热尔马诺·阿尔梅达在明德卢当律师，这里也是《席尔瓦·阿劳若先生的遗嘱》（1989）的主要背景；这部喜剧小说被葡萄牙评论界誉为佛得角文学的重要时刻，后来还拍成了电影。2018 年阿尔梅达获葡语文学最高奖卡蒙斯奖。佛得角没有可用的本国名单，所以作为公认的经典破例收入。照片是明德卢城和海湾。图钉标在城里"),
    b.ORIG("cv-caleijao", "Caleijão, São Nicolau", "圣尼古劳岛卡莱让", *C("cv-caleijao"),
        "Village in the middle of the island of São Nicolau, two kilometres south-west of Ribeira Brava. Baltasar Lopes (1907–1989), born here, co-founded the review Claridade, which set out to plant Cape Verdean writing firmly in its own soil, and taught at the liceu in Mindelo. His only novel, Chiquinho (1947), which opens with the narrator remembering the little house where he was born in Caleijão, marked the beginning of realism in the Cape Verdean novel and is considered the greatest of them. Cabo Verde has no national list that can be used, so it is taken as a recognised classic. The photo shows Ribeira Brava, the island's main town, two kilometres from Caleijão. The pin uses Wikipedia's coordinates for Caleijão",
        "圣尼古劳岛中部的一个村子，在里贝拉布拉瓦西南两公里。生于此地的巴尔塔萨·洛佩斯（1907–1989）是《清晰》杂志的创办人之一——这本杂志主张让佛得角文学扎根本土——也在明德卢的中学任教。他唯一的小说《希基尼奥》（1947）开篇就是叙述者回忆自己在卡莱让出生的小屋；这部小说开创了佛得角小说的现实主义，被视为最伟大的佛得角小说。佛得角没有可用的本国名单，所以作为公认的经典破例收入。照片是离卡莱让两公里的岛上主镇里贝拉布拉瓦。图钉用的是维基百科给卡莱让的坐标"),
]

lines = [
    b.S("cv-last-will-1", "the-last-will-and-testament-of-senhor-da-silva-araujo", "cv-mindelo", "The novel as a whole", "全书",
        "Senhor Napumoceno da Silva Araújo, a poor boy from São Nicolau who became one of the leading merchants of Mindelo, owner of the island's first automobile and a pillar of respectability, is buried with all due solemnity. His nephew Carlos expects to inherit everything, but the will, 387 pages long, is read aloud on a hot afternoon until reader after reader is exhausted, and it holds a shock: the fortune goes to an illegitimate daughter, born of a secret affair with his maid, whom no one knew existed. The will turns out to be a memoir as well, a web of elaborate self-deceptions, and the image of the upright old businessman cracks beyond repair.",
        "纳普莫塞诺·达席尔瓦·阿劳若先生出身圣尼古劳岛的穷苦人家，后来成了明德卢数一数二的富商，拥有岛上第一辆汽车，是体面人的楷模；他的葬礼办得隆重庄严。侄子卡洛斯以为自己能继承全部家产，可这份长达 387 页的遗嘱在一个炎热的下午被一个接一个的人轮流宣读，直到读的人都筋疲力尽，里面却藏着惊人的消息：财产留给了一个私生女，是他和女佣私通所生，谁都不知道她的存在。这份遗嘱同时也是一部回忆录，满是精心编织的自我欺骗，这位正派老商人的形象就此彻底崩塌。",
        ["Mindelo"], ["明德卢"], W + "The_Last_Will_and_Testament_of_Senhor_da_Silva_Ara%C3%BAjo ; https://www.ndbooks.com/author/germano-almeida/ ; https://www.litnet.co.za/african-library-the-last-will-and-testament-of-senhor-da-silva-araujo-by-germano-almeida/ ; https://publishersweekly.com/978-0-8112-1565-7 ; https://www.librarything.com/work/3461914"),
    b.S("cv-chiquinho-1", "chiquinho", "cv-caleijao", "The novel as a whole", "全书",
        "Like someone listening to a sad tune, Chiquinho remembers the little house in Caleijão where he was born, and looks back on his childhood with his family and community on São Nicolau, where he learns his first letters, then on his years at the liceu on São Vicente, and on his return to his native island. A Bildungsroman that is also a picture of Cape Verdean life in hardship and neglect, it follows a young man who comes to see that in his land life is a long tragedy given meaning only by courage, generosity and dignity, and in which the dream of emigration is always present.",
        "希基尼奥像听着一支忧伤的曲子那样，想起自己在卡莱让出生的小屋，回顾自己在圣尼古劳岛与家人和乡亲们一起度过、开始识字的童年，回顾在圣维森特岛读中学的岁月，以及重返故乡小岛的经历。这是一部成长小说，也是一幅艰难困苦、被人遗忘的佛得角生活图景：小说里的年轻人逐渐明白，在他的土地上，生活是一场漫长的悲剧，只有勇气、无私和尊严才赋予它意义；而移民的梦想始终萦绕其中。",
        ["Caleijão"], ["卡莱让"], W + "Chiquinho_(novel) ; " + W + "Baltasar_Lopes_da_Silva ; https://britannica.com/biography/Baltasar-Lopes ; https://revistarascunhos.mensae.ufms.br/files/2015/08/10ed_artigo_5.pdf ; https://ojs.lib.umassd.edu/index.php/plcs/article/download/PLCS33_Simoes_page154/1310/5004"),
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

HEAD = "// Cabo Verde, hand-written content (tools/content/batches/add_cv1.py, 2026-12-05).\n"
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
