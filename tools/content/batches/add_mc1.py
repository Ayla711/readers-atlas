"""12-05: Monaco (tools/selection/mc.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Graham Greene's Loser Takes All is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Monte Carlo Casino: where Bertram plays his system, beside the Hôtel de Paris (in the book).
The map (data/mc/geo.js) is Natural Earth admin-1: a single region for the principality (Natural Earth's placeholder code MC-X01~ is renamed MC-MC).
Usage: python3 -I tools/content/batches/add_mc1.py <app_dir> tools/content/batches/coords/add_mc1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mc", DATE)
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
    BK("loser-takes-all", "Loser Takes All", "输家全赢", None, "Graham Greene", "格雷厄姆·格林", "1955", "en", False),
]
OLD = []

places = [
    b.ORIG("mc-casino", "Monte Carlo Casino", "蒙特卡洛赌场", *C("mc-casino"),
        "Casino on the Place du Casino in Monte Carlo, Monaco, built in the 1860s and enlarged by Charles Garnier, the architect of the Paris Opera; the Hôtel de Paris stands beside it on the same square. Graham Greene's comic novella Loser Takes All (1955) sends a London accountant on honeymoon to the Hôtel de Paris and into the casino's gaming rooms; Greene adapted it for the 1956 film. Monaco has no national list that can be used, so it is taken as a recognised classic. The photo shows the casino and its gardens. The pin is the casino",
        "蒙特卡洛赌场位于摩纳哥蒙特卡洛的赌场广场，建于 19 世纪 60 年代，后由巴黎歌剧院的建筑师夏尔·加尼耶扩建；巴黎酒店就在同一广场上紧挨着它。格雷厄姆·格林的喜剧中篇小说《输家全赢》（1955）让一个伦敦会计带着新婚妻子住进巴黎酒店，走进赌场的赌厅；格林还亲自把它改编成 1956 年的电影。摩纳哥没有可用的本国名单，所以作为公认的经典破例收入。照片是赌场和门前的花园。图钉标在赌场"),
]

lines = [
    b.S("mc-loser-1", "loser-takes-all", "mc-casino", "The novella as a whole", "全书",
        "Bertram, an unambitious assistant accountant planning a quiet second wedding and two weeks in Bournemouth, is noticed by Dreuther, the powerful director of his firm, who decides that Bertram and his fiancée Cary must marry in Monte Carlo instead and join him on his yacht. Dreuther fails to turn up, and the couple, married anyway, are stranded at the Hôtel de Paris with bills they cannot pay. Bertram goes to the casino, loses at first, then his system at roulette begins to win; as he spends his days at the tables and plots revenge on Dreuther, he almost loses Cary.",
        "贝特拉姆是个胸无大志的助理会计，正打算第二次结婚，安安静静办个婚礼，再去伯恩茅斯过两个星期。公司里大权在握的董事德罗伊特注意到了他，决定让贝特拉姆和未婚妻凯莉改在蒙特卡洛结婚，然后登上他的游艇。德罗伊特却没有露面；两人照样结了婚，被困在巴黎酒店，账单付不起。贝特拉姆走进赌场，起初输钱，后来他的轮盘赌系统开始赢钱；他整天泡在赌桌边，一心盘算报复德罗伊特，差点失去了凯莉。",
        ["Monte Carlo"], ["蒙特卡洛"], W + "Loser_Takes_All ; " + W + "Loser_Takes_All_(film) ; https://www.penguinrandomhouse.com/books/353584/loser-takes-all-by-graham-greene ; https://kirkusreviews.com/book-reviews/graham-greene/loser-takes-all/print ; https://www.perlego.com/book/2428016/loser-takes-all-pdf ; " + W + "Monte_Carlo_Casino"),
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

HEAD = "// Monaco, hand-written content (tools/content/batches/add_mc1.py, 2026-12-05).\n"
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
