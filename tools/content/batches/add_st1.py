"""12-05: São Tomé and Príncipe (tools/selection/st.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Miguel Sousa Tavares's Equator is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- São Tomé: the governor's capital (in the book).
The map (data/st/geo.js) is Natural Earth admin-1: two provinces, one for each island.
Usage: python3 -I tools/content/batches/add_st1.py <app_dir> tools/content/batches/coords/add_st1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "st", DATE)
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
    BK("equador", "Equator", "赤道", "Equador", "Miguel Sousa Tavares", "米格尔·索萨·塔瓦雷斯", "2003", "pt", False, ["Equador"]),
]
OLD = []

places = [
    b.ORIG("st-sao-tome", "São Tomé", "圣多美", *C("st-sao-tome"),
        "Capital of São Tomé and Príncipe, on the northeast coast of São Tomé island, a little north of the equator. In the early twentieth century the islands, then a Portuguese colony, were among the world's largest producers of cocoa, grown on plantations, the roças, by contract labourers brought from Angola. Miguel Sousa Tavares's first novel, Equador (2003), a bestseller in Portugal, is set in these years. São Tomé and Príncipe has no national list that can be used, so it is taken as a recognised classic. The photo shows the city and the bay of Ana Chaves from the air. The pin is the city",
        "圣多美和普林西比的首都，位于圣多美岛东北岸，在赤道以北不远。20 世纪初，这两座岛还是葡萄牙殖民地，是世界上最大的可可产地之一；可可种在叫作“罗萨”的种植园里，劳力是从安哥拉运来的契约工。米格尔·索萨·塔瓦雷斯的第一部小说《赤道》（2003）写的就是这些年，在葡萄牙是畅销书。圣多美和普林西比没有可用的本国名单，所以作为公认的经典破例收入。照片是从空中看到的圣多美城和安娜·沙韦斯湾。图钉标在城里"),
]

lines = [
    b.S("st-equador-1", "equador", "st-sao-tome", "The novel as a whole", "全书",
        "In December 1905 Luís Bernardo Valença, a thirty-seven-year-old Lisbon bachelor who owns a small shipping company, is summoned by King Carlos to Vila Viçosa and asked to go out as governor of São Tomé and Príncipe. Britain is threatening to boycott the islands' cocoa, claiming that it is grown by slave labour, and the new governor must convince the British consul, David Jameson, that it is not, while keeping the plantation owners in check. A man of liberal opinions who has written against slavery, Luís Bernardo finds the reality of the roças harder than he imagined, and on the island he also falls in love.",
        "1905 年 12 月，三十七岁的里斯本单身汉、一家小航运公司的老板路易斯·贝尔纳多·瓦伦萨被国王卡洛斯召到维索萨镇，请他去当圣多美和普林西比总督。英国扬言抵制这两座岛的可可，说它们是奴隶劳动种出来的；新总督必须让英国领事戴维·詹姆森相信并非如此，同时还得管住种植园主。路易斯·贝尔纳多思想开明，写过反对奴隶制的文章，却发现种植园的现实比他想象的艰难得多；也是在这座岛上，他坠入了爱河。",
        ["São Tomé"], ["圣多美"], "https://www.infopedia.pt/artigos/$equador-(obra) ; https://fpabramo.org.br/em-equador-ficcao-e-historia-para-falar-sobre-escravidao-e-tratados-de-livre-comercio/ ; https://www.skoob.com.br/book/3898 ; https://www.fantasticfiction.com/t/miguel-sousa-tavares/equator.htm"),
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

HEAD = "// São Tomé and Príncipe, hand-written content (tools/content/batches/add_st1.py, 2026-12-05).\n"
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
