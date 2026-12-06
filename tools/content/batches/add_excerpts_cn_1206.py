"""12-06: excerpts for the Chinese books that had none (the reader asked 12-05 to fill the books with no excerpts, the
biggest gaps first, translated and marked draft). Public-domain books: a passage cut from Chinese Wikisource or Project
Gutenberg (never typed; Wikisource's variant-reading notes and footnote marks dropped), the original in text_orig with
our own English; text_zh is the same passage in simplified characters, converted character by character with the table
in tools/content/t2s_cn_1206.json (made with OpenCC t2s, 乾 kept as the hexagram name) and with 「」『』 turned into
“”‘’. Books still in copyright, and the Sixth Dalai Lama's Tibetan songs (we cannot translate Tibetan reliably): a scene
note in our own words in both languages (kind: scene), checked against the Wikipedia article in fact_source. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_cn_1206.py"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); import batchlib as b
ROOT = os.getcwd()
b.init(ROOT, os.path.join(ROOT, "cache/wszh"), "cn", "2026-12-06")
W = "https://en.wikipedia.org/wiki/"
WZH = "https://zh.wikipedia.org/wiki/"
WSU = "https://zh.wikisource.org/wiki/"
D = ", 2026-12-06"
T2S = json.load(open(os.path.join(ROOT, "tools/content/t2s_cn_1206.json"), encoding="utf-8"))
def s(t):
    t = "".join(T2S.get(c, c) for c in t)
    return t.replace("「", "“").replace("」", "”").replace("『", "‘").replace("』", "’")
def _tx(d): b.TX = os.path.join(ROOT, "cache", d); b._cache.clear()
def WS(name, a, z): _tx("wszh"); return b.prose(name, a, z)
def LINES(name, start, n, skip=lambda l: False, fix=lambda l: l):
    _tx("wszh"); ls = [b.norm(l.strip()) for l in b.flat(name)[0].split("\n") if l.strip()]
    i = [k for k, l in enumerate(ls) if l.startswith(start)][0]
    return "\n".join([fix(l) for l in ls[i:i + 12] if not skip(l)][:n])

def G(id, book, places, loc, loc_zh, src, orig, hl_o, en, hl_en):
    zh = s(orig); hl_zh = s(hl_o)
    assert hl_o in orig, (id, hl_o); assert hl_en in en, (id, hl_en)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_orig=orig, highlight_orig=[hl_o],
                text_en=en, highlight_en=[hl_en], text_zh=zh, highlight_zh=[hl_zh], translation="own", status="draft", checked=src + D)
def S(id, book, places, en, zh, hl, hl_zh, src, loc="The book", loc_zh="全书"):
    assert hl in en, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, kind="scene", book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=en, text_zh=zh,
                highlight_en=[hl], highlight_zh=[hl_zh], status="draft", fact_source=src)

SRC = {"teahouse": WSU + "%E8%8C%B6%E9%A6%86", "rickshaw-boy": WSU + "%E9%A7%B1%E9%A7%9D%E7%A5%A5%E5%AD%90",
       "cat-country": WSU + "%E8%B2%93%E5%9F%8E%E8%A8%98", "tao-te-ching": WSU + "%E9%81%93%E5%BE%B7%E7%B6%93_(%E7%8E%8B%E5%BC%BC%E6%9C%AC)",
       "analects": WSU + "%E8%AB%96%E8%AA%9E", "shijing": WSU + "%E8%A9%A9%E7%B6%93", "art-of-war": WSU + "%E5%AD%AB%E5%AD%90%E5%85%B5%E6%B3%95",
       "i-ching": WSU + "%E5%91%A8%E6%98%93", "mencius": WSU + "%E5%AD%9F%E5%AD%90"}
bp = b.data("books.js"); bs = open(bp, encoding="utf-8").read()
for bid, url in SRC.items():
    head = 'id: "%s", ' % bid
    line = bs.split(head)[1].split("\n")[0]
    if "source_url: null" in line:
        bs = bs.replace(head + line, head + line.replace("source_url: null", 'source_url: "%s"' % url, 1), 1)
open(bp, "w", encoding="utf-8").write(bs)

E = [
 G("cn-ddj-x1", "tao-te-ching", ["cn-louguantai"], "Chapter 1", "第一章", "Chinese Wikisource, 道德經 (王弼本), the commentary left out",
   LINES("ddj", "道可道", 5, skip=lambda l: l.startswith("〈")), "道可道，非常道",
   "The way that can be spoken of is not the constant way; the name that can be named is not the constant name.\nThe nameless is the beginning of heaven and earth; the named is the mother of the ten thousand things.\nSo, ever without desire, one sees its subtlety;\never with desire, one sees its bounds.\nThese two come out together but differ in name; together they are called the dark. Dark upon dark: the gate of all subtleties.",
   "The way that can be spoken of is not the constant way"),
 G("cn-ana-x1", "analects", ["cn-qufu-kong-temple"], "Book 1, “Xue Er”, 1", "《学而》第一章", "Chinese Wikisource, 論語/學而第一",
   WS("lunyu1", "子曰：「學而時習之", "不亦君子乎？」"), "學而時習之",
   "The Master said: To learn, and at due times to practise what one has learned, is that not a pleasure? To have friends come from far away, is that not a joy? To go unrecognised and feel no resentment, is that not to be a gentleman?",
   "To learn"),
 G("cn-shi-x1", "shijing", ["cn-qufu-kong-temple"], "Airs of the States, Zhou Nan, “Guan Ju”, stanzas 1–2", "《国风·周南·关雎》第一、二章", "Chinese Wikisource, 詩經/關雎, the variant-reading notes left out",
   LINES("guanju", "關關雎鳩", 4, fix=lambda l: re.sub(r"一作「[^」]*」", "", l)), "關關雎鳩",
   "Guan guan cry the ospreys\non the islet in the river.\nThe lovely, gentle maiden,\na fine match for the lord.\nWater-mallows, long and short,\nleft and right we follow them.\nThe lovely, gentle maiden,\nwaking and sleeping he seeks her.",
   "Guan guan cry the ospreys"),
 G("cn-aow-x1", "art-of-war", ["cn-yinqueshan"], "Chapter 1, “Laying Plans”, opening", "《始计》开头", "Chinese Wikisource, 孫子兵法",
   WS("sunzi", "孫子曰：兵者，國之大事", "不可不察也。"), "兵者，國之大事",
   "Sun Tzu said: War is a great matter of the state, the ground of death and life, the road to survival or ruin; it cannot be left unexamined.",
   "War is a great matter of the state"),
 G("cn-ic-x1", "i-ching", ["cn-youli"], "Hexagram 1, Qian: the judgement and the image", "第一卦乾：卦辞与象辞", "Chinese Wikisource, 周易/乾",
   WS("qian", "乾：元亨。利貞。", "乾：元亨。利貞。") + b.GAP + WS("qian", "天行健", "自強不息。"), "自強不息",
   "Qian: supreme success; constancy brings benefit.\n…\nHeaven moves with strength; so the gentleman strengthens himself without cease.",
   "strengthens himself without cease"),
 G("cn-men-x1", "mencius", ["cn-mengmiao"], "Book 1A, “King Hui of Liang”, 1", "《梁惠王上》第一章", "Chinese Wikisource, 孟子/梁惠王上",
   WS("mengzi1", "孟子見梁惠王。", "亦將有以利吾國乎？」") + "\n" + WS("mengzi1", "孟子對曰：「王！何必曰利？", "亦有仁義而已矣。"), "何必曰利",
   "Mencius went to see King Hui of Liang. The king said: \"Venerable sir, you have not counted a thousand li too far to come; surely you have something that will profit my state?\"\nMencius replied: \"Why must Your Majesty speak of profit? There is simply benevolence and righteousness.",
   "Why must Your Majesty speak of profit?"),
 G("cn-st-x1", "strange-tales", ["cn-pu-songling"], "Juan 1, “The Little Man in the Ear”", "卷一《耳中人》", "Project Gutenberg #51828",
   (lambda: (_tx("pg"), b.paras(51828, ("譚晉玄，邑諸生也。", "若有所得。"), ("一日方趺坐", "可以見矣。\"")))[1])(), "耳中小語",
   "Tan Jinxuan was a licentiate of our county. He firmly believed in the arts of breathing and kept them up winter and summer. After some months of practice he seemed to have gained something.\nOne day, as he sat cross-legged, he heard a tiny voice in his ear, like a fly, saying: \"You may see me now.\"",
   "a tiny voice in his ear"),
 G("cn-rb-x1", "rickshaw-boy", ["cn-lao-she-memorial"], "Chapter 1", "第一章", "Chinese Wikisource, 駱駝祥子/1, the footnote mark left out",
   re.sub(r"[①-⑳]", "", WS("xiangzi1", "北平的洋車夫有許多派", "但也不在乎。")), "北平的洋車夫",
   "Peiping's rickshaw pullers come in many kinds. The young and strong, quick on their feet, make a point of renting smart rickshaws and pulling 'by the whole day', free to go out and come in whenever they like; once out, they set down at a fixed 'stand' or a mansion gate and wait for fares who want to go fast. If luck is with them they may make a dollar or two at a stroke; if not, they may waste a whole day without even earning the rickshaw rent, but they don't care.",
   "Peiping's rickshaw pullers"),
 G("cn-th-x1", "teahouse", ["cn-lao-she-memorial"], "Act One, the opening stage direction", "第一幕开幕的舞台说明", "Chinese Wikisource, 茶馆/第一幕",
   WS("chaguan1", "这种大茶馆现在已经不见了。", "也到这里来。"), "这种大茶馆",
   "Teahouses this big are not to be seen any more. A few decades ago every city had at least one. They sold tea, and simple snacks and meals as well. Bird fanciers, after walking their thrushes and orioles, came here every day to rest their legs, drink tea and let their birds show off their singing. People came here to talk business, and matchmakers and go-betweens came too.",
   "Teahouses this big"),
 G("cn-cc-x1", "cat-country", ["cn-lao-she-memorial"], "Chapter 1", "第一章", "Chinese Wikisource, 貓城記/1",
   WS("maocheng1", "飛機是碎了。我將", "也不敢想啊！"), "飛機是碎了。",
   "The plane was smashed. How was I to get back to Earth? I dared not think! All I had were the clothes on my back, torn into rags like strips of dried spinach hung out, and the dry rations in my stomach; never mind a plan for getting back, I dared not even think how I was to stay alive here!",
   "The plane was smashed."),

 S("cn-tsy-s1", "songs-of-tsangyang-gyatso", ["cn-potala"],
   "The Sixth Dalai Lama's poems circulated widely and in scattered form across Tibet. In 1930 the Tibetologist Yu Daoquan gathered sixty-six of them and published them in Chinese and English; because so many are about love, Chinese readers call them love songs, though Tibetans call them mgur glu, songs of spiritual experience.",
   "六世达赖喇嘛的诗歌在藏区广泛而零散地流传。1930 年，藏学家于道泉整理出 66 首，译成中文和英文出版；因为其中很多写的是爱情，汉人称之为“情歌”，藏人却称它们为“道歌”。",
   "love songs", "情歌", WZH + "%E5%80%89%E5%A4%AE%E5%98%89%E6%8E%AA%E8%A9%A9%E6%AD%8C"),
 S("cn-tst-s1", "thunderstorm", ["cn-cao-yu-residence"],
   "Summer 1925, the drawing room of the wealthy, half-Westernised Zhou family. The servant Lu Gui tells his daughter Sifeng, also in service there, of a secret affair between the master's wife Fanyi and her stepson Zhou Ping, and Sifeng is shaken, because she and Zhou Ping are in love.",
   "1925 年夏天，富有而半西化的周家客厅里。仆人鲁贵告诉同在周家帮佣的女儿四凤：太太繁漪和她的继子周萍有私情。四凤大吃一惊，因为她正和周萍相爱。",
   "Zhou family", "周家", W + "Thunderstorm_(play)", loc="Act I", loc_zh="第一幕"),
 S("cn-gc-s1", "golden-cangue", ["cn-changde-apartment"],
   "In Shanghai, Ch'i-ch'iao, a sesame-oil shopkeeper's daughter, is married for money into the Chiang family, to the crippled Second Master; the novelette follows her long decline and her family's, and the golden cangue she bears stands for the destructiveness she visits on them.",
   "上海，麻油店老板的女儿曹七巧为了钱嫁进姜家，嫁给残疾的二少爷；小说写她和她一家长久的沉沦，她戴着的那副“黄金的枷”，象征着她带给家人的毁灭。",
   "golden cangue", "黄金的枷", W + "The_Golden_Cangue"),
 S("cn-ge-s1", "good-earth", ["cn-pearl-buck-house"],
   "The story begins on the farmer Wang Lung's wedding day. He and O-Lan, once a slave in the great House of Hwang, work their land and save to buy one plot after another from the declining Hwang family, through famine and the rise and fall of their fortunes.",
   "故事从农民王龙结婚那天开始。他和曾在黄家大户当婢女的阿兰辛苦耕作、攒钱，从日渐衰败的黄家手里一块一块地买地，经历饥荒，也经历家道的兴衰起落。",
   "Wang Lung", "王龙", W + "The_Good_Earth"),
 S("cn-fsc-s1", "fang-si-chi", ["cn-nccu"],
   "Lin Yi-han's first and only novel, published in Taiwan in February 2017, follows Fang Si-chi, a secondary-school girl groomed and sexually abused by her teacher, Li Guo-hua. The sociologist Li Yinhe said it raises social awareness of child sexual abuse.",
   "林奕含唯一的一部小说，2017 年 2 月在台湾出版。它写中学女生房思琪被她的老师李国华诱骗、性侵。社会学家李银河说，它唤起了社会对儿童性侵问题的关注。",
   "Fang Si-chi", "房思琪", W + "Fang_Si-Chi%27s_First_Love_Paradise"),
 S("cn-atm-s1", "atop-the-mountains", ["cn-beiji-village"],
   "Chi Zijian's novel, published by the People's Literature Publishing House in 2015; in 2016 it received the expert recommendation of the Dream of the Red Chamber Award. She was born in Beiji, China's northernmost village, and is the only writer to have won the Lu Xun Literary Prize three times.",
   "迟子建的长篇小说，2015 年由人民文学出版社出版，2016 年获第六届红楼梦奖专家推荐奖。迟子建生于中国最北的北极村，是唯一三次获得鲁迅文学奖的作家。",
   "Dream of the Red Chamber Award", "红楼梦奖", WZH + "%E8%BF%9F%E5%AD%90%E5%BB%BA"),
 S("cn-rs-s1", "red-sorghum", ["cn-mo-yan-museum"],
   "The narrator tells the story of three generations of his family in Northeast Gaomi Township, Shandong, between 1923 and 1976: first as distillers of sorghum wine, then as resistance fighters against the Japanese. The red sorghum of the fields frames it all.",
   "叙述者讲他家三代人在山东高密东北乡从 1923 到 1976 年的故事：先是酿高粱酒的烧锅，后来成了抗日的游击队员。田里的红高粱贯穿了这一切。",
   "Northeast Gaomi Township", "高密东北乡", W + "Red_Sorghum_(novel)"),
 S("cn-sm-s1", "silent-majority", ["cn-wang-xiaobo-grave"],
   "A collection of Wang Xiaobo's essays, one of his essay books alongside The Pleasure of Thought, My Spiritual Homeland and A Maverick Pig. He began writing in the Yunnan production corps in 1968, studied at the University of Pittsburgh in the 1980s, and died in 1997, aged forty-four.",
   "王小波的杂文集，与《思维的乐趣》《我的精神家园》《一只特立独行的猪》并列为他的杂文代表作。他 1968 年在云南兵团开始写作，八十年代在匹兹堡大学求学，1997 年去世，年仅四十四岁。",
   "essays", "杂文集", W + "Wang_Xiaobo"),
 S("cn-bls-s1", "balzac-seamstress", ["cn-yaan"],
   "In the Cultural Revolution two teenage boys, Luo, a born storyteller, and the narrator, a fine musician, are sent for re-education to a mountain called Phoenix of the Sky because their doctor parents have been declared enemies of the state. They work in the coal mine and the rice fields and both fall for the Little Seamstress, the local tailor's daughter.",
   "文化大革命中，两个十几岁的男孩——会讲故事的罗和懂音乐的“我”——因为当医生的父母被定为“阶级敌人”，被送到一座叫“天凤山”的山上接受再教育。他们下煤矿、种水稻，又都爱上了当地裁缝的女儿小裁缝。",
   "Phoenix of the Sky", "天凤山", W + "Balzac_and_the_Little_Chinese_Seamstress"),
 S("cn-som-s1", "soul-mountain", ["cn-shennongjia"],
   "'You', a city man with sturdy shoes and a backpack, sets out in search of the elusive Lingshan, a sacred mountain, turning his back on a safe, settled life of job, family and savings.",
   "“你”是一个久居城市的人，穿着结实的运动鞋，背着双肩包，去寻找一座难以寻觅的圣山——灵山；他背弃了工作、家庭、存款那种安稳的生活。",
   "Lingshan", "灵山", W + "Soul_Mountain"),
]
p = b.data("lines.js"); txt = open(p, encoding="utf-8").read()
have = set(re.findall(r'id: "([^"]+)"', txt))
assert not have & {e["id"] for e in E}, have & {e["id"] for e in E}
assert len({e["id"] for e in E}) == len(E)
b.append(p, E, "12-06: excerpts for books that had none (Chinese originals with our English and a simplified-character text; scene notes for books in copyright), all draft")
print("added", len(E), "books", len({e["book_id"] for e in E}))
for e in E[:10]: print("--", e["id"]); print(e["text_zh"])
