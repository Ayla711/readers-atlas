"""12-05: Guinea-Bissau (tools/selection/gw.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Abdulai Sila's The Ultimate Tragedy is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Bissau: where Ndani comes looking for work (in the book).
The map (data/gw/geo.js) is Natural Earth admin-1: eight regions and the autonomous sector of Bissau.
Usage: python3 -I tools/content/batches/add_gw1.py <app_dir> tools/content/batches/coords/add_gw1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "gw", DATE)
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
    BK("the-ultimate-tragedy", "The Ultimate Tragedy", "最后的悲剧", "A Última Tragédia", "Abdulai Sila", "阿卜杜拉伊·西拉", "1995", "pt", False),
]
OLD = []

places = [
    b.ORIG("gw-bissau", "Bissau", "比绍", *C("gw-bissau"),
        "Capital and port of Guinea-Bissau, on the estuary of the Geba. Abdulai Sila, born in Catió in 1958 and trained as an engineer in Dresden, is the country's pioneer novelist: his Eterna Paixão (1994) was the first novel published in Guinea-Bissau, and The Ultimate Tragedy (A Última Tragédia), written in 1984 but published in 1995, opens a trilogy set before, during and after the struggle for independence. In 2017 it became the first novel from Guinea-Bissau translated into English. Guinea-Bissau has no national list that can be used, so it is taken as a recognised classic. The photo shows the Avenida dos Combatentes da Liberdade da Pátria in Bissau. The pin is the city",
        "几内亚比绍的首都和港口，在热巴河河口。1958 年生于卡蒂奥、在德累斯顿学工程出身的阿卜杜拉伊·西拉是该国小说的开拓者：他的《永恒的激情》（1994）是在几内亚比绍出版的第一部小说；《最后的悲剧》1984 年写成、1995 年出版，是一部三部曲的第一部，三部曲写的是独立斗争之前、之中和之后的岁月。2017 年它成为第一部译成英文的几内亚比绍小说。几内亚比绍没有可用的本国名单，所以作为公认的经典破例收入。照片是比绍的祖国自由战士大道。图钉标在城里"),
]

lines = [
    b.S("gw-ultimate-tragedy-1", "the-ultimate-tragedy", "gw-bissau", "The novel as a whole", "全书",
        "In the years leading up to the armed revolt against the Portuguese, Ndani, a young girl from Biombo, comes to the capital, Bissau, and goes from door to door asking \"Sinhora, quer criado?\", \"Madam, do you want a servant?\". In the hands of the Portuguese she is taught to read, baptised and drilled in the catechism, and becomes a victim of rape. Moving between Biombo and Bissau, her story is a tragedy that stands for the condition of women and of a whole people under colonial rule.",
        "在反抗葡萄牙人的武装起义爆发前的那些年里，来自比翁博的年轻姑娘恩达尼来到首都比绍，挨家挨户地问：“太太，要佣人吗？”在葡萄牙人手里，她学会了读书识字，受了洗，背熟了教理问答，却遭到强暴。她的故事在比翁博和比绍之间展开，这场悲剧代表着殖民统治下妇女乃至整个民族的处境。",
        ["Bissau"], ["比绍"], W + "Abdulai_Sil%C3%A1 ; https://brittlepaper.com/2017/08/translating-guineabissaus-book/ ; https://www.librarything.com/work/19399023 ; https://revistas.ufg.br/sig/article/download/29264/17372/138139 ; https://pos-graduacao.uepb.edu.br/ppgli/download/publicacaoonline/Literaturas/1.pdf"),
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

HEAD = "// Guinea-Bissau, hand-written content (tools/content/batches/add_gw1.py, 2026-12-05).\n"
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
