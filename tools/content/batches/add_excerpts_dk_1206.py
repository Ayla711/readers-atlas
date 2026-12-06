"""12-06: excerpts for the books pinned to Danish places that had none (all of Europe in one go). Public-domain books
with a text here: a passage cut from Danish Wikisource, with our own English and Chinese. Books in copyright, and the
public-domain books with no usable Danish text here (Andersen's memoir, Either/Or, Jeppe on the Hill, Niels Lyhne, The
Word): a scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_dk_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("dk")
WSD, WDA = "https://da.wikisource.org/wiki/", "https://da.wikipedia.org/wiki/"
sources({"emperors-new-clothes": WSD + "Keiserens_nye_Kl%C3%A6der", "wild-swans-andersen": WSD + "De_vilde_Svaner"})
E = [
 G("dk-ugly-x1", "ugly-duckling", ["dk-andersen-hus"], "Opening", "开头", "Danish Wikisource, Den grimme Ælling",
   P("wsda", "ugly", "Der var saa deiligt ude paa Landet", "lært af sin Moder."), "ude paa Landet",
   "It was so lovely out in the country; it was summer, the wheat stood yellow, the oats green, the hay had been put up in stacks down in the green meadows, and there the stork walked on his long red legs and chattered Egyptian, for that was the language he had learned from his mother.",
   "out in the country",
   "乡下真美啊；那是夏天，麦子黄了，燕麦还绿着，干草在下面绿色的草地上堆成了垛，鹳鸟迈着它那又长又红的腿走来走去，说着埃及话——那是它从妈妈那里学来的语言。",
   "乡下"),
 G("dk-kejser-x1", "emperors-new-clothes", ["dk-andersen-hus"], "Opening", "开头", "Danish Wikisource, Keiserens nye Klæder",
   P("wsda", "kejser", "For mange Aar siden levede en Keiser", "for ret at blive pyntet."), "smukke nye Klæder",
   "Many years ago there lived an Emperor who was so tremendously fond of fine new clothes that he spent all his money on being well dressed.",
   "fine new clothes",
   "很多年以前，有一位皇帝，他非常喜欢漂亮的新衣服，把所有的钱都花在了打扮上。",
   "漂亮的新衣服"),
 G("dk-svaner-x1", "wild-swans-andersen", ["dk-andersen-hus"], "Opening", "开头", "Danish Wikisource, De vilde Svaner",
   P("wsda", "svaner", "Langtborte herfra", "een Datter, Elisa."), "elleve Sønner",
   "Far away from here, where the swallows fly when we have winter, there lived a King who had eleven sons and one daughter, Elisa.",
   "eleven sons",
   "离这儿很远很远的地方，就是我们这里过冬时燕子飞去的地方，住着一位国王，他有十一个儿子和一个女儿，叫艾丽莎。",
   "十一个儿子"),
 G("dk-guld-x1", "golden-horns", ["dk-gallehus"], "Opening, lines 1–8", "开头第 1—8 行", "Danish Wikisource, Guldhornene",
   V("wsda", "guld", "De higer og søger", 8), "De higer og søger",
   "They seek and they search\nin old books,\nin opened barrows\nwith peering eye,\non swords and shields\nin mouldering ramparts,\non rune-stones\namong crumbling bones.",
   "They seek and they search",
   "他们寻寻觅觅，\n在古老的书里，\n在掘开的坟丘里，\n睁着窥探的眼睛，\n在剑上，在盾上，\n在腐朽的土垒里，\n在如尼石碑上，\n在碎裂的白骨间。",
   "他们寻寻觅觅"),

 S("dk-eventyr-s1", "fairy-tale-of-my-life", ["dk-andersen-hus"],
   "Andersen's autobiography, finished on his fiftieth birthday, 2 April 1855, and published that year. It opens by calling his life a beautiful fairy tale, rich and blissful, yet it also shows how complicated and contradictory his mind was.",
   "安徒生的自传，在他五十岁生日——1855 年 4 月 2 日——那天完稿，当年出版。开头说他的一生是一个美丽的童话，丰富而幸福，可书里也显出他那颗复杂而充满矛盾的心。",
   "fiftieth birthday", "五十岁生日", WDA + "Mit_Livs_Eventyr"),
 S("dk-either-s1", "either-or", ["dk-assistens"],
   "Kierkegaard's first published work, in two volumes of 1843 under the pseudonymous editorship of 'Victor Eremita', sets two views of life against each other, each written by its own fictional author: the essentially hedonistic aesthetic life and the ethical life founded on commitment.",
   "克尔凯郭尔出版的第一部作品，1843 年分两卷问世，假托“隐士维克多”编辑。书里让两种人生观彼此对照，各由一位虚构的作者执笔：本质上享乐主义的审美人生，和以承担为根基的伦理人生。",
   "Victor Eremita", "隐士维克多", W + "Either/Or_(Kierkegaard_book)"),
 S("dk-jeppe-s1", "jeppe-on-the-hill", ["dk-soro"],
   "Jeppe, a peasant bullied by his wife Nille and exploited by his masters, is sent off to buy soap, drinks all his money away at Jakob Skomager's inn and is found dead drunk by the baron and his servants, who carry him to the castle as a joke and dress him as a nobleman.",
   "农民耶珀受老婆妮勒欺负、被东家盘剥。老婆打发他出远门去买肥皂，他却在鞋匠雅各布的酒馆里把钱全喝光了；男爵和仆人们发现他醉得不省人事，开玩笑把他抬进城堡，给他穿上贵族的衣服。",
   "baron", "男爵", W + "Jeppe_on_the_Hill"),
 S("dk-lyhne-s1", "niels-lyhne", ["dk-thisted"],
   "A novel of the Modern Breakthrough that follows Niels Lyhne through the loss of his faith, his bereavements, and his failures as a lover and an artist, to disillusionment and death. Rilke named Jacobsen's work and the Bible as the two books most worth reading.",
   "一部“现代突破”运动的小说，跟着尼尔斯·吕内走过失去信仰、一次次丧亲、在爱情和艺术上的失败，直到幻灭与死亡。里尔克说，最值得读的两本书是《圣经》和雅各布森的作品。",
   "Modern Breakthrough", "现代突破", W + "Niels_Lyhne"),
 S("dk-ordet-s1", "ordet", ["dk-vederso"],
   "West Jutland in the 1920s: the big farmer Borgen, a Grundtvigian, will not let his son Anders marry Anne because her family belongs to the Inner Mission. Inger, who believes love conquers all, dies in childbirth, and at her coffin the mad Johannes cries out to the Lord for a miracle.",
   "二十年代的西日德兰：信奉格伦特维派的大农场主博根，不许儿子安德斯娶安妮，因为她家属于“内地会”。相信爱能战胜一切的英厄死于难产；在她的棺材旁，疯癫的约翰内斯向主呼求一个奇迹。",
   "a miracle", "奇迹", WDA + "Ordet_(skuespil)"),
 S("dk-gothic-s1", "seven-gothic-tales", ["dk-rungstedlund"],
   "Blixen's first book, published under the pen name Isak Dinesen in 1934, three years before Out of Africa: tales set mostly in the nineteenth century, among them 'The Deluge at Norderney' and 'The Supper at Elsinore'. She translated it into Danish herself.",
   "布里克森的第一本书，1934 年以伊萨克·迪内森的笔名出版，比《走出非洲》早三年。书中的故事大多发生在十九世纪，包括《诺德尼的洪水》和《埃尔西诺的晚餐》。她后来亲自把它译成了丹麦文。",
   "Isak Dinesen", "伊萨克·迪内森", W + "Seven_Gothic_Tales"),
 S("dk-anec-s1", "anecdotes-of-destiny", ["dk-rungstedlund"],
   "The last book Blixen published in her lifetime, on 12 October 1958. Two of its stories became films: 'The Immortal Story', directed by Orson Welles in 1968, and 'Babette's Feast', directed by Gabriel Axel in 1987.",
   "布里克森生前出版的最后一本书，1958 年 10 月 12 日问世。其中两篇被拍成了电影：奥逊·威尔斯 1968 年导演的《不朽的故事》，和加布里埃尔·阿克塞尔 1987 年导演的《芭贝特之宴》。",
   "Babette's Feast", "芭贝特之宴", W + "Anecdotes_of_Destiny"),
]
append("dk", E, "12-06: excerpts for books that had none (Danish originals with our English and Chinese; scene notes), all draft")
