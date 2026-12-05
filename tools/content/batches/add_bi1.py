"""12-05: Burundi (tools/selection/bi.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Burundian national list was found, so Gaël Faye's Small Country (Petit pays, 2016;
Prix Goncourt des lycéens) is taken as a recognised classic (the 12-02 rule). Place, with the reason:
- Bujumbura: Gaby's neighbourhood, Kinanira, and the impasse where the novel is set (in the book).
Roland Rugero's Baho! (2012) is set in an invented village, Hariho, and Tracy Kidder's Strength in What Remains is
non-fiction, so neither is added.
The map (data/bi/geo.js) is Natural Earth admin-1: seventeen provinces (Rumonge, created in 2015, is not split out).
Usage: python3 -I tools/content/batches/add_bi1.py <app_dir> tools/content/batches/coords/add_bi1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bi", DATE)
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
    BK("small-country", "Small Country", "小小的国", "Petit pays", "Gaël Faye", "加埃尔·法伊", "2016", "fr", False, ["Petit pays"]),
]
OLD = []

places = [
    b.ORIG("bi-bujumbura", "Bujumbura", "布琼布拉", *C("bi-bujumbura"),
        "Largest city and economic capital of Burundi, on the north-eastern shore of Lake Tanganyika; it was the capital until the government moved to Gitega in 2019. Gaël Faye, born here in 1982 to a French father and a Rwandan mother, left for France with his family in 1995. His first novel, Small Country (Petit pays, 2016), is set in Kinanira, a comfortable neighbourhood of the city, in the years when the Burundian civil war and the genocide in Rwanda reached into a boy's world. It won the Prix Goncourt des lycéens, was shortlisted for the Prix Goncourt and has been translated into more than thirty languages. Burundi has no national list that can be used, so it is taken as a recognised classic. The photo shows rooftops and a street in Bujumbura. The pin is the city",
        "布隆迪最大的城市和经济首都，在坦噶尼喀湖东北岸；2019 年政府迁往基特加之前，这里一直是首都。加埃尔·法伊 1982 年生在这里，父亲是法国人，母亲是卢旺达人，1995 年随家人去了法国。他的第一部小说《小小的国》（2016）写的是城里一个叫基纳尼拉的富裕街区，那几年布隆迪内战和卢旺达大屠杀一步步闯进了一个男孩的世界。这部小说获法国龚古尔中学生奖，进入龚古尔奖决选，已译成三十多种语言。布隆迪没有可用的本国名单，所以作为公认的经典破例收入。照片是布琼布拉的屋顶和街道。图钉标在城里"),
]

lines = [
    b.S("bi-small-country-1", "small-country", "bi-bujumbura", "The novel as a whole", "全书",
        "Gabriel, called Gaby, now in his thirties and living near Paris, looks back on Bujumbura in 1993, when he was ten. He lives with his French father Michel, his Rwandan mother Yvonne and his little sister Ana in Kinanira, and spends his days with his friends Gino, Armand and the twins in the cul-de-sac they call the impasse, getting up to mischief. Then his parents separate. In October the newly elected president Ndadaye is killed in a coup, and the hatred between Hutu and Tutsi turns into civil war in Burundi; the next year comes the genocide in Rwanda. His mother crosses the border to look for her Tutsi family and comes back broken, Gaby shuts himself away with books while his friends are drawn into the fighting, and he tries in vain to stay neutral as the killings reach the streets of Bujumbura.",
        "加布里埃尔——大家叫他加比——如今三十多岁，住在巴黎附近，回想起 1993 年的布琼布拉，那年他十岁。他和法国父亲米歇尔、卢旺达母亲伊冯娜、妹妹安娜住在基纳尼拉，整天和吉诺、阿尔芒还有一对双胞胎泡在他们叫“死胡同”的那条小巷里，四处调皮捣蛋。后来父母分开了。那年 10 月，新当选的总统恩达达耶在政变中遇害，胡图族和图西族之间的仇恨在布隆迪变成了内战；第二年，卢旺达发生了大屠杀。母亲越过边境去寻找她的图西族亲人，回来时已经垮了；加比把自己关在书里，朋友们却被卷进了打杀；杀戮蔓延到布琼布拉的街头，他想置身事外，却做不到。",
        ["Bujumbura"], ["布琼布拉"], W + "Small_Country ; https://fr.wikipedia.org/wiki/Petit_Pays_(roman) ; https://www.litnet.co.za/african-library-small-country-by-gael-faye/ ; https://www.publishersweekly.com/9781524759872 ; https://www.jean-jaures.org/?p=15960 ; https://www.goodreads.com/author_blog_posts/22457265-the-missing-pieces"),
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

HEAD = "// Burundi, hand-written content (tools/content/batches/add_bi1.py, 2026-12-05).\n"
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
