"""12-05: excerpts for the French books that had none (the reader asked 12-05 to fill the books with no excerpts, the
biggest gaps first, translated and marked draft). Public-domain books: a passage cut from a downloaded text (Project
Gutenberg or French Wikisource, never typed), the French original with our own English and Chinese (translation "own").
Books still in copyright: a scene note in our own words in both languages (kind: scene), checked against the Wikipedia
article given in fact_source. All status draft. Public-domain books quoted here that had no full-text link get the
text the passage was cut from.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_fr_1205.py"""
import os, sys, re
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); import batchlib as b
ROOT = os.getcwd()
b.init(ROOT, os.path.join(ROOT, "cache/pg"), "fr", "2026-12-05")
W = "https://en.wikipedia.org/wiki/"
D = ", 2026-12-05"
PGU = "https://www.gutenberg.org/ebooks/"
WSU = "https://fr.wikisource.org/wiki/"

def _tx(d): b.TX = os.path.join(ROOT, "cache", d); b._cache.clear()
def PG(n, a, z): _tx("pg"); return b.prose(n, a, z)
def WS(name, a, z): _tx("wsfr"); return b.prose(name, a, z)
def PGP(n, *pairs): _tx("pg"); return b.paras(n, *pairs)
def WSP(name, *pairs): _tx("wsfr"); return b.paras(name, *pairs)
def LR(d, book, start, n, back=0):
    """n non-empty lines of a play, starting `back` lines before the line containing `start` (speaker names kept)"""
    _tx(d); ne = [b.norm(l.strip()) for l in b.flat(book)[0].split("\n") if l.strip()]
    i = [k for k, l in enumerate(ne) if start in l][0]
    return "\n".join(ne[i - back:i - back + n])
def PR(d, book, start, n, back=0):
    """n consecutive paragraphs (a prose play: speaker names are their own paragraphs)"""
    _tx(d); ps = [p for p in b.flat(book)[1] if p]
    i = [k for k, p in enumerate(ps) if start in p][0]
    return "\n".join(ps[i - back:i - back + n])
def VS(d, book, start, n): _tx(d); return "\n".join(b.verse(book, start, n))

def G(id, book, places, loc, loc_zh, src, orig, hl_o, en, hl_en, zh, hl_zh):
    assert hl_o in orig, (id, hl_o); assert hl_en in en, (id, hl_en); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_orig=orig, highlight_orig=[hl_o],
                text_en=en, highlight_en=[hl_en], text_zh=zh, highlight_zh=[hl_zh], translation="own", status="draft", checked=src + D)
def S(id, book, places, en, zh, hl, hl_zh, src, loc="The book", loc_zh="全书"):
    assert hl in en, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, kind="scene", book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=en, text_zh=zh,
                highlight_en=[hl], highlight_zh=[hl_zh], status="draft", fact_source=src)

SRC = {"fr-cousin-bette": PGU + "74126", "fr-paris-spleen": WSU + "Petits_Po%C3%A8mes_en_prose", "fr-bel-ami": PGU + "57430",
       "fr-tartuffe": PGU + "50173", "fr-misanthrope": PGU + "50173", "fr-imaginary-invalid": WSU + "Le_Malade_imaginaire",
       "fr-fables": PGU + "56327", "fr-phedre": WSU + "Ph%C3%A8dre_(Racine)", "fr-confessions": WSU + "Les_Confessions_(Rousseau)",
       "fr-dangerous-liaisons": PGU + "52006", "fr-marriage-of-figaro": PGU + "20577", "fr-jacques-the-fatalist": PGU + "39976",
       "fr-villon-testament": PGU + "12246", "fr-democracy-in-america": PGU + "30513"}
bp = b.data("books.js"); bs = open(bp, encoding="utf-8").read()
for bid, url in SRC.items():
    head = 'id: "%s", ' % bid
    line = bs.split(head)[1].split("\n")[0]
    if "source_url: null" in line:
        bs = bs.replace(head + line, head + line.replace("source_url: null", 'source_url: "%s"' % url, 1), 1)
open(bp, "w", encoding="utf-8").write(bs)

E = [
 G("fr-robur-x1", "fr-robur-conqueror", ["fr-verne-house"], "Chapter I", "第 1 章", "Project Gutenberg #5126",
   PGP(5126, ("Les deux coups de pistolet", "cependant."), ("Quels étaient ces deux gentlemen?", "au-dessous des chutes.")), "Niagara",
   "The two pistol shots went off almost at the same moment. A cow grazing fifty paces away took one of the bullets in the spine. She had nothing to do with the affair, all the same.\nWho were these two gentlemen? No one knows, and yet this would surely have been the chance to hand their names down to posterity. All one can say is that the elder was English and the younger American. As for where the harmless ruminant had just cropped her last tuft of grass, nothing could be easier: it was on the right bank of the Niagara, not far from the suspension bridge that joins the American bank to the Canadian, three miles below the falls.",
   "Niagara",
   "两声枪响几乎同时迸发。五十步外正在吃草的一头母牛，背脊上挨了一颗子弹。这事其实跟它毫无关系。\n这两位绅士是谁？没人知道——本来这倒是让他们名垂后世的好机会。只能说，年长的是英国人，年轻的是美国人。至于这头无辜的反刍动物是在哪里啃下它最后一撮草的，那再容易说不过：在尼亚加拉河右岸，离连接美国岸和加拿大岸的那座吊桥不远，瀑布下游三英里。",
   "尼亚加拉"),
 G("fr-bette-x1", "fr-cousin-bette", ["fr-maison-de-balzac"], "Opening", "开头", "Project Gutenberg #74126",
   PG(74126, "Vers le milieu du mois de juillet de l'année 1838", "garde nationale."), "rue de l'Université",
   "Towards the middle of July in the year 1838, one of those carriages lately put into service on the cab ranks of Paris and called milords was making its way along the rue de l'Université, carrying a stout man of middling height in the uniform of a captain of the National Guard.",
   "rue de l'Université",
   "1838 年 7 月中旬，一辆新近在巴黎街头揽客、名叫“米洛”的马车，正沿着大学街慢慢走着，车上坐着一个中等个子的胖男人，穿着国民自卫军上尉的制服。",
   "大学街"),
 G("fr-fadette-x1", "fr-little-fadette", ["fr-sand-nohant"], "Chapter I", "第 1 章", "Project Gutenberg #34204",
   PG(34204, "La maison du père Barbeau était bien bâtie", "deux lieues aux entours."), "un beau verger",
   "Father Barbeau's house was well built, tile-roofed, set in good air on the hillside, with a garden that paid its way and a vineyard of six days' ploughing. And behind his barn he had a fine orchard, what we call an ouche in these parts, where the fruit came thick—plums and wild cherries, pears and sorb apples. Even the walnut trees along his hedges were the oldest and biggest for two leagues around.",
   "a fine orchard",
   "巴尔博老爹的房子盖得结实，铺着瓦，坐落在山坡上通风的地方，有一块出产不错的园子，还有一片六天才犁得完的葡萄地。他的谷仓后面另有一片好果园——我们这里管它叫“乌什”——李子、野樱桃、梨和花楸果结得满满的。就连他地边上的核桃树，也是方圆两里格之内最老、最粗的。",
   "一片好果园"),
 G("fr-educ-x1", "fr-sentimental-education", ["fr-trouville"], "Part One, Chapter I", "第一部第 1 章", "Project Gutenberg #49773",
   PGP(49773, ("Ce fut comme une apparition:", "Ce fut comme une apparition:"), ("Elle était assise, au milieu du banc", "il la regarda.")),
   "Ce fut comme une apparition",
   "It was like an apparition:\nShe was sitting in the middle of the bench, all alone; or at least he could make out no one else, in the dazzle her eyes cast on him. As he passed, she raised her head; he bowed his shoulders without meaning to; and when he had sat down further along, on the same side, he looked at her.",
   "like an apparition",
   "那简直像一个幻影：\n她独自坐在长凳中间；或者说，在她的眼睛投来的那一片炫目里，他再看不见别的人。他走过时，她抬起头；他不由自主地缩了缩肩膀；等他在同一边稍远处坐下，他便望着她。",
   "像一个幻影"),
 G("fr-spleen-x1", "fr-paris-spleen", ["fr-montparnasse-cemetery"], "XXXIII, “Get Drunk”", "第三十三篇《醉吧》",
   "French Wikisource, Enivrez-vous (Petits Poèmes en prose, Michel Lévy, 1869)",
   WSP("enivrez", ("Il faut être toujours ivre.", "sans trêve."), ("Mais de quoi ?", "Mais enivrez-vous.")), "Il faut être toujours ivre.",
   "One must always be drunk. That is all there is to it: it is the only question. So as not to feel the horrible burden of Time that breaks your shoulders and bends you towards the earth, you must get drunk without respite.\nBut on what? On wine, on poetry or on virtue, as you please. But get drunk.",
   "One must always be drunk.",
   "人必须永远醉着。一切都在这里：这是唯一的问题。为了不感到“时间”那可怕的重负压断你的肩膀、把你压弯向地面，你必须不停地醉。\n醉于什么？酒，诗，或者德行，随你。但你要醉。",
   "人必须永远醉着。"),
 G("fr-tart-x1", "fr-tartarin", ["fr-tarascon"], "Part One, Chapter I, “The Baobab Garden”", "第一部第 1 章《猴面包树花园》",
   "French Wikisource, Aventures prodigieuses de Tartarin de Tarascon/1/I (Dentu, 1872)",
   WS("tartarin1", "Ma première visite à Tartarin", "boîtes à cirage."), "Tartarin de Tarascon",
   "My first visit to Tartarin of Tarascon has stayed in my life as an unforgettable date; it was twelve or fifteen years ago, but I remember it better than yesterday. The intrepid Tartarin lived then at the entrance to the town, in the third house on the left on the Avignon road. A pretty little Tarascon villa with a garden in front and a balcony behind, very white walls, green shutters, and on the doorstep a brood of little Savoyard boys playing hopscotch or sleeping in the good sun, their heads on their shoeshine boxes.",
   "Tartarin of Tarascon",
   "我第一次拜访塔拉斯孔的达达兰，是我生命中一个忘不了的日子；那是十二年还是十五年前的事了，可我记得比昨天还清楚。勇敢的达达兰那时住在城口，阿维尼翁大路左手第三家。一座漂亮的塔拉斯孔小别墅，前面是花园，后面是阳台，墙刷得雪白，百叶窗是绿的，门口台阶上总有一窝萨瓦来的小擦鞋匠，在玩跳房子，或者头枕着擦鞋箱，在好太阳底下睡觉。",
   "塔拉斯孔的达达兰"),
 G("fr-assom-x1", "fr-lassommoir", ["fr-goutte-d-or"], "Chapter II", "第 2 章", "Project Gutenberg #6497",
   PGP(6497, ("Cependant, ils s'étaient déjà engagés", "levant les yeux, disant:"), ("Gervaise haussait le menton", "marchande de parapluies.")),
   "rue de la Goutte-d'Or",
   "Meanwhile they had already gone a hundred paces or so up the rue de la Goutte-d'Or when he stopped, looked up and said:\nGervaise lifted her chin and studied the front. On the street side the house was five storeys high, each lining up fifteen windows in a row, whose black shutters with their broken slats gave a ruined look to that huge stretch of wall. Below, four shops took up the ground floor: to the right of the door a big greasy cookshop; to the left a coal merchant, a haberdasher and a woman who sold umbrellas.",
   "rue de la Goutte-d'Or",
   "这时他们已经在金滴街上走了百来步，他停下来，抬起眼睛，说道：\n热尔维丝扬起下巴，打量着房子的正面。临街的一面有五层楼，每层并排十五扇窗，黑色的百叶窗叶片断了，让这一大片墙看上去像废墟。楼下四家铺子占了底层：门右边是一间油腻腻的大饭铺；左边是一家煤铺、一家针线铺和一个卖伞的女人。",
   "金滴街"),
 G("fr-belami-x1", "fr-bel-ami", ["fr-etretat-guillette"], "Part One, Chapter I", "第一部第 1 章", "Project Gutenberg #57430",
   PGP(57430, ("QUAND la caissière", "sortit du restaurant."), ("Comme il portait beau", "coups d'épervier.")), "Georges Duroy",
   "When the cashier had given him the change from his five-franc piece, Georges Duroy left the restaurant.\nAs he cut a fine figure, by nature and by the bearing of a former non-commissioned officer, he threw out his chest, twirled his moustache with a familiar military gesture, and cast over the lingering diners a quick, sweeping glance, one of those handsome young man's glances that spread like the cast of a net.",
   "Georges Duroy",
   "女收银员把他那枚五法郎硬币的零钱找给他，乔治·杜洛瓦就走出了饭馆。\n他天生仪表堂堂，又带着当过军士的架势，于是挺起腰身，用军人那种熟练的手势捻了捻胡子，向还没吃完的客人们迅速地扫了一圈——那是美男子的目光，像撒网一样撒开去。",
   "乔治·杜洛瓦"),
 G("fr-tr-x1", "fr-time-regained", ["fr-illiers-combray"], "Gilberte's letter from Tansonville during the war", "战时吉尔贝特从当松维尔寄来的信", "Project Gutenberg #74090",
   PG(74090, "Probablement vous comme moi", "ils ne l'ont pas pris."), "Méséglise",
   "Probably you, like me, never imagined that obscure Roussainville and dreary Méséglise, where our letters came from and where someone went to fetch the doctor when you were ill, would ever be famous places. Well, my dear friend, they have entered glory for ever, just like Austerlitz or Valmy. The battle of Méséglise lasted more than eight months, the Germans lost more than a hundred thousand men there, they destroyed Méséglise, but they did not take it.",
   "Méséglise",
   "大概你和我一样，从没想到那不起眼的鲁森维尔和沉闷的梅泽格利兹——我们的信是从那里送来的，你生病时也是去那里请的医生——有一天会成为名胜。可是，亲爱的朋友，它们已经和奥斯特利茨、瓦尔密一样，永远载入光荣了。梅泽格利兹战役打了八个多月，德国人在那里损失了十多万人，他们毁了梅泽格利兹，却没能拿下它。",
   "梅泽格利兹"),
 G("fr-tartuffe-x1", "fr-tartuffe", ["fr-comedie-francaise"], "Act I, Scene 5", "第一幕第 5 场", "Project Gutenberg #50173",
   LR("pg", 50173, "Tout s'est-il, ces deux jours", 13, 1), "Le pauvre homme!",
   "(To Dorine.)\nHas everything gone well these two days?\nWhat's happening here? How is everyone?\nDORINE.\nMadame had a fever till evening the day before yesterday,\nwith a headache you would hardly credit.\nORGON.\nAnd Tartuffe?\nDORINE.\nTartuffe! He's in the pink of health,\nfat and sleek, with a fresh complexion and red lips.\nORGON.\nThe poor man!",
   "The poor man!",
   "（对道丽娜）\n这两天家里一切都好吗？\n家里在做什么？大家身体怎样？\n道丽娜\n太太前天发烧，一直烧到晚上，\n头疼得叫人难以想象。\n奥尔贡\n那达尔杜弗呢？\n道丽娜\n达尔杜弗！他好得很呢，\n又胖又壮，脸色鲜亮，嘴唇红润。\n奥尔贡\n可怜的人！",
   "可怜的人！"),
 G("fr-mis-x1", "fr-misanthrope", ["fr-comedie-francaise"], "Act I, Scene 1", "第一幕第 1 场", "Project Gutenberg #50173",
   LR("pg", 50173, "Qu'est-ce donc? qu'avez-vous?", 17, 1), "Rayez cela de vos papiers.",
   "PHILINTE.\nWhat is it, then? What's the matter?\nALCESTE (seated).\nLeave me alone, I beg you.\nPHILINTE.\nBut tell me, still, what strange whim...\nALCESTE.\nLeave me alone, I tell you, and go and hide.\nPHILINTE.\nBut one can at least hear people out without getting angry.\nALCESTE.\nI mean to get angry, and I don't mean to hear.\nPHILINTE.\nI cannot understand you in your sudden sulks,\nand, though we are friends, I am the very first...\nALCESTE (rising abruptly).\nI, your friend? Strike that off your books.",
   "Strike that off your books.",
   "菲兰特\n怎么了？你这是怎么了？\n阿尔塞斯特（坐着）\n请你别管我。\n菲兰特\n可你总得告诉我，这是什么怪脾气……\n阿尔塞斯特\n别管我，我跟你说，你走开躲起来吧。\n菲兰特\n可人家说话，总可以听一听，不必发火吧。\n阿尔塞斯特\n我偏要发火，偏不要听。\n菲兰特\n你这阵突如其来的坏脾气，我真是弄不懂，\n况且，我们是朋友，我是头一个……\n阿尔塞斯特（猛地站起）\n我，你的朋友？把这一条从你的账本上划掉吧。",
   "把这一条从你的账本上划掉吧。"),
 G("fr-malade-x1", "fr-imaginary-invalid", ["fr-comedie-francaise"], "Act I, Scene 1", "第一幕第 1 场", "French Wikisource, Le Malade imaginaire/Acte I",
   WS("malade1", "Trois et deux font cinq, et cinq font dix", "toujours fort civiles."), "Trois et deux font cinq",
   "Three and two make five, and five make ten, and ten make twenty; three and two make five. \"Item, on the twenty-fourth, a small insinuative enema, preparative and emollient, to soften, moisten and refresh Monsieur's bowels.\" What I like about Monsieur Fleurant, my apothecary, is that his bills are always most civil.",
   "Three and two make five",
   "三加二得五，五加五得十，十加十得二十；三加二得五。“又，二十四日，滋润性、预备性、软化性小灌肠剂一剂，用以软化、滋润、清凉先生之肠胃。”我喜欢我的药剂师弗勒朗先生的，就是他的账单总是写得那么客气。",
   "三加二得五"),
 G("fr-fables-x1", "fr-fables", ["fr-la-fontaine-museum"], "Book I, Fable 1, “The Cicada and the Ant”", "第一卷第 1 篇《知了和蚂蚁》", "Project Gutenberg #56327",
   VS("pg", 56327, "La cigale, ayant chanté", 22), "dansez maintenant",
   "The cicada, having sung\nall summer long,\nfound herself quite destitute\nwhen the north wind came:\nnot a single little scrap\nof fly or grub.\nShe went crying famine\nat the ant's, her neighbour,\nbegging her to lend\na little grain to live on\ntill the new season.\n\"I'll pay you,\" she said,\n\"before August, on my word as an animal,\ninterest and principal.\"\nThe ant is no lender;\nthat is the least of her faults.\n\"What were you doing in the warm weather?\"\nshe said to the borrower.\n\"Night and day, to all comers,\nI sang, if you don't mind.\"\n\"You sang! I'm delighted to hear it.\nWell then! Now dance.\"",
   "Now dance",
   "知了唱了\n整整一夏，\n北风一来，\n她就一无所有：\n连一小块\n苍蝇或小虫都没有。\n她跑去哭穷，\n到邻居蚂蚁家，\n求蚂蚁借给她\n几粒粮食活命，\n一直撑到新的季节。\n“我会还你的，”她说，\n“八月以前，以动物的名义起誓，\n连本带利。”\n蚂蚁可不爱借东西；\n这是她最小的毛病。\n“天热的时候你在干什么？”\n她问这位借债的。\n“不分白天黑夜，见谁都唱，\n我唱歌，您别见怪。”\n“你唱歌！那我真高兴。\n好啊！现在你跳舞吧。”",
   "现在你跳舞吧"),
 G("fr-phedre-x1", "fr-phedre", ["fr-racine-ferte-milon"], "Act I, Scene 3", "第一幕第 3 场", "French Wikisource, Phèdre (Racine), Didot, 1854/Acte I",
   VS("wsfr", "phedre1", "Athènes me montra mon superbe ennemi", 7), "Je le vis, je rougis, je pâlis à sa vue",
   "Athens showed me my proud enemy:\nI saw him, I blushed, I paled at the sight of him;\na turmoil rose in my distracted soul;\nmy eyes no longer saw, I could not speak;\nI felt my whole body freeze and burn:\nI knew Venus and her fearful fires,\nthe inescapable torments of a blood she hounds.",
   "I saw him, I blushed, I paled at the sight of him",
   "雅典让我见到了我那骄傲的仇人：\n我看见他，我脸红，我一见他就脸色发白；\n我慌乱的心里掀起一阵骚动；\n我的眼睛看不见了，我说不出话；\n我觉得全身又冰冷又灼烧：\n我认出了维纳斯和她可怕的火焰，\n那是她追逼的血脉逃不掉的折磨。",
   "我看见他，我脸红，我一见他就脸色发白"),
 G("fr-conf-x1", "fr-confessions", ["fr-les-charmettes"], "Book VI", "第六卷", "French Wikisource, Les Confessions (Rousseau)/Livre VI",
   WS("conf6", "Je me levais avec le soleil", "un seul instant."), "j'étais heureux",
   "I rose with the sun, and I was happy; I went walking, and I was happy; I saw Maman, and I was happy; I left her, and I was happy; I roamed the woods and the hillsides, I wandered in the valleys, I read, I idled, I worked in the garden, I picked the fruit, I helped about the house, and happiness followed me everywhere: it lay in nothing one could name, it was all within me, it could not leave me for a single moment.",
   "I was happy",
   "我随太阳一同起身，我是幸福的；我去散步，我是幸福的；我见到妈妈，我是幸福的；我离开她，我是幸福的；我走遍树林和山坡，在山谷里闲逛，我读书，我无所事事，我在园子里干活，我摘果子，我帮着料理家务，幸福处处跟着我：它不在任何说得出的东西里，它全在我自己身上，一刻也不会离开我。",
   "我是幸福的"),
 G("fr-liais-x1", "fr-dangerous-liaisons", ["fr-ile-d-aix"], "Letter 81, the Marquise de Merteuil to the Vicomte de Valmont", "第 81 封信，梅尔特伊侯爵夫人致瓦尔蒙子爵", "Project Gutenberg #52006",
   PG(52006, "Mais moi, qu'ai-je de commun", "je suis mon ouvrage."), "je suis mon ouvrage",
   "But I—what have I in common with these thoughtless women? When have you seen me stray from the rules I have laid down for myself, or fail my principles? I say my principles, and I say it on purpose: for they are not, like other women's, left to chance, taken on without examination and followed out of habit; they are the fruit of my deep reflection. I created them, and I can say that I am my own work.",
   "I am my own work",
   "可是我，我和这些轻率的女人有什么相干？你什么时候见我背离过自己定下的规矩、违背过我的原则？我说“我的原则”，是有意这么说的：它们不像别的女人的原则那样听凭偶然、不加审视地接受、凭着习惯去遵守；它们是我深思熟虑的结果。是我创造了它们，我可以说，我是我自己的作品。",
   "我是我自己的作品"),
 G("fr-figaro-x1", "fr-marriage-of-figaro", ["fr-odeon"], "Act I, Scene 1", "第一幕第 1 场", "Project Gutenberg #20577",
   PR("pg", 20577, "Dix-neuf pieds sur vingt-six.", 6, 1), "Dix-neuf pieds sur vingt-six.",
   "FIGARO.\nNineteen feet by twenty-six.\nSUZANNE.\nHere, Figaro, here's my little hat: do you like it better this way?\nFIGARO (taking her hands).\nBeyond compare, my lovely. Oh! how sweet that pretty maiden's posy, perched on a fair girl's head, is on the wedding morning to a loving husband's eye!...",
   "Nineteen feet by twenty-six.",
   "费加罗\n十九尺乘二十六尺。\n苏珊娜\n喂，费加罗，看我的小帽子：这样戴你是不是更喜欢？\n费加罗（握住她的手）\n美得没法比，我的宝贝。啊！婚礼的早晨，一束纯洁的小花插在美丽姑娘的头上，在多情丈夫的眼里是多么甜美啊！……",
   "十九尺乘二十六尺。"),
 G("fr-jacq-x1", "fr-jacques-the-fatalist", ["fr-langres-diderot"], "Opening", "开头", "Project Gutenberg #39976",
   PG(39976, "Comment s'étaient-ils rencontrés?", "était écrit là-haut."), "écrit là-haut",
   "How had they met? By chance, like everyone. What were their names? What does it matter to you? Where were they coming from? From the nearest place. Where were they going? Does anyone know where they are going? What were they saying? The master said nothing; and Jacques said that his captain used to say that everything good and bad that happens to us here below was written up above.",
   "written up above",
   "他们是怎么遇上的？偶然，跟所有人一样。他们叫什么名字？跟您有什么关系？他们从哪里来？从最近的地方来。他们到哪里去？谁知道自己要到哪里去呢？他们在说什么？主人什么也没说；雅克说，他的队长常说，我们在这下界遇到的一切好事坏事，都是在天上写好了的。",
   "在天上写好了的"),
 G("fr-villon-x1", "fr-villon-testament", ["fr-sorbonne"], "The Testament: Ballade of the Ladies of Times Past, stanza 1", "《遗嘱集》：《古代美人谣》第一节", "Project Gutenberg #12246",
   VS("pg", 12246, "Dictes-moy où, n'en quel pays", 8), "neiges d'antan",
   "Tell me where, in what country,\nis Flora, the fair Roman;\nArchipiada, or Thaïs,\nwho was her first cousin;\nEcho, who answers when a sound is made\nover river or over pond,\nwhose beauty was more than human?\nBut where are the snows of last year!",
   "the snows of last year",
   "告诉我，在哪里，在哪个国度，\n是那美丽的罗马女子弗洛拉；\n阿基比阿达，还有泰伊丝，\n她的表姐妹；\n还有厄科，有人在河上、在池边\n一出声她就应答，\n她的美远胜凡人？\n可去年的雪，如今在哪里！",
   "去年的雪"),
 G("fr-poil-x1", "fr-poil-de-carotte", ["fr-chitry"], "“The Hens”, opening", "《母鸡》开头", "Project Gutenberg #4559",
   PGP(4559, ("—Je parie, dit madame Lepic", "fermer les poules."), ("C'est vrai.", "porte ouverte.")), "fermer les poules",
   "\"I bet,\" said Madame Lepic, \"Honorine has forgotten to shut the hens in again.\"\nIt's true. You can see it from the window. Over there, at the far end of the big yard, the little henhouse roof cuts out against the night the black square of its open door.",
   "shut the hens in",
   "“我敢打赌，”勒皮克太太说，“奥诺丽娜又忘了关鸡窝了。”\n真是这样。从窗口就看得见。那边，大院子的最里头，小鸡窝的屋顶在夜色里，衬出它那扇敞开的门的一方黑影。",
   "关鸡窝"),
 G("fr-sido-x1", "fr-sido", ["fr-colette-house"], "Sido", "《茜多》", "Project Gutenberg #71251",
   PG(71251, "Elle atteignait, loyale", "en plein visage."), "entrait dans le jardin",
   "Loyally, she would reach the end of the task. Then she crossed the two steps of our threshold and went into the garden. At once her sullen agitation and her resentment fell away. The presence of growing things worked on her like an antidote, and she had a strange way of lifting roses by the chin to look them full in the face.",
   "went into the garden",
   "她总是尽职地把活儿干到底。然后她跨过我们家门前的两级台阶，走进园子。她那股闷闷的焦躁和怨气立刻就消了。草木的存在对她就像一剂解药；她有一种奇特的习惯，托着玫瑰的下巴把它们抬起来，正面端详它们的脸。",
   "走进园子"),
 G("fr-tocq-x1", "fr-democracy-in-america", ["fr-tocqueville"], "Volume I, Introduction", "第一卷，绪论", "Project Gutenberg #30513",
   PG(30513, "Parmi les objets nouveaux", "habitudes particulières aux gouvernés."), "l'égalité des conditions",
   "Among the new things that caught my attention during my stay in the United States, none struck me more forcibly than the equality of conditions. I easily discovered the prodigious influence this first fact exerts on the course of society; it gives public opinion a certain direction and the laws a certain turn, new maxims to those who govern and particular habits to the governed.",
   "the equality of conditions",
   "我在美国逗留期间，见到的新鲜事物里，最强烈地吸引我目光的，莫过于身份的平等。我不难发现，这个首要的事实对社会的进程有着巨大的影响：它给舆论定了某种方向，给法律定了某种倾向，给治人者以新的准则，给治于人者以特有的习惯。",
   "身份的平等"),

 S("fr-lp-s1", "fr-little-prince", ["fr-little-prince-lyon"],
   "A pilot whose plane has come down in the Sahara, far from anyone, is woken by a small boy who asks him to draw a sheep. After three failed tries the pilot draws a box and says the sheep is inside, and the little prince is delighted.",
   "一个飞行员的飞机掉在撒哈拉沙漠，远离人烟。一个小男孩把他叫醒，请他画一只羊。画了三次都不成，飞行员就画了一只箱子，说羊在里面——小王子高兴极了。",
   "draw a sheep", "画一只羊", W + "The_Little_Prince"),
 S("fr-pad-s1", "fr-promise-at-dawn", ["fr-nice-promenade"],
   "Gary's memoir of his mother, a former Russian actress who believes without reservation that her son will be a great man. After a humiliation at school in Wilno she moves them to Nice, where she finally finds stability managing the Hôtel-Pension Mermonts while Romain writes and waits for the fame he wants to lay at her feet.",
   "加里写他的母亲：一个当过演员的俄国女人，毫无保留地相信儿子会成为大人物。在维尔诺的学校里受了一次侮辱后，她带着他搬到尼斯；她终于当上梅尔蒙公寓旅馆的经理，生活安定下来，罗曼则埋头写作，盼着早日成名，好把荣耀献给她。",
   "Nice", "尼斯", W + "Promise_at_Dawn_(novel)"),
 S("fr-lum-s1", "fr-life-a-users-manual", ["fr-perec-rue-linne"],
   "The rich Englishman Bartlebooth spends ten years learning watercolour, twenty years sailing round the world painting a port every fortnight, and the rest of his life solving the five hundred paintings, each cut into a jigsaw by Gaspard Winckler, a neighbour in the Paris building at 11 rue Simon-Crubellier.",
   "富有的英国人巴特布斯花十年学水彩，花二十年环游世界、每两周画一座港口，余生再把这五百幅画一幅幅拼回来——每幅都由西蒙-克吕贝利埃街 11 号同楼的邻居加斯帕尔·温克勒切成了拼图。",
   "11 rue Simon-Crubellier", "西蒙-克吕贝利埃街 11 号", W + "Life:_A_User%27s_Manual"),
 S("fr-years-s1", "fr-the-years", ["fr-yvetot"],
   "Writing about herself in the third person for the first time, Ernaux follows one woman's life alongside French society from just after the Second World War to the early 2000s, a book one reviewer called a collective autobiography.",
   "埃尔诺第一次用第三人称“她”来写自己，把一个女人的一生和法国社会并排写下，从二战刚结束一直写到二十一世纪初；有评论家称它为一部“集体的自传”。",
   "third person", "第三人称", W + "The_Years_(Ernaux_book)"),
 S("fr-amp-s1", "fr-a-mans-place", ["fr-yvetot"],
   "An autobiographical account of Ernaux's father and of growing up in a small Normandy town, and of how education carried her away from her parents' world and the class she came from. It won the Prix Renaudot in 1984.",
   "一部自传性的作品，写埃尔诺的父亲，写她在诺曼底小城长大，写读书怎样把她带离父母的世界、带离她出身的阶层。这本书获得 1984 年勒诺多奖。",
   "Ernaux's father", "父亲", W + "Annie_Ernaux"),
 S("fr-sf-s1", "fr-suite-francaise", ["fr-issy-leveque"],
   "Némirovsky planned five novels on France after June 1940 and finished two: Storm in June, the flight of Parisians before the German advance, and Dolce, a small country town in the first strangely peaceful months of the occupation. She was arrested in July 1942 and murdered at Auschwitz; the notebook was published in 2004.",
   "内米洛夫斯基计划写五部小说，写 1940 年 6 月以后的法国，完成了两部：《六月风暴》写德军逼近前巴黎人的大逃亡，《甜蜜》写一座乡间小镇在被占领最初那几个月里奇异的平静。1942 年 7 月她被捕，死于奥斯威辛；那本笔记本直到 2004 年才出版。",
   "Storm in June", "《六月风暴》", W + "Suite_fran%C3%A7aise_(N%C3%A9mirovsky_novel)"),
 S("fr-mat-s1", "fr-map-and-territory", ["fr-chatelus"],
   "Jed Martin becomes the most celebrated artist in France, first by photographing Michelin maps, then with paintings of people at their work. He asks the writer Michel Houellebecq to write his catalogue and paints his portrait in return; a few months later Houellebecq is brutally murdered, and Jed is drawn into the case.",
   "杰德·马丹先是拍米其林地图，后来画各行各业的人在工作，成了全法国最出名的艺术家。他请作家米歇尔·维勒贝克给他的画展写目录，作为交换为他画了一幅肖像；几个月后，维勒贝克惨遭杀害，杰德也被卷进了案子。",
   "Michelin maps", "米其林地图", W + "The_Map_and_the_Territory"),
 S("fr-toc-s1", "fr-tropic-of-cancer", ["fr-villa-seurat"],
   "Miller's half-autobiographical novel of his life as a broke writer among the bohemians of Paris in the late 1920s and early 1930s, going hungry and homeless, written in the first person and moving back and forth between past and present.",
   "米勒半自传的小说，写二十年代末、三十年代初他在巴黎的波希米亚圈子里当一个穷作家：挨饿，无家可归。全书用第一人称，在过去与现在之间来回跳跃。",
   "bohemians of Paris", "巴黎的波希米亚圈子", W + "Tropic_of_Cancer_(novel)"),
 S("fr-mad-s1", "fr-madeline", ["fr-place-de-la-concorde"],
   "In an old house in Paris live twelve little girls; the smallest is Madeline, seven years old, the only redhead and the bravest. One night Miss Clavel wakes to find her crying, and Doctor Cohn rushes her to hospital with appendicitis; when the others visit and see her scar, they all want their appendix out too.",
   "巴黎的一座老房子里住着十二个小女孩，最小的是七岁的玛德琳，唯一的红头发，胆子也最大。一天夜里，克拉维尔小姐惊醒，发现她在哭；科恩医生把她送进医院割了阑尾。其他女孩来探望，看到她的伤疤，也都吵着要割阑尾。",
   "appendicitis", "阑尾", W + "Madeline_(book)"),
 S("fr-aot-s1", "fr-arch-of-triumph", ["fr-arc-de-triomphe"],
   "Paris, 1939. Ravic, a stateless German surgeon who has fled the Nazis, has for two years been operating in secret on behalf of two less skilful French doctors, living without papers under constant threat of being caught and deported, until he meets the actress Joan Madou.",
   "1939 年的巴黎。逃离纳粹的德国外科医生拉维克没有国籍，两年来一直替两位手艺不如他的法国医生暗中做手术；他没有证件，随时可能被抓、被驱逐出境——直到他遇见女演员琼·玛杜。",
   "stateless German surgeon", "没有国籍", W + "Arch_of_Triumph_(novel)"),
 S("fr-gr-s1", "fr-giovannis-room", ["fr-cafe-de-flore"],
   "David, a young American left alone in Paris while his fiancée Hella travels in Spain, begins an affair with Giovanni, an Italian. He tells the story on the night before the morning Giovanni is to be guillotined for murder.",
   "年轻的美国人大卫，未婚妻赫拉去了西班牙，他独自留在巴黎，和意大利人乔瓦尼相爱。整个故事是他在一夜之间讲出来的——第二天早上，乔瓦尼就要因谋杀罪被送上断头台。",
   "Giovanni", "乔瓦尼", W + "Giovanni%27s_Room"),
 S("fr-nig-s1", "fr-the-nightingale", ["fr-urrugne"],
   "Two estranged sisters live through the German occupation of France: Vianne, a schoolteacher in the town of Carriveau whose husband is a prisoner of war and who must billet German officers in her home, and her sister Isabelle, who takes a very different path.",
   "一对疏远的姐妹经历德军占领下的法国：姐姐维安娜是卡里沃镇的教师，丈夫当了战俘，家里还被迫住进德国军官；妹妹伊莎贝尔则走上了截然不同的路。",
   "estranged sisters", "疏远的姐妹", W + "The_Nightingale_(Hannah_novel)"),
 S("fr-froth-s1", "fr-froth-on-the-daydream", ["fr-cite-veron"],
   "In a surreal world where objects and animals reflect human feelings, the rich young Colin falls in love with Chloe and marries her. On the honeymoon she falls ill: a water lily is growing in her lung, and only surrounding her with flowers can help, so Colin spends his fortune and takes ever worse jobs to pay for them.",
   "在一个物件和动物都映照人心的超现实世界里，富有的年轻人科兰爱上克洛埃，和她结了婚。蜜月里她病倒了：她的肺里长了一朵睡莲，只有用鲜花围着她才有救。科兰花光了家产，去做越来越糟的工作来买花。",
   "water lily", "睡莲", W + "Froth_on_the_Daydream"),
 S("fr-par-s1", "fr-paroles", ["fr-cite-veron"],
   "Prévert's collection of poems, first published in 1946, became one of the best-loved books of French poetry; Le Monde later ranked it sixteenth among its hundred books of the century, and Lawrence Ferlinghetti translated forty-four of the poems into English.",
   "普雷维尔的诗集，1946 年初版，成了法国最受喜爱的诗集之一；《世界报》后来把它列为“世纪百本好书”第十六名，劳伦斯·费林盖蒂把其中四十四首译成了英文。",
   "1946", "1946 年", W + "Paroles"),
 S("fr-ss-s1", "fr-second-sex", ["fr-montparnasse-cemetery"],
   "Beauvoir's study of how women have been made the 'other' of men. Its best-known line says that no one is born a woman but becomes one, which later readers such as Judith Butler took as an early distinction between sex and gender.",
   "波伏瓦研究女人怎样被造就成男人的“他者”。书里最有名的一句说，女人不是生成的，而是变成的；后来朱迪斯·巴特勒等人把它读作对“性”与“性别”最早的区分之一。",
   "becomes one", "变成的", W + "The_Second_Sex"),
 S("fr-mansfate-s1", "fr-mans-fate", ["fr-pantheon"],
   "Over twenty-two days in Shanghai in 1927, a handful of communist insurrectionists, Ch'en, Kyo Gisors, Katov, and the Baron de Clappique alongside them, live through the rising and Chiang Kai-shek's swift and murderous crackdown; Ch'en throws himself with a bomb at a car he believes is carrying Chiang.",
   "1927 年上海的二十二天里，几个共产党起义者——陈、清·吉索尔、卡托夫，还有身边的克拉皮克男爵——经历了起义，也经历了蒋介石迅速而血腥的镇压；陈抱着炸弹扑向一辆他以为载着蒋介石的汽车。",
   "Shanghai", "上海", W + "Man%27s_Fate"),
 S("fr-bt-s1", "fr-bonjour-tristesse", ["fr-cajarc"],
   "Seventeen-year-old Cécile spends the summer in a villa on the Riviera with her charming, philandering father Raymond and his young mistress Elsa, and has her first romance with Cyril next door, until Anne, an old friend of her late mother's, arrives and wins Raymond's heart.",
   "十七岁的塞西尔和她迷人又风流的父亲雷蒙、父亲年轻的情妇艾尔莎，在里维埃拉的一座别墅里过夏天，还和隔壁的西里尔开始了初恋——直到她亡母的老朋友安娜到来，赢得了雷蒙的心。",
   "Riviera", "里维埃拉", W + "Bonjour_Tristesse"),
]
p = b.data("lines.js"); s = open(p, encoding="utf-8").read()
have = set(re.findall(r'\{ id: "([^"]+)"', s))
assert not have & {e["id"] for e in E}, have & {e["id"] for e in E}
assert len({e["id"] for e in E}) == len(E)
b.append(p, E, "12-05: excerpts for books that had none (French originals with our English and Chinese; scene notes for books in copyright), all draft")
print("added", len(E), "books", len({e["book_id"] for e in E}))
