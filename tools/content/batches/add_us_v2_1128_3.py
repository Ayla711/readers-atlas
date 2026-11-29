"""11-28: United States, rule-v2 re-check (tools/selection/us.md), batch 3: New England and upstate New York.
New books (all in copyright, scene notes, no quotation):
- The Handmaid's Tale (Margaret Atwood): the Widener Library, Harvard, which in the novel serves as the headquarters of
  Gilead's secret service; the action takes place in what was once the Harvard Square neighbourhood of Cambridge;
- A Separate Peace (John Knowles) and A Prayer for Owen Meany (John Irving): Phillips Exeter Academy, the prototype of Devon
  School and of Gravesend Academy (en.wikipedia "Phillips Exeter Academy", In popular culture); coordinates from Wikidata, as
  the Wikipedia article gives none;
- Charlotte's Web (E. B. White): the E. B. White farm in Brooklin, Maine, the inspiration for the book; the farm is private,
  so the photo shows another part of Brooklin.
Books already in the app that had no line, now given one (user 11-28: the house-only books on an A list get their story place
and a passage):
- Poems (Emily Dickinson, 1890, public domain): the prelude, "This is my letter to the world", verbatim from English
  Wikisource ("Poems (Dickinson)/Prelude", from the 1890 edition), at the existing Emily Dickinson Museum; the page prints
  the first word in small capitals (THIS), which is set here in ordinary case;
- Ironweed (William Kennedy): a scene note at a new place, St. Agnes Cemetery in Menands, where the novel opens;
- An American Tragedy (Theodore Dreiser, 1925, public domain in the US, but on neither Wikisource nor a reachable Gutenberg):
  a scene note, no quotation, at the existing Big Moose Lake.
Not taken from the selection after all: The Legend of Sleepy Hollow (the user decided 11-28 not to add it).
Held back for now: The Wapshot Chronicle (sources disagree on whether St. Botolphs is Quincy), The Human Stain (Athena College
is invented), Olive Kitteridge (Crosby, Maine is invented), The World According to Garp (no source places the Steering School).
Coordinates: coords/add_us_v2_1128_3.json.
Usage: python3 -I tools/content/batches/add_us_v2_1128_3.py <app_dir> tools/content/batches/coords/add_us_v2_1128_3.json <wikisource_dir>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
import wikisource as ws

APP, CO, WS = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
DATE = "2026-11-28"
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

def BK(id, title, zh, author, author_zh, year, aliases):
    return dict(id=id, title=title, title_zh=zh, title_orig=title, author=author, author_zh=author_zh, year=year, orig_lang="en",
                public_domain=False, source_url=None, author_orig=author, aliases=aliases)

def verse(title, first, n):
    t = ws.text(WS, title).split("\n")
    k = [i for i, l in enumerate(t) if l.strip() == first]; assert len(k) == 1, (title, first)
    out = [l.strip() for l in t[k[0]:k[0] + n]]
    assert all(out) and not any(re.fullmatch(r"\d+", l) for l in out), out
    return "\n".join(out)

DP = "Poems (Dickinson)/Prelude"
prelude = verse(DP, "THIS is my letter to the world,", 8)
assert prelude.startswith("THIS is ") and prelude.endswith("Judge tenderly of me!")
prelude = "This" + prelude[4:]   # small capitals of the printed first word, set in ordinary case

books = [
    BK("handmaids-tale", "The Handmaid's Tale", "使女的故事", "Margaret Atwood", "玛格丽特·阿特伍德", "1985",
       ["The Handmaid's Tale", "Offred", "Gilead", "Republic of Gilead", "Serena Joy", "Ofglen", "Mayday", "Atwood"]),
    BK("separate-peace", "A Separate Peace", "独自和平", "John Knowles", "约翰·诺尔斯", "1959",
       ["A Separate Peace", "Gene Forrester", "Phineas", "Finny", "Devon School", "Knowles"]),
    BK("owen-meany", "A Prayer for Owen Meany", "为欧文·米尼祈祷", "John Irving", "约翰·欧文", "1989",
       ["A Prayer for Owen Meany", "Owen Meany", "John Wheelwright", "Gravesend", "Gravesend Academy", "Irving"]),
    BK("charlottes-web", "Charlotte's Web", "夏洛的网", "E. B. White", "E. B. 怀特", "1952",
       ["Charlotte's Web", "Wilbur", "Charlotte A. Cavatica", "Fern Arable", "Templeton", "Zuckerman", "Some Pig"]),
]

places = [
    b.ORIG("us-widener-library", "Widener Library, Harvard University", "哈佛大学 · 怀德纳图书馆", *C("us-widener-library"),
        "Harvard's central library, in Harvard Yard, built by Eleanor Elkins Widener in memory of her son Harry, a Harvard graduate and book collector who died in the sinking of the Titanic in 1912; it holds some 3.5 million books. Margaret Atwood, who studied at Radcliffe and Harvard, spent much time here as a researcher. Her novel The Handmaid's Tale (1985) takes place in what was once the Harvard Square neighbourhood of Cambridge, and in it this library has become the headquarters of Gilead's secret service",
        "哈佛大学的主图书馆，在哈佛园里。它由埃莉诺·埃尔金斯·怀德纳为纪念儿子哈里而建；哈里是哈佛毕业生、藏书家，1912 年死于泰坦尼克号沉船。馆藏约三百五十万册。玛格丽特·阿特伍德在拉德克利夫学院和哈佛读过书，做研究时常泡在这里。她的《使女的故事》（1985）发生在昔日剑桥哈佛广场一带，书里这座图书馆成了基列国秘密警察的总部"),
    b.PROTO("us-phillips-exeter", "Phillips Exeter Academy, Exeter", "新罕布什尔 · 菲利普斯·埃克塞特学院", *C("us-phillips-exeter"),
        "The boarding school founded in 1781 in Exeter, New Hampshire, the sixth-oldest in the country. Several of its former students have written it into novels under an invented name that keeps its character: John Knowles's A Separate Peace (1959) calls it Devon School, where Gene and Finny jump from a tree into the river in the summer of 1942, and John Irving's A Prayer for Owen Meany (1989) calls it Gravesend Academy, in the invented town of Gravesend, New Hampshire",
        "新罕布什尔州埃克塞特的寄宿学校，1781 年创办，是美国第六古老的寄宿学校。好几位校友把它写进小说，换了校名，学校的样子却没变：约翰·诺尔斯的《独自和平》（1959）叫它德文学校，1942 年夏天，吉恩和菲尼就在这里从河边的大树上跳进河里；约翰·欧文的《为欧文·米尼祈祷》（1989）叫它格雷夫森德学院，在虚构的新罕布什尔小镇格雷夫森德"),
    b.PROTO("us-eb-white-house", "E. B. White's farm, Brooklin, Maine", "缅因州布鲁克林 · E. B. 怀特农场", *C("us-eb-white-house"),
        "The late-18th-century farmhouse and barn overlooking Allen's Cove on Blue Hill Bay that E. B. White bought as a summer home in 1933, made fit for living in all year in 1937, and lived in until his death there in 1985. The farm was the inspiration for Charlotte's Web (1952): the barn and its rope swing, a spider spinning in the barn, which White watched in October 1950, the routines of the farm animals and the Blue Hill Fair all went into the book, though the book never says where the Zuckerman farm is. At White's wish the farm and barn have been kept off limits to the public; the photo shows Center Harbor, elsewhere in Brooklin",
        "俯瞰蓝山湾艾伦湾的一座十八世纪末农舍和谷仓。E. B. 怀特 1933 年买下这里作夏天的住处，1937 年改造成能常年居住的房子，一直住到 1985 年在这里去世。这座农场就是《夏洛的网》（1952）的灵感来源：谷仓和里面的绳子秋千、1950 年 10 月怀特在谷仓里看到的那只结网的蜘蛛、农场上牲口的日常，还有蓝山集市，都写进了书里，只是书里从没说过朱克曼农场在哪儿。按怀特生前的意愿，农场和谷仓至今不对外开放；照片拍的是布鲁克林镇上另一处的中心港"),
    b.ORIG("us-st-agnes-cemetery", "St. Agnes Cemetery, Menands", "纽约州梅南兹 · 圣阿格尼丝公墓", *C("us-st-agnes-cemetery"),
        "A Catholic cemetery of 108 acres in Menands, just north of Albany, consecrated in 1867 and laid out in the manner of the rural cemetery movement. William Kennedy's Ironweed (1983) opens here: on Halloween 1938 Francis Phelan, hired for a day's gravedigging, rides up the cemetery's winding road in the back of a truck, past the graves of his parents and of his infant son Gerald",
        "梅南兹镇一座占地一百零八英亩的天主教公墓，就在奥尔巴尼北边，1867 年祝圣启用，按“乡村公墓运动”的样式布局。威廉·肯尼迪的《紫苑草》（1983）就从这里开场：1938 年万圣节，弗朗西斯·费伦被雇来挖一天坟，坐在卡车车斗里沿着公墓弯弯曲曲的路往上走，经过父母的墓，也经过他襁褓中死去的儿子杰拉德的墓"),
]

lines = [
    dict(id="dickinson-q1", book_id="dickinson-poems", place_ids=["us-amherst-dickinson-museum"], location="Poems (1890), prelude", location_zh="《诗集》（1890）卷首诗",
         text_en=prelude,
         highlight_en=["my letter to the world"],
         text_zh="这是我写给世界的信，\n它从不曾写信给我——\n是大自然讲述的简单消息，\n带着温柔的庄严。\n她的讯息已经托付\n给我看不见的手；\n为了爱她，亲爱的同胞，\n请温柔地评判我！",
         highlight_zh=["写给世界的信"], translation="original", status="draft", checked=f"English Wikisource, {DP}, {DATE}"),
    b.S("handmaid-s1", "handmaids-tale", "us-widener-library", "Throughout", "全书",
        "In the near future a theocratic coup overthrows the government of the United States and sets up the Republic of Gilead; the story takes place in what was once the Harvard Square neighbourhood of Cambridge, Massachusetts. Women may not read or own property. Offred, caught trying to escape to Canada with her husband and daughter, has her daughter taken from her and is made a Handmaid, assigned to bear a child for a Commander and his wife, Serena Joy; her name is made of “of” and her Commander's first name. In a red dress and white bonnet she walks to the shops with her partner Ofglen, who turns out to belong to the Mayday resistance. The Commander secretly invites her into his library to play Scrabble; Serena arranges for her to sleep with Nick, the driver. At the end a van comes for her, and she cannot tell whether the men are the secret police, the Eyes, or Mayday. Atwood studied at Harvard, and in the novel the Widener Library serves as the headquarters of Gilead's secret service.",
        "在不远的将来，一场神权政变推翻了美国政府，建立起基列共和国；故事发生在昔日马萨诸塞州剑桥的哈佛广场一带。女人不准读书，不准拥有财产。奥芙弗雷德带着丈夫和女儿逃往加拿大时被抓，女儿被夺走，她被罚做“使女”，派给一位大主教和他的妻子赛丽娜·乔伊生孩子；她的名字就是“of”加上大主教的名字拼成的。她穿着红裙、戴着白色的帽子，和搭档奥芙格伦一起去商店，后来才知道奥芙格伦属于地下抵抗组织“五月天”。大主教偷偷叫她到书房里玩拼字游戏；赛丽娜则安排她和司机尼克同房。最后一辆车来带她走，她分不清那些人是秘密警察“眼目”，还是“五月天”。阿特伍德在哈佛读过书，小说里，怀德纳图书馆成了基列国秘密警察的总部。",
        ["Harvard Square", "Widener Library"], ["哈佛广场", "怀德纳图书馆"],
        "https://en.wikipedia.org/wiki/The_Handmaid%27s_Tale; https://en.wikipedia.org/wiki/Widener_Library"),
    b.S("separatepeace-s1", "separate-peace", "us-phillips-exeter", "Throughout", "全书",
        "Fifteen years after graduating, Gene Forrester goes back to Devon School to look at two places he fears: a flight of marble stairs and a big tree by the river. In the “gypsy summer” of 1942, Gene, quiet and studious, rooms with Phineas, called Finny, a carefree natural athlete who invents the Super Suicide Society of the Summer Session, whose members jump from the tree into the Devon River. Gene's envy grows until, as the two stand on a limb together, he jounces it; Finny falls and shatters his leg. That winter, as the war draws the boys in, their classmate Brinker stages a mock trial that accuses Gene; Finny leaves, falls on the marble stairs and breaks the leg again. The two forgive each other, and the next day Finny dies during the operation to set the bone. Knowles drew Devon from his own school, Phillips Exeter Academy.",
        "毕业十五年后，吉恩·福雷斯特回到德文学校，去看两处让他害怕的地方：一段大理石楼梯，和河边的一棵大树。1942 年那个“吉卜赛之夏”，安静用功的吉恩和天生好动、无忧无虑的菲尼亚斯（菲尼）同住一屋；菲尼发起了“暑期学期超级自杀会”，入会的人要从那棵树上跳进德文河。吉恩的嫉妒越积越深，直到有一天两人一起站在树枝上，他晃了一下树枝，菲尼摔下来，腿摔得粉碎。那年冬天，战争把男孩们一个个卷进去；同学布林克搞了一场“审判”，指控吉恩。菲尼离开时在那段大理石楼梯上摔倒，腿再次骨折。两人终于彼此原谅，第二天菲尼却死在接骨手术中。诺尔斯笔下的德文学校，原型就是他的母校菲利普斯·埃克塞特学院。",
        ["Devon School"], ["德文学校"],
        "https://en.wikipedia.org/wiki/A_Separate_Peace; https://en.wikipedia.org/wiki/Phillips_Exeter_Academy"),
    b.S("owenmeany-s1", "owen-meany", "us-phillips-exeter", "Throughout", "全书",
        "John Wheelwright, now living in Toronto, remembers growing up in the 1950s and 1960s in the town of Gravesend, New Hampshire, with his best friend Owen Meany: a tiny boy with a strange, high voice who believes he is God's instrument. At a Little League game Owen hits a foul ball that kills John's mother. Playing in A Christmas Carol, Owen believes he has seen his own name and the date of his death on Scrooge's gravestone. The two go to Gravesend Academy together, where Owen writes a column as “The Voice” and the boys keep practising “The Shot”, John lifting Owen to dunk a basketball in under four seconds. Expelled after a feud with the headmaster, Owen goes through ROTC into the army. On the foretold date, at an airport in Arizona, the two use The Shot to get a grenade away from a group of Vietnamese children, and Owen is fatally wounded. Gravesend Academy is drawn from Phillips Exeter Academy, where Irving was a student.",
        "如今住在多伦多的约翰·惠尔赖特，回忆五六十年代在新罕布什尔小镇格雷夫森德和好友欧文·米尼一起长大的日子：欧文个子极小，嗓音尖细古怪，相信自己是“上帝的工具”。一场少年棒球赛上，欧文打出的界外球砸死了约翰的母亲。演《圣诞颂歌》时，欧文相信自己在斯克鲁奇的墓碑上看到了自己的名字和死期。两人一起进了格雷夫森德学院，欧文用“那个声音”的笔名给校报写专栏，两个男孩一遍遍练“那一投”：约翰把欧文举起来扣篮，要在四秒内完成。欧文因为和校长结怨被开除，后来经后备军官训练进了军队。到了预言的那一天，在亚利桑那的机场，两人用“那一投”把一颗手榴弹从一群越南孩子身边扔开，欧文受了致命伤。格雷夫森德学院取材于作者约翰·欧文读过书的菲利普斯·埃克塞特学院。",
        ["Gravesend Academy"], ["格雷夫森德学院"],
        "https://en.wikipedia.org/wiki/A_Prayer_for_Owen_Meany; https://en.wikipedia.org/wiki/Phillips_Exeter_Academy"),
    b.S("charlottesweb-s1", "charlottes-web", "us-eb-white-house", "Throughout", "全书",
        "Fern Arable begs her father to spare the runt of a new litter of pigs, and raises him as Wilbur. When he grows too big he is sold to her uncle, Homer Zuckerman, and goes to live in the barn on the Zuckerman farm, where a ram tells him he is being fattened to be killed. A barn spider, Charlotte, whose web hangs in the doorway above his pen, promises to save him. She weaves words into her web, “Some Pig”, “Terrific”, “Radiant” and “Humble”, and people crowd into the barn to see the miracle. At the fair Wilbur wins a prize that means Zuckerman will never kill him, but Charlotte, worn out from making her egg sac, is dying and cannot come home. Wilbur, with the help of the rat Templeton, carries the egg sac back to the barn, and three of her children stay with him. White called the book a story of the barn: the barn of his own farm in Brooklin.",
        "弗恩·阿拉布尔求父亲饶了一窝新生小猪里最瘦小的那只，把它养大，取名威尔伯。威尔伯长大了，被卖给弗恩的舅舅霍默·朱克曼，住进朱克曼农场的谷仓，在那里听一只公羊说，自己被养肥了是要宰掉的。网结在猪圈上方门口的谷仓蜘蛛夏洛答应救它。她在网上织出字来：“好猪”“了不起”“光彩照人”“谦卑”，人们挤进谷仓看这桩奇迹。在集市上，威尔伯得了奖，朱克曼从此再也不会杀它；可夏洛为了织卵袋耗尽了力气，快要死了，不能回家。威尔伯靠老鼠坦普尔顿帮忙，把卵袋带回谷仓，她的孩子里有三只留下来陪着它。怀特说这是“一个谷仓的故事”，那个谷仓就在他自己在布鲁克林的农场上。",
        ["Zuckerman farm", "barn"], ["朱克曼农场", "谷仓"],
        "https://en.wikipedia.org/wiki/Charlotte%27s_Web; https://en.wikipedia.org/wiki/E._B._White_House; https://www.maine.gov/sos/maineatlas/explore-the-atlas/eb-white; https://www.npr.org/transcripts/162735079"),
    b.S("ironweed-s1", "ironweed", "us-st-agnes-cemetery", "Chapter 1, opening", "第一章开头",
        "Albany during the Great Depression, over Halloween, All Saints' Day and All Souls' Day of 1938. Francis Phelan, once a major-league ballplayer and now a bum, is back in his home town for the first time in twenty-two years; he left his family after he dropped his infant son Gerald, who died. The novel opens with Francis riding up the winding road of St. Agnes Cemetery in the back of a truck, hired for a day's gravedigging because he cannot pay his lawyer's small fee, while the dead in their graves, his parents among them, watch him pass. For the first time he stands at Gerald's grave and talks to him. Over the following days he wanders the city, seeing and speaking to the dead of his troubled past.",
        "大萧条时期的奥尔巴尼，1938 年的万圣节前夜、诸圣节和万灵节。弗朗西斯·费伦当年是大联盟的棒球手，如今是个流浪汉，离家二十二年后头一回回到故乡；当年他失手摔了襁褓中的儿子杰拉德，孩子死了，他便抛下了家。小说开场，弗朗西斯坐在卡车车斗里，沿着圣阿格尼丝公墓弯弯曲曲的路往上走：他付不起律师那点费用，只好来公墓挖一天坟抵账，而墓里的死者，包括他的父母，都看着他经过。他第一次站到杰拉德的墓前，对儿子说话。此后几天他在城里游荡，一路看见那些从他不堪的过去里走出来的死者，也同他们说话。",
        ["St. Agnes Cemetery"], ["圣阿格尼丝公墓"],
        "https://en.wikipedia.org/wiki/Ironweed_(novel); https://muse.jhu.edu/article/366321; https://www.supersummary.com/ironweed/chapters-1-2/; https://lsupress.org/?p=16232; https://mbird.com/addiction/sometimes-the-scariest-ghosts-are-our-own/; https://www.edrants.com/?p=17743"),
    b.S("americantragedy-s1", "american-tragedy", "us-big-moose-lake", "Book Two", "第二部",
        "Clyde Griffiths, raised by poor, devout parents in their street mission work, comes east to his rich uncle's shirt-collar factory in Lycurgus, New York, a fictional city. He begins a secret affair with Roberta, who works under him, while he courts the wealthy Sondra. When Roberta becomes pregnant and insists that he marry her, Clyde, who has read a newspaper report of a boating accident, plans to drown her. He takes her out in a canoe on Big Bittern Lake in the Adirondacks and rows to a secluded bay, then freezes. When she moves toward him he strikes her in the face with his camera, unintentionally, and the boat capsizes; Roberta, who cannot swim, drowns, and Clyde, unwilling to save her, swims to shore. He is convicted and dies in the electric chair. Dreiser based the story on the 1906 death of Grace Brown on Big Moose Lake, which the novel calls Big Bittern Lake.",
        "克莱德·格里菲思由贫穷而虔诚的父母带大，从小跟着他们上街传教。他来到东部，在富有的伯父设在纽约州虚构城市莱克格斯的衬衫领子厂做事，一边偷偷和手下的女工罗伯塔相好，一边追求富家女桑德拉。罗伯塔怀了孕，坚持要他娶她；克莱德在报上读到一则划船出事的新闻，便打算把她淹死。他带她在阿迪朗达克山区的大苦水湖上划独木舟，划到一处僻静的湖湾，却又下不了手。她向他凑过来时，他无意间用相机打中了她的脸，船翻了；不会游泳的罗伯塔淹死了，克莱德没有去救，自己游上了岸。他被判有罪，死在电椅上。德莱塞取材于 1906 年格雷丝·布朗死在大穆斯湖的真实案件，小说里把这片湖叫作大苦水湖。",
        ["Big Bittern Lake", "Big Moose Lake"], ["大苦水湖", "大穆斯湖"],
        "https://en.wikipedia.org/wiki/An_American_Tragedy"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books and {"dickinson-poems", "ironweed", "american-tragedy"} <= all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert {"us-amherst-dickinson-museum", "us-big-moose-lake"} <= all_places
assert not {l["id"] for l in lines} & all_lines
if __name__ == "__main__":
    note = "11-28 US rule-v2 re-check, batch 3: New England and upstate New York (add_us_v2_1128_3.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
