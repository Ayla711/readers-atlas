"""12-05: Vanuatu (tools/selection/vu.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Vanuatu national list was found, and thegreatestbooks.org lists no novel set in
Vanuatu. James Michener's Tales of the South Pacific (1947) qualifies on its own evidence (Pulitzer Prize 1948; over
15,000 Goodreads ratings); J. Maarten Troost's travel book Getting Stoned with Savages (2006) is taken as a recognised
classic (the 12-02 rule). Places, with the reason for each:
- Espiritu Santo: the naval base where Michener served and gathered the stories (real-life model; the islands in the
  stories mostly have invented names).
- Port Vila: where Troost and his wife lived (travel book).
The map (data/vu/geo.js) is Natural Earth admin-1: six provinces.
Usage: python3 -I tools/content/batches/add_vu1.py <app_dir> tools/content/batches/coords/add_vu1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "vu", DATE)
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
    BK("tales-of-the-south-pacific", "Tales of the South Pacific", "南太平洋故事", None, "James A. Michener", "詹姆斯·米切纳", "1947", "en", False),
    BK("getting-stoned-with-savages", "Getting Stoned with Savages", "与野人同醉", None, "J. Maarten Troost", "J. 马丁·特鲁斯特", "2006", "en", False),
]
OLD = []

places = [
    b.PROTO("vu-espiritu-santo", "Espiritu Santo", "圣埃斯皮里图岛", *C("vu-espiritu-santo"),
        "The largest island of Vanuatu, the New Hebrides of the Second World War, when the United States built a great naval base here to supply the war in the Solomons. James Michener served at the base as a naval officer, and wrote Tales of the South Pacific (1947), nineteen linked stories of sailors, nurses, planters and islanders around the Coral Sea, out of what he saw there; many of the islands in the stories have invented names. The book won the Pulitzer Prize in 1948 (the board widened the prize to admit it and renamed it the Pulitzer Prize for Fiction) and has more than 15,000 ratings on Goodreads. Two of its stories became the musical South Pacific (1949). The photo shows the coast of Espiritu Santo. The pin is the island",
        "瓦努阿图最大的岛，二战时这里还叫新赫布里底，美国在岛上修了一座大型海军基地，给所罗门群岛的战事做后勤。詹姆斯·米切纳作为海军军官在这座基地服役，根据自己的所见所闻写出了《南太平洋故事》（1947）：十九个互相勾连的故事，写珊瑚海周围的水兵、护士、种植园主和岛民；故事里的许多岛用了虚构的名字。这本书获 1948 年普利策奖（评委会为了它放宽了规则，把奖项改名为普利策小说奖），在 Goodreads 上有一万五千多人评分。其中两个故事被改编成音乐剧《南太平洋》（1949）。照片是圣埃斯皮里图岛的海岸。图钉标在岛上", region="VU-SAM"),
    b.ORIG("vu-port-vila", "Port Vila", "维拉港", *C("vu-port-vila"),
        "Capital of Vanuatu, on a deep harbour on the island of Efate. In the 2000s the American writer J. Maarten Troost and his wife Sylvia moved here from Washington, and his comic travel book Getting Stoned with Savages (2006) begins with their life in Port Vila, where the rent turned out to be higher than in Washington. The book has more than 14,000 ratings on Goodreads; Vanuatu has no national list that can be used, so it is taken as a recognised classic. The photo shows Port Vila and its harbour from the air. The pin is the town",
        "瓦努阿图首都，在埃法特岛一处深水港湾边。2000 年代，美国作家 J. 马丁·特鲁斯特和妻子西尔维娅从华盛顿搬到这里；他那本诙谐的游记《与野人同醉》（2006）就从两人在维拉港的生活写起——这里的房租居然比华盛顿还贵。这本书在 Goodreads 上有一万四千多人评分；瓦努阿图没有可用的本国名单，所以作为公认的经典破例收入。照片是从空中看到的维拉港和港湾。图钉标在城里"),
]

lines = [
    b.S("vu-tales-1", "tales-of-the-south-pacific", "vu-espiritu-santo", "The book as a whole", "全书",
        "An unnamed naval officer, the Commander, carries papers from island to island during the hard years of the Pacific war and gathers the stories of the people he meets, from the building of an airstrip on Norfolk Island in 1942 to the invasion of an island called Kuralei early in 1944. In \"Our Heroine\", Nellie Forbush, a twenty-two-year-old Navy nurse from a small town in Arkansas, falls in love with the French planter Emile de Becque, recoils when she learns that he has eight mixed-race daughters by four women, and in the end overcomes her prejudice to marry him. In \"Fo' Dolla'\", the Marine lieutenant Joe Cable falls in love with Liat, the daughter of the shrewd Tonkinese trader Bloody Mary.",
        "一位没有名字的海军军官——“指挥官”——在太平洋战争最艰难的年月里从一座岛跑到另一座岛递送文件，一路收集遇到的人的故事：从 1942 年在诺福克岛修飞机跑道，到 1944 年初进攻一座叫库拉莱的岛。《我们的女英雄》里，来自阿肯色州小镇、二十二岁的海军护士内莉·福布什爱上了法国种植园主埃米尔·德贝克，得知他和四个女人生了八个混血女儿后一度退缩，最后还是克服了偏见，嫁给了他。《四块钱》里，海军陆战队中尉乔·凯布尔爱上了精明的东京湾商贩“血腥玛丽”的女儿莉亚特。",
        ["Commander"], ["指挥官"], W + "Tales_of_the_South_Pacific ; https://www.ebsco.com/research-starters/literature-and-writing/tales-south-pacific-james-michener ; https://supersummary.com/tales-of-the-south-pacific/summary ; https://greatbooksguy.com/2022/09/03/in-appreciation-of-james-micheners-tales-of-the-south-pacific"),
    b.S("vu-stoned-1", "getting-stoned-with-savages", "vu-port-vila", "The book as a whole", "全书",
        "Tired of his well-paid job at the World Bank in Washington and missing the atoll where he once lived, Troost sets off with his wife Sylvia for Vanuatu, a nation of some eighty islands with more than a hundred languages, a history of cannibalism, cargo cults and smouldering volcanoes. They settle in Port Vila on Efate, in a house on a hill visited by floods and foot-long venomous centipedes, and he falls hard for kava. Through typhoons and earthquakes he goes in search of cannibals and visits a volcano where he has to dodge falling lava bombs. When Sylvia becomes pregnant, they move to Fiji so that she can have the baby with better medical care, and the birth of their son leads him to conclude that it is time to stop looking for paradise.",
        "特鲁斯特厌倦了在华盛顿世界银行那份高薪工作，又怀念当年住过的环礁，便和妻子西尔维娅动身去瓦努阿图——一个由八十来座岛组成、有一百多种语言、有过食人风俗、流行“船货崇拜”、火山冒着烟的国家。他们在埃法特岛的维拉港住下，房子在山坡上，时常遭水淹，还有一尺长的毒蜈蚣登门，而他一下子迷上了卡瓦酒。在台风和地震之间，他去寻访食人族，还到一座火山边上躲过了落下来的熔岩弹。西尔维娅怀孕后，两人搬到斐济，好让她在医疗条件更好的地方生孩子；儿子的出生让他觉得，是时候停止寻找天堂了。",
        ["Port Vila"], ["维拉港"], "https://fajrdrako.livejournal.com/1125412.html ; https://bemis.marmot.org/GroupedWork/85080b06-d91e-5bc1-fd9f-eed3d07a3ae8 ; https://www.publishersweekly.com/9780767921992 ; https://kirkusreviews.com/book-reviews/j-maarten-troost/getting-stoned-with-savages/print ; " + W + "Getting_Stoned_with_Savages"),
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

HEAD = "// Vanuatu, hand-written content (tools/content/batches/add_vu1.py, 2026-12-05).\n"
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
