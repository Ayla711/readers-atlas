"""12-03: Thailand (tools/selection/th.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and said on 12-03 that fewer is fine where few qualify). A1 is the Thailand
Research Fund's 100 good books Thais should read (Witayakorn Chiangkul and ten researchers, 1997-98; Thai books of
1868-1976, not ranked). Only one book qualifies: Kampoon Boontawee's A Child of the Northeast (the A1 list, and the
S.E.A. Write Award of 1979, counted here as Thailand's highest literary award). On 12-03 the reader decided to take four
more as exceptions: Kukrit Pramoj's Four Reigns (A1 list only), Alex Garland's The Beach, John Burdett's Bangkok 8 and
Michel Houellebecq's Platform (Goodreads only). All given as scene notes. Places, with the reason for each:
- Sai Mun, Yasothon (pilgrimage): Kampoon's birthplace; the novel's village is unnamed.
- Grand Palace: Phloi's royal court in Four Reigns.  - Khaosan Road: the opening of The Beach.
- Bangkok: Sonchai's city in Bangkok 8.  - Pattaya: Platform.
The map (data/th/geo.js) is Natural Earth admin-1 (76 provinces and Bangkok), which matches Thailand's outline in the
China view.
Usage: python3 -I tools/content/batches/add_th1.py <app_dir> tools/content/batches/coords/add_th1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "th", DATE)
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
    BK("luk-isan", "A Child of the Northeast", "东北之子", "ลูกอีสาน", "Kampoon Boontawee", "坎蓬·汶塔威", "1976", "th", False, ["Luk Isan", "Koon", "Son of the Northeast"]),
    BK("four-reigns", "Four Reigns", "四朝代", "สี่แผ่นดิน", "Kukrit Pramoj", "克立·巴莫", "1953", "th", False, ["Si Phaendin", "Phloi"]),
    BK("the-beach-garland", "The Beach", "海滩", None, "Alex Garland", "亚历克斯·加兰", "1996", "en", False, ["Richard", "Daffy Duck"]),
    BK("bangkok-8", "Bangkok 8", "曼谷八号", None, "John Burdett", "约翰·伯德特", "2003", "en", False, ["Sonchai Jitpleecheep"]),
    BK("platform-houellebecq", "Platform", "站台", "Plateforme", "Michel Houellebecq", "米歇尔·韦勒贝克", "2001", "fr", False, ["Plateforme", "Valérie"]),
]
OLD = []

places = [
    b.PIL("th-sai-mun", "Sai Mun, Yasothon: Kampoon Boontawee's village", "益梭通府赛门：坎蓬·汶塔威的家乡", *C("th-sai-mun"),
        "District in Yasothon province in Isan, the dry north-east of Thailand. Kampoon Boontawee was born here in 1928 as Koon, in the village of Ban Sai Mun, then part of Ubon Ratchathani province. His semi-autobiographical novel A Child of the Northeast (1976), on the Thailand Research Fund's list of 100 good books Thais should read and in 1979 the first Thai winner of the S.E.A. Write Award, tells of a boy named Koon growing up in a drought-stricken Isan village in the 1930s. Kampoon was named a National Artist in literature in 2001. The novel never names the village, so the pin is the district where he was born. The photo shows the Buddha park at Wat Phu Sung in Yasothon province",
        "伊森（泰国干旱的东北部）益梭通府的一个县。坎蓬·汶塔威 1928 年生在这里的赛门村，原名坤，当时还属乌汶府。他带自传色彩的小说《东北之子》（1976）进了泰国研究基金会的“泰国人应读的 100 本好书”，1979 年成为第一部获东盟文学奖（S.E.A. Write）的泰国作品，写一个叫坤的男孩 20 世纪 30 年代在伊森一个大旱的村子里长大。坎蓬 2001 年被授予国家艺术家（文学）称号。小说没有写出村子的名字，所以图钉标在他出生的县。照片是益梭通府普松寺的佛教公园",
        ["luk-isan"]),
    b.ORIG("th-grand-palace", "Grand Palace, Bangkok", "曼谷大王宫", *C("th-grand-palace"),
        "Royal palace on the east bank of the Chao Phraya in Bangkok. Kukrit Pramoj's Four Reigns, serialised in his newspaper Siam Rath in 1951-52 and published as a book in 1953, is on the Thailand Research Fund's list of 100 good books Thais should read and is called by the Encyclopaedia Britannica probably the best-selling Thai novel of all time. Its heroine, Phloi, a girl from a noble family, is brought to live in the royal court as an attendant to one of King Chulalongkorn's princesses, and lives on through the reigns of four kings, from Rama V to Rama VIII (1868-1946), past the end of absolute monarchy in 1932. Kukrit was later prime minister of Thailand (1975-76). The photo shows the Chakri Maha Prasat Throne Hall. The pin is the palace",
        "曼谷湄南河东岸的王宫。克立·巴莫的《四朝代》1951—52 年在他自己办的《沙炎叻报》上连载，1953 年出书，进了泰国研究基金会的“泰国人应读的 100 本好书”，大英百科说它大概是泰国史上最畅销的小说。女主人公帕洛伊出身贵族，被送进王宫，在朱拉隆功国王的一位公主身边当侍女，一路经历了拉玛五世到拉玛八世四个王朝（1868—1946），也经历了 1932 年君主专制的终结。克立后来当过泰国总理（1975—76）。照片是节基宫。图钉标在王宫"),
    b.ORIG("th-khao-san", "Khaosan Road, Bangkok", "曼谷考山路", *C("th-khao-san"),
        "Street in the old quarter of Bangkok that became the backpackers' crossroads of Southeast Asia. Alex Garland's first novel, The Beach (1996), opens here: its first seven chapters take place on Khaosan Road, where on his first night the young English backpacker Richard meets a Scot who calls himself Daffy Duck, who kills himself and leaves him a hand-drawn map to a hidden beach on an island in the Gulf of Thailand. The novel added to the street's fame. The photo shows the street. The pin is the street",
        "曼谷老城区的一条街，后来成了东南亚背包客的十字路口。亚历克斯·加兰的第一部小说《海滩》（1996）就从这里开始：前七章都发生在考山路，年轻的英国背包客理查德到的第一晚，遇到一个自称“达菲鸭”的苏格兰人，那人自杀了，给他留下一张手绘地图，指向泰国湾某座岛上一片隐秘的海滩。这部小说让这条街更出名了。照片是这条街。图钉标在街上"),
    b.ORIG("th-bangkok", "Bangkok", "曼谷", *C("th-bangkok"),
        "Capital of Thailand. John Burdett's Bangkok 8 (2003) is the first of six crime novels about Sonchai Jitpleecheep, a devout Buddhist detective of the city's District 8 police, half Thai and half Western, who spent much of his childhood in Europe and the United States; the series runs through the city's sex industry and red-light districts. The photo shows the skyline along the Chao Phraya. The pin is the city",
        "泰国首都。约翰·伯德特的《曼谷八号》（2003）是六部推理小说里的第一部，主人公颂差·吉普利奇是曼谷第八警区的警探，虔诚的佛教徒，泰国和西方混血，童年大多在欧洲和美国度过；这套书一路写到曼谷的色情业和红灯区。照片是湄南河沿岸的城市天际线。图钉标在城里"),
    b.ORIG("th-pattaya", "Pattaya", "芭提雅", *C("th-pattaya"),
        "Seaside resort city on the eastern shore of the Gulf of Thailand. Michel Houellebecq's Platform (2001), whose publisher describes it as running from Paris to Pattaya Beach, follows Michel Renault, a Parisian civil servant who goes on a package tour of Thailand after his father's death and meets Valérie, a travel agent; together they set up sex-tourism holidays, and the novel ends in a terrorist attack that kills her, often compared with the Bali bombings of the following year. The photo shows Pattaya from the pier. The pin is the city",
        "泰国湾东岸的海滨度假城市。米歇尔·韦勒贝克的《站台》（2001），出版社的介绍说它从巴黎一路写到芭提雅海滩：巴黎公务员米歇尔·雷诺在父亲死后参加了一个泰国跟团游，认识了旅行社的瓦莱丽；两人合伙办起了性旅游度假，小说以一场夺走她性命的恐怖袭击收尾，常被拿来和第二年的巴厘岛爆炸案相比。照片是从码头望见的芭提雅。图钉标在城里"),
]

lines = [
    b.S("th-li-1", "luk-isan", "th-sai-mun", "The novel as a whole", "全书",
        "Koon is eight, a child of a poor family in an Isan village in the 1930s, in years of drought when the ponds have dried up and neighbours are leaving to find land with water. His parents decide to stay. When hunger comes close, the family sets out by ox-cart for the Chi River to catch and preserve fish, and brings back enough to trade for rice; along the way Koon learns how the people of Isan live from the land, among Thai, Chinese and Vietnamese neighbours.",
        "坤八岁，是 20 世纪 30 年代伊森一个村子里穷人家的孩子。那几年大旱，池塘干了，邻居们纷纷搬走去找有水的地方，他的父母却决定留下。饥饿逼近时，一家人赶着牛车去奇河捕鱼、腌鱼，带回来的鱼足够换米；一路上，坤在泰族、华人和越南人邻居中间，学会了伊森人怎样靠土地过活。",
        ["Isan village"], ["伊森"], "https://www.librarything.com/work/2998756 ; https://hdl.handle.net/1959.11/21136 ; https://so03.tci-thaijo.org/index.php/JHUMANS/article/view/281786 ; https://th.wikipedia.org/wiki/%E0%B8%84%E0%B8%B3%E0%B8%9E%E0%B8%B9%E0%B8%99_%E0%B8%9A%E0%B8%B8%E0%B8%8D%E0%B8%97%E0%B8%A7%E0%B8%B5"),
    b.S("th-fr-1", "four-reigns", "th-grand-palace", "The novel as a whole", "全书",
        "Phloi, a girl from a noble family, is brought as a child to live in the royal court, in the household of one of King Chulalongkorn's princesses, and grows up inside the palace walls among its etiquette and ceremonies. Over four reigns she marries, raises her children and watches Siam change around her, from the old court world to the revolution of 1932 that ends absolute monarchy and the war that follows, until her death in 1946.",
        "出身贵族的帕洛伊小时候被送进王宫，住在朱拉隆功国王一位公主的宫中，在宫墙里的礼仪和典礼中长大。四个王朝过去，她嫁人、养大孩子，看着暹罗在身边变化：从旧日的宫廷世界，到 1932 年终结君主专制的革命，再到随后的战争，直到她 1946 年去世。",
        ["royal court"], ["王宫"], "https://en.wikipedia.org/wiki/Four_Reigns ; https://en.wikipedia.org/wiki/Kukrit_Pramoj ; https://www.librarything.com/work/282414"),
    b.S("th-be-1", "the-beach-garland", "th-khao-san", "Khaosan Road; the island", "考山路；岛上",
        "On his first night on Khaosan Road, in a cheap guesthouse, Richard meets a Scot calling himself Daffy Duck, who leaves a map taped to his door and kills himself. With a French couple, Étienne and Françoise, Richard follows the map by way of Ko Samui to a hidden lagoon, where some thirty travellers live a self-sufficient life next to a cannabis field guarded by armed farmers, until the paradise falls apart.",
        "在考山路一家廉价旅馆的第一晚，理查德遇到一个自称“达菲鸭”的苏格兰人，那人把一张地图贴在他门上，随后自杀了。理查德和一对法国情侣艾蒂安、弗朗索瓦丝按图出发，经苏梅岛找到一处隐秘的泻湖，那里三十来个旅人过着自给自足的日子，旁边就是有武装农民看守的大麻田，直到这片天堂分崩离析。",
        ["Khaosan Road"], ["考山路"], "https://en.wikipedia.org/wiki/The_Beach_(novel) ; https://edition.cnn.com/travel/article/bangkok-khao-san-road-evolution ; https://blackwells.co.uk/bookshop/product/The-Beach-by-Alex-Garland/9780141801278"),
    b.S("th-b8-1", "bangkok-8", "th-bangkok", "The novel as a whole", "全书",
        "The first case of Sonchai Jitpleecheep, a half-Thai Buddhist detective who can meditate even in a Bangkok traffic jam, begins with the death of an American, killed when a container of cobras is released into his car and he is prevented from escaping. The series that follows moves through Thailand's sex industry and the red-light districts of Bangkok.",
        "颂差·吉普利奇是个泰国混血的佛教徒警探，在曼谷大堵车里也能打坐。他的第一个案子始于一个美国人之死：一整箱眼镜蛇被放进他的车里，他被困在车中逃不出来。此后这套书一路写到泰国的色情业和曼谷的红灯区。",
        ["Bangkok"], ["曼谷"], "https://en.wikipedia.org/wiki/John_Burdett"),
    b.S("th-pf-1", "platform-houellebecq", "th-pattaya", "The novel as a whole", "全书",
        "Michel Renault, a misanthropic Parisian civil servant, spends his inheritance on a group holiday in Thailand and meets Valérie, a travel agent on the same package. Back in France they persuade her boss at the hotel and resort group she works for to launch holiday clubs aimed at sex tourists, with Thailand as the first destination; on a return trip gunmen and a bomb attack the club, Valérie is killed, and Michel goes back to Thailand to die.",
        "厌世的巴黎公务员米歇尔·雷诺用遗产参加了一个泰国跟团游，认识了同团的旅行社职员瓦莱丽。回到法国，他们说服她所在的酒店度假集团的老板，开办面向性游客的度假俱乐部，第一站选在泰国；再去泰国时，持枪的人和一颗炸弹袭击了俱乐部，瓦莱丽遇难，米歇尔回到泰国等死。",
        ["Thailand"], ["泰国"], "https://en.wikipedia.org/wiki/Platform_(novel) ; https://kirkusreviews.com/book-reviews/michel-houellebecq/platform/print ; https://publishersweekly.com/9780375414626"),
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

HEAD = "// Thailand, hand-written content (tools/content/batches/add_th1.py, 2026-12-03).\n"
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
