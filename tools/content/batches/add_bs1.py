"""12-05: Bahamas (tools/selection/bs.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Ernest Hemingway's Islands in the Stream is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Bimini: Thomas Hudson's island in the novel's first part (in the book).
The map (data/bs/geo.js) is Natural Earth admin-1: thirty districts (Natural Earth's placeholder code BS-X01~ for New Providence is renamed BS-NP).
Usage: python3 -I tools/content/batches/add_bs1.py <app_dir> tools/content/batches/coords/add_bs1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bs", DATE)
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
    BK("islands-in-the-stream", "Islands in the Stream", "岛在湾流中", None, "Ernest Hemingway", "欧内斯特·海明威", "1970", "en", False),
]
OLD = []

places = [
    b.ORIG("bs-bimini", "Bimini", "比米尼", *C("bs-bimini"),
        "The westernmost islands of the Bahamas, about eighty kilometres east of Florida across the Gulf Stream, long a base for big-game fishing. In 1935 Ernest Hemingway spent the summer fishing out of Bimini with the painter Henry Strater, and the islands became the setting of the first part of Islands in the Stream, the novel Mary Hemingway found among his papers after his death and published in 1970. The Bahamas have no national list that can be used, so it is taken as a recognised classic. The photo shows a wreck on the rocky shore at Alice Town. The pin is Alice Town, the main settlement of North Bimini",
        "巴哈马最西边的一组岛屿，隔着墨西哥湾流与佛罗里达相距约八十公里，向来是远洋钓大鱼的据点。1935 年夏天，欧内斯特·海明威和画家亨利·斯特拉特在比米尼出海钓鱼；这里后来成了《岛在湾流中》第一部的故事地点——这部小说是他去世后玛丽·海明威在他的遗稿中找到、于 1970 年出版的。巴哈马没有可用的本国名单，所以作为公认的经典破例收入。照片是爱丽丝镇岩石海岸上的一处沉船残骸。图钉标在北比米尼的主要聚落爱丽丝镇"),
]

lines = [
    b.S("bs-islands-stream-1", "islands-in-the-stream", "bs-bimini", "Part One: Bimini", "第一部：比米尼",
        "Thomas Hudson, an American painter, has found a kind of peace on Bimini, living by a strict routine of work. The routine is broken when his three sons come to the island for the summer, and most of the first part follows their weeks together, with Hudson's old friend the writer Roger Davis, fishing and swimming in the waters off the island. The part ends soon after the boys leave, when Hudson learns that his two youngest sons have been killed. The novel's two later parts, 'Cuba' and 'At Sea', follow him into the war years.",
        "美国画家托马斯·赫德森在比米尼找到了某种平静，过着严格按部就班作画的日子。三个儿子来岛上过暑假，打破了这份规律；第一部大半写的就是父子几人一起度过的这几个星期，还有赫德森的老朋友、作家罗杰·戴维斯，他们在岛外的海上钓鱼、游泳。孩子们离开后不久，赫德森得知两个小儿子遇难，第一部就此结束。小说后两部《古巴》和《在海上》写他进入战争年代以后的经历。",
        ["Bimini"], ["比米尼"], W + "Islands_in_the_Stream_(novel) ; " + W + "Bimini"),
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

HEAD = "// Bahamas, hand-written content (tools/content/batches/add_bs1.py, 2026-12-05).\n"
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
