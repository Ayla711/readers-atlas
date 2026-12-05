"""12-05: Lesotho (tools/selection/ls.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Thomas Mofolo's Pitseng is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Pitseng: the village of the novel (in the book).
Mofolo's Chaka (1925) is set in Zululand, now South Africa, so it is not placed in Lesotho.
The map (data/ls/geo.js) is Natural Earth admin-1: ten districts.
Usage: python3 -I tools/content/batches/add_ls1.py <app_dir> tools/content/batches/coords/add_ls1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ls", DATE)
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
    BK("pitseng", "Pitseng", "皮采恩", None, "Thomas Mofolo", "托马斯·莫福洛", "1910", "st", True, ["Pitseng: The Search for True Love"]),
]
OLD = []

places = [
    b.ORIG("ls-pitseng", "Pitseng", "皮采恩", *C("ls-pitseng"),
        "Community of villages in the Leribe district of northern Lesotho. Thomas Mofolo (1876–1948), born in Khojane and often called the first great modern African novelist, worked for the mission press at Morija; his first novel, Moeti oa Bochabela (1907), is widely accepted as the first novel published in an African language, and his Chaka (1925) became a classic of world literature. His second novel, Pitseng, written in Sesotho and serialised in the mission paper Leselinyana in 1909–10, is set in the village of the same name; an English translation appeared only in 2013. Lesotho has no national list that can be used, so it is taken as a recognised classic. The photo shows farmland and sandstone hills in the Leribe district. The pin uses the Wikidata coordinates of Pitseng",
        "莱索托北部莱里贝区的一片村落。生于霍贾内的托马斯·莫福洛（1876–1948）常被称为现代非洲第一位伟大的小说家，曾在莫里加的教会印书馆工作；他的第一部小说《东方旅人》（1907）被公认为第一部以非洲语言出版的小说，《恰卡》（1925）则成了世界文学的经典。他用塞索托语写的第二部小说《皮采恩》1909—1910 年在教会报纸《莱索托之光》上连载，故事就发生在同名的村子；英译本直到 2013 年才出版。莱索托没有可用的本国名单，所以作为公认的经典破例收入。照片是莱里贝区的农田和砂岩山丘。图钉用的是维基数据给皮采恩的坐标"),
]

lines = [
    b.S("ls-pitseng-1", "pitseng", "ls-pitseng", "The novel as a whole", "全书",
        "A newly arrived teacher and evangelist in the village of Pitseng, known by his nickname Mr Katse, wins souls by living as he preaches. Two young Christians grow up under his influence, Alfred Phakoe and Aria Sebaka; Alfred goes on to further studies in the Cape and travels about southern Africa, studying the places and people he meets, and in the end the two marry and come home to work as evangelists in Pitseng, their native village. Told against the landscapes of Lesotho, it is a love story about the search for true love and about a society moving from tradition to modernity.",
        "一位新来的教师兼传道人来到皮采恩村，大家叫他“卡策先生”，他靠身体力行赢得了人心。两个年轻的基督徒在他的影响下长大——阿尔弗雷德·帕科和阿丽亚·塞巴卡；阿尔弗雷德到开普去深造，又走遍南部非洲，留心观察各地的风土人情；最后两人结为夫妻，回到家乡皮采恩当传道人。小说以莱索托的山川为背景，是一个寻找真爱的故事，也写出一个社会从传统走向现代的过程。",
        ["Pitseng"], ["皮采恩"], W + "Thomas_Mofolo ; https://ebsco.com/research-starters/history/thomas-mofolo ; https://mg.co.za/article/2013-09-27-00-tradition-and-love-weighed-by-aprogressive-pilgrim ; https://doaj.org/article/f10edb5a8e744e488d246ca5af61828b ; https://letterkunde.africa/article/view/1465/1219"),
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

HEAD = "// Lesotho, hand-written content (tools/content/batches/add_ls1.py, 2026-12-05).\n"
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
