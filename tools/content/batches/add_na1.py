"""12-04: Namibia (tools/selection/na.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No Namibian national list was found and no book set here has two lines of evidence, so two
books are taken as recognised classics (the 12-02 rule): Henno Martin's memoir The Sheltering Desert (1957 in
English) and Neshani Andreas's The Purple Violet of Oshaantu (2001).
Places, with the reason for each:
- Henno Martin Shelter, Kuiseb Canyon: where Martin and Korn hid (in the book); coordinates from the Commons object
  location of the shelter photo, since Wikipedia has no point for the canyon.
- The Owambo north (Ovamboland): the novel's village is imaginary; the pin stands for the north it is set in.
The map (data/na/geo.js) is Natural Earth admin-1: thirteen regions, with Caprivi renamed Zambezi and Kavango labelled
Kavango East and West (split in 2013).
Usage: python3 -I tools/content/batches/add_na1.py <app_dir> tools/content/batches/coords/add_na1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "na", DATE)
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
    BK("sheltering-desert", "The Sheltering Desert", "庇护的沙漠", "Wenn es Krieg gibt, gehen wir in die Wüste", "Henno Martin", "亨诺·马丁", "1957", "de", False, ["Wenn es Krieg gibt, gehen wir in die Wüste"]),
    BK("purple-violet-oshaantu", "The Purple Violet of Oshaantu", "奥尚图的紫罗兰", None, "Neshani Andreas", "内莎妮·安德烈亚斯", "2001", "en", False, ["Oshaantu"]),
]
OLD = []

places = [
    b.ORIG("na-kuiseb", "Henno Martin Shelter, Kuiseb Canyon", "库伊塞布峡谷的亨诺·马丁栖身处", *C("na-kuiseb"),
        "Rock overhang in the canyon of the Kuiseb, the ephemeral river that rises in the Khomas Highland west of Windhoek and cuts through the Namib towards Walvis Bay; the site lies close to the C14 road and is open to visitors. In 1940 two young German geologists, Henno Martin and Hermann Korn, who had left Germany in 1935 to work in South West Africa, fled into the Namib with their dog Otto rather than be interned as enemy aliens by the South African government, and they lived in the Kuiseb Canyon for two and a half years, sheltering under overhangs like this one. Martin's account, written in German and first published in English as The Sheltering Desert in 1957, is called a Namibian classic. Namibia has no national list, so the memoir is taken as a recognised classic. The photo shows the remains of the shelter. The pin is the shelter",
        "库伊塞布峡谷里的一处岩檐。库伊塞布河是一条时令河，发源于温得和克以西的霍马斯高原，穿过纳米布沙漠流向鲸湾；这处遗址就在 C14 公路边，对游人开放。1940 年，两位年轻的德国地质学家亨诺·马丁和赫尔曼·科恩——他们 1935 年离开德国到西南非洲工作——不愿被南非政府当作敌侨关押，带着狗奥托逃进纳米布沙漠，在库伊塞布峡谷里住了两年半，就栖身在这样的岩檐下。马丁用德文写下这段经历，1957 年首次以英文《庇护的沙漠》出版，被称为纳米比亚的经典。纳米比亚没有本国名单，所以这部回忆录作为公认的经典破例收入。照片是栖身处的遗迹。图钉标在栖身处"),
    b.ORIG("na-ovamboland", "The Owambo north (Ovamboland)", "北部的奥万博地区", *C("na-ovamboland"),
        "The north-central part of Namibia inhabited by the Ovambo people, once ruled by kingdoms such as Ondonga, Ongandjera and Oukwanyama and later made into a bantustan by the apartheid government; flat land crossed by iishana, shallow channels that flood in the rainy season. Neshani Andreas, born in Walvis Bay in 1964, taught at a rural school in northern Namibia from 1988 to 1992, and that experience went into her only novel, The Purple Violet of Oshaantu (2001), set in an imaginary village in the north; it was the first novel by a Namibian in Heinemann's African Writers Series and is already counted a classic. The village is invented, so the pin stands for the Owambo north. Namibia has no national list, so the novel is taken as a recognised classic. The photo shows palm trees in the Oshana Region. The pin is the region's Wikipedia coordinate",
        "纳米比亚中北部奥万博人居住的地区，从前有翁东加、翁甘杰拉、奥夸尼亚马等王国，后来被种族隔离政府划为“班图斯坦”；这里地势平坦，纵横着雨季会涨水的浅河道“伊沙纳”。内莎妮·安德烈亚斯 1964 年生于鲸湾，1988 至 1992 年在纳米比亚北部一所乡村学校教书，这段经历写进了她唯一的长篇小说《奥尚图的紫罗兰》（2001）——背景是北部一个虚构的村子。这是第一部进入海涅曼“非洲作家丛书”的纳米比亚小说，已被视为经典。村子是虚构的，所以图钉代表北部的奥万博地区。纳米比亚没有本国名单，所以这部小说作为公认的经典破例收入。照片是奥沙纳区的棕榈树。图钉标在维基百科给出的地区坐标"),
]

lines = [
    b.S("na-sd-1", "sheltering-desert", "na-kuiseb", "The memoir as a whole", "全书",
        "The book opens at the end: after two and a half years in the desert, the two geologists hand themselves over and are locked in separate cells, Korn sick with beriberi. Then Martin goes back to 1940, when, convinced that \"if war comes, we'll go into the desert\", they set out into the Namib with their dog Otto and only a little ammunition to escape internment. In the Kuiseb Canyon they live like Stone Age hunters, sheltering under rock overhangs, hunting game, and finding carp in a pool below a cliff they name Carp Cliff, while they argue about war, nature and civilisation and watch the desert, beautiful even in its cruelty.",
        "书从结尾讲起：在沙漠里待了两年半后，两位地质学家自首，被分别关进牢房，科恩得了脚气病。接着马丁回到 1940 年：他们认定“一旦打仗，我们就进沙漠”，带着狗奥托和很少的弹药走进纳米布，躲避拘押。在库伊塞布峡谷里，他们像石器时代的猎人一样生活，栖身在岩檐下，打猎为生，还在一处悬崖下的水潭里发现了鲤鱼，便把那处悬崖叫作“鲤鱼崖”；他们争论战争、自然和文明，看着这片即便残酷也依然美丽的沙漠。",
        ["Kuiseb Canyon", "Carp Cliff"], ["库伊塞布峡谷", "鲤鱼崖"], W + "Henno_Martin ; https://mg.co.za/?p=257045 ; https://www.namibiana.de/namibia-information/lexikon/begriff/the-sheltering-desert-by-henno-martin.html ; https://pressreader.com/uk/the-daily-telegraph-travel/20210626/282033330166896"),
    b.S("na-pvo-1", "purple-violet-oshaantu", "na-ovamboland", "The novel as a whole", "全书",
        "In Oshaantu, a village in the north of Namibia where women are the backbone of the home but are expected to submit to their husbands, Mee Ali is happily married to Michael. Her friend and neighbour Kauna is not so lucky: her husband Shange beats her, humiliates her and is unfaithful to her. When Shange dies, Kauna balks at tradition and will not weep for the end of her beatings, and the village, with its customs of mourning and the suspicions that surround a death, closes in on her. Through Mee Ali's eyes the book follows Kauna into widowhood and shows how the friendship of women carries them through.",
        "奥尚图是纳米比亚北部的一个村子，那里的女人是一家的支柱，却被要求顺从丈夫。米·阿莉和丈夫迈克尔过得很幸福；她的朋友兼邻居考娜就没那么幸运了：丈夫尚格打她、羞辱她，还对她不忠。尚格死了，考娜不肯照传统为挨打日子的结束而哭泣，村子里的丧葬习俗和围绕死亡的种种猜疑便向她围拢过来。这本书透过米·阿莉的眼睛，跟着考娜走进守寡的日子，写女人之间的友谊怎样支撑她们走下去。",
        ["Oshaantu"], ["奥尚图"], "https://www.proquest.com/docview/194847461 ; https://cloud.clz.com/houseofbooks/books/detail/10448956 ; https://www.namibian.com.na/neshani-andreas-namibian-author-for-womens-rights/ ; https://ajol.info/index.php/lwati/article/view/189903/179117"),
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

HEAD = "// Namibia, hand-written content (tools/content/batches/add_na1.py, 2026-12-04).\n"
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
