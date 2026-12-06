"""12-05: excerpts for the Brazilian books that had none (the reader asked 12-05 to fill the books with no excerpts, the
biggest gaps first, translated and marked draft). Public-domain books: a passage cut from Portuguese Wikisource (never
typed), the original with our own English and Chinese (translation "own"). Books still in copyright: a scene note in
our own words in both languages (kind: scene), checked against the Wikipedia article in fact_source. All status draft.
Brazil's books live in data/sa/books.js.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_br_1205.py"""
import os, sys, re
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); import batchlib as b
ROOT = os.getcwd()
b.init(ROOT, os.path.join(ROOT, "cache/wspt"), "br", "2026-12-05")
W = "https://en.wikipedia.org/wiki/"
WPT = "https://pt.wikipedia.org/wiki/"
WSU = "https://pt.wikisource.org/wiki/"
D = ", 2026-12-05"
P = b.prose

def G(id, book, places, loc, loc_zh, src, orig, hl_o, en, hl_en, zh, hl_zh):
    assert hl_o in orig, (id, hl_o); assert hl_en in en, (id, hl_en); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_orig=orig, highlight_orig=[hl_o],
                text_en=en, highlight_en=[hl_en], text_zh=zh, highlight_zh=[hl_zh], translation="own", status="draft", checked=src + D)
def S(id, book, places, en, zh, hl, hl_zh, src, loc="The book", loc_zh="全书"):
    assert hl in en, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, kind="scene", book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=en, text_zh=zh,
                highlight_en=[hl], highlight_zh=[hl_zh], status="draft", fact_source=src)

SRC = {"barren-lives": WSU + "Vidas_S%C3%AAcas", "macunaima": WSU + "Macuna%C3%ADma/1928",
       "policarpo-quaresma": WSU + "Triste_Fim_de_Policarpo_Quaresma"}
bp = os.path.join(ROOT, "data/sa/books.js"); bs = open(bp, encoding="utf-8").read()
for bid, url in SRC.items():
    head = 'id: "%s", ' % bid
    line = bs.split(head)[1].split("\n")[0]
    if "source_url: null" in line:
        bs = bs.replace(head + line, head + line.replace("source_url: null", 'source_url: "%s"' % url, 1), 1)
open(bp, "w", encoding="utf-8").write(bs)

E = [
 G("br-vs-x1", "barren-lives", ["br-graciliano-ramos-house"], "Chapter 1, “Moving On”", "第 1 章《迁徙》", "Portuguese Wikisource, Vidas Sêcas/Mudança (José Olympio, 2nd ed., 1947)",
   P("vidas1", "Arrastaram-se para lá, devagar", "iam atrás."), "a cachorra Baleia",
   "They dragged themselves towards it, slowly: Sinhá Vitória with the younger boy astride her hip and the tin trunk on her head; Fabiano gloomy and bow-legged, the game bag slung across him, the gourd hanging from a strap fastened to his belt, the flintlock on his shoulder. The older boy and the dog Baleia came behind.",
   "the dog Baleia",
   "他们慢慢地朝那边挪过去：维多利亚大婶把小儿子跨坐在胯上，头顶着铁皮箱子；法比亚诺阴沉着脸，罗圈着腿，斜挎着猎袋，水瓢用一根皮带挂在腰带上，肩上扛着燧发枪。大儿子和母狗巴莱雅跟在后面。",
   "母狗巴莱雅"),
 G("br-mac-x1", "macunaima", ["br-casa-mario-de-andrade"], "Chapter I, opening", "第 1 章开头", "Portuguese Wikisource, Macunaíma/1928/I",
   P("macu1", "No fundo do mato-virgem", "chamaram de Macunaíma."), "heroi da nossa gente",
   "Deep in the virgin forest Macunaíma was born, hero of our people. He was jet black and the son of the fear of the night. There came a moment when the silence, listening to the murmur of the Uraricoera, grew so great that the Tapanhumas woman gave birth to an ugly child. That child is the one they called Macunaíma.",
   "hero of our people",
   "在原始森林的深处，诞生了马库纳伊玛——我们民族的英雄。他漆黑漆黑，是黑夜恐惧的儿子。有那么一刻，寂静听着乌拉里科埃拉河的低语，静得出奇，塔潘尤马斯部落的女人便生下了一个丑孩子。这孩子，就是大家叫作马库纳伊玛的那个。",
   "我们民族的英雄"),
 G("br-pq-x1", "policarpo-quaresma", ["br-rio-de-janeiro"], "Part One, Chapter I, “The Guitar Lesson”", "第一部第 1 章《吉他课》", "Portuguese Wikisource, Triste Fim de Policarpo Quaresma/I/I",
   P("poli1", "Como de hábito, Policarpo Quaresma", "padaria francesa."), "Major Quaresma",
   "As usual, Policarpo Quaresma, better known as Major Quaresma, arrived home at a quarter past four in the afternoon. It had been happening for more than twenty years. Leaving the War Arsenal, where he was under-secretary, he would pick up a little fruit at the pastry shops, buy a cheese now and then, and always the bread from the French bakery.",
   "Major Quaresma",
   "照老习惯，波利卡波·夸雷斯马——大家更常叫他“夸雷斯马少校”——下午四点一刻到家。二十多年来天天如此。他从兵工厂下班（他在那里当副秘书），总要在糕点铺买点水果，有时买一块奶酪，面包则一定是法国面包房的。",
   "夸雷斯马少校"),

 S("br-gs-s1", "the-devil-to-pay-in-the-backlands", ["br-guimaraes-rosa-museum"],
   "Riobaldo, once a jagunço, a hired gunman of the sertão, the dry backlands of Minas Gerais and Bahia, and now an old rancher, tells his long story to a silent visitor from the city, in one unbroken stretch with no chapters.",
   "当过“雇佣枪手”的里奥巴尔多，如今是个老牧场主，在米纳斯吉拉斯和巴伊亚干旱的腹地，对一位从城里来、始终不出声的客人讲述他漫长的一生；全书一气呵成，不分章节。",
   "jagunço", "雇佣枪手", W + "The_Devil_to_Pay_in_the_Backlands"),
 S("br-hs-s1", "the-hour-of-the-star", ["br-clarice-statue"],
   "The narrator, Rodrigo S. M., struggles to begin the story of Macabéa, a nineteen-year-old orphan from Alagoas who lives in a cramped tenement on Acre Street in Rio de Janeiro and works, very badly, as a typist.",
   "叙述者罗德里戈·S. M. 好不容易才开始讲马卡贝娅的故事：她是来自阿拉戈斯的十九岁孤女，住在里约热内卢阿克里街一间拥挤的出租屋里，当一个错误百出的打字员。",
   "Macabéa", "马卡贝娅", W + "The_Hour_of_the_Star"),
 S("br-nwh-s1", "near-to-the-wild-heart", ["br-clarice-statue"],
   "Lispector's first novel has no conventional plot: it moves in flashes between Joana's present as a young woman and her childhood, opening with the little girl in the garden making up poems for her father, wild, inventive with words, likened by turns to a bird, a snake, a wildcat, a horse and a dog.",
   "李斯佩克朵的第一部小说没有常规的情节，而是在若安娜的青年时代和童年之间闪回。开篇是小女孩在花园里给父亲编诗；她野性十足，语言上天马行空，书里一会儿把她比作鸟，一会儿比作蛇、野猫、马和狗。",
   "Joana", "若安娜", W + "Near_to_the_Wild_Heart"),
 S("br-hen-s1", "a-hen-lispector", ["br-clarice-statue"],
   "'Uma Galinha' is one of the thirteen stories in Lispector's Laços de Família (Family Ties), first published by Francisco Alves in 1960; several of them had appeared before, in Alguns Contos and in newspapers.",
   "《一只母鸡》是李斯佩克朵短篇集《家庭纽带》里的十三篇之一，这本集子 1960 年由弗朗西斯科·阿尔维斯出版社初版；其中好几篇此前已在《短篇数则》和报纸上发表过。",
   "Laços de Família", "《家庭纽带》", WPT + "La%C3%A7os_de_Fam%C3%ADlia_(livro)"),
 S("br-tm-s1", "tent-of-miracles", ["br-jorge-amado-foundation"],
   "In 1968 a famous Columbia University professor arrives in Brazil full of praise for Pedro Archanjo, a long-forgotten self-taught Bahian writer and social scientist, and announces that it is his centenary, setting off a stampede to find out who Archanjo was and to profit from him.",
   "1968 年，一位哥伦比亚大学的名教授来到巴西，对早已被遗忘的巴伊亚自学成才的作家、社会学家佩德罗·阿尔尚若赞不绝口，还宣布这一年是他的百年诞辰——于是人人争着去打听阿尔尚若是谁，想从他身上捞好处。",
   "Pedro Archanjo", "佩德罗·阿尔尚若", W + "Tent_of_Miracles_(novel)"),
 S("br-omd-s1", "obscene-madame-d", ["br-casa-do-sol"],
   "One of the prose works Hilst wrote after she withdrew to the Casa do Sol, the estate she built near Campinas to give her life to writing; like several of her books it reached English-language readers only after her death, as The Obscene Madame D.",
   "这是希尔斯特隐居“太阳之家”后写的散文作品之一——那是她在坎皮纳斯郊外建的庄园，为的是把一生交给写作；和她的好几本书一样，它在她去世后才以《淫秽的D夫人》之名来到英语读者面前。",
   "Casa do Sol", "太阳之家", W + "Hilda_Hilst"),
 S("br-sb-s1", "sao-bernardo", ["br-graciliano-ramos-house"],
   "Paulo Honório, a simple but ambitious man, claws his way up to become a great landowner in the sertão of Alagoas. He marries Madalena to get an heir, cannot understand her humane way of seeing the world, and tries to crush her with his authority.",
   "保罗·奥诺里奥是个朴实却野心勃勃的人，一步步爬上去，成了阿拉戈斯腹地的大庄园主。他娶马达莱娜是为了要个继承人，却理解不了她看待世界的那份仁厚，便想用自己的专横把她压垮。",
   "Paulo Honório", "保罗·奥诺里奥", WPT + "S._Bernardo_(romance)"),
 S("br-weow-s1", "war-of-the-end-of-the-world", ["br-canudos"],
   "In the backlands of Bahia, after a terrible drought and the end of slavery, the poor flock to Antônio Conselheiro, 'the Counselor', who preaches that the end of the world is near and that the new republic is the devil's work; on a seized fazenda at Canudos his followers build a large town and beat back one military expedition after another.",
   "巴伊亚腹地，大旱之后，奴隶制又刚废除，穷人纷纷投奔“劝世者”安东尼奥·孔塞列罗：他宣讲世界末日就要来临，新成立的共和国是魔鬼的杰作。他的追随者占了卡努杜斯的一座庄园，建起一座大城，一次又一次打退前来征讨的军队。",
   "Canudos", "卡努杜斯", W + "The_War_of_the_End_of_the_World"),
]
p = b.data("lines.js"); s = open(p, encoding="utf-8").read()
have = set(re.findall(r'id: "([^"]+)"', s))
assert not have & {e["id"] for e in E}, have & {e["id"] for e in E}
assert len({e["id"] for e in E}) == len(E)
b.append(p, E, "12-05: excerpts for books that had none (Portuguese originals with our English and Chinese; scene notes for books in copyright), all draft")
print("added", len(E), "books", len({e["book_id"] for e in E}))
for e in E[:3]: print("--", e["id"]); print(e["text_orig"])
