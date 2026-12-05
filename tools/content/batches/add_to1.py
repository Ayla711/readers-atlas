"""12-05: Tonga (tools/selection/to.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Tongan national list was found, so both books are taken as recognised classics
(the 12-02 rule): Epeli Hauʻofa's Tales of the Tikongs (1983) and Georg Forster's A Voyage Round the World (1777).
Places, with the reason for each:
- Nukuʻalofa: the capital of the Tonga that the imaginary island of Tiko stands for (real-life model).
- ʻEua: Middelburg, the island where Cook's ships anchored in 1773 and Forster went ashore (travel book).
The map (data/to/geo.js) is Natural Earth admin-1: five island divisions.
Usage: python3 -I tools/content/batches/add_to1.py <app_dir> tools/content/batches/coords/add_to1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "to", DATE)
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
    BK("tales-of-the-tikongs", "Tales of the Tikongs", "蒂孔人的故事", None, "Epeli Hauʻofa", "埃佩利·豪奥法", "1983", "en", False),
    BK("voyage-round-the-world-forster", "A Voyage Round the World", "环球航行记", None, "Georg Forster", "格奥尔格·福斯特", "1777", "en", True),
]
OLD = []

places = [
    b.PROTO("to-nukualofa", "Nukuʻalofa", "努库阿洛法", *C("to-nukualofa"),
        "Capital of the Kingdom of Tonga, on the north shore of Tongatapu, with the white wooden Royal Palace by the sea. Epeli Hauʻofa, born in 1939 in Papua to Tongan missionary parents, worked in Tonga before teaching at the University of the South Pacific in Fiji; his Tales of the Tikongs (1983), twelve satirical stories set on the imaginary island of Tiko, is usually read as a picture of Tonga, with something of Fiji, in the years of foreign aid and \"development\", and has long been regarded as a milestone of Pacific literature. Tonga has no national list that can be used, so it is taken as a recognised classic. The photo shows the Royal Palace in Nukuʻalofa. The pin is the capital",
        "汤加王国首都，在汤加塔布岛北岸，海边立着白色木结构的王宫。埃佩利·豪奥法 1939 年生于巴布亚，父母是汤加传教士；他在汤加工作过，后来到斐济的南太平洋大学任教。他的《蒂孔人的故事》（1983）由十二篇讽刺短篇组成，故事发生在虚构的蒂科岛上，通常被看作外援与“发展”年代汤加（也带点斐济）的写照，一直被视为太平洋文学的里程碑。汤加没有可用的本国名单，所以作为公认的经典破例收入。照片是努库阿洛法的王宫。图钉标在首都", region="TO-04"),
    b.ORIG("to-eua", "ʻEua", "埃瓦岛", *C("to-eua"),
        "Hilly, forested island south-east of Tongatapu, named Middelburg by the Dutch navigator Abel Tasman. In October 1773 James Cook's ships on his second voyage anchored here before going on to Tongatapu. The young naturalist Georg Forster, sailing with his father, described the island's houses, food, tattoos and pierced ears in A Voyage Round the World (1777), a seminal work of travel writing that deeply influenced Alexander von Humboldt. Tonga has no national list that can be used, so it is taken as a recognised classic. The photo shows the wooded cliffs and coast of ʻEua. The pin is the island",
        "汤加塔布岛东南方一座多山、多林的岛，荷兰航海家阿贝尔·塔斯曼给它取名“米德尔堡”。1773 年 10 月，詹姆斯·库克第二次远航的船队先在这里停泊，然后去了汤加塔布。随父亲一同出航的年轻博物学家格奥尔格·福斯特在《环球航行记》（1777）里记下了岛上的房屋、食物、文身和耳洞；这部书是游记写作的开山之作，深深影响了亚历山大·冯·洪堡。汤加没有可用的本国名单，所以作为公认的经典破例收入。照片是埃瓦岛林木覆盖的悬崖和海岸。图钉标在岛上"),
]

lines = [
    b.S("to-tikongs-1", "tales-of-the-tikongs", "to-nukualofa", "The book as a whole", "全书",
        "Tiko, a tiny island somewhere in the South Pacific, a few years after the Union Jack has come down, is swamped by \"development\", which threatens to wash away the old ways. Through twelve loosely linked stories, with Manu and other characters coming back again and again, the Tikongs meet it with their own resilience and cunning: multinational experts and aid consultants, religious enthusiasts, con men, \"simple\" villagers and corrupt politicians all appear,, on an island where truth bends whichever way suits the moment.",
        "蒂科是南太平洋上某处的一座小岛。英国国旗降下没几年，一股“发展”的大潮扑面而来，眼看要把古老的生活方式冲个精光。在十二篇松散相连的故事里——马努等人物一再登场——蒂孔人用自己的韧劲和机灵来应对：跨国专家和援助顾问、宗教狂热分子、骗子、“淳朴”的村民和腐败的政客轮番出场；在这座岛上，真相怎么方便就怎么弯。",
        ["Tiko"], ["蒂科"], "https://www.goodreads.com/book/show/420934 ; https://www.publishersweekly.com/978-0-14-010219-2 ; https://devpolicy.org/the-power-of-good-satire-20220211/ ; https://www.librarything.com/a/464083 ; https://teachaapi.org/resource/tales-of-the-tikongs/ ; " + W + "Epeli_Hau%CA%BBofa"),
    b.S("to-forster-1", "voyage-round-the-world-forster", "to-eua", "Volume I, the Friendly Islands", "第一卷，友爱群岛",
        "Cook's two ships, the Resolution and the Adventure, reach the island the Dutch had named Middelburg, and Forster sets down what he sees ashore: the islanders' houses, their food, their tattoos and their pierced ears. The ships go on to Tongatapu, where the people are friendly and Forster meets one of their priests, and he compares the Tongans with the Tahitians he has just left. On the voyage's return to the group the next year the ships call at Nomuka and other islands of what Cook named the Friendly Islands, where the sailors celebrate the second anniversary of their departure from England by drinking.",
        "库克的两艘船“决心号”和“冒险号”抵达荷兰人命名为米德尔堡的岛屿，福斯特记下了他在岸上的见闻：岛民的房屋、他们的食物、文身和耳洞。船队接着去了汤加塔布，那里的人们友善好客，福斯特还见到了他们的一位祭司，并把汤加人和刚刚离开的塔希提人作了比较。第二年航程中重返这片群岛时，船队停靠诺穆卡等被库克称为“友爱群岛”的岛屿，水手们在那里喝酒庆祝离开英国两周年。",
        ["Middelburg"], ["米德尔堡"], W + "A_Voyage_Round_the_World"),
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

HEAD = "// Tonga, hand-written content (tools/content/batches/add_to1.py, 2026-12-05).\n"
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
