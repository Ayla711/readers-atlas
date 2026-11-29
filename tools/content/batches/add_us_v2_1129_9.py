"""11-29: United States, rule-v2 re-check (tools/selection/us.md), batch 9: California.
New books:
- The Maltese Falcon (Dashiell Hammett, 1930, in the US public domain since 1 January 2026): John's Grill, San Francisco;
  Spade's hurried supper there in Chapter XVII, verbatim from English Wikisource ("The Maltese Falcon (1930)/Chapter 17");
- Tales of the City (Armistead Maupin): Macondray Lane, which Maupin confirmed as the inspiration for Barbary Lane; scene note;
- The Joy Luck Club (Amy Tan): Chinatown, San Francisco, and Waverly Place, after which Waverly Jong is named (EBSCO; NEA Big
  Read); coordinates are those of Chinatown, as Waverly Place has none; scene note;
- The Day of the Locust (Nathanael West): Hollywood Boulevard; coordinates from Wikidata; scene note;
- The Sympathizer (Viet Thanh Nguyen): Occidental College, Los Angeles, where the narrator takes a clerical job in exile; scene
  note.
Held back: The Postman Always Rings Twice (a roadside diner in rural California, unnamed) and Barbarian Days (a surfing memoir
across many coasts, with no single place given weight by a source).
Coordinates: coords/add_us_v2_1129_9.json.
Usage: python3 -I tools/content/batches/add_us_v2_1129_9.py <app_dir> tools/content/batches/coords/add_us_v2_1129_9.json <wikisource_dir>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
import wikisource as ws

APP, CO, WS = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
DATE = "2026-11-29"
b.init(APP, "", "us", DATE)
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]

def append(path, entries, marker):
    s = open(path, encoding="utf-8").read()
    i = s.rstrip().rfind("];")
    head = s[:i].rstrip()
    sep = "\n" if head.endswith("[") else ",\n"
    s = head.rstrip(",") + sep + "  // —— " + marker + " ——\n" + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n"
    open(path + ".new", "w", encoding="utf-8").write(s); os.replace(path + ".new", path)

def BK(id, title, zh, author, author_zh, year, aliases, **kw):
    d = dict(id=id, title=title, title_zh=zh, title_orig=title, author=author, author_zh=author_zh, year=year, orig_lang="en",
             public_domain=False, source_url=None, author_orig=author, aliases=aliases)
    d.update(kw); return d

def part(title, start, end):
    """from `start` to the end of `end`, inside one line of the page"""
    t = ws.text(WS, title)
    i = t.find(start); assert i >= 0, (title, start)
    assert t.find(start, i + 1) < 0, (title, start, "not unique")
    j = t.find(end, i); assert j >= 0, (title, start, end)
    s = t[i:j + len(end)]
    assert "\n" not in s and "  " not in s and "\xa0" not in s and "[" not in s and "&#" not in s, (title, start)
    return s

MF = "The Maltese Falcon (1930)/Chapter 17"

books = [
    BK("maltese-falcon", "The Maltese Falcon", "马耳他之鹰", "Dashiell Hammett", "达希尔·哈米特", "1930",
       ["The Maltese Falcon", "Sam Spade", "Brigid O'Shaughnessy", "Miles Archer", "Casper Gutman", "Joel Cairo", "Hammett"],
       public_domain=True, source_url="https://en.wikisource.org/wiki/The_Maltese_Falcon_(1930)"),
    BK("tales-of-the-city", "Tales of the City", "城市故事", "Armistead Maupin", "阿米斯特德·莫平", "1978",
       ["Tales of the City", "Mary Ann Singleton", "Anna Madrigal", "Michael Tolliver", "Mouse", "Barbary Lane", "28 Barbary Lane", "Maupin"]),
    BK("joy-luck-club", "The Joy Luck Club", "喜福会", "Amy Tan", "谭恩美", "1989",
       ["The Joy Luck Club", "Jing-mei Woo", "June Woo", "Suyuan Woo", "Waverly Jong", "Lindo Jong", "An-mei Hsu", "Ying-ying St. Clair", "Tan"]),
    BK("day-of-the-locust", "The Day of the Locust", "蝗虫之日", "Nathanael West", "纳撒尼尔·韦斯特", "1939",
       ["The Day of the Locust", "Tod Hackett", "Faye Greener", "Homer Simpson", "The Burning of Los Angeles", "West"]),
    BK("the-sympathizer", "The Sympathizer", "同情者", "Viet Thanh Nguyen", "阮清越", "2015",
       ["The Sympathizer", "the Captain", "the General", "Bon", "Man", "Nguyen"]),
]

places = [
    b.ORIG("us-johns-grill", "John's Grill, Ellis Street, San Francisco", "旧金山 · 埃利斯街约翰烧烤馆", *C("us-johns-grill"),
        "An old restaurant in downtown San Francisco, a traditional meeting place for the city's power brokers and politicians. In Dashiell Hammett's The Maltese Falcon (1930) the detective Sam Spade eats a hurried supper of chops, baked potato and sliced tomatoes here; the Dashiell Hammett Society is based at the restaurant, which keeps memorabilia of the book and the 1941 film",
        "旧金山市中心的一家老餐馆，向来是城里权贵和政客聚会的地方。达希尔·哈米特的《马耳他之鹰》（1930）里，侦探萨姆·斯佩德在这里匆匆吃了一顿排骨、烤土豆和番茄片；达希尔·哈米特协会就设在这家餐馆，馆里还陈列着和小说、和 1941 年电影有关的纪念品"),
    b.PROTO("us-macondray-lane", "Macondray Lane, Russian Hill, San Francisco", "旧金山俄罗斯山 · 麦康德雷巷", *C("us-macondray-lane"),
        "A narrow, garden-lined pedestrian lane on Russian Hill, with wooden steps down to Taylor Street and views north to Alcatraz and the Bay. Armistead Maupin has confirmed that it was the inspiration for Barbary Lane in Tales of the City, the lane where Mary Ann Singleton rents a flat at No. 28 from the landlady Anna Madrigal",
        "俄罗斯山上一条花木夹道的窄窄步行巷，有木台阶通到泰勒街，向北望得见恶魔岛和海湾。阿米斯特德·莫平证实过，《城市故事》里的“巴巴里巷”就是照它写的：玛丽·安·辛格尔顿在巷子 28 号，从房东安娜·马德里加尔那里租下了一套公寓"),
    b.ORIG("us-sf-chinatown", "Chinatown and Waverly Place, San Francisco", "旧金山 · 唐人街韦弗利坊", *C("us-sf-chinatown"),
        "The oldest Chinatown in North America. Waverly Place, a block west of Grant Avenue, is lined with painted balconies, family associations and temples, among them the Tin How Temple. In Amy Tan's The Joy Luck Club (1989) three of the four families settle in Chinatown, and Lindo Jong names her daughter Waverly after the street they live on",
        "北美最古老的唐人街。韦弗利坊在都板街西边一个街区，两旁是彩绘的阳台、宗亲会馆和庙宇，其中有天后庙。谭恩美的《喜福会》（1989）里，四户人家有三户在唐人街落脚，钟林多就照自家住的这条街，给女儿起名叫“韦弗利”"),
    b.ORIG("us-hollywood-blvd", "Hollywood Boulevard, Los Angeles", "洛杉矶 · 好莱坞大道", *C("us-hollywood-blvd"),
        "The main street of Hollywood, with its movie palaces, premieres and crowds. Nathanael West's The Day of the Locust (1939) is set among the hangers-on of the Hollywood film industry in the 1930s, and ends with a riot of a frenzied crowd outside a premiere, while the set painter Tod Hackett pictures his painting The Burning of Los Angeles",
        "好莱坞的主街，电影宫、首映式和人潮都在这里。纳撒尼尔·韦斯特的《蝗虫之日》（1939）写三十年代好莱坞电影业边缘的那群人，结尾是一场首映式外失控人群的暴乱，布景画师托德·哈克特在推搡中想象着他的画《焚烧洛杉矶》"),
    b.ORIG("us-occidental-college", "Occidental College, Eagle Rock, Los Angeles", "洛杉矶 · 西方学院", *C("us-occidental-college"),
        "The liberal arts college in Eagle Rock, Los Angeles. In Viet Thanh Nguyen's The Sympathizer (2015) the unnamed narrator, a communist mole who has fled Saigon with the South Vietnamese general he serves, takes a clerical job at the college, working for an old Orientalist professor, while spying on the general's exile community",
        "洛杉矶鹰岩区的文理学院。阮清越的《同情者》（2015）里，无名的叙述者是潜伏的共产党间谍，随他效力的南越将军逃出西贡后，在这所学院当了文员，替一位老派的东方学教授做事，他一边上班，一边暗中监视将军身边的流亡圈子"),
]

lines = [
    dict(id="maltese-q1", book_id="maltese-falcon", place_ids=["us-johns-grill"], location="Chapter XVII", location_zh="第十七章",
         text_en=part(MF, "He went to John's Grill,", "came into the Grill and to his table."),
         highlight_en=["John's Grill"],
         text_zh="他去了约翰烧烤馆，叫侍者快点上他点的排骨、烤土豆和番茄片，匆匆吃完，正端着咖啡抽烟，一个结实的年轻人走进烧烤馆，来到他桌前：这人歪戴着一顶格子呢帽，眼睛颜色很淡，一张粗犷快活的脸。",
         highlight_zh=["约翰烧烤馆"], translation="original", status="draft", checked=f"English Wikisource, {MF}, {DATE}"),
    b.S("tales-s1", "tales-of-the-city", "us-macondray-lane", "Tales of the City and its sequels", "《城市故事》及续集",
        "San Francisco in the late 1970s. Mary Ann Singleton, a naive young woman from Cleveland, Ohio, visiting on holiday, impulsively decides to stay, and finds a flat at 28 Barbary Lane, the domain of the eccentric, marijuana-growing landlady Anna Madrigal, later revealed to be a transgender woman. She becomes friends with the other tenants: the hippyish, bisexual Mona Ramsey, the ladies' man Brian Hawkins, the cagey rooftop tenant Norman Neal Williams, and Michael Tolliver, a sweet gay man known as Mouse; beyond the house come her boss Edgar Halcyon, his socialite daughter DeDe and DeDe's scheming husband. First serialised, the stories grew into ten novels, from 1978 to 2024. Maupin based Barbary Lane on Macondray Lane.",
        "七十年代末的旧金山。来自俄亥俄州克利夫兰的天真姑娘玛丽·安·辛格尔顿来这里度假，一时冲动决定留下，在巴巴里巷 28 号租了套公寓；那是古怪的房东安娜·马德里加尔的地盘，她在院子里种大麻，后来才知道她是一位跨性别女性。玛丽·安和其他房客成了朋友：有嬉皮士气质的双性恋莫娜·拉姆齐，花花公子布赖恩·霍金斯，住在屋顶、行踪诡秘的诺曼·尼尔·威廉斯，还有温和可亲、外号“老鼠”的同性恋者迈克尔·托利弗；楼外还有她的老板埃德加·哈尔西恩、他那位社交名媛女儿迪迪，以及迪迪心怀鬼胎的丈夫。这些故事最早是连载的，后来写成了十部小说，从 1978 年一直写到 2024 年。莫平笔下的巴巴里巷，原型就是麦康德雷巷。",
        ["Barbary Lane"], ["巴巴里巷"],
        "https://en.wikipedia.org/wiki/Tales_of_the_City; https://en.wikipedia.org/wiki/Macondray_Lane"),
    b.S("joyluck-s1", "joy-luck-club", "us-sf-chinatown", "Throughout", "全书",
        "San Francisco. In 1949 four Chinese immigrant women, among them Suyuan Woo, meet at a Chinese church and start meeting to play mahjong, calling themselves the Joy Luck Club, after the club Suyuan had founded in wartime China. Sixteen interlocking stories, told by three of the mothers and their four American-born daughters, move between China and San Francisco: Waverly Jong, named after the street in Chinatown where her family lives, becomes a child chess champion; Lindo Jong recalls arriving in San Francisco and working at a fortune-cookie factory; Rose Hsu Jordan and Lena St. Clair struggle in their marriages. After Suyuan's death her daughter Jing-mei (June) takes her place at the mahjong table, and at the end flies to China with her father to meet the twin half-sisters her mother lost in the war.",
        "旧金山。1949 年，包括吴夙愿在内的四位中国移民女子在一座华人教会里相识，从此常聚在一起打麻将，把她们的聚会叫作“喜福会”，那是吴夙愿当年在抗战时的中国办过的会。十六个环环相扣的故事，由三位母亲和她们在美国出生的四个女儿讲述，在中国和旧金山之间来回：钟韦弗利因唐人街上自家住的那条街得名，小时候成了国际象棋冠军；钟林多回忆初到旧金山、在幸运饼干厂做工的日子；许露丝和圣克莱尔·莉娜在婚姻里挣扎。吴夙愿死后，女儿精美（琼）接替她坐上了麻将桌，最后和父亲一起飞到中国，去见母亲在战乱中失散的一对双胞胎姐姐。",
        ["Chinatown", "Joy Luck Club"], ["唐人街", "喜福会"],
        "https://en.wikipedia.org/wiki/The_Joy_Luck_Club_(novel); https://ebsco.com/research-starters/literature-and-writing/joy-luck-club-analysis-setting; https://arts.gov/initiatives/nea-big-read/joy-luck-club"),
    b.S("locust-s1", "day-of-the-locust", "us-hollywood-blvd", "Throughout", "全书",
        "Hollywood in the 1930s, during the Great Depression. Tod Hackett, a young painter from the Yale School of Fine Arts, is hired by a studio to learn set and costume design, and sketches the people on the fringes of the film business for a painting he plans to call The Burning of Los Angeles. He falls for Faye Greener, an aspiring starlet with no talent beyond work as an extra, and befriends Homer Simpson, a timid bookkeeper from Iowa who has come to California for his health; around them drift the dwarf Abe Kusich, the screenwriter Claude Estee and the fake cowboy Earle Shoop. In the end, outside a film premiere at Mr. Kahn's Pleasure Dome, Homer, taunted beyond endurance by a child actor, attacks him, and the waiting crowd erupts into a riot, in which Tod, crushed and shoved, revises The Burning of Los Angeles in his mind.",
        "大萧条时期，三十年代的好莱坞。耶鲁美术学院出身的年轻画家托德·哈克特被一家电影公司雇去学布景和服装设计，他一边速写电影业边缘的形形色色的人，一边构思一幅名叫《焚烧洛杉矶》的画。他爱上了想当明星、却除了跑龙套什么也演不了的费伊·格林纳，又和霍默·辛普森交上了朋友，那是个从艾奥瓦来加州养病的胆小会计；在他们周围晃来晃去的，还有侏儒阿贝·库西奇、编剧克劳德·埃斯蒂和冒牌牛仔厄尔·肖普。结尾，在“卡恩先生的欢乐宫”外的一场电影首映式上，霍默被一个童星逗弄得忍无可忍，对他下了手，等着看明星的人群随即爆发成一场暴乱；托德在推搡挤压中，在脑子里把《焚烧洛杉矶》重新画了一遍。",
        ["Hollywood"], ["好莱坞"],
        "https://en.wikipedia.org/wiki/The_Day_of_the_Locust"),
    b.S("sympathizer-s1", "the-sympathizer", "us-occidental-college", "Throughout", "全书",
        "Written as the coerced confession of a political prisoner. The unnamed narrator, half Vietnamese and half French, is an aide to a South Vietnamese general and secretly a communist mole. In the fall of Saigon in 1975 he arranges a last-minute flight out for the general and his blood brother Bon, whose wife and child are killed in the escape. In exile in Los Angeles the general opens a liquor store and plots to send an army of expatriates back into Vietnam; the narrator takes a clerical job at Occidental College, begins affairs with his colleague Ms. Mori and the general's daughter Lana, and at the general's orders kills a suspected informer. He goes to the Philippines as consultant on a Hollywood film about the war, and finally returns to Vietnam with the exiles' raid, is captured and sent to a re-education camp. The novel won the Pulitzer Prize in 2016.",
        "全书写成一个政治犯被迫写下的供状。无名的叙述者一半越南血统、一半法国血统，是一位南越将军的副官，暗地里却是共产党的间谍。1975 年西贡陷落时，他为将军和结拜兄弟邦安排了最后一班撤离的飞机，邦的妻儿在逃离途中遇难。流亡洛杉矶后，将军开了家酒铺，又谋划让流亡者组成一支军队杀回越南；叙述者在西方学院当了文员，先后和同事森小姐、将军的女儿拉娜有了私情，还奉将军之命杀了一个被怀疑是内奸的人。他去菲律宾给一部关于越战的好莱坞电影当顾问，最后随流亡者的突袭队回到越南，被俘后关进了再教育营。小说获得 2016 年普利策小说奖。",
        ["Occidental College", "Los Angeles"], ["西方学院", "洛杉矶"],
        "https://en.wikipedia.org/wiki/The_Sympathizer"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert not {l["id"] for l in lines} & all_lines
for l in lines:
    for h in l["highlight_en"]: assert h in l["text_en"], (l["id"], h)
    for h in l.get("highlight_zh", []): assert h in l["text_zh"], (l["id"], h)
if __name__ == "__main__":
    note = "11-29 US rule-v2 re-check, batch 9: California (add_us_v2_1129_9.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
