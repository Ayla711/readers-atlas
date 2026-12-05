"""12-05: Tuvalu (tools/selection/tv.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Philip Ells's Where the Hell Is Tuvalu? is taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- Funafuti: where Ells worked as the People's Lawyer (memoir).
The map (data/tv/geo.js) is Natural Earth admin-1: a single region for the country (Natural Earth's placeholder code TV-X01~ is renamed TV-TV; the map is framed on Funafuti).
Usage: python3 -I tools/content/batches/add_tv1.py <app_dir> tools/content/batches/coords/add_tv1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "tv", DATE)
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
    BK("where-the-hell-is-tuvalu", "Where the Hell Is Tuvalu?", "图瓦卢到底在哪儿？", None, "Philip Ells", "菲利普·埃尔斯", "2000", "en", False, ["The People's Lawyer"]),
]
OLD = []

places = [
    b.ORIG("tv-funafuti", "Funafuti", "富纳富提", *C("tv-funafuti"),
        "Atoll and capital of Tuvalu, a ring of narrow islets around a large lagoon; the government sits on the islet of Fongafale. Philip Ells, a young London lawyer who had tired of the City, came out with Voluntary Service Overseas in the mid-1990s and served for two years as the People's Lawyer, the public legal adviser of what was then the fourth-smallest country in the world. His memoir was first published as The People's Lawyer (2000) and reissued as Where the Hell Is Tuvalu? Tuvalu has no national list that can be used, so the book, a memoir, is taken under the rule for countries with few books. The photo shows a road through the township on Funafuti. The pin is Fongafale",
        "图瓦卢的首都所在的环礁：一圈狭长的小岛围着一片大潟湖，政府设在丰阿法莱岛上。菲利普·埃尔斯是个厌倦了伦敦金融城的年轻律师，20 世纪 90 年代中期随英国海外志愿服务社来到这里，当了两年“人民律师”——当时世界第四小国家的公共法律顾问。他的回忆录最初以《人民律师》（2000）为名出版，后来改名《图瓦卢到底在哪儿？》再版。图瓦卢没有可用的本国名单，所以这部回忆录按“书少的国家”的办法破例收入。照片是富纳富提镇上的一条路。图钉标在丰阿法莱岛", offshore_island=True),
]

lines = [
    b.S("tv-ells-1", "where-the-hell-is-tuvalu", "tv-funafuti", "The memoir as a whole", "全书",
        "Ells arrives dreaming of turquoise seas and palm trees, and finds them, along with a job nothing in his training had prepared him for. As the People's Lawyer, whom friends and clients alike call the People's Liar, he must advise on everything from the gravest crimes to the theft of a pig, travelling between islands and learning to look a shark in the eye. Much of the book is comedy at his own expense: his life among the other foreigners, the palagis, and his efforts to do the right thing in a culture that often manages better without his laws. Beneath the jokes it records a small island society changing fast.",
        "埃尔斯来的时候满脑子是碧蓝的海水和棕榈树，这些他都见到了，同时还有一份他受过的训练完全没让他准备好的工作。他是“人民律师”——朋友和客户都管他叫“人民的骗子”——大到最严重的罪案，小到偷猪，样样都得出主意；他在各岛之间奔波，还学会了直视鲨鱼的眼睛。书里很多地方是拿自己开玩笑：他在其他外国人（当地叫“帕拉吉”）中间的生活，以及他在一种往往不靠他的法律反而运转得更好的文化里努力“做对的事”。玩笑之下，这本书记录了一个正在迅速变化的小岛社会。",
        ["People's Lawyer"], ["人民律师"], "https://www.penguin.co.uk/books/399850/where-the-hell-is-tuvalu-by-ells-philip/9780753547854 ; https://www.lawgazette.co.uk/news/a-lawyers-paradise-lost-and-found/29602.article ; https://besttravelbooks.net/blog-1/2017/10/20/where-the-hell-is-tuvalu-by-philip-ells ; https://www.tonyturton.com/?p=1103 ; " + W + "Funafuti"),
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

HEAD = "// Tuvalu, hand-written content (tools/content/batches/add_tv1.py, 2026-12-05).\n"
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
