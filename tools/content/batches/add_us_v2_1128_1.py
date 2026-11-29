"""11-28: United States, rule-v2 re-check (tools/selection/us.md), batch 1: Manhattan and Brooklyn.
New books (all in copyright, scene notes, no quotation):
- The Catcher in the Rye (J. D. Salinger): the Central Park Carousel, where Holden watches Phoebe ride at the end; the carousel
  Salinger wrote about burned in 1950 and the present one took its place in 1951;
- Winter's Tale (Mark Helprin): Grand Central Terminal, where Peter Lake has his hideout in the ceiling;
- Ragtime (E. L. Doctorow): the Morgan Library, which Coalhouse Walker seizes and wires with dynamite;
- Underworld (Don DeLillo): the site of the Polo Grounds, where the prologue's game of 3 October 1951 is played;
- The Autobiography of Malcolm X (Malcolm X with Alex Haley): the Audubon Ballroom, where Malcolm X was shot in February 1965.
Books already in the app that were shown only at a place's book list, now given a line (user 11-28: the house-only books on an
A list get their story place and a passage):
- The House of Mirth (Edith Wharton, 1905, public domain): Grand Central, the opening of the novel, verbatim from English
  Wikisource ("The House of Mirth/Book 1/Chapter 1"); the page prints the first word in capitals (SELDEN), so the passage starts
  with the second sentence;
- Leaves of Grass (Walt Whitman): "Crossing Brooklyn Ferry", section 1, verbatim from English Wikisource ("Leaves of Grass
  (1882)/Crossing Brooklyn Ferry"), at the existing Fulton Ferry Landing;
- Go Tell It on the Mountain (James Baldwin): a scene note at the existing Harlem place;
- Another Country (James Baldwin): a scene note at the existing Washington Square Park place.
Coordinates: coords/add_us_v2_1128_1.json (en.wikipedia).
Usage: python3 -I tools/content/batches/add_us_v2_1128_1.py <app_dir> tools/content/batches/coords/add_us_v2_1128_1.json <wikisource_dir>"""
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

HOM = "The House of Mirth/Book 1/Chapter 1"
CBF = "Leaves of Grass (1882)/Crossing Brooklyn Ferry"
def part(title, start, end):
    """from `start` to the end of `end`, inside one line of the page"""
    t = ws.text(WS, title)
    i = t.find(start); assert i >= 0, (title, start)
    assert t.find(start, i + 1) < 0, (title, start, "not unique")
    j = t.find(end, i); assert j >= 0, (title, start, end)
    s = t[i:j + len(end)]
    assert "\n" not in s and "  " not in s and "\xa0" not in s and "[" not in s, (title, start)
    return s
def verse(title, first, n):
    t = ws.text(WS, title).split("\n")
    k = [i for i, l in enumerate(t) if l.strip() == first]; assert len(k) == 1, (title, first)
    out = [l.strip() for l in t[k[0]:k[0] + n]]
    assert all(out) and not any(re.fullmatch(r"\d+", l) for l in out), out
    return "\n".join(out)

books = [
    BK("catcher-in-the-rye", "The Catcher in the Rye", "麦田里的守望者", "J. D. Salinger", "J. D. 塞林格", "1951",
       ["The Catcher in the Rye", "Holden Caulfield", "Phoebe Caulfield", "Pencey Prep", "Salinger"]),
    BK("winters-tale-helprin", "Winter's Tale", "冬日奇缘", "Mark Helprin", "马克·赫尔普林", "1983",
       ["Winter's Tale", "A New York Winter's Tale", "Peter Lake", "Beverly Penn", "Athansor", "Pearly Soames", "Helprin"]),
    BK("ragtime", "Ragtime", "拉格泰姆时代", "E. L. Doctorow", "E. L. 多克托罗", "1975",
       ["Ragtime", "Coalhouse Walker", "Tateh", "Mother's Younger Brother", "Doctorow"]),
    BK("underworld-delillo", "Underworld", "地下世界", "Don DeLillo", "唐·德里罗", "1997",
       ["Underworld", "Pafko at the Wall", "Nick Shay", "Cotter Martin", "Klara Sax", "DeLillo"]),
    BK("autobiography-malcolm-x", "The Autobiography of Malcolm X", "马尔科姆·X自传", "Malcolm X", "马尔科姆·X", "1965",
       ["The Autobiography of Malcolm X", "Malcolm X", "Malcolm Little", "El-Hajj Malik El-Shabazz", "Alex Haley"]),
]

places = [
    b.ORIG("us-grand-central", "Grand Central Terminal, Manhattan", "曼哈顿 · 中央车站", *C("us-grand-central"),
        "The Beaux-Arts rail terminal on 42nd Street, opened in 1913, whose Main Concourse is roofed with a painted sky of constellations. Edith Wharton's The House of Mirth (1905) opens in the earlier Grand Central, with Lawrence Selden catching sight of Lily Bart in the afternoon rush; Salinger's Holden Caulfield spends a night there, and in Mark Helprin's Winter's Tale (1983) the burglar Peter Lake has his hideout up in the ceiling",
        "42 街上的布杂风格铁路总站，1913 年启用，主大厅的穹顶画着一片星座天空。伊迪丝·华顿的《欢乐之家》（1905）就从更早的那座中央车站开场：劳伦斯·塞尔登在午后的人潮里一眼看见了莉莉·巴特；塞林格笔下的霍尔顿·考尔菲德在这里熬过一夜；马克·赫尔普林的《冬日奇缘》（1983）里，窃贼彼得·莱克的藏身处就在大厅的天花板里"),
    b.ORIG("us-central-park-carousel", "Central Park Carousel", "中央公园旋转木马", *C("us-central-park-carousel"),
        "The wooden carousel near East 65th Street in the south of Central Park. The Catcher in the Rye (1951) ends here: Holden Caulfield buys his little sister Phoebe a ticket and watches her go round in the rain. The carousel Salinger wrote about, with its brass ring for riders to grab, burned down in 1950; the present one, carved in 1908 for a Coney Island trolley terminal, was moved here in 1951, without the ring",
        "中央公园南部、东 65 街附近的木雕旋转木马。《麦田里的守望者》（1951）在这里结尾：霍尔顿·考尔菲德给妹妹菲比买了票，在雨里看着她一圈圈转。塞林格写的那座旋转木马有供骑手伸手去够的铜环，1950 年烧毁了；现在这座是 1908 年为科尼岛的电车总站雕制的，1951 年搬来，没有再装铜环"),
    b.ORIG("us-morgan-library", "The Morgan Library & Museum, Manhattan", "曼哈顿 · 摩根图书馆与博物馆", *C("us-morgan-library"),
        "J. P. Morgan's private library on Madison Avenue, built in 1902–1906 to hold his collection of manuscripts and rare books, and a public institution since 1924. In E. L. Doctorow's Ragtime (1975), the ragtime pianist Coalhouse Walker and his young followers seize the library, wire it with dynamite and hold its treasures hostage; Doctorow used it as a symbol of the wealthy",
        "J. P. 摩根在麦迪逊大道上的私人图书馆，1902 至 1906 年为收藏他的手稿和珍本而建，1924 年起成为公共机构。E. L. 多克托罗的《拉格泰姆时代》（1975）里，拉格泰姆钢琴手科尔豪斯·沃克带着一帮年轻追随者占领了这座图书馆，埋上炸药，拿馆里的珍宝作人质；多克托罗用它来代表富人的世界"),
    b.ORIG("us-polo-grounds", "Site of the Polo Grounds, Manhattan", "曼哈顿 · 马球场体育场旧址", *C("us-polo-grounds"),
        "The ballpark in Coogan's Hollow in Upper Manhattan, home of the New York Giants, where Bobby Thomson's home run of 3 October 1951, the Shot Heard 'Round the World, won the pennant over the Brooklyn Dodgers. Don DeLillo's Underworld (1997) opens with that game. After the Mets moved to Shea Stadium in 1964 the Polo Grounds was demolished; the Polo Grounds Towers housing now stands on the site",
        "曼哈顿北部库根谷里的棒球场，纽约巨人队的主场。1951 年 10 月 3 日，鲍比·汤姆森在这里打出“传遍世界的一击”本垒打，替巨人队从布鲁克林道奇队手里夺下联盟锦标。唐·德里罗的《地下世界》（1997）就从这场比赛开场。1964 年大都会队搬去谢伊体育场后，马球场被拆除，原址上建起了马球场大楼公共住宅"),
    b.ORIG("us-audubon-ballroom", "Audubon Ballroom, Washington Heights", "华盛顿高地 · 奥杜邦舞厅", *C("us-audubon-ballroom"),
        "The theatre and ballroom of 1912 at Broadway and West 165th Street, where Malcolm X's Organization of Afro-American Unity held its weekly meetings, and where he was shot dead while speaking on 21 February 1965; Alex Haley's epilogue to The Autobiography of Malcolm X tells of his last days. Two-thirds of the facade were kept when the building was largely demolished in the 1990s, and since 2005 the Malcolm X and Dr. Betty Shabazz Memorial and Educational Center has been in its lobby",
        "百老汇大道与西 165 街路口一座 1912 年的剧院兼舞厅。马尔科姆·X 创立的非裔美国人团结组织每周在这里开会，1965 年 2 月 21 日他正在台上讲话时被枪杀；《马尔科姆·X自传》的后记由亚历克斯·黑利执笔，讲的就是他最后的日子。上世纪九十年代建筑大部分被拆，保留了三分之二的立面；2005 年起，马尔科姆·X 与贝蒂·沙巴兹博士纪念教育中心设在它的门厅里"),
]

lines = [
    dict(id="mirth-q1", book_id="house-of-mirth", place_ids=["us-grand-central"], location="Book I, Chapter I, opening", location_zh="第一部第一章开头",
         text_en="\n".join([
             part(HOM, "In the afternoon rush of the Grand Central Station", "the sight of Miss Lily Bart."),
             part(HOM, "It was a Monday in early September,", "the mask of a very definite purpose.")]),
         highlight_en=["Grand Central Station", "Lily Bart"],
         text_zh="在中央车站午后的人潮里，他的眼睛因为看见莉莉·巴特小姐而为之一亮。\n那是九月初的一个星期一，他匆匆到乡下去了一趟，正赶回城里上班；可是巴特小姐在这个季节进城做什么呢？要是她看上去是在赶火车，他也许会推断，自己正撞见她在两座乡间别墅之间转场——纽波特的社交季一结束，那些别墅就争着请她去做客；可她那副漫无目的的样子让他困惑。她站在人群之外，任人流从她身边涌向站台或街上，脸上带着犹豫不决的神情；照他猜想，这神情也许正掩饰着一个十分明确的目的。",
         highlight_zh=["中央车站", "莉莉·巴特"], translation="original", status="draft", checked=f"English Wikisource, {HOM}, {DATE}"),
    dict(id="leaves-q-cbf1", book_id="leaves-of-grass", place_ids=["us-fulton-ferry"], location="“Crossing Brooklyn Ferry”, section 1", location_zh="《过布鲁克林渡口》第 1 节",
         text_en=verse(CBF, "Flood-tide below me! I see you face to face!", 5),
         highlight_en=["Flood-tide", "ferry-boats"],
         text_zh="涨潮就在我脚下！我与你面对面！\n西天的云——太阳还有半小时高——我也与你们面对面。\n穿着寻常衣裳的男男女女，你们在我眼里多么新奇！\n渡船上成百上千横渡回家的人，在我眼里比你们想的还要新奇，\n而你们，多年以后将从此岸渡到彼岸的人，对我来说更重要，在我的冥想里占的分量，比你们想的还要多。",
         highlight_zh=["涨潮", "渡船"], translation="original", status="draft", checked=f"English Wikisource, {CBF}, {DATE}"),
    b.S("catcher-s1", "catcher-in-the-rye", "us-central-park-carousel", "Chapters 1–26, ending at the carousel", "第 1–26 章，结尾在旋转木马",
        "Holden Caulfield looks back on a long weekend shortly before Christmas. Expelled from Pencey Prep, a boarding school in Pennsylvania, he takes the train to New York and, rather than go home, drifts around the city for a few days: a hotel, nightclubs, a date, a long night in Grand Central. He slips into his family's apartment to see his little sister Phoebe and tells her the one thing he would like to be: the catcher in the rye, catching children before they run off a cliff, a fantasy built on mishearing Burns's poem. He decides to run away, but when Phoebe insists on coming with him he takes her through Central Park to the zoo and buys her a ticket for the carousel. It starts to rain, and watching her ride round and round makes him suddenly happy. The carousel Salinger knew, with its brass ring for riders to reach for, burned down in 1950; the present one replaced it in 1951.",
        "霍尔顿·考尔菲德回忆圣诞节前不久的一个长周末。他被宾夕法尼亚的寄宿学校潘西预科开除，坐火车到了纽约，却不回家，在城里游荡了几天：住旅馆，泡夜总会，约会，在中央车站熬过漫长的一夜。他溜回家里的公寓去看妹妹菲比，告诉她自己唯一想做的事：做麦田里的守望者，在孩子们跑向悬崖的时候把他们抓住——这个念头来自他听错了的彭斯的诗。他决定出走，可菲比坚持要跟他一起走，他便带她穿过中央公园去动物园，给她买了一张旋转木马的票。下起雨来，看着她一圈又一圈地转，他忽然觉得很快乐。塞林格知道的那座有铜环可够的旋转木马 1950 年烧毁了，现在这座是 1951 年换上的。",
        ["carousel", "Central Park"], ["旋转木马", "中央公园"],
        "https://en.wikipedia.org/wiki/The_Catcher_in_the_Rye; https://en.wikipedia.org/wiki/Central_Park_Carousel"),
    b.S("winterstale-s1", "winters-tale-helprin", "us-grand-central", "Part I, “The City”, and throughout", "第一部《城市》，及全书",
        "A mythic New York at the turn of the twentieth century. Turned away at Ellis Island, a consumptive immigrant couple set their baby son adrift in New York Harbor in a model ship; Peter Lake is found in the reeds and raised by the Baymen of the Bayonne Marsh, then sent to Manhattan, where he becomes a mechanic and a burglar and the mortal enemy of Pearly Soames, leader of the Short Tails gang. Cornered one winter morning, he is rescued by a white horse, Athansor, and his hideout is up in the ceiling of Grand Central, under its painted stars. Breaking into a mansion on the Upper West Side that he believes empty, he finds the daughter of the house at home: Beverly Penn, daughter of the newspaper owner Isaac Penn, who is dying of consumption. His love for her drives a story that runs on across the century.",
        "一个神话般的世纪之交的纽约。一对患肺病的移民夫妇在埃利斯岛被拒入境，把襁褓中的儿子放进一只船模，任他漂进纽约港。彼得·莱克在芦苇丛里被人发现，由巴约讷沼泽的“湾人”养大，成年后被送到曼哈顿，当了机械工，又当了窃贼，成了短尾帮头目珀利·索姆斯的死对头。一个冬天的清晨他被逼到绝路，一匹白马阿坦瑟救了他；他的藏身处就在中央车站的天花板里，头顶是画上去的星空。他闯进上西区一座以为没人的宅子行窃，却撞见了在家的女儿：报业老板艾萨克·佩恩的女儿贝芙莉·佩恩，她得了肺病，将不久于人世。他对她的爱推动着一个横跨整个世纪的故事。",
        ["Grand Central"], ["中央车站"],
        "https://en.wikipedia.org/wiki/Winter%27s_Tale_(novel); https://kirkusreviews.com/book-reviews/mark-helprin/winters-tale-2/print; https://www.pluggedin.com/book-reviews/winters-tale/; https://www.barnesandnoble.com/w/winters-tale-mark-helprin/1100157295"),
    b.S("ragtime-s1", "ragtime", "us-morgan-library", "Throughout", "全书",
        "New Rochelle and New York before the First World War, where an invented family, known only as Father, Mother, Mother's Younger Brother, Grandfather and the little boy, crosses paths with real people such as Robert Peary, Evelyn Nesbit, J. P. Morgan and Booker T. Washington. Coalhouse Walker Jr., a Black ragtime pianist, is courting Sarah, whose abandoned baby the family has taken in, when a racist volunteer fire crew led by Will Conklin wrecks his Model T. The courts give him no redress; Sarah is killed trying to help him, and Coalhouse begins bombing firehouses. With a band of angry young men, joined by Younger Brother and his skill with explosives, he seizes J. P. Morgan's library, wires it with dynamite and holds its treasures hostage until his car is restored and Conklin handed over. Father and Booker T. Washington are drawn in as mediators; Coalhouse lets his men leave in the restored car, and is shot when he comes out to surrender.",
        "第一次世界大战前的新罗谢尔和纽约。一个虚构的家庭——只称作父亲、母亲、母亲的弟弟、祖父和小男孩——与罗伯特·皮里、伊芙琳·内斯比特、J. P. 摩根、布克·T. 华盛顿等真实人物的命运交错。黑人拉格泰姆钢琴手小科尔豪斯·沃克正在追求莎拉，这家人收留了莎拉被遗弃的婴儿；这时，由威尔·康克林带头的一伙种族主义志愿消防员砸坏了他的 T 型车。法院不给他公道；莎拉为帮他而送了命，科尔豪斯开始炸消防站。他带着一帮愤怒的年轻人，加上懂炸药的“弟弟”，占领了 J. P. 摩根的图书馆，埋上炸药，拿馆里的珍宝作人质，要求修好他的车、交出康克林。父亲和布克·T. 华盛顿被卷进来居中调停；科尔豪斯让手下开着修好的车离开，自己出来投降时被枪杀。",
        ["library", "Morgan"], ["图书馆", "摩根"],
        "https://en.wikipedia.org/wiki/Ragtime_(novel); https://en.wikipedia.org/wiki/The_Morgan_Library_%26_Museum"),
    b.S("underworld-s1", "underworld-delillo", "us-polo-grounds", "Prologue, “The Triumph of Death”", "序章《死亡的胜利》",
        "The prologue, first published as the novella Pafko at the Wall, is the game at the Polo Grounds on 3 October 1951, when Bobby Thomson's home run, the Shot Heard 'Round the World, wins the pennant for the New York Giants over the Brooklyn Dodgers. A young Black fan, Cotter Martin, comes away with the winning ball. In the stands J. Edgar Hoover is told that the Soviet Union has tested a second atomic bomb, and pages torn from Life magazine, among them a reproduction of Bruegel's The Triumph of Death, flutter down on him. The rest of the novel runs backwards in time through the life of Nick Shay, the man who ends up with the ball, from waste-management executive in 1990s Arizona to boyhood in the Bronx in the 1950s. DeLillo said the book began with the front page of The New York Times of 4 October 1951, which carried the game and the bomb side by side.",
        "序章最早以中篇《帕夫科在墙边》发表，写的是 1951 年 10 月 3 日马球场的那场比赛：鲍比·汤姆森打出“传遍世界的一击”本垒打，纽约巨人队击败布鲁克林道奇队，夺下联盟锦标。一个年轻的黑人球迷科特·马丁抢到了这颗致胜球。看台上，J. 埃德加·胡佛得到报告：苏联刚刚试爆了第二颗原子弹；有人撕碎的《生活》杂志纸页从上面飘落到他身上，其中有一页印着勃鲁盖尔的《死亡的胜利》。小说其余部分沿着时间倒着走，讲最后得到这颗球的尼克·谢伊的一生：从九十年代在亚利桑那当废物处理公司高管，一直回溯到五十年代在布朗克斯的童年。德里罗说，这本书源于 1951 年 10 月 4 日《纽约时报》的头版，那一版上球赛和原子弹并排登着。",
        ["Polo Grounds"], ["马球场"],
        "https://en.wikipedia.org/wiki/Underworld_(DeLillo_novel); https://en.wikipedia.org/wiki/Polo_Grounds"),
    b.S("malcolmx-s1", "autobiography-malcolm-x", "us-audubon-ballroom", "Chapters 1–19 and Alex Haley's epilogue", "第 1–19 章及亚历克斯·黑利的后记",
        "Told to the journalist Alex Haley in interviews between 1963 and 1965, and published nine months after Malcolm X's death. Born Malcolm Little in Omaha, he grows up around Lansing, Michigan, where his father dies in questionable circumstances and his mother is committed to a psychiatric hospital. As a young man in Boston and New York he turns to crime and serves six and a half years in prison. Afterwards he becomes a minister of Elijah Muhammad's Nation of Islam and rises to be its national spokesman; he breaks with it in March 1964, makes the pilgrimage to Mecca and turns to orthodox Sunni Islam. On 21 February 1965, speaking at a meeting of his Organization of Afro-American Unity in the Audubon Ballroom, he was shot dead before the book was finished; Haley's epilogue tells of his last days.",
        "根据记者亚历克斯·黑利 1963 至 1965 年间的访谈写成，在马尔科姆·X 死后九个月出版。他原名马尔科姆·利特尔，生在奥马哈，在密歇根兰辛一带长大；父亲死得不明不白，母亲被送进了精神病院。年轻时在波士顿和纽约，他走上犯罪的路，坐了六年半牢。出狱后他成为以利亚·穆罕默德领导的“伊斯兰国度”的牧师，一路升为该组织的全国发言人；1964 年 3 月与该组织决裂，去麦加朝觐，转信正统逊尼派伊斯兰教。1965 年 2 月 21 日，他在奥杜邦舞厅为自己创立的非裔美国人团结组织讲话时被枪杀，书还没有写完；黑利写的后记讲述了他最后的日子。",
        ["Audubon Ballroom"], ["奥杜邦舞厅"],
        "https://en.wikipedia.org/wiki/The_Autobiography_of_Malcolm_X; https://en.wikipedia.org/wiki/Audubon_Ballroom"),
    b.S("gotellit-s1", "go-tell-it", "us-harlem", "Parts One to Three", "第一至三部",
        "One day and night in Harlem in 1935. John Grimes wakes on his birthday hoping for something special, gets the usual breakfast and chores, and with a little money from his mother walks through Central Park and down Fifth Avenue to a movie. At home his half-brother Roy has been cut in a knife fight; their stepfather Gabriel, who sometimes preaches at the family's storefront church and seems never to have loved John, strikes their mother Elizabeth and whips Roy until his sister Florence stops him. That evening John cleans the church with Elisha, an older boy he admires. In Part Two, as the saints pray through the night, the lives of Florence, Gabriel and Elizabeth unfold in flashbacks to the South and to earlier years in Harlem. In Part Three, on the threshing-floor, John passes through visions and feels himself saved; it is morning when he comes to.",
        "1935 年哈莱姆的一天一夜。约翰·格莱姆斯在生日这天醒来，盼着能有点特别，等来的却是平常的早饭和家务；他拿着母亲给的一点零钱，穿过中央公园，沿第五大道走去看了一场电影。回到家，同母异父的弟弟罗伊在斗殴里被刀划伤；继父加布里埃尔有时在家里那座店面小教堂布道，似乎从来不爱约翰。他打了母亲伊丽莎白，又用皮带抽罗伊，直到他的妹妹弗洛伦斯出面拦住。当晚约翰和他崇拜的大男孩以利沙一起打扫教堂。第二部里，“圣徒们”彻夜祈祷，弗洛伦斯、加布里埃尔和伊丽莎白的往事在回忆里一一展开，回到南方，也回到早年的哈莱姆。第三部在“打谷场”上，约翰经历了一连串异象，觉得自己得救了；醒来时天已大亮。",
        ["Harlem"], ["哈莱姆"],
        "https://en.wikipedia.org/wiki/Go_Tell_It_on_the_Mountain_(novel)"),
    b.S("anothercountry-s1", "another-country", "us-washington-square-park", "Book One and after", "第一部及以后",
        "New York. Rufus Scott, a Harlem jazz drummer, takes up with Leona, a white woman from the South, and brings her into his circle: his closest friend Vivaldo, a struggling novelist, Vivaldo's more successful mentor Richard, and Richard's wife Cass. The affair turns violent, Leona ends up in a mental hospital in the South, and Rufus, broken, jumps from the George Washington Bridge. The rest of the novel follows the friends he leaves behind, around Greenwich Village: Vivaldo falls in love with Rufus's sister Ida, who wants to be a singer; Eric, an actor and Rufus's first male lover, comes back from France; and affairs across the lines of race, sex and marriage strain them all. Baldwin called Rufus “the black corpse floating in the national psyche”.",
        "纽约。哈莱姆的爵士鼓手鲁弗斯·斯科特和一个南方来的白人女子利昂娜好上了，把她带进自己的朋友圈：最要好的朋友、还在苦熬的小说家维瓦尔多，维瓦尔多更成功的引路人理查德，以及理查德的妻子卡丝。这段感情变得暴力，利昂娜最后被送进南方的一家精神病院，心力交瘁的鲁弗斯从乔治·华盛顿大桥上跳了下去。小说其余部分跟着他身后留下的朋友们，在格林威治村一带：维瓦尔多爱上了鲁弗斯想当歌手的妹妹艾达；演员埃里克，鲁弗斯的第一个男性恋人，从法国回来了；跨越种族、性别和婚姻界线的私情让他们每个人都不堪重负。鲍德温称鲁弗斯是“漂在国民心灵里的那具黑人尸体”。",
        ["Greenwich Village"], ["格林威治村"],
        "https://en.wikipedia.org/wiki/Another_Country_(novel)"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books
assert {"house-of-mirth", "leaves-of-grass", "go-tell-it", "another-country"} <= all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert {"us-fulton-ferry", "us-harlem", "us-washington-square-park"} <= all_places
assert not {l["id"] for l in lines} & all_lines
if __name__ == "__main__":
    note = "11-28 US rule-v2 re-check, batch 1: Manhattan and Brooklyn (add_us_v2_1128_1.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
