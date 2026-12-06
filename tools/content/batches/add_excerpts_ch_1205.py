"""12-05: excerpts for the Swiss books that had none (the reader asked 12-05 to fill the books with no excerpts, the
biggest gaps first, translated and marked draft). Public-domain books with a text here: a passage cut from a downloaded
text (Project Gutenberg, German, French or Latin Wikisource, never typed; Wikisource's line numbers dropped), the
original with our own English and Chinese (translation "own"). Books still in copyright, and Green Henry, Uli the
Farmhand and Derborence (no usable text here): a scene note in our own words in both languages (kind: scene), checked
against the Wikipedia article in fact_source. All status draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_ch_1205.py"""
import os, sys, re
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); import batchlib as b
ROOT = os.getcwd()
b.init(ROOT, os.path.join(ROOT, "cache/pg"), "ch", "2026-12-05")
W = "https://en.wikipedia.org/wiki/"
D = ", 2026-12-05"
PGU = "https://www.gutenberg.org/ebooks/"

def _tx(d): b.TX = os.path.join(ROOT, "cache", d); b._cache.clear()
def PG(n, a, z): _tx("pg"); return b.prose(n, a, z)
def WS(d, name, a, z): _tx(d); return b.prose(name, a, z)
def VN(d, book, start, n):
    """n verse lines from the line containing `start`, Wikisource's bare line-number lines dropped"""
    _tx(d); ls = [b.norm(l.strip()) for l in b.flat(book)[0].split("\n")]
    ls = [l for l in ls if l and not l.isdigit()]
    i = [k for k, l in enumerate(ls) if l.startswith(start)][0]
    return "\n".join(ls[i:i + n])

def G(id, book, places, loc, loc_zh, src, orig, hl_o, en, hl_en, zh, hl_zh):
    assert hl_o in orig, (id, hl_o); assert hl_en in en, (id, hl_en); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_orig=orig, highlight_orig=[hl_o],
                text_en=en, highlight_en=[hl_en], text_zh=zh, highlight_zh=[hl_zh], translation="own", status="draft", checked=src + D)
def S(id, book, places, en, zh, hl, hl_zh, src, loc="The book", loc_zh="全书"):
    assert hl in en, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, kind="scene", book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=en, text_zh=zh,
                highlight_en=[hl], highlight_zh=[hl_zh], status="draft", fact_source=src)

SRC = {"kleider-machen-leute": PGU + "28042", "duino-elegies": "https://de.wikisource.org/wiki/Duineser_Elegien",
       "corinne": PGU + "60810", "praise-of-folly": "https://la.wikisource.org/wiki/Moriae_encomium",
       "julie-new-heloise": "https://fr.wikisource.org/wiki/Julie_ou_la_Nouvelle_H%C3%A9lo%C3%AFse", "malte-laurids-brigge": PGU + "2188"}
bp = b.data("books.js"); bs = open(bp, encoding="utf-8").read()
for bid, url in SRC.items():
    head = 'id: "%s", ' % bid
    line = bs.split(head)[1].split("\n")[0]
    if "source_url: null" in line:
        bs = bs.replace(head + line, head + line.replace("source_url: null", 'source_url: "%s"' % url, 1), 1)
open(bp, "w", encoding="utf-8").write(bs)

E = [
 G("ch-kml-x1", "kleider-machen-leute", ["ch-keller"], "Opening", "开头", "Project Gutenberg #28042 (Die Leute von Seldwyla, vol. 2)",
   PG(28042, "An einem unfreundlichen Novembertage", "von Seldwyla entfernt ist."), "Goldach",
   "On a raw November day a poor little tailor was walking along the highroad to Goldach, a small, rich town only a few hours from Seldwyla.",
   "Goldach",
   "十一月里一个阴冷的日子，一个穷小裁缝在通往戈尔达赫的大路上走着；戈尔达赫是个富裕的小城，离塞尔德维拉只有几个钟头的路。",
   "戈尔达赫"),
 G("ch-duino-x1", "duino-elegies", ["ch-muzot"], "The First Elegy, lines 1–7", "第一首哀歌第 1—7 行", "German Wikisource, Die erste Elegie (Duineser Elegien, Insel 1923)",
   VN("ws", "duino1", "WER, wenn ich schriee", 7), "Ein jeder Engel ist schrecklich.",
   "WHO, if I cried out, would hear me among the angels'\norders? and even if one of them suddenly\ntook me to his heart: I would perish of his\nstronger existence. For beauty is nothing\nbut the beginning of terror, which we can only just bear,\nand we admire it so because it calmly disdains\nto destroy us. Every angel is terrible.",
   "Every angel is terrible.",
   "我若呼喊，天使的序列中有谁\n会听见我？即便其中一位突然\n把我拥入怀中：我也会在他更强大的存在里\n消亡。因为美不过是\n可怖之物的开端，我们刚好还能承受，\n我们之所以如此赞叹它，是因为它泰然地不屑于\n毁灭我们。每一位天使都是可怖的。",
   "每一位天使都是可怖的。"),
 G("ch-cor-x1", "corinne", ["ch-coppet"], "Book I, Chapter 1, opening", "第一卷第 1 章开头", "Project Gutenberg #60810",
   PG(60810, "Oswald, lord Nelvil, pair d'Écosse", "de 1794 à 1795."), "pour se rendre en Italie",
   "Oswald, Lord Nelvil, a Scottish peer, left Edinburgh for Italy in the winter of 1794 to 1795.",
   "for Italy",
   "苏格兰贵族奥斯瓦尔德·内尔维尔勋爵，在 1794 年到 1795 年的冬天离开爱丁堡，前往意大利。",
   "前往意大利"),
 G("ch-folly-x1", "praise-of-folly", ["ch-basel-erasmus"], "Folly begins her speech", "愚人女神开讲", "Latin Wikisource, Moriae encomium (edition of 1892)",
   WS("wsit", "moria", "Utcunque de me vulgo mortales loquuntur", "Deos atque homines exhilaro"), "Deos atque homines exhilaro",
   "Whatever mortals commonly say of me (for I am well aware how ill Folly is spoken of, even among the greatest fools), yet I am the one, I say the only one, whose divine power gladdens gods and men",
   "gladdens gods and men",
   "不管凡人通常怎样议论我（因为我并非不知道，愚人即便在最愚蠢的人当中也名声不佳），我却是那一个——我说，唯一的一个——用我的神力使诸神和凡人欢乐的",
   "使诸神和凡人欢乐"),
 G("ch-julie-x1", "julie-new-heloise", ["ch-clarens"], "Part IV, Letter XI, Saint-Preux to Lord Edward", "第四部第 11 封信，圣普乐致爱德华勋爵",
   "French Wikisource, Julie ou la Nouvelle Héloïse/Quatrième partie",
   WS("wsfr", "julie4", "Il y avait plusieurs jours que j'entendais parler de cet Elysée", "nous nous y rendîmes ensemble."), "cet Elysée",
   "For several days I had been hearing talk of this Elysium, which they made into a kind of mystery for me. At last, yesterday after dinner, the extreme heat making it almost equally unbearable outside the house and in, M. de Wolmar proposed to his wife that she give herself a holiday that afternoon and, instead of withdrawing as usual to her children's room until evening, come with us to take the air in the orchard; she agreed, and we went there together.",
   "this Elysium",
   "好几天来，我一直听人说起这个“爱丽舍”，他们对我说得神神秘秘的。终于，昨天午饭后，天热得屋里屋外都差不多一样难熬，德·沃尔玛先生向妻子提议，下午给自己放个假，别像平常那样待在孩子们的房间里直到傍晚，而是跟我们一起到果园里去透透气；她答应了，我们便一同去了。",
   "爱丽舍"),
 G("ch-malte-x1", "malte-laurids-brigge", ["ch-muzot"], "Opening, “11 September, rue Toullier”", "开头，《9 月 11 日，图利耶街》", "Project Gutenberg #2188",
   PG(2188, "So, also hierher kommen die Leute", "Ja, sie war noch da."), "um zu leben",
   "So, this is where people come to live; I would rather have thought this was a place to die. I have been out. I have seen: hospitals. I have seen a man who swayed and sank down. People gathered round him, which spared me the rest. I have seen a pregnant woman. She was pushing herself heavily along a high, warm wall, feeling for it now and then as if to make sure it was still there. Yes, it was still there.",
   "to live",
   "原来人们是到这里来生活的，我倒觉得，人是到这里来死的。我出去过了。我看见了：医院。我看见一个人摇晃着倒了下去。人们围拢过去，这倒省得我看下去了。我看见一个怀孕的女人。她沿着一堵高高的、暖和的墙艰难地挪着，时不时伸手去摸它，好像要确认它还在。是的，它还在。",
   "来生活"),

 S("ch-gh-s1", "green-henry", ["ch-keller"],
   "Heinrich Lee, a Swiss burgher's son brought up too tenderly by his widowed mother, is named for the green he always wears. Dismissed from school, he resolves to be a painter and goes to the artists' bohemia of Munich, then comes home to his dying mother and ends up a chancery clerk.",
   "海因里希·李是瑞士一个市民的儿子，守寡的母亲把他养得太娇；因为总穿绿衣服，人称“绿衣亨利”。他被学校开除后立志当画家，去了慕尼黑的艺术家圈子，后来回家见到垂死的母亲，最后当了一名公署书记员。",
   "green", "绿衣亨利", W + "Green_Henry"),
 S("ch-visit-s1", "the-visit", ["ch-centre-durrenmatt"],
   "The run-down town of Güllen prepares to welcome the billionaire Claire Zachanassian, who grew up there; the shopkeeper Alfred Ill, once her lover, is to talk her into a donation. She offers a billion, half for the town and half for its families, on one condition: that someone kill Alfred.",
   "破败的小城居伦准备迎接在这里长大的亿万富婆克莱尔·察哈纳西安；杂货店老板阿尔弗雷德·伊尔当年是她的情人，大家指望他去说动她捐钱。她答应捐十亿，一半给城里，一半分给各家——条件只有一个：有人杀了阿尔弗雷德。",
   "Güllen", "居伦", W + "The_Visit_(play)"),
 S("ch-sid-s1", "siddhartha", ["ch-montagnola"],
   "In ancient India, Siddhartha, the handsome son of a Brahmin, leaves home with his best friend Govinda to seek enlightenment among the Samanas, the wandering ascetics: he fasts, gives away everything he owns and meditates.",
   "古代印度，婆罗门的英俊儿子悉达多和好友戈文达一起离家，去投奔云游的苦行沙门，寻求开悟：他斋戒，舍弃一切财物，潜心冥想。",
   "Govinda", "戈文达", W + "Siddhartha_(novel)"),
 S("ch-walk-s1", "the-walk-walser", ["ch-biel"],
   "A writer short of money sets out for a walk that takes him into the forest but also to the bank and the tax office. On the way he flatters a dignified lady and a singing girl, meets the eerie 'giant' Tomzack, and scolds the tailor Dünn for botching his suit. Walser wrote it in an attic room of the Hotel Blaues Kreuz in Biel.",
   "一个手头拮据的作家出门散步，一路走进了树林，也走到了银行和税务所。路上他恭维一位端庄的夫人和一个唱歌的姑娘，遇见阴森的“巨人”汤扎克，还责怪裁缝师傅邓恩把他的西装做坏了。瓦尔泽是在比尔的蓝十字旅馆一间阁楼里写下它的。",
   "Hotel Blaues Kreuz", "蓝十字旅馆", "https://de.wikipedia.org/wiki/Der_Spaziergang_(Walser)"),
 S("ch-trans-s1", "prose-transsiberian", ["ch-la-chaux-de-fonds"],
   "The poem tells of a young man, Cendrars himself, riding the Trans-Siberian from Moscow to Harbin with Jehanne, who turns out along the way to be a prostitute. Sonia Delaunay laid it out and painted it as a single long folding sheet, meant as the first 'simultaneous book'.",
   "这首长诗写一个年轻人——就是桑德拉尔自己——和让娜一起坐西伯利亚大铁路从莫斯科到哈尔滨，一路上才看出她是个妓女。索尼娅·德劳内为它做了版面和配画，印成一整张长长的折页，号称第一本“同时性的书”。",
   "Trans-Siberian", "西伯利亚大铁路", "https://fr.wikipedia.org/wiki/La_Prose_du_Transsib%C3%A9rien_et_de_la_petite_Jehanne_de_France"),
 S("ch-jvg-s1", "jakob-von-gunten", ["ch-biel"],
   "Jakob, from a well-off family, runs away from home to get out of the shadow of his father, an alderman, and enrols at the Benjamenta Institute, a school for servants where, strangely, no teacher is ever seen. He tells it all in his diary.",
   "出身富裕人家的雅各布，为了躲开当市议员的父亲的影子，离家出走，进了本雅门塔学校——一所培养仆人的学校，奇怪的是从来见不到一个老师。这一切都写在他的日记里。",
   "Benjamenta Institute", "本雅门塔学校", W + "Jakob_von_Gunten"),
 S("ch-hf-s1", "homo-faber", ["ch-berzona"],
   "In Caracas in 1957 the engineer Walter Faber writes up the last few months. On a flight from New York to Mexico his plane made a forced landing in the desert; there he met Herbert, the brother of his old friend Joachim, went with him to Joachim's plantation, and found that Joachim had hanged himself.",
   "1957 年，工程师瓦尔特·法贝尔在加拉加斯写下过去几个月的经过。他从纽约飞往墨西哥，飞机迫降在沙漠里；他在那里遇见老朋友约阿希姆的弟弟赫伯特，跟他一起去了约阿希姆的种植园，却发现约阿希姆已经上吊身亡。",
   "forced landing", "迫降", W + "Homo_Faber_(novel)"),
 S("ch-mor-s1", "moravagine", ["ch-la-chaux-de-fonds"],
   "The narrator, a doctor called Raymond la Science, meets Moravagine, a deranged murderer locked in an asylum and the last degenerate heir of an old Eastern European noble line. He helps him escape and follows him round the world, from Russian terrorists to the Americas, until they get back to Europe just in time for the First World War.",
   "叙述者是一位叫“科学雷蒙”的医生，他在疯人院里结识了莫拉瓦金——一个精神错乱的杀人犯，一个东欧古老贵族世家最后的堕落后裔。医生帮他逃了出来，跟着他走遍世界，从俄国恐怖分子一直到美洲，最后正好赶在第一次世界大战爆发时回到欧洲。",
   "Moravagine", "莫拉瓦金", W + "Moravagine"),
 S("ch-phy-s1", "the-physicists", ["ch-centre-durrenmatt"],
   "The play is set in the drawing room of Les Cerisiers, a private asylum run by Fräulein Doktor Mathilde von Zahnd. Three physicists are patients there: one believes he is Newton, one Einstein, and the third, Möbius, that King Solomon visits him; as it opens, 'Einstein' has just killed a nurse.",
   "戏发生在私人疗养院“樱桃园”的客厅里，院长是玛蒂尔德·冯·灿德医生小姐。这里住着三个物理学家病人：一个自认是牛顿，一个自认是爱因斯坦，第三个叫默比乌斯，说所罗门王常来看他。开场时，“爱因斯坦”刚刚杀死了一名护士。",
   "Les Cerisiers", "樱桃园", W + "The_Physicists"),
 S("ch-uli-s1", "uli-the-farmhand", ["ch-sumiswald"],
   "Gotthelf's novel first came out in 1841 as How Uli the Farmhand Finds Happiness, subtitled A Gift for Servants and Masters: an episodic novel of education meant to steer readers right in money matters and in reverence for God and master, written in a strongly Bernese German. A sequel, Uli the Tenant, followed in 1849.",
   "戈特黑尔夫的这部小说 1841 年初版，书名是《雇工乌利怎样得到幸福》，副题《献给仆人和东家的礼物》。它是一部由一段段故事串起来的教育小说，要把读者在钱财上、在敬畏上帝和东家上都引上正路，用的是浓重的伯尔尼方言。续篇《佃户乌利》1849 年出版。",
   "A Gift for Servants and Masters", "献给仆人和东家的礼物", "https://de.wikipedia.org/wiki/Uli_der_Knecht_(Roman)"),
 S("ch-der-s1", "derborence", ["ch-derborence"],
   "At midsummer Antoine Pont and his uncle by marriage, Séraphin, take their cows up to the high pastures, where Antoine pines for Thérèse, his wife of two months. One night a landslide crashes down on the summer village, apparently killing them and many other herdsmen, and Thérèse learns of it just as she finds she is pregnant.",
   "仲夏时节，安托万·蓬和妻子的舅舅塞拉芬把牛赶上高山牧场，安托万却一心想着才结婚两个月的妻子泰蕾兹。一天夜里，山崩压垮了夏季村落，他们俩和许多牧人看来都死了；泰蕾兹得知噩耗时，正发现自己怀了孕。",
   "a landslide", "山崩", W + "Derborence_(novel)"),
]
p = b.data("lines.js"); s = open(p, encoding="utf-8").read()
have = set(re.findall(r'id: "([^"]+)"', s))
assert not have & {e["id"] for e in E}, have & {e["id"] for e in E}
assert len({e["id"] for e in E}) == len(E)
b.append(p, E, "12-05: excerpts for books that had none (German, French and Latin originals with our English and Chinese; scene notes for books in copyright or without a text here), all draft")
print("added", len(E), "books", len({e["book_id"] for e in E}))
for e in E[:6]: print("--", e["id"]); print(e["text_orig"][:400])
