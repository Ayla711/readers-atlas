"""12-05: Barbados (tools/selection/bb.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so George Lamming's In the Castle of My Skin is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Bridgetown: Creighton's Village is modelled on Carrington Village, on the edge of the city, which has no published coordinates (real-life model).
The map (data/bb/geo.js) is Natural Earth admin-1: eleven parishes.
Usage: python3 -I tools/content/batches/add_bb1.py <app_dir> tools/content/batches/coords/add_bb1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bb", DATE)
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
    BK("in-the-castle-of-my-skin", "In the Castle of My Skin", "在我皮肤的城堡里", None, "George Lamming", "乔治·拉明", "1953", "en", False),
]
OLD = []

places = [
    b.PROTO("bb-bridgetown", "Bridgetown: Creighton's Village and its model", "布里奇敦：克赖顿村和它的原型", *C("bb-bridgetown"),
        "Capital of Barbados, on Carlisle Bay. George Lamming (1927–2022) was born in Carrington Village, a semi-rural village on the edge of Bridgetown in the parish of Saint Michael that had grown out of a sugar plantation, and it became Creighton's Village in his first novel, In the Castle of My Skin (1953), which won the Somerset Maugham Award. No coordinates for Carrington Village are published, so the pin is Bridgetown. Barbados has no national list that can be used, so it is taken as a recognised classic. The photo shows boats moored along the Careenage in the centre of Bridgetown. The pin is the city",
        "巴巴多斯首都，濒临卡莱尔湾。乔治·拉明（1927–2022）生在卡灵顿村——布里奇敦边上、圣迈克尔区的一个半乡村的村子，从一座甘蔗种植园演变而来；在他的第一部小说《在我皮肤的城堡里》（1953）中，它成了“克赖顿村”。这部小说获得了萨默塞特·毛姆奖。卡灵顿村没有公开的坐标，所以图钉标在布里奇敦。巴巴多斯没有可用的本国名单，所以作为公认的经典破例收入。照片是布里奇敦市中心卡里纳奇河港沿岸停泊的船只。图钉标在城里"),
]

lines = [
    b.S("bb-castle-skin-1", "in-the-castle-of-my-skin", "bb-bridgetown", "The novel as a whole", "全书",
        "The novel opens on the narrator G.'s ninth birthday, when a flood sweeps through Creighton's Village, a village that lies in the shadow of its English landlord, Mr Creighton, and his house on the hill. Moving between G.'s own voice and the talk of the villagers, it follows him through school and boyhood games while the old order breaks up: unrest in the island reaches the village, and the land is sold off by the landlord to men led by Mr Slime, a local leader the villagers had trusted. It ends with G., after high school, about to leave Barbados for a teaching post in Trinidad.",
        "小说开篇是叙述者 G. 九岁生日那天，洪水漫过克赖顿村——这个村子笼罩在英国地主克赖顿先生和他山坡上那座大宅的阴影下。小说在 G. 自己的声音和村民们的闲谈之间来回切换，跟着他上学、和伙伴们玩耍，同时旧秩序渐渐瓦解：岛上的骚乱波及村子，地主把土地卖给了以斯莱姆先生为首的一伙人，而村民们曾经信任这位本地领袖。结尾时，读完中学的 G. 即将离开巴巴多斯，去特立尼达当教师。",
        ["Creighton's Village"], ["克赖顿村"], W + "In_the_Castle_of_My_Skin ; " + W + "George_Lamming ; https://www.encyclopedia.com/arts/educational-magazines/castle-my-skin ; https://www.ebsco.com/research-starters/literature-and-writing/castle-my-skin-george-lamming ; https://barbadostoday.bb/?p=373676"),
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

HEAD = "// Barbados, hand-written content (tools/content/batches/add_bb1.py, 2026-12-05).\n"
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
