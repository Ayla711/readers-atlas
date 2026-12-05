"""12-05: Antigua and Barbuda (tools/selection/ag.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Jamaica Kincaid's Annie John is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- St. John's: the town where Annie grows up (in the book).
The map (data/ag/geo.js) is Natural Earth admin-1: six parishes and the dependencies of Barbuda and Redonda.
Usage: python3 -I tools/content/batches/add_ag1.py <app_dir> tools/content/batches/coords/add_ag1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ag", DATE)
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
    BK("annie-john", "Annie John", "安妮·约翰", None, "Jamaica Kincaid", "牙买加·琴凯德", "1985", "en", False),
]
OLD = []

places = [
    b.ORIG("ag-st-johns", "St. John's", "圣约翰斯", *C("ag-st-johns"),
        "Capital of Antigua and Barbuda, on a deep harbour on the northwest coast of Antigua. Jamaica Kincaid was born here in 1949 as Elaine Potter Richardson, left for the United States at seventeen and wrote for The New Yorker, where the chapters of her first novel, Annie John (1985), first appeared as stories. The book follows a girl growing up in colonial Antigua in the 1950s, as Kincaid herself did in St. John's, and has become one of the novels most widely taught in American high schools. Antigua and Barbuda has no national list that can be used, so it is taken as a recognised classic. An old postcard shows St. John's and its harbour seen from Rat Island. The pin is the city",
        "安提瓜和巴布达首都，位于安提瓜岛西北岸的一处深水港边。牙买加·琴凯德 1949 年生在这里，原名伊莱恩·波特·理查森，十七岁去了美国，后来为《纽约客》写稿；她的第一部小说《安妮·约翰》（1985）的各章最初就是作为短篇发表在这本杂志上的。这本书写一个女孩在 20 世纪 50 年代殖民地安提瓜的成长，正如琴凯德自己在圣约翰斯长大，如今已是美国中学里讲授最广的小说之一。安提瓜和巴布达没有可用的本国名单，所以作为公认的经典破例收入。老明信片上是从拉特岛望见的圣约翰斯和港湾。图钉标在城里"),
]

lines = [
    b.S("ag-annie-john-1", "annie-john", "ag-st-johns", "The novel as a whole", "全书",
        "Annie John tells her own story from early childhood, when she adores her beautiful mother, also named Annie John, follows her everywhere and wears dresses cut from the same cloth, to the age of seventeen. As she grows up the bond turns into a fierce struggle with her mother; at school, where her mostly English teachers teach her about Roman Britain and Columbus, she is clever and rebellious, and she forms intense friendships with other girls. After a long illness, she leaves Antigua at the end of the novel to study nursing in England.",
        "安妮·约翰讲述自己的故事：从幼年时崇拜美丽的母亲——母亲也叫安妮·约翰，她处处跟着母亲，穿和母亲同一块布料裁的裙子——一直到十七岁。随着她长大，这份依恋变成了和母亲激烈的角力；在学校里，老师大多是英国人，教她罗马时代的不列颠和哥伦布，她聪明又叛逆，和别的女孩结下了炽烈的友谊。一场长病之后，小说结尾，她离开安提瓜，去英国学护理。",
        ["Antigua"], ["安提瓜"], W + "Annie_John ; " + W + "Jamaica_Kincaid ; https://www.ebsco.com/research-starters/literature-and-writing/annie-john-jamaica-kincaid ; https://www.encyclopedia.com/arts/culture-magazines/annie-john ; https://mitpressbookstore.mit.edu/book/9780313302541"),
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

HEAD = "// Antigua and Barbuda, hand-written content (tools/content/batches/add_ag1.py, 2026-12-05).\n"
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
