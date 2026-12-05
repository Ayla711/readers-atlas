"""12-05: Comoros (tools/selection/km.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Ali Zamir's A Girl Called Eel is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Mutsamudu: Eel's home town (in the book).
The map (data/km/geo.js) is Natural Earth admin-1: three islands (Mayotte, a French department, is drawn with France).
Usage: python3 -I tools/content/batches/add_km1.py <app_dir> tools/content/batches/coords/add_km1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "km", DATE)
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
    BK("a-girl-called-eel", "A Girl Called Eel", "名叫鳗鱼的女孩", "Anguille sous roche", "Ali Zamir", "阿里·扎米尔", "2016", "fr", False),
]
OLD = []

places = [
    b.ORIG("km-mutsamudu", "Mutsamudu", "穆察穆杜", *C("km-mutsamudu"),
        "Capital and port of the island of Anjouan, with an old medina climbing from the harbour. Ali Zamir, born here in 1987, studied French literature in Cairo and came back to work in culture on Anjouan; his first novel, A Girl Called Eel (Anguille sous roche, 2016), a single sentence running to well over 250 pages, won the Prix Senghor for a first novel in French and became the first Comorian novel to circulate in translation in Europe. Comoros has no national list that can be used, so it is taken as a recognised classic. The photo shows Mutsamudu and its port. The pin is the town",
        "昂儒昂岛的首府和港口，古老的麦地那老城从港口沿山坡而上。1987 年生于此地的阿里·扎米尔在开罗学法国文学，后来回到昂儒昂从事文化工作；他的第一部小说《名叫鳗鱼的女孩》（2016）全书只有一句话、长达二百五十多页，获桑戈尔法语首部小说奖，成为第一部在欧洲以译本流传的科摩罗小说。科摩罗没有可用的本国名单，所以作为公认的经典破例收入。照片是穆察穆杜城和港口。图钉标在城里"),
]

lines = [
    b.S("km-girl-called-eel-1", "a-girl-called-eel", "km-mutsamudu", "The novel as a whole", "全书",
        "Anguille, \"Eel\", seventeen, has left her island and is drowning at sea; facing death, she tells her whole life in one long breath. She grew up in Mutsamudu, in the fishing community of Mjihari, where her father, All-Knowing, an illiterate sage, is a leading figure, alongside her twin sister Rattler. At first the good daughter, who rebuffs the boys who want her, she falls for Voracious, a handsome fisherman and her father's colleague; she begins drinking, smoking and missing school, becomes pregnant, and her world collapses when her father finds out and she learns that Voracious is a serial womaniser.",
        "十七岁的安吉耶——“鳗鱼”——离开了她的岛，正在海上溺水；面对死亡，她一口气讲完了自己的一生。她在穆察穆杜的米吉哈里渔民社区长大，父亲“万事通”是个不识字的智者，在社区里很有威望；她还有个孪生妹妹“响尾蛇”。她起初是个乖女儿，拒绝了所有追求她的男孩，却爱上了父亲的同行、英俊的渔夫“贪婪”；她开始喝酒、抽烟、逃学，怀了孕——父亲发现了这一切，她也得知“贪婪”是个惯于拈花惹草的人，她的世界随之崩塌。",
        ["Mutsamudu"], ["穆察穆杜"], W + "Ali_Zamir ; https://www.livreshebdo.fr/article/la-noyee ; https://www.themodernnovel.org/africa/other-africa/comoros/ali-zamir/eel-under-rock/ ; https://www.eurolitnetwork.com/rivetingreviews-alyson-coombes-reviews-a-girl-called-eel-by-ali-zamir/ ; https://www.worldofbooks.com/en-gb/products/girl-called-eel-book-ali-zamir-9781909762817"),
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

HEAD = "// Comoros, hand-written content (tools/content/batches/add_km1.py, 2026-12-05).\n"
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
