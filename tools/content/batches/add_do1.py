"""12-03: Dominican Republic (tools/selection/do.md; the reader chose on 12-01 to open the countries not yet covered, the
great literatures first, 5 to 10 books each). Two national lists were found, neither ranked: the 1999 jury list of the
hundred best Dominican books of the twentieth century, and Miguel Collado's 2015 CEDIBIL survey of 95 writers and
scholars on the twenty best Dominican novels. Four books qualify: The Feast of the Goat (top ten of El País 2016 and
Semana 2007; already in the app in the shared South American list, here given its Dominican place), The Brief Wondrous
Life of Oscar Wao (already in the US pack; here given its Dominican place), In the Time of the Butterflies (1999 list,
thegreatestbooks, Goodreads) and How the García Girls Lost Their Accents (thegreatestbooks, Goodreads). The Dominican
classics on both national lists (La sangre, Over, El Masacre se pasa a pie and others) have only that one kind of
evidence and are not taken. All given as scene notes. Places, with the reason for each:
- Santo Domingo: Urania's return in The Feast of the Goat; the García family's flight.
- Baní: La Inca raises Beli in Oscar Wao.  - Salcedo (for Ojo de Agua): the Mirabal sisters' home.
The map (data/do/geo.js) is Natural Earth admin-1 (31 provinces and the Distrito Nacional), which matches the
Dominican Republic's outline in the China view.
Usage: python3 -I tools/content/batches/add_do1.py <app_dir> tools/content/batches/coords/add_do1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "do", DATE)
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
    BK("in-the-time-of-the-butterflies", "In the Time of the Butterflies", "蝴蝶飞舞的时节", None, "Julia Alvarez", "胡莉娅·阿尔瓦雷斯", "1994", "en", False, ["Las Mariposas", "Mirabal sisters", "Dedé", "Minerva"]),
    BK("how-the-garcia-girls-lost-their-accents", "How the García Girls Lost Their Accents", "加西亚家的女孩如何失去了口音", None, "Julia Alvarez", "胡莉娅·阿尔瓦雷斯", "1991", "en", False, ["García Girls", "Yolanda", "Chucha"]),
]
OLD = ["feast-of-the-goat", "oscar-wao"]

places = [
    b.ORIG("do-santo-domingo", "Santo Domingo", "圣多明各", *C("do-santo-domingo"),
        "Capital of the Dominican Republic, the oldest continuously inhabited European settlement in the Americas, renamed Ciudad Trujillo during the dictator's rule. Mario Vargas Llosa's The Feast of the Goat (2000), first on El País's 2016 list of the milestones of Spanish-language writing of the last twenty-five years and second on Semana's 2007 list of the best Spanish-language novels, opens with Urania Cabral coming back here in 1996 for the first time since she left at fourteen, and goes back to the last day of Trujillo in 1961. Julia Alvarez's How the García Girls Lost Their Accents (1991) ends in the family compound on the island, from which the García family flees Santo Domingo for New York in 1960. Vargas Llosa won the Nobel Prize in Literature in 2010. The photo shows Calle El Conde in the colonial city. The pin is the city",
        "多米尼加共和国首都，美洲有人连续居住至今最古老的欧洲人定居点，独裁时期改名“特鲁希略城”。马里奥·巴尔加斯·略萨的《公羊的节日》（2000）在《国家报》2016 年“近 25 年西语文学里程碑”里排第一，在《周刊》2007 年“近 25 年最佳西语小说”里排第二：小说开头，乌拉尼娅·卡夫拉尔十四岁离开后第一次回到这里，那是 1996 年；故事又回到 1961 年特鲁希略的最后一天。胡莉娅·阿尔瓦雷斯的《加西亚家的女孩如何失去了口音》（1991）结束在岛上的家族大院里，1960 年加西亚一家就是从圣多明各逃往纽约的。巴尔加斯·略萨 2010 年获诺贝尔文学奖。照片是殖民老城的孔德街。图钉标在城里"),
    b.ORIG("do-bani", "Baní", "巴尼", *C("do-bani"),
        "Town on the south coast, capital of Peravia province. In Junot Díaz's The Brief Wondrous Life of Oscar Wao (2007), winner of the Pulitzer Prize for Fiction, Oscar's mother Beli, orphaned under Trujillo, is taken in and raised by her aunt La Inca in Baní, where the narrator says La Inca has made her own Lothlórien; it is from here that the girl goes out into the dangers that end with her beaten in a cane field. The photo shows the dunes on the coast near Baní. The pin is the town",
        "南部海岸的小城，佩拉维亚省首府。朱诺·迪亚斯的《奥斯卡·瓦奥短暂而奇妙的一生》（2007）获普利策小说奖：奥斯卡的母亲贝利在特鲁希略时代成了孤儿，被姨妈拉因卡收养，在巴尼长大，叙述者说拉因卡在这里造了一座她自己的“罗瑞安”；女孩也是从这里走出去，走进那些危险，最后在甘蔗地里被打得半死。照片是巴尼附近海岸的沙丘。图钉标在城里"),
    b.ORIG("do-salcedo", "Salcedo and Ojo de Agua: the Mirabal sisters' home", "萨尔塞多与奥霍德阿瓜：米拉瓦尔姐妹的家", *C("do-salcedo"),
        "Town in the Cibao valley, in the province now named Hermanas Mirabal after the three sisters, Patria, Minerva and María Teresa, who resisted Trujillo under the code name Las Mariposas, the Butterflies, and were murdered by his men on 25 November 1960. Their family farm was in the village of Ojo de Agua nearby, and the house is now a museum. Julia Alvarez's In the Time of the Butterflies (1994), on the 1999 list of the hundred best Dominican books of the twentieth century, opens in 1994 with Dedé, the sister who survived, still living in the family house and receiving an interviewer. Ojo de Agua and the museum have no coordinates in Wikipedia, so the pin is Salcedo. The photo shows the mausoleum in Salcedo that holds the remains of the three sisters and of Minerva's husband, Manolo",
        "锡瓦奥谷地的小城，所在省份如今以米拉瓦尔姐妹命名：帕特里亚、米内尔瓦和玛丽亚·特蕾莎三姐妹以“蝴蝶”为代号反抗特鲁希略，1960 年 11 月 25 日被他的手下杀害。她们家的农庄在附近的奥霍德阿瓜村，老宅如今是博物馆。胡莉娅·阿尔瓦雷斯的《蝴蝶飞舞的时节》（1994）进了 1999 年评出的“20 世纪多米尼加百部最佳图书”，小说开头是 1994 年，活下来的妹妹德德仍住在老宅里，接待一位来采访的人。奥霍德阿瓜村和博物馆在维基百科里没有坐标，所以图钉标在萨尔塞多。照片是萨尔塞多安葬三姐妹和米内尔瓦的丈夫马诺洛的陵墓"),
]

lines = [
    b.S("do-fg-1", "feast-of-the-goat", "do-santo-domingo", "The novel as a whole", "全书",
        "In 1996 Urania Cabral, who has made her life in New York, comes back to Santo Domingo for the first time since she fled at fourteen, to sit with her father Agustín, once one of Trujillo's inner circle and now mute after a stroke. Her chapters alternate with the last day of Trujillo, 30 May 1961, and with the conspirators waiting to kill him, until Urania tells what was done to her and why she left.",
        "1996 年，在纽约安了家的乌拉尼娅·卡夫拉尔回到圣多明各，这是她十四岁逃走后第一次回来，坐在父亲阿古斯丁身边；父亲当年是特鲁希略的心腹，如今中风失语。她的章节和特鲁希略的最后一天——1961 年 5 月 30 日——交替展开，也和那些等着刺杀他的密谋者交替展开，直到乌拉尼娅说出当年自己遭遇了什么、为什么离开。",
        ["Santo Domingo"], ["圣多明各"], "https://en.wikipedia.org/wiki/The_Feast_of_the_Goat"),
    b.S("do-gg-1", "how-the-garcia-girls-lost-their-accents", "do-santo-domingo", "Part three, 1960–1956", "第三部（1960—1956）",
        "The book runs backwards, from Yolanda's return to the island as a grown woman in 1989 to the four sisters' childhood in the family compound, among cousins, aunts and servants. In the last part their father's role in a plot against Trujillo is discovered, and the family must flee to New York; before they go, the Haitian maid Chucha says a voodoo goodbye and warns them they will be haunted by what they do and don't remember.",
        "这本书倒着讲：从 1989 年长大成人的约兰达回到岛上，一直讲回四姐妹在家族大院里、在表亲、姨妈和仆人中间度过的童年。最后一部分，父亲参与反对特鲁希略的密谋被发现，一家人只得逃往纽约；临走前，海地女仆丘查用伏都教的方式为她们送行，说她们将被自己记得和不记得的事情纠缠。",
        ["the family compound"], ["家族大院"], "https://en.wikipedia.org/wiki/How_the_Garc%C3%ADa_Girls_Lost_Their_Accents ; https://www.goodreads.com/book/show/18297963"),
    b.S("do-ow-1", "oscar-wao", "do-bani", "Beli's story", "贝利的故事",
        "Oscar's mother, Hypatía Belicia Cabral, is the daughter of a doctor imprisoned by Trujillo; her mother and sisters die, and the dark-skinned orphan is rescued and raised by her aunt La Inca in Baní. As a teenager she falls for a gangster, Dionisio, who turns out to be married to one of Trujillo's sisters; Beli is taken to a cane field and beaten almost to death, and she escapes to the United States.",
        "奥斯卡的母亲伊帕蒂娅·贝利西娅·卡夫拉尔是一位被特鲁希略关进监狱的医生的女儿；她的母亲和姐姐们相继死去，这个皮肤黝黑的孤女被姨妈拉因卡救下，在巴尼养大。少女时代她爱上了黑帮分子迪奥尼西奥，没想到他娶的是特鲁希略的一个姐妹；贝利被带进甘蔗地，差点被活活打死，之后她逃到了美国。",
        ["Baní"], ["巴尼"], "https://en.wikipedia.org/wiki/The_Brief_Wondrous_Life_of_Oscar_Wao"),
    b.S("do-bf-1", "in-the-time-of-the-butterflies", "do-salcedo", "Dedé, 1994", "德德，1994",
        "In 1994 Dedé, the one Mirabal sister who never joined the underground and the only one to survive 1960, still lives in the family house, sells life insurance and has raised her sisters' children. When a woman she calls the gringa dominicana comes to interview her, she shows her the portraits on the wall and goes back in memory to an evening around 1943, when the family sat in the yard and Papá foretold his daughters' futures.",
        "1994 年，德德——米拉瓦尔姐妹里唯一没有参加地下运动、也唯一活过 1960 年的一个——仍住在老宅里，卖人寿保险，把姐妹们的孩子拉扯大。一个被她称作“美国化的多米尼加女人”的人来采访她，她领着对方看墙上的肖像，在回忆里回到 1943 年前后的一个傍晚：一家人坐在院子里，爸爸预言女儿们的将来。",
        ["Dedé"], ["德德"], "https://www.litcharts.com/lit/in-the-time-of-the-butterflies/chapter-1-dede-1994-and-circa-1943 ; https://www.encyclopedia.com/arts/culture-magazines/time-butterflies-0 ; https://en.wikipedia.org/wiki/Mirabal_sisters"),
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

HEAD = "// Dominican Republic, hand-written content (tools/content/batches/add_do1.py, 2026-12-03).\n"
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
