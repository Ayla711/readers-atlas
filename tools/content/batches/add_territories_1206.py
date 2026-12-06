"""12-06: four territories as their own entries, like Greenland and Hawaii (on 12-06 the reader asked for the places the
atlas drew but could not open, where there are books worth a marker): Puerto Rico (United States), the Faroe Islands
(Denmark), French Polynesia (France) and the Isle of Man (Crown Dependency). Two to four recognised classics each:
- Puerto Rico: Zeno Gandía's La charca (1894, the classic naturalist novel; Peñuelas, where a 2009 study sets it),
  Esmeralda Santiago's When I Was Puerto Rican (Macún, Toa Baja) and Julia de Burgos's Poema en veinte surcos
  (the Río Grande de Loíza, her river and her first poem).
- Faroe Islands: Jørgen-Frantz Jacobsen's Barbara (Tórshavn; Miðvágur, home of Beinta Broberg, its model), William
  Heinesen's The Lost Musicians (Tórshavn) and Heðin Brú's The Old Man and His Sons (Skálavík, where Brú was born),
  the Faroese "Book of the twentieth century".
- French Polynesia: Melville's Typee (Taipivai) and Omoo (Papeete), Loti's Le Mariage de Loti (Papeete) and
  Gauguin's Noa Noa (Papeete; his grave at Atuona).
- Isle of Man: Hall Caine's The Manxman (Ramsey) and The Deemster (Peel Castle), and Greeba Castle, his home.
Public-domain books: a passage cut from Project Gutenberg or French Wikisource; the others: a scene note in our own
words, checked against Wikipedia. All lines draft. Maps: Natural Earth admin-1 (data/<code>/geo.js, tools/build_geo.py).
Run from the repo root: python3 -I tools/content/batches/add_territories_1206.py"""
import glob, os, re, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content"))
from excerpt_kit import *
import batchlib as b

WES, WDA, WSF = "https://es.wikipedia.org/wiki/", "https://da.wikipedia.org/wiki/", "https://fr.wikisource.org/wiki/"
ALL = {}
for f in glob.glob("data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))
def BK(id, title, zh, orig, author, author_zh, year, lang, pd, src, aliases=()):
    a = ALL.get(author) or (author, author_zh, None)
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2]: d["author_orig"] = a[2]
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=src)
    if aliases: d["aliases"] = list(aliases)
    return d
def WK(t): return f"{t} (Wikipedia coordinates)"

T = {}   # code -> (books, places, lines)

# ---------------------------------------------------------------- Puerto Rico
init("pr")
books = [
    BK("la-charca", "La charca", "沼泽", None, "Manuel Zeno Gandía", "曼努埃尔·塞诺·甘迪亚", "1894", "es", True, None, ["The Pond", "Silvina", "Peñuelas"]),
    BK("when-i-was-puerto-rican", "When I Was Puerto Rican", "当我是波多黎各人的时候", None, "Esmeralda Santiago", "埃斯梅拉达·圣地亚哥", "1993", "en", False, None, ["Macún", "Almost a Woman"]),
    BK("poema-en-veinte-surcos", "Poema en veinte surcos", "二十道犁沟里的诗", None, "Julia de Burgos", "胡利娅·德·布尔戈斯", "1938", "es", False, None, ["Río Grande de Loíza", "Poem in Twenty Furrows"]),
]
places = [
    b.PROTO("pr-penuelas", "Peñuelas", "佩尼乌埃拉斯", 18.05944444, -66.7225, WK("Peñuelas, Puerto Rico"), W + "Pe%C3%B1uelas,_Puerto_Rico",
        "Town and municipality in the Peñuelas Valley on the south coast of Puerto Rico, west of Ponce. Manuel Zeno Gandía's La charca (1894), the naturalist novel of a poor and violent countryside exploited by its landowners, names no town; a study of 2009 places its action here. The pin is the town",
        "波多黎各南海岸佩尼乌埃拉斯谷里的城镇，在庞塞以西。曼努埃尔·塞诺·甘迪亚的自然主义小说《沼泽》（1894）写一片贫穷、暴力、受地主盘剥的乡村，书里没有点出地名；2009 年的一项研究认为故事就发生在这里。图钉标在镇上",
        book_ids=["la-charca"]),
    b.ORIG("pr-macun", "Macún (Candelaria, Toa Baja)", "马昆（托阿巴哈的坎德拉里亚）", 18.406447, -66.218092, WK("Candelaria, Toa Baja"), W + "Candelaria,_Toa_Baja,_Puerto_Rico",
        "Macún is a sector of Candelaria barrio in Toa Baja, on the north coast of Puerto Rico west of San Juan. Esmeralda Santiago's memoir When I Was Puerto Rican (1993), the first of three, begins with her childhood here, before her mother takes the children to New York. The pin is Candelaria",
        "马昆是波多黎各北海岸托阿巴哈市坎德拉里亚区里的一片，在圣胡安以西。埃斯梅拉达·圣地亚哥的回忆录《当我是波多黎各人的时候》（1993）是三部曲的第一部，从她在这里的童年写起，直到母亲带着孩子们去了纽约。图钉标在坎德拉里亚"),
    b.ORIG("pr-rio-grande-de-loiza", "Río Grande de Loíza", "洛伊萨大河", 18.4382795, -65.87822, WK("Rio Grande de Loíza"), W + "R%C3%ADo_Grande_de_Lo%C3%ADza",
        "Puerto Rico's largest river by discharge, about 64 km from the Sierra de Cayey to the Atlantic a few miles east of San Juan, through Caguas, Carolina and Loíza. Julia de Burgos, born on a farm near Carolina, said her childhood was all a poem in the river; her first work was 'Río Grande de Loíza', one of the poems of Poema en veinte surcos (1938). The pin is the river near its mouth",
        "波多黎各流量最大的河，从卡耶山流向大西洋，全长约 64 公里，经过卡瓜斯、卡罗来纳和洛伊萨，在圣胡安以东几英里处入海。胡利娅·德·布尔戈斯生在卡罗来纳附近的一座农场，她说自己的童年整个就是河里的一首诗；她的第一部作品就是《洛伊萨大河》，收在《二十道犁沟里的诗》（1938）里。图钉标在河口附近"),
]
lines = [
    S("pr-charca-s1", "la-charca", ["pr-penuelas"],
      "A naturalist novel of rural Puerto Rico (1894): underdevelopment and neglect, landowners who exploit the poor, the loss of morals, violence and the deep decay of people's lives, in a choral book where every character, Silvina, Marcelo, Ciro, Leandra, Gaspar and the rest, counts as a lead and nature itself is one more character.",
      "一部写波多黎各乡村的自然主义小说（1894）：落后与边缘，地主对穷人的盘剥，道德的沦丧，暴力，人的深深堕落。这是一部群像小说，西尔维娜、马塞洛、西罗、莱安德拉、加斯帕尔……每个人物都可以算作主角，连大自然本身也是其中一个角色。",
      "nature itself is one more character", "连大自然本身也是其中一个角色", WES + "La_charca"),
    S("pr-macun-s1", "when-i-was-puerto-rican", ["pr-macun"],
      "Esmeralda, the eldest of her parents' children, grows up in Macún while her mother suspects her father of an affair; when her brother Raymond is badly hurt in a bicycle accident, her mother takes the children to New York for better doctors, where Esmeralda meets racism and a new language. The memoir ends with her audition for New York's Performing Arts High School.",
      "埃斯梅拉达是父母共同的孩子里最大的一个，在马昆长大，母亲一直怀疑父亲有外遇。弟弟雷蒙德骑自行车出了严重事故，母亲为了让他得到更好的治疗，带着孩子们去了纽约；在那里，埃斯梅拉达遭遇了种族歧视，也得从头学一门新语言。回忆录以她去纽约表演艺术高中面试结尾。",
      "Macún", "马昆", W + "When_I_Was_Puerto_Rican"),
    S("pr-loiza-s1", "poema-en-veinte-surcos", ["pr-rio-grande-de-loiza"],
      "Julia de Burgos (1914–1953), poet, journalist and advocate of Puerto Rican independence, was born the eldest of thirteen children on a farm near Carolina, a town the Río Grande de Loíza runs through. Her childhood, she said, was all a poem in the river and a river in the poem of her first dreams, and her first work was 'Río Grande de Loíza'.",
      "胡利娅·德·布尔戈斯（1914—1953）是诗人、记者，也是波多黎各独立的倡导者。她生在卡罗来纳附近的一座农场，是十三个孩子里的老大；洛伊萨大河就流经卡罗来纳。她说，她的童年整个就是河里的一首诗，是她最初的梦里那首诗里的一条河；她的第一部作品就是《洛伊萨大河》。",
      "Río Grande de Loíza", "洛伊萨大河", W + "Julia_de_Burgos"),
]
T["pr"] = (books, places, lines)

# ---------------------------------------------------------------- Faroe Islands
init("fo")
books = [
    BK("barbara-jacobsen", "Barbara", "芭芭拉", None, "Jørgen-Frantz Jacobsen", "约恩-弗朗茨·雅各布森", "1939", "da", False, None, ["Beinta Broberg", "Pastor Poul"]),
    BK("lost-musicians", "The Lost Musicians", "迷失的乐师", "De fortabte spillemænd", "William Heinesen", "威廉·海内森", "1950", "da", False, None, ["De fortabte spillemænd", "Orfeus"]),
    BK("old-man-and-his-sons", "The Old Man and His Sons", "父子行", "Feðgar á ferð", "Heðin Brú", "赫丁·布鲁", "1940", "fo", False, None, ["Feðgar á ferð", "Fattigmandsære"]),
]
places = [
    b.ORIG("fo-torshavn", "Tórshavn", "托尔斯港", 62.01166667, -6.7675, WK("Tórshavn"), W + "T%C3%B3rshavn",
        "Capital and largest town of the Faroe Islands. William Heinesen, who once called it 'the navel of the world', set nearly all his writing here, among them The Lost Musicians (1950), its amateur musicians up against the temperance zealots in the early 20th century. Jørgen-Frantz Jacobsen, born here in 1900, opens Barbara with the ship Fortuna bringing the new pastor into its harbour. The pin is the town",
        "法罗群岛的首府和最大的城镇。威廉·海内森曾称它为“世界的肚脐”，他几乎所有作品都发生在这里，包括《迷失的乐师》（1950）：二十世纪初，一群业余乐师和禁酒运动的狂热分子针锋相对。1900 年生于此地的约恩-弗朗茨·雅各布森，让《芭芭拉》从“福尔图娜号”载着新牧师驶进这里的港口开始。图钉标在城里"),
    b.PROTO("fo-midvagur", "Miðvágur", "米兹瓦古尔", 62.05111111, -7.19388889, WK("Miðvágur"), W + "Mi%C3%B0v%C3%A1gur",
        "Largest village of Vágar, on the island's south coast, with Kálvalíð, a turf-roofed house probably from the end of the Middle Ages that is now a museum. Beinta Broberg (1667–1752), a pastor's wife of Miðvágur whom legend made the ruin of her husbands, all of them priests, is held to be the model for Barbara, the best-known Faroese novel, whose pastor comes to the parish of Vágar. The pin is the village",
        "瓦加尔岛上最大的村子，在岛的南岸，村里的卡尔瓦利兹是一座草皮屋顶的老房子，大概建于中世纪末，如今是博物馆。米兹瓦古尔的牧师妻子拜因塔·布罗贝格（1667—1752）在传说里害了她那几任当牧师的丈夫，一般认为她就是最有名的法罗小说《芭芭拉》主人公的原型；小说里的牧师就是来瓦加尔教区上任的。图钉标在村里",
        book_ids=["barbara-jacobsen"]),
    b.PIL("fo-skalavik", "Skálavík", "斯卡拉维克", 61.83333333, -6.65, WK("Skálavík"), W + "Sk%C3%A1lav%C3%ADk",
        "Village on the east coast of Sandoy, named for its bowl-shaped bay, with a stone church of 1891. Heðin Brú, the pen name of Hans Jacob Jacobsen, was born here in 1901 and fished before he became an agricultural adviser; his The Old Man and His Sons (1940) was voted the Faroese book of the twentieth century and was the first novel translated from Faroese into English. The pin is the village",
        "桑德岛东岸的村子，因为碗形的海湾得名，有一座 1891 年的石砌教堂。赫丁·布鲁是汉斯·雅各布·雅各布森的笔名，他 1901 年生在这里，打过鱼，后来当了农业顾问；他的《父子行》（1940）被法罗人选为二十世纪之书，也是第一部从法罗语译成英文的小说。图钉标在村里",
        ["old-man-and-his-sons"]),
]
lines = [
    S("fo-barbara-s1", "barbara-jacobsen", ["fo-torshavn"],
      "The ship Fortuna comes into Tórshavn bringing Poul, the new pastor for Vágar, and the town turns out to meet it. Among the crowd is Barbara, the widow of two pastors, blamed by many for their early deaths. Poul is warned about her but falls for her; her feelings for him are real, yet she cannot resist other men. Jacobsen died in 1938 before he had finished it, and his friend William Heinesen saw it through to print.",
      "“福尔图娜号”驶进托尔斯港，送来了瓦加尔教区的新牧师波尔，全城的人都出来迎接。人群里有芭芭拉——两任牧师的遗孀，许多人把两人的早逝怪到她头上。波尔受了告诫，却还是爱上了她；她对他的感情是真的，可她抵挡不住别的男人。雅各布森 1938 年去世时还没写完这本书，是他的朋友威廉·海内森把它付印的。",
      "Fortuna", "福尔图娜号", W + "J%C3%B8rgen-Frantz_Jacobsen"),
    S("fo-barbara-s2", "barbara-jacobsen", ["fo-midvagur"],
      "The novel grows out of an eighteenth-century Faroese legend of Beinta Broberg, or Benthe, said to have been cruel to her three husbands, all of them priests, and to have caused their deaths; a fourth broke off the engagement before the wedding. Jacobsen's Barbara is a pastor's widow of twenty-eight whom gossip blames for the deaths of her two pastor husbands.",
      "小说取材于十八世纪的一个法罗传说：拜因塔·布罗贝格（又名本特）据说对她的三任丈夫都很恶毒——三个人都是牧师——还害死了他们；第四个牧师在婚前就解除了婚约。雅各布森笔下的芭芭拉是一个二十八岁的牧师遗孀，闲言碎语说她害死了前两任当牧师的丈夫。",
      "Beinta Broberg", "拜因塔·布罗贝格", WDA + "Barbara_(roman)"),
    S("fo-musicians-s1", "lost-musicians", ["fo-torshavn"],
      "In Tórshavn, never named but plain to see, in the early twentieth century, a band of dreamers gathered round amateur musicians, among them the brothers Moritz, Sirius and Little Kornelius, lives for music and pleasure against the Lutheran zealots of the temperance movement. At the end Orfeus, Moritz's gifted son, sails for Denmark to study music. The book is laid out in four 'movements'.",
      "二十世纪初的托尔斯港——书里没有点名，但一看便知——一群做梦的人围着几位业余乐师，其中有莫里茨、西里乌斯和小科尔内柳斯三兄弟，他们为音乐和欢乐而活，和禁酒运动里的路德宗狂热分子作对。书的结尾，莫里茨极有天分的儿子奥菲斯乘船去丹麦学音乐。全书分为四个“乐章”。",
      "four 'movements'", "四个“乐章”", W + "The_Lost_Musicians"),
    S("fo-fedgar-s1", "old-man-and-his-sons", ["fo-skalavik"],
      "A tale of a rural society turning into a modern nation of fisheries, and of the quarrels between the generations that come with it. John F. West's English translation of 1970 was the first of any Faroese novel; the book has been translated into nine languages.",
      "讲一个农村社会如何变成以渔业为生的现代国家，以及随之而来的两代人之间的冲突。约翰·F·韦斯特 1970 年的英译本，是第一部被译成英文的法罗语小说；这本书一共被译成了九种语言。",
      "fisheries", "渔业", W + "The_Old_Man_and_his_Sons_(novel)"),
]
T["fo"] = (books, places, lines)

# ---------------------------------------------------------------- French Polynesia
init("pf")
books = [
    BK("typee", "Typee", "泰比", None, "Herman Melville", "赫尔曼·梅尔维尔", "1846", "en", True, PGU + "1900", ["Typee: A Peep at Polynesian Life", "Tommo", "Toby", "Nuku Hiva"]),
    BK("omoo", "Omoo", "奥穆", None, "Herman Melville", "赫尔曼·梅尔维尔", "1847", "en", True, PGU + "4045", ["Omoo: A Narrative of Adventures in the South Seas", "Tahiti"]),
    BK("mariage-de-loti", "The Marriage of Loti", "洛蒂的婚礼", "Le Mariage de Loti", "Pierre Loti", "皮埃尔·洛蒂", "1880", "fr", True, PGU + "7263", ["Le Mariage de Loti", "Rarahu", "Tahiti"]),
    BK("noa-noa", "Noa Noa", "诺阿诺阿", "Noa Noa", "Paul Gauguin", "保罗·高更", "1901", "fr", True, WSF + "Noa_Noa", ["Gauguin", "Tahiti"]),
]
places = [
    b.ORIG("pf-taipivai", "Taipivai (Nuku Hiva)", "泰皮瓦伊（努库希瓦岛）", -8.87308611, -140.06098333, WK("Taipivai"), W + "Taipivai",
        "Valley and settlement on Nuku Hiva in the Marquesas, following the stream down from the island's mountains; once known as Taipi. In 1842 the young Herman Melville deserted his whaling ship here with his shipmate Toby Greene and spent about four weeks in the valley, the matter of his first book, Typee (1846), which made him famous as the man who lived among the cannibals. The pin is the settlement",
        "马克萨斯群岛努库希瓦岛上的山谷和村落，顺着从山里流下的溪水展开，旧称泰皮。1842 年，年轻的赫尔曼·梅尔维尔和船友托比·格林在这里逃离了捕鲸船，在山谷里待了大约四个星期；这段经历成了他的第一本书《泰比》（1846），让他以“在食人族中生活过的人”出了名。图钉标在村里"),
    b.ORIG("pf-papeete", "Papeete", "帕皮提", -17.535, -149.5696, WK("Papeete"), W + "Papeete",
        "Capital of French Polynesia, on Tahiti. Melville's Omoo (1847) brings his whaler into its harbour in 1842, where a third of the mutinous crew end up in the island's jail; Pierre Loti, posted here for two months as a young naval officer in 1872, made it the scene of Le Mariage de Loti (1880); and Paul Gauguin soon found its colonial life a burden, as he tells in Noa Noa, and set up his studio at Mataiea, 45 km away. The pin is the city",
        "法属波利尼西亚的首府，在塔希提岛上。梅尔维尔的《奥穆》（1847）让他的捕鲸船在 1842 年驶进这里的港口，哗变的船员有三分之一被关进了岛上的监狱；皮埃尔·洛蒂 1872 年作为年轻海军军官在这里驻扎了两个月，后来把它写成了《洛蒂的婚礼》（1880）的舞台；保罗·高更很快就受不了这里的殖民地生活——他在《诺阿诺阿》里写过这段——把画室搬到了 45 公里外的马塔伊亚。图钉标在城里"),
    b.PIL("pf-atuona", "Atuona (Hiva Oa)", "阿图奥纳（希瓦瓦岛）", -9.80305556, -139.03972222, WK("Atuona"), W + "Atuona",
        "Village on Atuona Bay on the south side of Hiva Oa in the Marquesas, under the 1,213 m peak of Temetiu. It was Paul Gauguin's last home: he died here in 1903 and is buried in the Calvary Cemetery above the town, where the singer Jacques Brel also lies; a Paul Gauguin Cultural Centre opened in 2003. The pin is the village",
        "马克萨斯群岛希瓦瓦岛南岸阿图奥纳湾边的村子，背后是 1213 米高的泰梅蒂乌峰。这里是保罗·高更最后的家：他 1903 年死在这里，葬在俯瞰小镇的髑髅地墓园，歌手雅克·布雷尔也葬在那里；2003 年这里建成了保罗·高更文化中心。图钉标在村里",
        ["noa-noa"]),
]
lines = [
    Q("pf-typee-x1", "typee", ["pf-taipivai"], "Chapter Eleven", "第十一章", "Project Gutenberg 1900, Typee",
      P("pg", "1900", "Was it possible that, after all", "unrelenting tribe of savages?"), "the terrible valley of Typee",
      "难道真有这种可能：经历了这一切波折之后，我们竟真的落进了可怕的泰比山谷，落进了那个凶猛无情的野蛮部族手里？",
      "可怕的泰比山谷"),
    Q("pf-omoo-x1", "omoo", ["pf-papeete"], "Chapter XIX", "第十九章", "Project Gutenberg 4045, Omoo",
      P("pg", "4045", "With all our light sails wooingly spread", "came into view."), "Papeetee, the village metropolis of Tahiti",
      "我们张起所有轻帆，迎风撩人地展开，一路向前，直到用医生的望远镜望见了帕皮提——塔希提那座村庄般的首府。",
      "帕皮提——塔希提那座村庄般的首府"),
    G("pf-loti-x1", "mariage-de-loti", ["pf-papeete"], "Part One, Loti's letter to his sister", "第一部，洛蒂给姐姐的信",
      "Project Gutenberg 7263, Le Mariage de Loti",
      P("pg", "7263", "C'est bien Papeete, cependant", "qui était connu."), "C'est bien Papeete",
      "It is Papeete all right; that palace of the queen, over there under the greenery, this bay with its tall palms, these high mountains with their jagged outlines: all of it was what I knew.",
      "It is Papeete all right",
      "这确实就是帕皮提：那边绿荫下女王的宫殿，这片长着高大棕榈的海湾，这些轮廓参差的高山——这一切都是我早就认识的。",
      "这确实就是帕皮提"),
    G("pf-noanoa-x1", "noa-noa", ["pf-papeete"], "'Le conteur parle'", "《讲述者开口》", "French Wikisource, Noa Noa (1901)",
      P("wsfr", "noanoa2", "La vie, à Papeete", "affranchir !"), "La vie, à Papeete",
      "Life in Papeete soon became a burden to me. It was Europe, the very Europe I had thought I was freeing myself from!",
      "Life in Papeete",
      "在帕皮提的生活很快就让我难以忍受。那就是欧洲——正是我以为自己已经摆脱了的那个欧洲！",
      "在帕皮提的生活"),
    S("pf-gauguin-s1", "noa-noa", ["pf-atuona"],
      "Gauguin's travelogue of his first years in Tahiti, published in 1901 with Charles Morice and first conceived as a commentary on his paintings. Modern critics hold that it is partly invented and partly borrowed. He ended his life far from Tahiti, in Atuona on Hiva Oa, where he died in 1903.",
      "高更记述他在塔希提最初几年的游记，1901 年和夏尔·莫里斯一起出版，最初是打算给他的画作写的说明。现代评论家认为书里有些是虚构的，有些是借来的。他最后远离塔希提，死在希瓦瓦岛的阿图奥纳，那是 1903 年。",
      "Atuona", "阿图奥纳", W + "Paul_Gauguin ; " + W + "Atuona"),
]
T["pf"] = (books, places, lines)

# ---------------------------------------------------------------- Isle of Man
init("im")
books = [
    BK("the-manxman", "The Manxman", "马恩岛人", None, "Hall Caine", "霍尔·凯恩", "1894", "en", True, PGU + "25570", ["Pete Quilliam", "Philip Christian", "Kate Cregeen"]),
    BK("the-deemster", "The Deemster", "马恩岛法官", None, "Hall Caine", "霍尔·凯恩", "1887", "en", True, PGU + "35781", ["Dan Mylrea", "Mona", "Ewan"]),
]
places = [
    b.ORIG("im-ramsey", "Ramsey", "拉姆齐", 54.321111, -4.384444, WK("Ramsey, Isle of Man"), W + "Ramsey,_Isle_of_Man",
        "Coastal town in the north of the Isle of Man, with one of the island's biggest harbours. Hall Caine's The Manxman (1894), the love triangle of Kate Cregeen, the good-hearted Pete Quilliam and his cultured cousin Philip Christian, begins in Sulby, where Kate's parents live, and much of its later action is in Ramsey, where Pete and Kate make their home and Philip's family house stands at Ballure. The pin is the town",
        "马恩岛北部的海滨小城，有岛上最大的港口之一。霍尔·凯恩的《马恩岛人》（1894）写凯特·克雷金、心地善良的皮特·奎廉和他受过良好教育的表兄菲利普·克里斯琴之间的三角恋：故事从凯特父母住的萨尔比开始，后来大部分发生在拉姆齐——皮特和凯特在这里安家，菲利普家的宅子在这里的巴卢尔。图钉标在城里"),
    b.ORIG("im-peel-castle", "Peel Castle", "皮尔城堡", 54.22638889, -4.69916667, WK("Peel Castle"), W + "Peel_Castle",
        "Castle on St Patrick's Isle at Peel, joined to the town by a causeway, first built by Norwegians in the 11th century under King Magnus Barefoot. In Hall Caine's The Deemster (1887), set in the late 17th and early 18th centuries, the Bishop's son Dan Mylrea gives himself up for his cousin Ewan's death and is taken to Peel Castle to await trial. The pin is the castle",
        "皮尔圣帕特里克岛上的城堡，有堤道和小城相连，最早由挪威人在 11 世纪“赤脚王”马格努斯统治时修建。霍尔·凯恩的《马恩岛法官》（1887）以 17 世纪末、18 世纪初为背景：主教的儿子丹·迈尔雷亚为表兄伊万之死投案自首，被押到皮尔城堡等候审判。图钉标在城堡",
        offshore_island=True),
    b.PIL("im-greeba-castle", "Greeba Castle", "格里巴城堡", 54.19305556, -4.58888889, WK("Greeba Castle"), W + "Greeba_Castle",
        "House on the main A1 Peel road in the parish of German, under Greeba Mountain. Hall Caine, the Manx novelist of The Deemster and The Manxman, rented it for six months when he moved to the island in 1894, bought it in 1896 and lived here until his death in 1931. The pin is the house",
        "德国教区 A1 皮尔公路边的一座宅子，背靠格里巴山。写《马恩岛法官》和《马恩岛人》的马恩岛小说家霍尔·凯恩 1894 年搬到岛上时租住了这里六个月，1896 年把它买下，一直住到 1931 年去世。图钉标在宅子",
        ["the-deemster", "the-manxman"]),
]
lines = [
    Q("im-manxman-x1", "the-manxman", ["im-ramsey"], "Part I, chapter I", "第一部第一章", "Project Gutenberg 25570, The Manxman",
      P("pg", "25570", "Her name was Mona Crellin", "jovial spirits of the town."), "half a mile south of Ramsey",
      "她叫莫娜·克雷林，住在拉姆齐以南半英里的巴卢尔宅子所在的山坡上，是一个人称“比利·巴卢尔”的退休船长的女儿；这位船长和镇上所有爱热闹的人都称兄道弟。",
      "拉姆齐以南半英里"),
    Q("im-deemster-x1", "the-deemster", ["im-peel-castle"], "Chapter XXXVI", "第三十六章", "Project Gutenberg 35781, The Deemster",
      P("pg", "35781", "Toward half-past ten old Paton Gorry", "the dungeon of Peel Castle."), "the dungeon of Peel Castle",
      "快到十点半的时候，老帕顿·戈里——教会法庭的传票吏——走下那段又窄又曲折的台阶，下到皮尔城堡的地牢里。",
      "皮尔城堡的地牢"),
    Q("im-deemster-x2", "the-deemster", ["im-greeba-castle"], "Chapter XXXVI", "第三十六章", "Project Gutenberg 35781, The Deemster",
      P("pg", "35781", "The mountain was called Greeba", "the native word for grief."), "The mountain was called Greeba",
      "那座山叫格里巴，在本地话里就是“悲伤”的意思。",
      "那座山叫格里巴"),
]
T["im"] = (books, places, lines)

# ---------------------------------------------------------------- write
def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
have_b, have_p = set(), set()
for f in glob.glob("data/*/books.js"): have_b |= ids_in(f)
for f in glob.glob("data/*/places.js"): have_p |= ids_in(f)
for cc, (bk, pl, ln) in T.items():
    nb, np_ = {x["id"] for x in bk}, {x["id"] for x in pl}
    assert not nb & have_b, nb & have_b
    assert not np_ & have_p, np_ & have_p
    for l in ln: assert l["book_id"] in nb and set(l["place_ids"]) <= np_, l["id"]
    assert {l["book_id"] for l in ln} == nb, cc
    assert all(any(p["id"] in l["place_ids"] for l in ln) for p in pl), cc

NAMES = {"pr": "Puerto Rico", "fo": "Faroe Islands", "pf": "French Polynesia", "im": "Isle of Man"}
def write(cc, name, key, entries, extra=""):
    p = os.path.join("data", cc, name)
    assert not os.path.exists(p), ("already there", p)
    with open(p + ".new", "w", encoding="utf-8") as fh:
        fh.write(f"// {NAMES[cc]}, hand-written content (tools/content/batches/add_territories_1206.py, {DATE}).\n" + extra
                 + "window.RA_DATA = window.RA_DATA || {};\nwindow.RA_DATA." + key + " = [\n"
                 + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n")
    os.replace(p + ".new", p)
for cc, (bk, pl, ln) in T.items():
    write(cc, "books.js", "books", bk)
    write(cc, "places.js", "places", pl, "// Each place's admin-1 region is worked out from its coordinates by app.js.\n")
    write(cc, "lines.js", "lines", ln)
    print(cc, len(bk), "books,", len(pl), "places,", len(ln), "lines")
