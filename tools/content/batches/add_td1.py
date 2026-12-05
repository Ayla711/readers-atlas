"""12-05: Chad (tools/selection/td.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Romain Gary's The Roots of Heaven is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- N'Djamena (Fort-Lamy): where the novel's characters gather around Morel's story (in the book).
The map (data/td/geo.js) is Natural Earth admin-1: 22 provinces (Natural Earth's placeholder code TD-X01~ for Ennedi is renamed TD-EN).
Usage: python3 -I tools/content/batches/add_td1.py <app_dir> tools/content/batches/coords/add_td1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "td", DATE)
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
    BK("the-roots-of-heaven", "The Roots of Heaven", "天根", "Les Racines du ciel", "Romain Gary", "罗曼·加里", "1956", "fr", False),
]
OLD = []

places = [
    b.ORIG("td-ndjamena", "N'Djamena (Fort-Lamy)", "恩贾梅纳（拉密堡）", *C("td-ndjamena"),
        "Capital of Chad, where the Logone joins the Chari, known as Fort-Lamy under French rule. Romain Gary, a wartime airman and the only writer to win the Prix Goncourt twice, set The Roots of Heaven (Les Racines du ciel, 1956), his first Goncourt winner, in French Equatorial Africa in 1955, with Fort-Lamy as the town where the people caught up in Morel's story meet and argue; it was filmed in 1958. Chad has no national list that can be used, so it is taken as a recognised classic. The photo shows storm clouds gathering over N'Djamena. The pin is the city",
        "乍得首都，在洛贡河与沙里河交汇处，法国统治时期叫拉密堡。二战飞行员出身、唯一两度获龚古尔奖的作家罗曼·加里，把《天根》（1956）放在 1955 年的法属赤道非洲，被卷进莫雷尔故事的各色人物就在拉密堡聚集、争吵。这部小说为他赢得了第一个龚古尔奖，1958 年被拍成电影。乍得没有可用的本国名单，所以作为公认的经典破例收入。照片是恩贾梅纳上空聚集的暴风雨云。图钉标在城里"),
]

lines = [
    b.S("td-roots-of-heaven-1", "the-roots-of-heaven", "td-ndjamena", "The novel as a whole", "全书",
        "Morel, a Frenchman who survived a concentration camp by imagining herds of elephants roaming free, launches a one-man campaign in French Equatorial Africa to save the elephants from the hunters and ivory traders, seeing them as the last \"roots of heaven\". In Fort-Lamy officials, hunters, adventurers and journalists of every nationality argue over him, and the nationalist leader Waitari tries to use him in the struggle for independence. Hunted down at last, Morel is cornered at Lake Kuru, where a vast gathering of elephants has come to drink.",
        "法国人莫雷尔靠想象成群的大象自由奔走，熬过了集中营。如今他在法属赤道非洲孤身发起一场运动，要从猎人和象牙贩子手里救下大象——在他看来，大象是最后的“天根”。在拉密堡，来自各国的官员、猎人、冒险家和记者围绕他争论不休，民族主义领袖怀塔里则想把他拉进争取独立的斗争。莫雷尔最终遭到追捕，被逼到库鲁湖边——那里正聚集着来饮水的大群大象。",
        ["Fort-Lamy"], ["拉密堡"], W + "The_Roots_of_Heaven_(novel) ; https://blackwells.co.uk/bookshop/product/Racines-Du-Ciel-by-Romain-Gary/9782070362424 ; https://www.librarything.com/work/46304 ; https://readings.com.au/product/9781567926262/the-roots-of-heaven--romain-gary--2018--9781567926262 ; https://thoughtsonpapyrus.com/2020/10/02/review-the-roots-of-heaven-by-romain-gary/"),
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

HEAD = "// Chad, hand-written content (tools/content/batches/add_td1.py, 2026-12-05).\n"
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
