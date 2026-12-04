"""12-04: Madagascar (tools/selection/mg.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No Malagasy national list was found and no book set here has two lines of evidence
(thegreatestbooks.org's Madagascar page could not be read on 12-04), so two books are taken as recognised classics
(the 12-02 rule): Jean-Joseph Rabearivelo's Presque-songes (1934), by the poet widely held to be Africa's first modern
poet, and Naivo's Beyond the Rice Fields (2012), the first Malagasy novel translated into English.
Places, with the reason for each:
- Antananarivo: Rabearivelo's city, where he worked at the press that printed Presque-songes (pilgrimage).
- The Rova of Antananarivo: the palace of Queen Ranavalona I, whose reign closes in on Beyond the Rice Fields.
The map (data/mg/geo.js) is Natural Earth admin-1: Madagascar's 22 regions (Natural Earth still has Vatovavy-Fitovinany
as one region), keyed by adm1_code because ISO 3166-2 codes only the six former provinces.
Usage: python3 -I tools/content/batches/add_mg1.py <app_dir> tools/content/batches/coords/add_mg1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mg", DATE)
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
    BK("presque-songes", "Almost-Dreams (Presque-songes)", "近乎梦", "Presque-songes / Sari-nofy", "Jean-Joseph Rabearivelo", "让-约瑟夫·拉贝阿里韦洛", "1934", "fr", True, ["Presque-songes", "Sari-nofy", "Almost-Dreams", "Rabearivelo"]),
    BK("beyond-the-rice-fields", "Beyond the Rice Fields", "稻田之外", "Au-delà des rizières", "Naivo", "奈沃", "2012", "fr", False, ["Au-delà des rizières", "Tsito", "Fara"]),
]
OLD = []

places = [
    b.PIL("mg-antananarivo", "Antananarivo, Rabearivelo's city", "拉贝阿里韦洛的城市塔那那利佛", *C("mg-antananarivo"),
        "Capital of Madagascar, spread over a ring of hills in the central highlands. Jean-Joseph Rabearivelo, widely considered Africa's first modern poet, spent his life here: from 1924 until his death in 1937 he worked as a proofreader at the Imprimerie de l'Imerina, which also published his collection Presque-songes in 1934, and he edited its literary journals. Presque-songes and Traduit de la nuit (1935) are counted his most important books. At independence in 1960 the government named him the national poet; a lycée in the city has borne his name since 1946, and so does a street. Madagascar has no national list, so the book is taken as a recognised classic. The photo shows Antananarivo from one of its hills. The pin is the city",
        "马达加斯加首都，散布在中部高原的一圈山丘上。让-约瑟夫·拉贝阿里韦洛被普遍视为非洲第一位现代诗人，他一生都在这里度过：1924 年起直到 1937 年去世，他在伊梅里纳印刷所当校对员，还编辑印刷所的文学刊物；他的诗集《近乎梦》1934 年也由这家印刷所出版。《近乎梦》和《译自黑夜》（1935）被认为是他最重要的作品。1960 年独立时，政府把他定为国民诗人；城里有一所 1946 年起以他命名的中学，还有一条街也以他命名。马达加斯加没有本国名单，所以作为公认的经典破例收入。照片是从山上看塔那那利佛。图钉标在城里",
        ["presque-songes"]),
    b.ORIG("mg-rova", "The Rova of Antananarivo", "塔那那利佛王宫", *C("mg-rova"),
        "Royal compound on Analamanga, once the highest of Antananarivo's hills, home of the Merina sovereigns in the seventeenth, eighteenth and nineteenth centuries. Queen Ranavalona I, whose reign darkens the later part of Naivo's Beyond the Rice Fields (2012), had its great palace, Manjakamiadana, built of wood in 1839 and 1840; in 1867, under Ranavalona II, it was encased in the stone walls seen in the photo. A fire in 1995 destroyed nearly everything else on the hill, and the restoration was completed only at the end of 2025. Beyond the Rice Fields, set between a village of rice fields and this capital, the City of Thousands, was the first novel from Madagascar to be translated into English (by Allison M. Charette, 2017); Madagascar has no national list, so it is taken as a recognised classic. The pin is the Rova",
        "位于阿纳拉曼加山上的王室建筑群；这座山曾是塔那那利佛群山中最高的一座，17 至 19 世纪是梅里纳君主的居所。奈沃的《稻田之外》（2012）后面的部分笼罩在拉纳瓦洛娜一世的统治之下；正是这位女王在 1839、1840 年下令用木头建起了这里的大宫殿曼贾卡米亚达纳；1867 年拉纳瓦洛娜二世在位时，宫殿外面又包上了照片中看到的石墙。1995 年的一场大火几乎烧毁了山上的其他一切，修复直到 2025 年底才完成。《稻田之外》的故事在一个稻田环绕的村子和这座“千人之城”的都城之间展开，是第一部译成英语的马达加斯加长篇小说（艾莉森·M. 夏雷特译，2017）；马达加斯加没有本国名单，所以作为公认的经典破例收入。图钉标在王宫"),
]

lines = [
    b.S("mg-presque-1", "presque-songes", "mg-antananarivo", "The collection as a whole", "全书",
        "A collection of poems that Rabearivelo wrote in two languages, French and Malagasy, the Malagasy version bearing the title Sari-nofy; it was printed in Antananarivo by the press where he worked as a proofreader. Largely self-taught, he had read the French poets passionately and called Baudelaire his master, and his work shows the influence of the Symbolists and the Surrealists; but these poems are rooted in the landscapes and the folklore of Madagascar, and in the old oral poetry of Imerina, the hainteny, which he loved and championed.",
        "这是拉贝阿里韦洛用法语和马达加斯加语两种语言写成的诗集，马达加斯加语本题为《萨里诺菲》；它在塔那那利佛由他当校对员的那家印刷所印行。他基本上是自学成才的，痴迷地读过法国诗人的作品，称波德莱尔为自己的老师，作品里看得出象征派和超现实主义的影响；但这些诗扎根于马达加斯加的风景和民间传说，扎根于伊梅里纳古老的口传诗歌“海恩泰尼”——那是他热爱并大力推崇的。",
        ["Imerina"], ["伊梅里纳"], W + "Jean-Joseph_Rabearivelo ; https://fr.wikipedia.org/wiki/Jean-Joseph_Rabearivelo ; https://erudit.org/en/revue/ela/2007/v/n23/1035451ar.pdf"),
    b.S("mg-ricefields-1", "beyond-the-rice-fields", "mg-rova", "The novel as a whole", "全书",
        "Tsito's forest village is destroyed by Merina soldiers, and the boy is bought as a slave by Rado, a trader, and taken to Sahasoa, a village of cattle and rice fields, where he becomes the companion of Rado's daughter Fara. In alternating chapters the two tell their story, from childhood friendship to a love that their places in the world forbid, while Madagascar's history sweeps over them: the rise of the Merina kingdom, the coming of European missionaries and of Christianity, and finally the reign of Queen Ranavalona I, whose proclamations set off witch-hunts and the persecution of Christians. Tsito buys his freedom and travels far from home, but neither he nor Fara can escape the tyranny, superstition and fear that close in on their world.",
        "提托所在的森林村庄被梅里纳士兵毁掉，这个男孩被商人拉多买下当奴隶，带到满是牛群和稻田的村子萨哈苏阿，成了拉多的女儿法拉的玩伴。两人轮流讲述各自的故事，从童年的友谊到一段为各自身份所不容的爱情，而马达加斯加的历史从他们头上席卷而过：梅里纳王国的崛起，欧洲传教士和基督教的到来，最后是女王拉纳瓦洛娜一世的统治——她的诏令掀起了猎巫和对基督徒的迫害。提托赎回了自由，远走他乡，但他和法拉都逃不脱一步步笼罩他们世界的暴政、迷信和恐惧。",
        ["Ranavalona"], ["拉纳瓦洛娜"], "https://restlessbooks.org/bookstore/beyond-the-rice-fields ; https://bookriot.com/?p=146643 ; https://pen.org/?p=15405 ; https://asymptotejournal.com/blog/tag/madacascar"),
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

HEAD = "// Madagascar, hand-written content (tools/content/batches/add_mg1.py, 2026-12-04).\n"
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
