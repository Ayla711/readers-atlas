"""12-03: Iraq (tools/selection/iq.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No Iraqi national list was found; as for Egypt and Lebanon, the Arab Writers
Union's 105 best Arabic novels of the 20th century (A1) and Banipal's 100 best Arabic novels (A2, 2018) count as A lists,
and the International Prize for Arabic Fiction counts as C, as in the Egyptian table. Seven books qualify: The Epic of
Gilgamesh and the One Thousand and One Nights (thegreatestbooks.org and Goodreads), In Search of Walid Masoud and Men in
the Sun (top ten of A1), Frankenstein in Baghdad (A2, IPAF), Redeployment and The Yellow Birds (US and British prizes,
Goodreads). The Long Way Back (A1 only) is taken as a classic under the 12-02 rule for countries without a national
list. All given as scene notes. Places, with the reason for each:
- Uruk: Gilgamesh's city.  - Baghdad: Harun al-Rashid's city in the Nights.
- Basra: Men in the Sun; Sinbad's port.  - Bataween: Frankenstein in Baghdad.
- Mansour (pilgrimage): Jabra's house on Princesses' Street, destroyed in 2010; no coordinates of its own.
- Bab al-Sheikh: The Long Way Back; pinned at the Gilani shrine, the neighbourhood has no coordinates.
- Fallujah: Redeployment.  - Tal Afar (prototype): Al Tafar in The Yellow Birds is fictional; Powers served here.
The map (data/iq/geo.js) is Natural Earth admin-1 (18 governorates), which matches Iraq's outline in the China view.
Usage: python3 -I tools/content/batches/add_iq1.py <app_dir> tools/content/batches/coords/add_iq1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "iq", DATE)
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
    BK("epic-of-gilgamesh", "The Epic of Gilgamesh", "吉尔伽美什史诗", None, "Anonymous", "佚名", "13th–10th century BC", "akk", True, ["Gilgamesh", "Enkidu", "Utnapishtim", "Uruk", "Sîn-lēqi-unninni"]),
    BK("arabian-nights", "One Thousand and One Nights", "一千零一夜", "ألف ليلة وليلة", "Anonymous", "佚名", "8th–14th century", "ar", True, ["Arabian Nights", "Alf Layla wa-Layla", "Scheherazade", "Shahrazad", "Harun al-Rashid", "Sinbad the Sailor", "The Three Apples"]),
    BK("in-search-of-walid-masoud", "In Search of Walid Masoud", "寻找瓦利德·马苏德", "البحث عن وليد مسعود", "Jabra Ibrahim Jabra", "杰卜拉·易卜拉欣·杰卜拉", "1978", "ar", False, ["al-Bahth 'an Walid Mas'ud", "Walid Masoud"]),
    BK("men-in-the-sun", "Men in the Sun", "阳光下的人们", "رجال في الشمس", "Ghassan Kanafani", "格桑·卡纳法尼", "1962", "ar", False, ["Rijal fi al-Shams", "Abu Qais", "Assad", "Marwan"]),
    BK("the-long-way-back", "The Long Way Back", "漫长的归途", "الرجع البعيد", "Fuad al-Takarli", "福阿德·塔克尔利", "1980", "ar", False, ["al-Raj' al-Ba'id", "Munira"]),
    BK("frankenstein-in-baghdad", "Frankenstein in Baghdad", "弗兰肯斯坦在巴格达", "فرانكشتاين في بغداد", "Ahmed Saadawi", "艾哈迈德·萨达维", "2013", "ar", False, ["Whatsitsname", "Hadi al-Attag", "Elishva"]),
    BK("redeployment", "Redeployment", "重新部署", None, "Phil Klay", "菲尔·克莱", "2014", "en", False, ["Operation Scooby"]),
    BK("the-yellow-birds", "The Yellow Birds", "黄鸟", None, "Kevin Powers", "凯文·鲍尔斯", "2012", "en", False, ["John Bartle", "Murph", "Al Tafar"]),
]
OLD = []

places = [
    b.ORIG("iq-uruk", "Uruk", "乌鲁克", *C("iq-uruk"),
        "Ruins of the Sumerian city of Uruk (Warka) in southern Iraq, east of Samawah. The Epic of Gilgamesh, whose standard Babylonian version in Akkadian was put together between the 13th and 10th centuries BC and is credited to a scholar named Sîn-lēqi-unninni, is the story of Gilgamesh, king of Uruk; it opens with his rule over the city and ends with him back home, praising its massive walls. The tablets were found in the 1850s in the library of Ashurbanipal at Nineveh, and George Smith read the first translated fragments in London in 1872. The epic ranks 254th on thegreatestbooks.org's overall list. The photo shows the ziggurat at Uruk. The pin is the ruins",
        "伊拉克南部萨马沃以东的苏美尔古城乌鲁克（瓦尔卡）遗址。《吉尔伽美什史诗》的标准巴比伦版用阿卡德语写成，编定于公元前 13 至 10 世纪之间，相传出自一位名叫辛-莱克-乌尼尼的学者之手，讲的是乌鲁克国王吉尔伽美什：开头写他统治这座城，结尾写他回到家乡，赞叹那道巨大的城墙。泥板是 19 世纪 50 年代在尼尼微的亚述巴尼拔图书馆里发现的，1872 年乔治·史密斯在伦敦第一次宣读了译出的片段。这部史诗在 thegreatestbooks.org 总榜排第 254。照片是乌鲁克的塔庙。图钉标在遗址"),
    b.ORIG("iq-baghdad", "Baghdad", "巴格达", *C("iq-baghdad"),
        "Capital of Iraq, on the Tigris. The One Thousand and One Nights, the collection of tales that Scheherazade tells night after night, grew from a Persian core translated into Arabic; in Iraq in the ninth or tenth century Arab stories were added to it, and one cycle of tales centres on real people of ninth-century Baghdad: the Abbasid caliph Harun al-Rashid, his vizier Ja'far and the poet Abu Nuwas. Antoine Galland's French translation (1704–1717) was the first in Europe. The Nights ranks 47th on thegreatestbooks.org's overall list. The photo shows the Tigris in Baghdad in 1958. The pin is the city",
        "伊拉克首都，在底格里斯河边。《一千零一夜》是山鲁佐德一夜接一夜讲下去的故事集，核心来自一部译成阿拉伯语的波斯故事集；九、十世纪时在伊拉克又加进了阿拉伯故事，其中一组故事围绕九世纪巴格达的真实人物展开：阿拔斯王朝的哈里发哈伦·拉希德、他的宰相贾法尔和诗人艾布·努瓦斯。安托万·加朗的法译本（1704—1717）是欧洲第一个译本。这部书在 thegreatestbooks.org 总榜排第 47。照片是 1958 年巴格达的底格里斯河。图钉标在城里"),
    b.ORIG("iq-basra", "Basra", "巴士拉", *C("iq-basra"),
        "Iraq's port city on the Shatt al-Arab, the river formed where the Tigris and the Euphrates meet. Ghassan Kanafani's novella Men in the Sun (1962), fifth on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century, begins here, where three Palestinian refugees look for a way to be smuggled across the desert into Kuwait. In the One Thousand and One Nights, Sinbad the Sailor, a merchant of Baghdad, sets out on his voyages from Basra. The photo shows the Shatt al-Arab at Basra. The pin is the city",
        "伊拉克的港口城市，在阿拉伯河边，这条河由底格里斯河和幼发拉底河汇流而成。格桑·卡纳法尼的中篇小说《阳光下的人们》（1962）在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 5，故事就从这里开始：三个巴勒斯坦难民想找人把他们偷偷带过沙漠，去科威特。《一千零一夜》里，巴格达商人航海家辛巴达也是从巴士拉出海的。照片是巴士拉的阿拉伯河。图钉标在城里"),
    b.ORIG("iq-bataween", "Bataween, Baghdad", "巴格达巴塔温区", *C("iq-bataween"),
        "Neighbourhood on the east bank of the Tigris in Baghdad, built in the 1930s by Iraqi Jews and Armenian Christians; until the invasion of 2003 it was the city's main Jewish quarter. Ahmed Saadawi's Frankenstein in Baghdad (2013) is set here in the violent years after the American invasion: its junk dealer Hadi lives in Bataween, and so does his neighbour Elishva, an old Assyrian Christian woman. The novel won the International Prize for Arabic Fiction in 2014, the first Iraqi novel to do so, and is 15th on Banipal's list of the 100 best Arabic novels (2018). The photo shows central Baghdad on the east bank, with the Ishtar Sheraton and Palestine hotels. The pin is the neighbourhood",
        "巴格达底格里斯河东岸的一个街区，20 世纪 30 年代由伊拉克犹太人和亚美尼亚基督徒建起，2003 年美军入侵之前一直是城里主要的犹太人聚居区。艾哈迈德·萨达维的《弗兰肯斯坦在巴格达》（2013）就以美军入侵后那几年暴力横行的这里为背景：小说里的旧货贩子哈迪住在巴塔温，他的邻居、年老的亚述基督徒伊莉什娃也住在这里。小说 2014 年获阿拉伯小说国际奖，是第一部获此奖的伊拉克作品，在 Banipal 杂志“100 部最佳阿拉伯语小说”（2018）里排第 15。照片是底格里斯河东岸的巴格达市中心，能看到伊什塔尔喜来登酒店和巴勒斯坦酒店。图钉标在街区"),
    b.PIL("iq-mansour", "Mansour, Baghdad: Jabra Ibrahim Jabra's house", "巴格达曼苏尔区：杰卜拉·易卜拉欣·杰卜拉故居", *C("iq-mansour"),
        "District on the west side of Baghdad. Jabra Ibrahim Jabra (1919–1994), born in Adana and raised in Bethlehem and Jerusalem, settled in Baghdad after 1948, taught English at the University of Baghdad and became an Iraqi citizen; his house on Princesses' Street in Mansour was a meeting place for Iraqi intellectuals. After his death a relative lived there, and in 2010 a car bomb aimed at the Egyptian embassy next door destroyed the house, with thousands of his letters and a number of his paintings. His novel In Search of Walid Masoud (1978), about a Palestinian intellectual living in Baghdad, is second on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century and eighth on Banipal's list of the 100 best (2018). The house has no coordinates of its own, so the pin is the Mansour district. The photo shows a building in Mansour",
        "巴格达西边的一个区。杰卜拉·易卜拉欣·杰卜拉（1919—1994）生在阿达纳，在伯利恒和耶路撒冷长大，1948 年后定居巴格达，在巴格达大学教英语，入了伊拉克籍；他在曼苏尔区公主街的家是伊拉克知识分子聚会的地方。他去世后，一位亲戚住了进去；2010 年，一枚冲着隔壁埃及大使馆去的汽车炸弹炸毁了这座房子，他的几千封信和一些画作也一同毁掉了。他写一位住在巴格达的巴勒斯坦知识分子的小说《寻找瓦利德·马苏德》（1978），在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 2，在 Banipal 杂志“100 部最佳阿拉伯语小说”（2018）里排第 8。故居没有单独的坐标，所以图钉标在曼苏尔区。照片是曼苏尔区的一座建筑",
        ["in-search-of-walid-masoud"]),
    b.ORIG("iq-bab-al-sheikh", "Bab al-Sheikh, Baghdad", "巴格达巴布谢赫", *C("iq-bab-al-sheikh"),
        "Old neighbourhood on the Rusafa (east) side of Baghdad, grown up around the shrine of the Sufi sheikh Abd al-Qadir al-Gilani. Fuad al-Takarli's The Long Way Back (1980), 13th on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century, follows four generations of one family in an old house in Bab al-Sheikh through the last months of Abd al-Karim Qasim's rule, up to the Baathist coup of February 1963. Al-Takarli, born in Baghdad in 1927, was a judge who rose to head the city's Court of Appeal. The neighbourhood article gives no coordinates, so the pin is the Gilani shrine at its heart. The photo shows the shrine in the 1960s",
        "巴格达鲁萨法（东岸）的一个老街区，围着苏菲派谢赫阿卜杜·卡迪尔·吉拉尼的陵墓发展起来。福阿德·塔克尔利的《漫长的归途》（1980）在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 13，写巴布谢赫一座老房子里四代同堂的一家人，时间是阿卜杜勒-卡里姆·卡塞姆统治的最后几个月，一直写到 1963 年 2 月复兴党的政变。塔克尔利 1927 年生在巴格达，当过法官，后来做到巴格达上诉法院院长。街区的条目没有坐标，所以图钉标在街区中心的吉拉尼陵墓。照片是 20 世纪 60 年代的吉拉尼陵墓"),
    b.ORIG("iq-fallujah", "Fallujah", "费卢杰", *C("iq-fallujah"),
        "City on the Euphrates in Anbar province, west of Baghdad, the scene of two major battles of the Iraq War in 2004. Phil Klay, a US Marine who served in Anbar in 2007–08, won the National Book Award in 2014 with Redeployment, twelve stories of soldiers and veterans of the war. In the title story a Marine comes home from a tour that included Fallujah to civilians who have no idea where the city is. The photo shows Fallujah during the war. The pin is the city",
        "安巴尔省幼发拉底河边的城市，在巴格达以西，2004 年伊拉克战争中的两场大战都发生在这里。菲尔·克莱是美国海军陆战队员，2007—08 年在安巴尔服役，2014 年凭短篇小说集《重新部署》获美国国家图书奖，书里是十二个写这场战争中士兵和老兵的故事。标题篇里，一个陆战队员结束了包括费卢杰在内的一轮派驻回到家，身边的平民根本不知道费卢杰在哪儿。照片是战争期间的费卢杰。图钉标在城里"),
    b.PROTO("iq-tal-afar", "Tal Afar", "泰勒阿费尔", *C("iq-tal-afar"),
        "City in Nineveh province in north-western Iraq, west of Mosul. Kevin Powers enlisted in the US Army at 17 and served as a machine gunner in Mosul and Tal Afar in 2004–05; his first novel, The Yellow Birds (2012), which won the Guardian First Book Award and the PEN/Hemingway Award and was a finalist for the National Book Award, draws on that year. Its Iraqi city is called Al Tafar, a fictional name, so the pin is Tal Afar, where Powers served. The photo shows Tal Afar Castle. The pin is the city",
        "伊拉克西北部尼尼微省的城市，在摩苏尔以西。凯文·鲍尔斯 17 岁参加美国陆军，2004—05 年在摩苏尔和泰勒阿费尔当机枪手；他的第一部小说《黄鸟》（2012）获英国《卫报》首作奖和笔会/海明威奖，入围美国国家图书奖决选，写的就是那一年的经历。书里的伊拉克城市叫“塔法尔”，是虚构的名字，所以图钉标在鲍尔斯服役过的泰勒阿费尔。照片是泰勒阿费尔城堡。图钉标在城里"),
]

lines = [
    b.S("iq-gi-1", "epic-of-gilgamesh", "iq-uruk", "The epic as a whole", "全篇",
        "Gilgamesh, king of Uruk, rules his people harshly, so the gods make a wild man, Enkidu, to match him. The two fight, become friends and set out together, killing the guardian of the Cedar Forest, Humbaba, and the Bull of Heaven. When Enkidu dies, Gilgamesh, terrified of death, goes in search of Utnapishtim, the man who survived the great flood and was granted eternal life. He fails to win immortality and comes home to Uruk, where he shows the boatman Urshanabi the city's walls and praises the work that will outlast him.",
        "乌鲁克国王吉尔伽美什对百姓十分暴虐，众神便造了一个野人恩奇都来和他抗衡。两人打了一架，成了朋友，一同出征，杀死了雪松林的守护者洪巴巴和天牛。恩奇都死后，吉尔伽美什害怕死亡，去寻找在大洪水中幸存、得到永生的乌特纳匹什提姆。他没能得到不死，回到乌鲁克，带船夫乌尔沙纳比看城墙，赞叹这件比他自己更长久的作品。",
        ["Uruk"], ["乌鲁克"], "https://en.wikipedia.org/wiki/Epic_of_Gilgamesh"),
    b.S("iq-an-1", "arabian-nights", "iq-baghdad", "“The Three Apples”", "《三个苹果》",
        "In the tale of the three apples, the caliph Harun al-Rashid comes into possession of a chest that turns out to hold the body of a murdered young woman. He orders his vizier Ja'far to find the killer within three days on pain of death, and when Ja'far fails he gives him three more days; the hunt through Baghdad is often called one of the earliest murder mysteries.",
        "在“三个苹果”的故事里，哈里发哈伦·拉希德得到一只箱子，打开一看，里面是一个被杀害的年轻女子的尸体。他命令宰相贾法尔三天之内找到凶手，找不到就处死他；贾法尔没找到，哈里发又宽限了三天。在巴格达城里的这场追查，常被称作最早的凶杀推理故事之一。",
        ["Baghdad"], ["巴格达"], "https://en.wikipedia.org/wiki/One_Thousand_and_One_Nights ; https://en.wikipedia.org/wiki/The_Three_Apples"),
    b.S("iq-an-2", "arabian-nights", "iq-basra", "The voyages of Sinbad the Sailor", "航海家辛巴达的航行",
        "Sinbad, a merchant of Baghdad in the early Abbasid age, makes seven voyages through the seas east of Africa and south of Asia. Each time he sails from Basra, is wrecked or stranded, meets monsters and marvels, from the giant roc to an island that is really a sleeping whale, and comes home richer, only to set out from Basra again.",
        "辛巴达是阿拔斯王朝早期巴格达的商人，七次航行穿过非洲以东、亚洲以南的海洋。每一次他都从巴士拉出海，遇上船难或被困，碰到各种怪物和奇事，从巨鸟大鹏到一座其实是睡着的鲸鱼的岛，然后发了财回家，过不久又从巴士拉启程。",
        ["Basra"], ["巴士拉"], "https://en.wikipedia.org/wiki/Sinbad_the_Sailor"),
    b.S("iq-wm-1", "in-search-of-walid-masoud", "iq-mansour", "The novel as a whole", "全书",
        "Walid Masoud, a Palestinian who came to Baghdad after 1948 and became a successful financier, writer and political activist, vanishes; his car is found abandoned in the desert near the Syrian border with a tape of rambling words inside. His friends, rivals and lovers among Baghdad's well-to-do intellectuals each tell in turn what they knew of him, until the man, and their own lives, come into view.",
        "瓦利德·马苏德是 1948 年后来到巴格达的巴勒斯坦人，成了成功的金融家、作家和政治活动家。他突然失踪了，他的车被发现扔在靠近叙利亚边境的沙漠里，车里有一盘录着断续话语的磁带。他在巴格达上层知识分子圈子里的朋友、对手和情人轮流讲出自己所知道的他，这个人和他们自己的生活也就一点点显露出来。",
        ["Baghdad"], ["巴格达"], "https://kirkusreviews.com/book-reviews/jabra-ibrahim-jabra/in-search-of-walid-masoud/print ; https://publishersweekly.com/9780815606468 ; https://en.wikipedia.org/wiki/In_Search_of_Walid_Masoud:_A_Novel"),
    b.S("iq-ms-1", "men-in-the-sun", "iq-basra", "The novella as a whole", "全篇",
        "Three Palestinian refugees of three generations, Abu Qais, Assad and Marwan, come to Basra to be smuggled into Kuwait, where the oil boom means work. Humiliated by a smuggler's clerk, they strike a deal instead with a Palestinian lorry driver, who hides them in the empty water tank of his truck at each border post. At the last checkpoint, almost within reach of Kuwait, officials keep the driver talking in the midday heat, and when he opens the tank the three men are dead.",
        "阿布·盖斯、阿萨德和马尔万是三代不同的巴勒斯坦难民，他们来到巴士拉，想让人把他们偷偷带进石油繁荣、有活儿干的科威特。在一个蛇头的账房那里受了羞辱后，他们改和一个巴勒斯坦卡车司机谈好价钱，每到一个关卡，司机就把他们藏进卡车上空着的水罐。最后一个检查站离科威特已近在咫尺，官员们在正午的酷热里拉着司机闲扯，等他打开水罐，三个人已经死了。",
        ["Basra"], ["巴士拉"], "https://en.wikipedia.org/wiki/Men_in_the_Sun"),
    b.S("iq-lw-1", "the-long-way-back", "iq-bab-al-sheikh", "The novel as a whole", "全书",
        "In an old house in Bab al-Sheikh, four generations of one family live side by side in the last year of Qasim's rule. A young cousin, Munira, comes to stay with her mother for several months, and two of the brothers of the house fall for her. The family's private quarrels, longings and disappointments run on, told in turn by several of them, while the city moves toward the Baathist coup of February 1963, and the violence in the streets ends up settling their fates.",
        "巴布谢赫的一座老房子里，一家四代人住在一起，这是卡塞姆统治的最后一年。年轻的表妹穆尼拉跟着母亲来住几个月，家里有两个兄弟都爱上了她。这一家人的争吵、渴望和失望由几个人轮流讲出来，而整座城正一步步走向 1963 年 2 月复兴党的政变，街头的暴力最终决定了他们的命运。",
        ["Bab al-Sheikh"], ["巴布谢赫"], "https://www.adlibris.com/fi/kirja/the-long-way-back-9789774160929 ; https://aljadid.com/node/174 ; https://www.banipal.co.uk/contributors/187/Fuad%20al-Takarli/ ; https://allinoneboat.org/the-long-way-back-by-fuad-al-takarli-a-novel-from-iraq"),
    b.S("iq-fb-1", "frankenstein-in-baghdad", "iq-bataween", "The novel as a whole", "全书",
        "In Baghdad after the American invasion, Hadi al-Attag, a junk dealer in Bataween, gathers the scattered body parts of bomb victims and stitches them into one body so that it can be buried. When a bombing destroys a guard's body completely, his soul enters the corpse and it walks. Hadi's neighbour Elishva, an old Assyrian Christian woman, takes it for her son Daniel, who went to the war with Iran twenty years before and never came back; the creature, which Hadi calls Whatsitsname, sets out to take revenge on the killers of the people it is made of.",
        "美军入侵后的巴格达，巴塔温的旧货贩子哈迪·阿塔格把爆炸遇难者散落的残肢收拢起来，缝成一具完整的身体，好让它能被下葬。一次爆炸把一个保镖炸得尸骨无存，他的魂进了这具尸体，尸体就活了过来。哈迪的邻居、年老的亚述基督徒伊莉什娃，把它当成二十年前去打两伊战争、再没回来的儿子丹尼尔；这个被哈迪叫作“那个谁”的怪物，开始替组成它身体的那些人向凶手复仇。",
        ["Bataween"], ["巴塔温"], "https://en.wikipedia.org/wiki/Frankenstein_in_Baghdad"),
    b.S("iq-rd-1", "redeployment", "iq-fallujah", "“Redeployment”", "《重新部署》",
        "The first story is told by a Marine sergeant whose unit in Iraq shot the stray dogs that fed on the bodies in the streets. Back at Camp Lejeune and then at home with his wife, he finds civilian life strange and the people around him unable to imagine where he has been, and he ends up having to put down his own old, sick dog.",
        "第一篇由一个陆战队中士讲述：他的部队在伊拉克开枪打死了在街上啃食尸体的野狗。回到勒琼营，再回到家里妻子身边，他觉得平民生活处处陌生，身边的人也想象不出他去过的地方，最后他不得不亲手让自己那条又老又病的狗安乐死。",
        ["Iraq"], ["伊拉克"], "https://en.wikipedia.org/wiki/Redeployment_(short_story_collection) ; https://www.penguinrandomhouse.com/books/311509/redeployment-by-phil-klay/9780143126829/readers-guide/ ; https://magazine.nd.edu/news/what-im-reading-redeployment-phil-klay/"),
    b.S("iq-yb-1", "the-yellow-birds", "iq-tal-afar", "The novel as a whole", "全书",
        "Private John Bartle, the narrator, has promised the mother of his young comrade Murph that he will bring her son home alive, and the two agree that neither will become the war's thousandth American death. Through the fighting in the city of Al Tafar in 2004 the novel lets the reader know early that Murph will die anyway; it moves between Iraq, training in New Jersey and Bartle's return to Richmond, Virginia, where he no longer wants to leave the house.",
        "叙述者约翰·巴特尔二等兵向年轻战友墨菲的母亲保证，一定把她儿子活着带回家，两人还约好，谁都不做这场战争里第一千个死去的美国人。小说写 2004 年塔法尔城里的战斗，很早就让读者知道墨菲终究会死；故事在伊拉克、新泽西的训练营和巴特尔回到家乡弗吉尼亚州里士满之间来回，回家后的他再也不想出门。",
        ["Al Tafar"], ["塔法尔"], "https://en.wikipedia.org/wiki/The_Yellow_Birds"),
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

HEAD = "// Iraq, hand-written content (tools/content/batches/add_iq1.py, 2026-12-03).\n"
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
