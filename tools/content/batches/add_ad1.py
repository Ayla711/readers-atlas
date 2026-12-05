"""12-05: Andorra (tools/selection/ad.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Antoni Morell's Borís I, rei d'Andorra is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Santa Coloma: where Boris Skossyreff lived on his first stay in Andorra (in the book).
The map (data/ad/geo.js) is Natural Earth admin-1: seven parishes.
Usage: python3 -I tools/content/batches/add_ad1.py <app_dir> tools/content/batches/coords/add_ad1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ad", DATE)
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
    BK("boris-i-rei-dandorra", "Borís I, rei d'Andorra", "鲍里斯一世，安道尔国王", None, "Antoni Morell", "安东尼·莫雷尔", "1984", "ca", False, ["Boris I, King of Andorra"]),
]
OLD = []

places = [
    b.ORIG("ad-santa-coloma", "Santa Coloma", "圣科洛马", *C("ad-santa-coloma"),
        "Village in the parish of Andorra la Vella, on the Gran Valira south of the capital, known for its pre-Romanesque church with a round bell tower. Boris Skossyreff, a Russian adventurer, lived here on his first stay in Andorra; in May 1934 he put proposals to the General Council of the Valleys, and that July proclaimed himself king of Andorra, until the Spanish Civil Guard arrested him at La Seu d'Urgell on 20 July. Antoni Morell (1941–2020), called the founding father of Andorran literature, turned the episode into the novel Borís I, rei d'Andorra (1984). Andorra has no national list that can be used, so it is taken as a recognised classic. The photo shows the church of Santa Coloma and its round bell tower. The pin is the village",
        "安道尔城堂区的村子，在首都以南的大瓦利拉河畔，以一座带圆形钟楼的前罗马式教堂闻名。俄国冒险家鲍里斯·斯科瑟列夫第一次来安道尔时就住在这里；1934 年 5 月他向安道尔谷地总议会提交方案，同年 7 月自立为安道尔国王，7 月 20 日在乌赫尔主教城被西班牙国民警卫队逮捕。被称为“安道尔文学奠基人”的安东尼·莫雷尔（1941–2020）把这段插曲写成了小说《鲍里斯一世，安道尔国王》（1984）。安道尔没有可用的本国名单，所以作为公认的经典破例收入。照片是圣科洛马教堂和它的圆形钟楼。图钉标在村里"),
]

lines = [
    b.S("ad-boris-1", "boris-i-rei-dandorra", "ad-santa-coloma", "The novel as a whole", "全书",
        "Morell's historical novel follows the strange summer of 1934, when a self-styled count, Boris Skossyreff, arrives in the Pyrenean valleys, puts his plans for the country before its councillors and declares himself King Boris I, only to fall within days to the authority of the bishop of Urgell, co-prince of Andorra, and the Spanish Civil Guard. Through the adventurer and the people around him the novel paints a picture of traditional Andorran society, its councils and households, in the years before the country opened to the world.",
        "莫雷尔这部历史小说写的是 1934 年那个离奇的夏天：自封伯爵的鲍里斯·斯科瑟列夫来到比利牛斯山的谷地，向议员们提出他对这个国家的种种计划，随后宣布自己为“鲍里斯一世国王”，不过几天就在安道尔的共治亲王乌赫尔主教和西班牙国民警卫队面前倒台。小说借这个冒险家和他周围的人，描绘出传统的安道尔社会——它的议会和家族——在这个国家向世界敞开之前的样子。",
        ["Boris"], ["鲍里斯"], W + "Boris_Skossyreff ; " + W + "Antoni_Morell_Mora ; https://www.vilaweb.cat/noticies/sha-mort-antoni-morell-referent-literari-andorra/ ; https://www.correos.es/es/es/particulares/filatelia/productos-filatelicos/sellos/andorra/2021/personatges-2021-antoni-morell-1941-2020-principat-d-ando ; https://traces.uab.cat/record/45347?ln=en ; https://ojs.library.dal.ca/dalhousiereview/article/view/11057/9825"),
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

HEAD = "// Andorra, hand-written content (tools/content/batches/add_ad1.py, 2026-12-05).\n"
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
