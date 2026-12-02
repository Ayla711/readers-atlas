"""12-02: Israel (tools/selection/il.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). Two lists: the Makor Rishon reader poll of the 50 best Hebrew books (2013; only
the top five are known) and the Jewish Review of Books poll of 70 scholars, writers and critics for Israel's 70th year
(2018; A Tale of Love and Darkness had the most votes). Agnon's Nobel Prize (1966) goes to Only Yesterday, and Grossman's
A Horse Walks into a Bar won the Man Booker International Prize in 2017. Two of the poll's top five are left out: Uri is
set in an unnamed village, and Adjusting Sights is set in fighting outside the area of this map. All given as scene notes.
Places:
- Kerem Avraham (Jerusalem): Amos Oz grew up here, the world of A Tale of Love and Darkness.
- Jaffa: Isaac Kumer lands and works as a house painter in Only Yesterday.
- Kiryat Haim (Haifa): the survivors' neighbourhood of Our Holocaust.
- Rosh Pinna: the settlement Gei Oni of Valley of Strength.
- Netanya: the comedy club town of A Horse Walks into a Bar.
The map of Israel (data/il/geo.js) is built from Natural Earth admin-1: its six districts.
Usage: python3 -I tools/content/batches/add_il1.py <app_dir> tools/content/batches/coords/add_il1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "il", DATE)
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

HE = "https://he.wikipedia.org/wiki/"
books = [
    BK("tale-of-love-and-darkness", "A Tale of Love and Darkness", "爱与黑暗的故事", "סיפור על אהבה וחושך", "Amos Oz", "阿摩司·奥兹", "2002", "he", False, ["Sipur al ahava ve-choshech"]),
    BK("only-yesterday-agnon", "Only Yesterday", "就在昨天", "תמול שלשום", "S. Y. Agnon", "阿格农", "1945", "he", False, ["Tmol Shilshom", "Isaac Kumer"]),
    BK("our-holocaust", "Our Holocaust", "我们的大屠杀", "שואה שלנו", "Amir Gutfreund", "阿米尔·古特弗罗因德", "2000", "he", False, ["Shoah Shelanu"]),
    BK("valley-of-strength", "Valley of Strength", "力量之谷", "גיא אוני", "Shulamit Lapid", "舒拉米特·拉皮德", "1982", "he", False, ["Gei Oni", "Fania"]),
    BK("a-horse-walks-into-a-bar", "A Horse Walks into a Bar", "一匹马走进酒吧", "סוס אחד נכנס לבר", "David Grossman", "大卫·格罗斯曼", "2014", "he", False, ["Dovaleh Greenstein"]),
]
OLD = []

places = [
    b.ORIG("il-kerem-avraham", "Kerem Avraham, Jerusalem", "耶路撒冷克雷姆亚伯拉罕区", *C("il-kerem-avraham"),
        "Neighbourhood near Geula in central Jerusalem, founded in 1855 around one of the first buildings outside the Old City. Amos Oz was born in Jerusalem in 1939 and grew up here, at 18 Amos Street, in what was then a poor neighbourhood; his memoir A Tale of Love and Darkness (2002) tells of his childhood in the city in the last years of Mandatory Palestine and the first years of the State of Israel. The pin is the neighbourhood",
        "耶路撒冷市中心盖乌拉附近的街区，1855 年围绕老城外最早的一批建筑之一发展起来。阿摩司·奥兹 1939 年生在耶路撒冷，在当时贫寒的这个街区长大，住在阿摩司街 18 号；他的回忆录《爱与黑暗的故事》（2002）写的就是英国托管末年和以色列建国初年他在这座城里的童年。图钉标在街区"),
    b.ORIG("il-jaffa", "Jaffa", "雅法", *C("il-jaffa"),
        "Ancient port city on the coast, now part of Tel Aviv-Yafo. In S. Y. Agnon's Only Yesterday (1945), Isaac Kumer, who comes from Galicia around 1907 dreaming of working the land, cannot find work on the farming settlements and makes his living in Jaffa as a house painter. Agnon, who came to the land in 1908, drew on his own years in Jaffa and Jerusalem. The pin is the old city",
        "海边的古港城，如今是特拉维夫-雅法的一部分。阿格农的《就在昨天》（1945）里，以撒·库默尔约 1907 年从加利西亚来到这里，梦想种地，却在农业定居点找不到活，只好在雅法当油漆匠糊口。阿格农本人 1908 年来到这片土地，书中用上了他在雅法和耶路撒冷的经历。图钉标在老城"),
    b.ORIG("il-kiryat-haim", "Kiryat Haim, Haifa", "海法基里亚特哈伊姆", *C("il-kiryat-haim"),
        "Seaside neighbourhood in the north of Haifa, one of the Krayot. In Amir Gutfreund's Our Holocaust (2000), Holocaust survivors gather in a small neighbourhood at the edge of Kiryat Haim, where the children of the street come to know them as their \"grandfathers\". The pin is the neighbourhood",
        "海法北部的海滨街区，属于“克拉约特”一带。阿米尔·古特弗罗因德的《我们的大屠杀》（2000）里，大屠杀的幸存者们聚居在基里亚特哈伊姆边上的一个小街区，街上的孩子们把他们叫作“爷爷”。图钉标在街区"),
    b.ORIG("il-rosh-pinna", "Rosh Pinna (Gei Oni)", "罗什平纳（盖奥尼）", *C("il-rosh-pinna"),
        "Village in the Upper Galilee. Jews from Safed founded it in 1878 as Gei Oni, \"Valley of my Strength\", a Hebrew adaptation of the name of the nearby Arab village of al-Ja'una; it was nearly abandoned, and in 1882 immigrants from Romania re-established it as Rosh Pinna. Shulamit Lapid's first novel, Valley of Strength (Gei Oni), tells of the hardships of its first settlers. The pin is the village",
        "上加利利的村镇。1878 年萨法德的犹太人在这里建村，取名盖奥尼，意为“我的力量之谷”，是对附近阿拉伯村庄贾乌纳名字的希伯来化；村子几乎被废弃，1882 年来自罗马尼亚的移民重建了它，改名罗什平纳。舒拉米特·拉皮德的第一部长篇《力量之谷》（盖奥尼）写的就是最早一批定居者的艰辛。图钉标在村里"),
    b.ORIG("il-netanya", "Netanya", "内坦亚", *C("il-netanya"),
        "City on the Mediterranean coast north of Tel Aviv. David Grossman's A Horse Walks into a Bar (2014), winner of the Man Booker International Prize in 2017, takes place over a single evening in a bar in Netanya, where the comedian Dovaleh Greenstein performs his stand-up show. The pin is the city",
        "特拉维夫以北地中海岸边的城市。大卫·格罗斯曼的《一匹马走进酒吧》（2014）获 2017 年曼布克国际奖，全书发生在内坦亚一家酒吧的一个晚上：喜剧演员杜瓦雷·格林斯坦在这里表演单口喜剧。图钉标在城里"),
]

lines = [
    b.S("il-tl-1", "tale-of-love-and-darkness", "il-kerem-avraham", "The memoir as a whole", "全书",
        "Oz tells of his childhood in Jerusalem in the last years of the British Mandate and the first years of the state. The love and darkness of the title belong to his mother, whose severe depression led her to take her own life in 1952, when he was a boy; after her death he went to live on Kibbutz Hulda. Writing the book was his effort to describe what he felt for her and the pain of losing her.",
        "奥兹写他在英国托管末年和建国初年的耶路撒冷度过的童年。书名里的爱与黑暗属于他的母亲：严重的抑郁让她在 1952 年结束了自己的生命，那时他还是个孩子；母亲死后，他去了胡尔达基布兹。写这本书，是他想说出对母亲的感情和失去她的痛。",
        ["his mother"], ["母亲"], W + "A_Tale_of_Love_and_Darkness ; " + W + "Amos_Oz"),
    b.S("il-oy-1", "only-yesterday-agnon", "il-jaffa", "The novel as a whole", "全书",
        "Isaac Kumer, a Galician Jew full of Zionist ideals, arrives around 1907 hoping to build a new life working the land, but finds no place on the farms and earns his bread as a house painter in Jaffa, then in Jerusalem. Blending symbolism and tragic comedy, Agnon's novel has been called an authoritative account of the Second Aliyah.",
        "满怀锡安主义理想的加利西亚犹太人以撒·库默尔约 1907 年来到这里，想靠种地开始新生活，却在农庄找不到位置，只能先在雅法、后在耶路撒冷当油漆匠谋生。阿格农把象征和悲喜剧糅在一起，这部小说被称为写“第二次阿利亚”最权威的作品。",
        ["Isaac Kumer"], ["以撒·库默尔"], W + "Only_Yesterday_(novel)"),
    b.S("il-oh-1", "our-holocaust", "il-kiryat-haim", "The novel as a whole", "全书",
        "In a small neighbourhood at the edge of Kiryat Haim, Holocaust survivors live together; along its main street, which they are sure is named after the poet of the Holocaust Yitzhak Katznelson, they take in distant relatives and give them the title of grandfather. Among them are Grandpa Lolek, who fled to the Soviet Union and fought at Monte Cassino, and Grandpa Yosef, who survived twelve camps.",
        "在基里亚特哈伊姆边上的一个小街区，大屠杀幸存者们住在一起；街区的主路叫卡茨奈尔松街，他们认定那是为大屠杀诗人伊扎克·卡茨奈尔松命名的。他们把远房亲戚收留进来，尊称为爷爷：其中有逃往苏联、在卡西诺山打过仗的洛列克爷爷，也有熬过十二座集中营的约瑟夫爷爷。",
        ["Grandpa"], ["爷爷"], HE + "%D7%A9%D7%95%D7%90%D7%94_%D7%A9%D7%9C%D7%A0%D7%95"),
    b.S("il-vs-1", "valley-of-strength", "il-rosh-pinna", "The novel as a whole", "全书",
        "Fania, a young mother with a small daughter, comes to Jaffa; two weeks later she meets Yehiel, a widower with two children, and they marry for convenience before going up to Gei Oni. Around their marriage the novel tells of the hardships of the first settlers of Gei Oni, as Rosh Pinna was then called.",
        "带着幼小女儿的年轻母亲芬妮娅来到雅法；两周后她遇见了带着两个孩子的鳏夫叶希尔，两人出于现实的考虑结了婚，一起上山去了盖奥尼。小说以他们的婚姻为线，写当时还叫盖奥尼的罗什平纳最早一批定居者的艰辛。",
        ["Fania"], ["芬妮娅"], HE + "%D7%92%D7%99%D7%90_%D7%90%D7%95%D7%A0%D7%99_(%D7%A1%D7%A4%D7%A8) ; " + W + "Rosh_Pinna"),
    b.S("il-hb-1", "a-horse-walks-into-a-bar", "il-netanya", "The novel as a whole", "全书",
        "Avishai Lazar, a retired district court judge, is invited out of the blue by Dovaleh Greenstein, a 57-year-old comedian he knew as a boy and has not seen for over forty years, to his stand-up show in a bar in Netanya. Over the evening, between divisive and offensive jokes, Dovaleh's act turns into the story of his own childhood.",
        "退休的地区法院法官阿维沙伊·拉扎尔突然接到杜瓦雷·格林斯坦的邀请，去内坦亚一家酒吧看他的单口喜剧。杜瓦雷五十七岁，是他少年时认识、四十多年没见的人。这一晚，在一个个尖刻冒犯的笑话之间，杜瓦雷的表演渐渐变成了讲述他自己童年的故事。",
        ["Netanya"], ["内坦亚"], W + "A_Horse_Walks_into_a_Bar"),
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

HEAD = "// Israel, hand-written content (tools/content/batches/add_il1.py, 2026-12-02).\n"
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
