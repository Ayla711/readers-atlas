"""12-03: Trinidad and Tobago (tools/selection/tt.md; the reader chose on 12-01 to open the countries not yet covered,
the great literatures first, 5 to 10 books each). No national poll or critics' list of the best books of Trinidad and
Tobago was found. Two books qualify by the rubric itself: A House for Mr Biswas (thegreatestbooks, Goodreads, Nobel) and
The Mermaid of Black Conch (Costa Book of the Year, Goodreads); Love After Love also qualifies but no real place in it
could be confirmed, and The Lonely Londoners qualifies but is set in London. Under the reader's rule of 12-02 for
countries with no national list, four recognised classics are taken as exceptions: Miguel Street, The Dragon Can't
Dance, A Brighter Sun and The Year in San Fernando. All given as scene notes. Places, with the reason for each:
- Lion House, Chaguanas: the model of Hanuman House (no coordinates of its own; pinned at Chaguanas).
- Woodbrook, Port of Spain: Luis Street, the model of Miguel Street (no coordinates; pinned at Port of Spain).
- Calvary Hill, Laventille: The Dragon Can't Dance.  - Barataria: A Brighter Sun.  - San Fernando: the novel.
- Charlotteville, Tobago: where Roffey first imagined her mermaid; Black Conch is based on the north of Tobago.
The map (data/tt/geo.js) is Natural Earth admin-1, which matches the outline in the China view; Tobago's two NE units
are merged into one region (TT-TOB).
Usage: python3 -I tools/content/batches/add_tt1.py <app_dir> tools/content/batches/coords/add_tt1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "tt", DATE)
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
    BK("a-house-for-mr-biswas", "A House for Mr Biswas", "毕斯沃斯先生的房子", None, "V. S. Naipaul", "V. S. 奈保尔", "1961", "en", False, ["Mr Biswas", "Hanuman House", "Tulsi"]),
    BK("miguel-street", "Miguel Street", "米格尔街", None, "V. S. Naipaul", "V. S. 奈保尔", "1959", "en", False, ["Bogart", "Popo"]),
    BK("the-dragon-cant-dance", "The Dragon Can't Dance", "龙不会跳舞", None, "Earl Lovelace", "厄尔·洛夫莱斯", "1979", "en", False, ["Aldrick", "Calvary Hill"]),
    BK("a-brighter-sun", "A Brighter Sun", "更明亮的太阳", None, "Sam Selvon", "萨姆·塞尔文", "1952", "en", False, ["Tiger", "Urmilla"]),
    BK("the-year-in-san-fernando", "The Year in San Fernando", "圣费尔南多的一年", None, "Michael Anthony", "迈克尔·安东尼", "1965", "en", False, ["Francis", "Mrs Chandles"]),
    BK("the-mermaid-of-black-conch", "The Mermaid of Black Conch", "黑海螺岛的美人鱼", None, "Monique Roffey", "莫妮克·罗菲", "2020", "en", False, ["Aycayia", "Black Conch"]),
]
OLD = []

places = [
    b.PROTO("tt-lion-house", "Lion House, Chaguanas (Hanuman House)", "查瓜纳斯狮子屋（哈努曼屋的原型）", *C("tt-lion-house"),
        "The Lion House, or Anand Bhavan, on the main road of Chaguanas: the family house of the Capildeos, V. S. Naipaul's mother's family, built by Pundit Capildeo Dubey, where Naipaul spent his early childhood. In A House for Mr Biswas (1961) it becomes Hanuman House, the 'alien white fortress' of the Tulsi family in the invented town of Arwacas, with the monkey-god Hanuman on its roof where the real house has lions. The house has no coordinates of its own in Wikipedia, so the pin is Chaguanas. The photo shows Chaguanas Main Road, where the house stands",
        "查瓜纳斯大街上的“狮子屋”（Anand Bhavan），是奈保尔母亲一家卡皮尔德奥家族的祖宅，由卡皮尔德奥·杜贝班智达建造，奈保尔幼年住在这里。在《毕斯沃斯先生的房子》（1961）里，它成了虚构小镇阿瓦卡斯的“哈努曼屋”——图尔西家族那座“异样的白色堡垒”，只是屋顶上的狮子换成了猴神哈努曼。这座房子在维基百科里没有自己的坐标，所以图钉标在查瓜纳斯。照片是狮子屋所在的查瓜纳斯大街"),
    b.PROTO("tt-woodbrook", "Woodbrook, Port of Spain (Miguel Street)", "西班牙港伍德布鲁克（米格尔街的原型）", *C("tt-woodbrook"),
        "District west of downtown Port of Spain, once a sugar estate. Naipaul lived here with his extended family in the 1940s, on Luis Street, which has been taken to be the model of Miguel Street (1959), his linked stories of the people of one poor wartime street as seen by a fatherless boy; he wrote the first of them in 1955 in the freelancers' room of the BBC in London. Woodbrook has no coordinates in Wikipedia, so the pin is Port of Spain. The picture is Michel-Jean Cazabon's 19th-century painting of cane being unloaded at the Woodbrook estate",
        "西班牙港市中心以西的街区，从前是一座甘蔗庄园。20 世纪 40 年代奈保尔和大家族住在这里的路易斯街，人们一般认为它就是《米格尔街》（1959）的原型：这本连环短篇小说集借一个没有父亲的男孩的眼睛，写战时一条穷街上的人；第一篇是他 1955 年在伦敦 BBC 的自由撰稿人办公室里写的。伍德布鲁克在维基百科里没有坐标，所以图钉标在西班牙港。图是米歇尔-让·卡扎邦 19 世纪画的伍德布鲁克庄园卸甘蔗的情景"),
    b.ORIG("tt-laventille", "Calvary Hill, Laventille", "拉文蒂尔的髑髅地山", *C("tt-laventille"),
        "Hillside suburb on the eastern edge of Port of Spain. Earl Lovelace's The Dragon Can't Dance (1979) is set on Calvary Hill in Laventille in the late 1950s and the 1960s, among the people of the yard who live for Carnival. The pin is Laventille. The picture is Michel-Jean Cazabon's 19th-century drawing View from Laventille Hill",
        "西班牙港东边山坡上的郊区。厄尔·洛夫莱斯的《龙不会跳舞》（1979）发生在 20 世纪 50 年代末到 60 年代拉文蒂尔的髑髅地山，写一院子为狂欢节而活的人。图钉标在拉文蒂尔。图是米歇尔-让·卡扎邦 19 世纪的素描《从拉文蒂尔山望去》"),
    b.ORIG("tt-barataria", "Barataria", "巴拉塔利亚", *C("tt-barataria"),
        "Village east of Port of Spain, now a suburb. In Sam Selvon's first novel, A Brighter Sun (1952), the sixteen-year-old Tiger and his bride Urmilla leave the cane fields of Chaguanas and make their first home here during the Second World War, among Afro-Creole neighbours, while the Americans build the Churchill-Roosevelt Highway nearby. The photo shows a hillside street in Barataria. The pin is Barataria",
        "西班牙港以东的村子，如今是郊区。萨姆·塞尔文的第一部小说《更明亮的太阳》（1952）里，16 岁的泰格和新娘乌尔米拉离开查瓜纳斯的甘蔗田，二战期间在这里安了第一个家，邻居是非洲裔克里奥尔人；美国人这时正在附近修丘吉尔-罗斯福公路。照片是巴拉塔利亚山坡上的一条街。图钉标在巴拉塔利亚"),
    b.ORIG("tt-san-fernando", "San Fernando", "圣费尔南多", *C("tt-san-fernando"),
        "Trinidad's second city, on the south-west coast below the San Fernando Hill. In Michael Anthony's The Year in San Fernando (1965), twelve-year-old Francis leaves home in Mayaro for the first time and spends a year here as servant and companion to the old Mrs Chandles; Anthony himself was sent from Mayaro to San Fernando as a boy. The photo looks over the city to the Gulf of Paria. The pin is the city",
        "特立尼达第二大城，在西南海岸、圣费尔南多山脚下。迈克尔·安东尼的《圣费尔南多的一年》（1965）里，12 岁的弗朗西斯第一次离开马亚罗的家，在这里给年老的钱德尔斯太太当了一年仆人兼陪伴；安东尼自己小时候也被从马亚罗送到圣费尔南多。照片越过城区望向帕里亚湾。图钉标在城里", region="TT-SFO"),
    b.PROTO("tt-charlotteville", "Charlotteville, Tobago (Black Conch)", "多巴哥岛夏洛特维尔（黑海螺岛的原型）", *C("tt-charlotteville"),
        "Fishing village at the north-eastern tip of Tobago. Monique Roffey, born in Port of Spain, first imagined her mermaid here in 2013, when she saw a marlin hung above the jetty after a fishing competition; the invented island of Black Conch in The Mermaid of Black Conch (2020), Costa Book of the Year, is based on the northern end of Tobago. The photo shows the village on Man-O-War Bay, seen from Fort Campbelton. The pin is the village",
        "多巴哥岛东北角的渔村。生于西班牙港的莫妮克·罗菲 2013 年在这里看见一场钓鱼比赛后挂在码头上方的马林鱼，第一次想到了她的美人鱼；获科斯塔年度图书奖的《黑海螺岛的美人鱼》（2020）里虚构的黑海螺岛，就以多巴哥岛的北端为原型。照片是从坎贝尔顿堡望见的曼奥沃湾和村子。图钉标在村里"),
]

lines = [
    b.S("tt-hb-1", "a-house-for-mr-biswas", "tt-lion-house", "Part One", "第一部",
        "Mohun Biswas, born with an extra finger and under evil omens, is pushed into marrying Shama, a daughter of the powerful Tulsi family, and moves into Hanuman House in Arwacas, where the Tulsis expect him to be one more obedient son-in-law. He refuses, and spends the rest of his life, as sign-writer, shopkeeper and journalist, trying to own a house of his own; at last he buys one in Port of Spain.",
        "穆洪·毕斯沃斯生来多一根手指，还带着凶兆。他被逼着娶了显赫的图尔西家的女儿莎玛，搬进阿瓦卡斯的哈努曼屋；图尔西家指望他做一个听话的上门女婿。他不肯，于是当招牌画匠、开小店、做记者，一辈子都想要一座属于自己的房子，最后终于在西班牙港买下了一座。",
        ["Hanuman House"], ["哈努曼屋"], W + "A_House_for_Mr_Biswas ; https://www.literarytraveler.com/articles/naipaul_trinidad/"),
    b.S("tt-ms-1", "miguel-street", "tt-woodbrook", "The book as a whole", "全书",
        "Seventeen linked stories told by a boy growing up on Miguel Street in wartime Port of Spain, each about one of its men: Bogart, who sits playing patience in his room; Popo the carpenter, always busy making 'the thing without a name'; Man Man; Hat. Their ambitions come to nothing, and at the end the narrator leaves the street for a scholarship abroad.",
        "十七个相互关联的故事，由战时西班牙港米格尔街上长大的一个男孩讲述，每篇写街上一个男人：整天在屋里玩单人纸牌的博加特；永远在做“那件没有名字的东西”的木匠波波；“曼曼”；“哈特”。他们的抱负一个个落空，最后讲故事的男孩拿到奖学金，离开了这条街。",
        ["Miguel Street"], ["米格尔街"], W + "Miguel_Street ; https://lareviewofbooks.org/article/walking-tour-v-s-naipauls-miguel-street/"),
    b.S("tt-dc-1", "the-dragon-cant-dance", "tt-laventille", "The novel as a whole", "全书",
        "On Calvary Hill, Aldrick Prospect works nowhere and spends the whole year sewing a new dragon costume, to dance on the streets for the two days of Carnival. Around him live the yard's other people: Fisheye, the hill's bad-john; seventeen-year-old Sylvia; Cleothilda, queen of the band; and Pariag, an Indian newcomer whom the hill will not accept.",
        "髑髅地山上，阿尔德里克·普罗斯佩克特哪儿也不上班，一整年都在缝一套新的龙服，只为狂欢节那两天在街上跳龙舞。院子里还有别的人：山上的恶霸“鱼眼”、17 岁的西尔维娅、乐队皇后克莱奥蒂尔达，还有山上的人不肯接纳的印度裔新来者帕里亚格。",
        ["Calvary Hill"], ["髑髅地山"], W + "The_Dragon_Can%27t_Dance ; https://www.ebsco.com/research-starters/literature-and-writing/dragon-cant-dance-earl-lovelace"),
    b.S("tt-bs-1", "a-brighter-sun", "tt-barataria", "The novel as a whole", "全书",
        "From New Year's Day 1939 to the end of the war: married off at sixteen to Urmilla, whom he has never seen, Tiger is given a plot of land in Barataria and has to learn to be a man, a husband and a neighbour to Joe and Rita, while he works on the American highway and tries to read and understand the world beyond the village.",
        "从 1939 年元旦到战争结束：16 岁的泰格被安排娶了素未谋面的乌尔米拉，分到巴拉塔利亚的一块地，从此要学着做男人、做丈夫，也学着和邻居乔、丽塔相处；他一边给美国人修公路，一边学认字，想弄懂村子外面的世界。",
        ["Barataria"], ["巴拉塔利亚"], "https://www.goodreads.com/book/show/409015 ; https://www.ebsco.com/research-starters/history/brighter-sun-samuel-selvon"),
    b.S("tt-ys-1", "the-year-in-san-fernando", "tt-san-fernando", "The novel as a whole", "全书",
        "Francis, twelve, has never left Mayaro until he is sent to San Fernando to keep the old, embittered Mrs Chandles company so that he can earn money for school. Told in his own voice over the changing seasons of one year, it ends with the bus taking him back to Mayaro.",
        "12 岁的弗朗西斯从没离开过马亚罗，直到被送去圣费尔南多陪伴脾气乖戾的老钱德尔斯太太，好挣钱上学。小说用他自己的口吻，随一年四季的变换慢慢展开，最后是载他回马亚罗的巴士。",
        ["San Fernando"], ["圣费尔南多"], "https://www.encyclopedia.com/topic/Michael_Anthony.aspx ; https://journalhosting.ucalgary.ca/index.php/ariel/article/view/32071/26132"),
    b.S("tt-mb-1", "the-mermaid-of-black-conch", "tt-charlotteville", "The novel as a whole", "全书",
        "In 1976 David, a fisherman of Black Conch, is singing to himself in his boat, waiting for a catch, when a mermaid raises her head from the sea: Aycayia, a young woman cursed long ago by jealous wives to live in the water. Soon an American father and son haul her out of the sea during a fishing competition, and what follows shakes the whole island.",
        "1976 年，黑海螺岛的渔夫大卫在船上一边等鱼上钩一边自己唱着歌，一条美人鱼从海里抬起了头：她叫艾卡伊娅，很久以前被嫉妒的妻子们诅咒，只能活在水里。不久，一对美国父子在钓鱼比赛中把她从海里拖了上来，接下来发生的事震动了整座岛。",
        ["Black Conch"], ["黑海螺岛"], W + "The_Mermaid_of_Black_Conch ; https://www.newstatesman.com/culture/books/goldsmiths-prize/2020/11/monique-roffey-job-writer-think-and-be-independent"),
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

HEAD = "// Trinidad and Tobago, hand-written content (tools/content/batches/add_tt1.py, 2026-12-02).\n"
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
