"""12-05: Brunei (tools/selection/bn.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Anthony Burgess's Devil of a State is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Bandar Seri Begawan: the real-life model for the capital of Dunia (real-life model).
The map (data/bn/geo.js) is Natural Earth admin-1: four districts.
Usage: python3 -I tools/content/batches/add_bn1.py <app_dir> tools/content/batches/coords/add_bn1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bn", DATE)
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
    BK("devil-of-a-state", "Devil of a State", "魔鬼之邦", None, "Anthony Burgess", "安东尼·伯吉斯", "1961", "en", False),
]
OLD = []

places = [
    b.PROTO("bn-bsb", "Bandar Seri Begawan", "斯里巴加湾市", *C("bn-bsb"),
        "Capital of Brunei, on the Brunei River, with the stilt houses of Kampong Ayer standing in the water; in the 1950s it was called Brunei Town. Anthony Burgess, author of A Clockwork Orange, taught at the Sultan Omar Ali Saifuddien College here in 1958–59 and drew on it for Devil of a State (1961), the fourth of his \"exotic novels\". Fearing a libel suit, his publisher made him move the setting to an imaginary state, Dunia, in East Africa, but Burgess wrote that the novel was, and is, about Brunei. Brunei has no national list that can be used, so it is taken as a recognised classic. The photo shows the stilt houses of Kampong Ayer. The pin is the city",
        "文莱首都，位于文莱河畔，水村的高脚屋立在水中；20 世纪 50 年代这里叫文莱城。《发条橙》的作者安东尼·伯吉斯 1958—1959 年在这里的苏丹奥马尔·阿里·赛福鼎学院教书，并以此为素材写出《魔鬼之邦》（1961），这是他的第四部“异域小说”。出版商怕吃诽谤官司，让他把故事搬到东非一个虚构的国家“杜尼亚”，但伯吉斯写道，这部小说过去和现在讲的都是文莱。文莱没有可用的本国名单，所以作为公认的经典破例收入。照片是水村的高脚屋。图钉标在城里"),
]

lines = [
    b.S("bn-devil-of-a-state-1", "devil-of-a-state", "bn-bsb", "The novel as a whole", "全书",
        "Dunia, a caliphate of palms, sweat and hot sauces, with villages on stilts along its river, stands on the verge of independence. Its Passport Officer, the fifty-year-old Lydgate, much married and often on the move, has a great deal to confess; a half-deaf UN adviser lives in the old Residency; and an Italian father and son are drawn into a tangle of interwoven plots among a large cast of unlikely expatriates and locals, in a comic portrait of colonial life at its end.",
        "哈里发国“杜尼亚”是个满是棕榈、汗水和辣酱的地方，河边的村庄立在高脚桩上，此刻正处在独立的前夕。五十岁的护照官利德盖特结过好几次婚、经常换地方，有一肚子的事要坦白；半聋的联合国顾问住在旧日的驻扎官邸；一对意大利父子也被卷进一团交织的情节，周围是一大群不可思议的外国人和本地人——这是一幅殖民生活走到尽头时的喜剧画像。",
        ["Dunia"], ["杜尼亚"], W + "Devil_of_a_State ; https://content.time.com/time/quotes/0,26174,1951949,00.html ; https://www.goodreads.com/book/show/230115.Devil_of_a_State ; https://www.febeyer.com/tag/brunei/ ; https://biblio.co.uk/devil-of-a-state-by-burgess-anthony/work/35160"),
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

HEAD = "// Brunei, hand-written content (tools/content/batches/add_bn1.py, 2026-12-05).\n"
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
