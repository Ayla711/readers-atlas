"""12-04: Qatar (tools/selection/qa.md; on 12-04 the reader asked to cover the rest of the world, and said fewer books
are fine where few qualify). No Qatari national list was found, and thegreatestbooks.org lists no fiction set in Qatar.
One novel is taken under the 12-04 rule: Mohanalakshmi Rajakumar's Love Comes Later (2012). Abdulaziz Al-Mahmoud's
The Corsair (2011) is not taken for Qatar: it is set in 1818-19, when its corsair, Rahmah ibn Jabir, was based at
Dammam, not in Qatar.
Places, with the reason for each:
- Doha: where Abdulla lives (in the book).
The map (data/qa/geo.js) is Natural Earth admin-1: seven municipalities.
Usage: python3 -I tools/content/batches/add_qa1.py <app_dir> tools/content/batches/coords/add_qa1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "qa", DATE)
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
    BK("love-comes-later", "Love Comes Later", "爱来得晚", None, "Mohanalakshmi Rajakumar", "莫哈娜拉克什米·拉贾库马尔", "2012", "en", False, ["Abdulla", "Hind", "Sangita"]),
]
OLD = []

places = [
    b.ORIG("qa-doha", "Doha", "多哈", *C("qa-doha"),
        "Capital of Qatar, on a bay of the Gulf coast; once a town of pearling and fishing, it has grown with oil and gas into a city of towers around its seafront Corniche. Mohanalakshmi Rajakumar, a South Asian American writer and teacher who has lived in Qatar since 2005, set her novel Love Comes Later (2012) between Doha and London; it won the Best Indie Book Award for romance in 2013. Qatar has no national list, and thegreatestbooks.org lists no fiction set in the country, so the novel is taken under the 12-04 rule to cover the rest of the world. The photo shows dhows on Doha Bay, with the towers of West Bay beyond. The pin is the city",
        "卡塔尔的首都，在海湾岸边的一处海湾上；从前是采珠、打鱼的小城，靠石油和天然气长成了一座环绕滨海大道的高楼之城。2005 年起住在卡塔尔的南亚裔美国作家、教师莫哈娜拉克什米·拉贾库马尔，把小说《爱来得晚》（2012）放在多哈和伦敦之间；这部小说获 2013 年独立图书奖爱情小说类奖。卡塔尔没有本国名单，thegreatestbooks.org 上也没有以卡塔尔为背景的小说，所以按 12-04 的规则（剩下的国家尽量补上）收入。照片是多哈湾上的独桅帆船，远处是西湾的高楼。图钉标在城里"),
]

lines = [
    b.S("qa-love-1", "love-comes-later", "qa-doha", "The novel as a whole", "全书",
        "Abdulla, a young Qatari in Doha, loses his new wife Fatima and their unborn child in a car accident, and his life falls apart. His family arranges a new marriage to his cousin Hind, who wins a reprieve: before the wedding she may go to London to study. There her Indian-American roommate Sangita becomes her friend, and when Abdulla turns up in London unannounced, Sangita tries to keep him busy so that Hind can slip away on a secret trip to India; Sangita and Abdulla are drawn to each other. Moving between Doha and London, the novel weighs loyalty to family and tradition against the freedom to choose whom to love.",
        "多哈的卡塔尔青年阿卜杜拉新婚不久，妻子法蒂玛和腹中的孩子就死于车祸，他的生活一下子崩塌了。家里又给他安排了一门亲事，对象是他的表妹欣德；欣德争取到一段缓冲：婚礼之前，她可以去伦敦读书。在伦敦，她的印度裔美国室友桑吉塔成了她的朋友；阿卜杜拉不打招呼就来到伦敦时，桑吉塔想方设法拖住他，好让欣德偷偷去印度一趟——结果桑吉塔和阿卜杜拉彼此吸引。小说在多哈和伦敦之间来回，掂量对家族和传统的忠诚，与自己选择爱谁的自由。",
        ["Doha"], ["多哈"], "https://www.goodreads.com/book/show/28593784 ; https://books.apple.com/de/book/love-comes-later/id1011111748 ; https://www.goodreads.com/author_blog_posts/3160796-book-review---love-comes-later-by-mohanalakshmi-rajakumar ; https://www.kirkusreviews.com/book-reviews/mohanalakshmi-rajakumar/love-comes-later/ ; https://mohadoha.com/books/love-comes-later/"),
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

HEAD = "// Qatar, hand-written content (tools/content/batches/add_qa1.py, 2026-12-04).\n"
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
