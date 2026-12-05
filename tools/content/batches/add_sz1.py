"""12-05: Eswatini (tools/selection/sz.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Sarah Mkhonza's Weeding the Flowerbeds is taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- Manzini: the town of the Nazarene mission school where Mkhonza boarded (memoir).
The map (data/sz/geo.js) is Natural Earth admin-1: four regions.
Usage: python3 -I tools/content/batches/add_sz1.py <app_dir> tools/content/batches/coords/add_sz1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sz", DATE)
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
    BK("weeding-the-flowerbeds", "Weeding the Flowerbeds", "给花圃除草", None, "Sarah Mkhonza", "萨拉·姆孔扎", "2008", "en", False),
]
OLD = []

places = [
    b.ORIG("sz-manzini", "Manzini", "曼齐尼", *C("sz-manzini"),
        "Largest city of Eswatini, in the middle of the country, and the seat of the Manzini region. The Church of the Nazarene runs a mission here with a high school, where Sarah Mkhonza, born in 1957, was a boarder in the 1970s, in the years just after Swaziland's independence from Britain. Mkhonza became a professor of English at the University of Swaziland; ordered to stop writing because her work criticised the authorities, and threatened and assaulted, she sought asylum in the United States in 2005. There she published Weeding the Flowerbeds (2008), a memoir of her schooldays. Eswatini has no national list that can be used, so it is taken under the rule for countries with few books. The photo shows the garden of an old hotel in Manzini. The pin is the city",
        "斯威士兰最大的城市，位于国土中部，是曼齐尼区的首府。拿撒勒人会在这里办有传教站和一所中学；1957 年出生的萨拉·姆孔扎 20 世纪 70 年代在这所中学寄宿，那正是斯威士兰脱离英国独立后不久。姆孔扎后来成为斯威士兰大学的英语教授；因为作品批评当局，她被勒令停笔，又遭到威胁和殴打，2005 年在美国获得庇护。她在那里出版了回忆学生时代的《给花圃除草》（2008）。斯威士兰没有可用的本国名单，按“书少的国家”的办法破例收入。照片是曼齐尼一家老旅馆的庭院。图钉标在城里"),
]

lines = [
    b.S("sz-weeding-1", "weeding-the-flowerbeds", "sz-manzini", "The memoir as a whole", "全书",
        "A lightly fictionalised memoir of boarding at Manzini Nazarene High School, a Christian mission school for girls. The narrator, who goes by a string of nicknames, describes the daily round of classes, prayers, rules and chores, the boredom, and the friendships among the girls, with their secret letters from boyfriends arriving at the school's post-office box. Teachers warn them bluntly about older men and pregnancy, and girls who fall pregnant are sent away. Other teachers show them what it means to be free in spirit. The book ends with the bus ride out of school, through mountains under a blue sky.",
        "这是一部略加虚构的回忆录，写作者在曼齐尼拿撒勒中学寄宿的日子——一所基督教会办的女子学校。叙述者有一连串绰号；她写每天周而复始的上课、祷告、规矩和杂务，写无聊，也写女孩们之间的友谊，以及男朋友偷偷寄到学校邮政信箱的信。老师们直截了当地警告她们提防年长的男人和怀孕，怀了孕的女孩会被送走。也有老师让她们明白什么叫精神上的自由。全书结束在离校的大巴上：车子穿过群山，头顶是蓝天。",
        ["Manzini"], ["曼齐尼"], W + "Sarah_Mkhonza ; https://ayearofreadingtheworld.com/2012/07/14/swaziland-teenage-rebellion ; https://themodernnovel.org/?p=6177 ; https://thereadersroom.org/2019/06/23/read-around-the-world-swaziland/ ; https://www.readingwide.com/tag/swaziland ; https://theculturetrip.com/swaziland/articles/sarah-mkhonza-fighting-for-swaziland/"),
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

HEAD = "// Eswatini, hand-written content (tools/content/batches/add_sz1.py, 2026-12-05).\n"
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
