"""12-05: South Sudan (tools/selection/ss.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Dave Eggers's What Is the What is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Marial Bai: Achak's village, attacked at the start of the novel (in the book).
Linda Sue Park's A Long Walk to Water (2010) is not added yet: Salva's home village is not named in the sources checked, so no place could be verified.
The map (data/ss/geo.js) is Natural Earth admin-1: ten states.
Usage: python3 -I tools/content/batches/add_ss1.py <app_dir> tools/content/batches/coords/add_ss1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ss", DATE)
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
    BK("what-is-the-what", "What Is the What", "什么是什么", None, "Dave Eggers", "戴夫·艾格斯", "2006", "en", False),
]
OLD = []

places = [
    b.ORIG("ss-marial-bai", "Marial Bai", "马里亚尔拜", *C("ss-marial-bai"),
        "Dinka village in Northern Bahr el Ghazal, between two rivers that join to form the Lol. It is the real home of Valentino Achak Deng, one of the \"Lost Boys of Sudan\", whose life Dave Eggers turned into What Is the What (2006). Eggers presented the book as a novel, which left him free to recreate conversations and reshape events; it was a finalist for the National Book Critics Circle Award, won the Prix Médicis étranger in 2009 and has close to 90,000 ratings on Goodreads. South Sudan has no national list that can be used, so it is taken as a recognised classic. The photo shows round huts at Aweil, the capital of Northern Bahr el Ghazal. The pin uses Wikipedia's coordinates for Marial Bai",
        "北加扎勒河州的一个丁卡人村子，位于两条汇成洛尔河的河流之间。这里是“苏丹失落的男孩”之一瓦伦蒂诺·阿查克·邓的真实家乡，戴夫·艾格斯把他的经历写成了《什么是什么》（2006）。艾格斯把这本书定为小说，这样就可以重构对话、调整情节；它进入美国国家书评人协会奖决选，2009 年获法国美第奇外国小说奖，在 Goodreads 上有近九万人评分。南苏丹没有可用的本国名单，所以作为公认的经典破例收入。照片是北加扎勒河州首府阿韦勒的一片圆顶茅屋。图钉用的是维基百科给马里亚尔拜的坐标"),
]

lines = [
    b.S("ss-what-is-the-what-1", "what-is-the-what", "ss-marial-bai", "The novel as a whole", "全书",
        "During the Second Sudanese Civil War militiamen attack Achak's village, Marial Bai, and he loses his family; he hides in a bag of grain and then sets off on foot with other boys. They reach the Pinyudo refugee camp in Ethiopia, where life falls far short of what they had hoped, and when soldiers open fire on them they flee again, to the Kakuma camp in Kenya, where Achak spends more than ten years. Around it all runs a frame set in Atlanta in 2005: robbed and beaten, Achak tells his story to the people he meets, a boy set to guard him, a hospital nurse, the members of a gym, and the book ends on a note of hope.",
        "第二次苏丹内战期间，民兵袭击了阿查克的村子马里亚尔拜，他失去了家人；他先躲进一只粮食袋里，然后和别的男孩一起徒步出逃。他们走到埃塞俄比亚的皮纽多难民营，那里的日子远不如他们期望；士兵向他们开枪后，他们再次逃亡，来到肯尼亚的卡库马难民营，阿查克在那里度过了十多年。贯穿全书的是 2005 年亚特兰大的框架故事：阿查克遭抢劫、被殴打，他把自己的经历讲给遇到的人听——看守他的男孩、医院的护士、健身房里的人——全书以希望作结。",
        ["Marial Bai"], ["马里亚尔拜"], W + "What_Is_the_What ; " + W + "Marial_Bai"),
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

HEAD = "// South Sudan, hand-written content (tools/content/batches/add_ss1.py, 2026-12-05).\n"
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
