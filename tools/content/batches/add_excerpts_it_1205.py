"""12-05: excerpts for the Italian books that had none (the reader asked 12-05 to fill the books with no excerpts, the
biggest gaps first, translated and marked draft). Public-domain books: a passage cut from a downloaded text (Project
Gutenberg, Italian or Latin Wikisource, never typed; Wikisource's printed line numbers and page marks dropped), the
original with our own English and Chinese (translation "own"); The Enchanted April in its English with our Chinese.
Books still in copyright, and Journey by Moonlight (no text here): a scene note in our own words in both languages
(kind: scene), checked against the Wikipedia article in fact_source. All status draft. Call Me by Your Name and I'm Not
Scared are pinned only to film locations, which cannot carry excerpts, and are left out.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_it_1205.py"""
import os, sys, re
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); import batchlib as b
ROOT = os.getcwd()
b.init(ROOT, os.path.join(ROOT, "cache/pg"), "it", "2026-12-05")
W = "https://en.wikipedia.org/wiki/"
WIT = "https://it.wikipedia.org/wiki/"
D = ", 2026-12-05"
PGU = "https://www.gutenberg.org/ebooks/"
WSU = "https://it.wikisource.org/wiki/"

def _tx(d): b.TX = os.path.join(ROOT, "cache", d); b._cache.clear()
def PG(n, a, z): _tx("pg"); return b.prose(n, a, z)
def WS(name, a, z): _tx("wsit"); return b.prose(name, a, z)
def _clean(l):
    l = re.sub(r"\[p\. \d+ modifica\]", "", b.norm(l.strip())).strip()
    return re.sub(r"\s*\d+$", "", re.sub(r"^\d+", "", l)).strip()      # Wikisource's line numbers, front or back
def VN(d, book, start, n, nth=0):
    """n verse lines from the nth line containing `start`, line numbers and page marks dropped"""
    _tx(d); ls = [_clean(l) for l in b.flat(book)[0].split("\n")]
    ls = [l for l in ls if l]
    i = [k for k, l in enumerate(ls) if start in l][nth]
    return "\n".join(ls[i:i + n])
def PR(d, book, start, n, back=0):
    """n consecutive paragraphs (dialogue: each speech is its own paragraph)"""
    _tx(d); ps = [p for p in b.flat(book)[1] if p]
    i = [k for k, p in enumerate(ps) if start in p][0]
    return "\n".join(ps[i - back:i - back + n])

def G(id, book, places, loc, loc_zh, src, orig, hl_o, en, hl_en, zh, hl_zh):
    assert hl_o in orig, (id, hl_o); assert hl_en in en, (id, hl_en); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_orig=orig, highlight_orig=[hl_o],
                text_en=en, highlight_en=[hl_en], text_zh=zh, highlight_zh=[hl_zh], translation="own", status="draft", checked=src + D)
def Q(id, book, places, loc, loc_zh, src, text, hl, zh, hl_zh):
    assert hl in text, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=text, highlight_en=[hl],
                text_zh=zh, highlight_zh=[hl_zh], translation="original", status="draft", checked=src + D)
def S(id, book, places, en, zh, hl, hl_zh, src, loc="The book", loc_zh="全书"):
    assert hl in en, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, kind="scene", book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=en, text_zh=zh,
                highlight_en=[hl], highlight_zh=[hl_zh], status="draft", fact_source=src)

SRC = {"metamorphoses": "https://la.wikisource.org/wiki/Metamorphoses_(Ovidius)",
       "petrarch-canzoniere": WSU + "Canzoniere_(Rerum_vulgarium_fragmenta)", "jerusalem-delivered": WSU + "Gerusalemme_liberata",
       "confessions-of-an-italian": WSU + "Le_confessioni_di_un_ottuagenario", "the-house-by-the-medlar-tree": WSU + "I_Malavoglia",
       "mastro-don-gesualdo": WSU + "Mastro-don_Gesualdo", "the-child-of-pleasure": WSU + "Il_piacere", "the-viceroys": WSU + "I_Vicer%C3%A9",
       "the-late-mattia-pascal": WSU + "Il_fu_Mattia_Pascal", "one-no-one-and-one-hundred-thousand": WSU + "Uno,_nessuno_e_centomila",
       "zenos-conscience": WSU + "La_coscienza_di_Zeno_(1930)", "enchanted-april": PGU + "16389"}
bp = b.data("books.js"); bs = open(bp, encoding="utf-8").read()
for bid, url in SRC.items():
    head = 'id: "%s", ' % bid
    line = bs.split(head)[1].split("\n")[0]
    if "source_url: null" in line:
        bs = bs.replace(head + line, head + line.replace("source_url: null", 'source_url: "%s"' % url, 1), 1)
open(bp, "w", encoding="utf-8").write(bs)

E = [
 G("it-met-x1", "metamorphoses", ["it-sulmona-ovid"], "Book I, lines 1–4", "第一卷第 1—4 行", "Latin Wikisource, Metamorphoses (Ovidius)/Liber I (with its vowel-length marks)",
   VN("wsit", "met1", "In nova fert animus", 4), "mūtātās dīcere fōrmās",
   "My mind moves me to tell of forms changed\ninto new bodies; gods, breathe on what I have begun (for you changed those too),\nand from the very first beginning of the world\ndraw down to my own times an unbroken song!",
   "forms changed",
   "我的心要我讲述形体怎样\n变成新的身体；众神啊，请眷顾我的开端（因为那些也是你们改变的），\n从世界最初的起源\n一直到我的时代，引出一首绵延不断的歌！",
   "形体怎样"),
 G("it-vn-x1", "vita-nuova", ["it-casa-di-dante"], "Chapter XXVI, the sonnet", "第 26 章的十四行诗", "Project Gutenberg #71218",
   VN("pg", 71218, "Tanto gentile e tanto onesta pare", 14, nth=1), "Tanto gentile e tanto onesta pare",
   "So gentle and so full of grace appears\nmy lady when she greets another\nthat every tongue, trembling, falls mute\nand eyes do not dare to look at her.\nShe goes her way, hearing herself praised,\nbenignly clothed in humility;\nand seems a thing that has come\nfrom heaven to earth to show a miracle.\nShe shows herself so pleasing to whoever gazes\nthat through the eyes she gives the heart a sweetness\nno one can understand who has not felt it.\nAnd from her lips there seems to move\na gentle spirit full of love\nthat goes saying to the soul: sigh.",
   "So gentle and so full of grace appears",
   "我的女郎向人致意的时候，\n她显得那样温雅，那样端庄，\n每一条舌头都颤抖着失了声，\n每一双眼睛都不敢向她凝望。\n她听着人们的赞美走过，\n仁慈地披着谦逊的衣裳；\n仿佛她是从天上\n降到人间来显示奇迹的。\n谁注视她，她就显得那样可爱，\n通过眼睛把一种甜蜜送进心房，\n没有尝过的人无法领会。\n从她的唇间仿佛飘出\n一缕充满爱意的柔和的精灵，\n它对灵魂说：叹息吧。",
   "那样温雅，那样端庄"),
 G("it-canz-x1", "petrarch-canzoniere", ["it-arqua-petrarca"], "Poem 1", "第 1 首",
   "Italian Wikisource, Canzoniere (Rerum vulgarium fragmenta)/Voi ch'ascoltate in rime sparse il suono",
   VN("wsit", "canz1", "Voi ch'ascoltate in rime sparse il suono", 14, nth=-1), "rime sparse",
   "You who hear in scattered rhymes the sound\nof those sighs on which I fed my heart\nin my first youthful error,\nwhen I was in part another man from the one I am,\nfor the varied style in which I weep and reason\nbetween vain hopes and vain sorrow,\nwherever there is one who knows love by trial,\nI hope to find pity, and pardon too.\nBut now I see well how to all the people\nI was long a byword, so that often\nI am ashamed of myself within;\nand of my raving, shame is the fruit,\nand repentance, and knowing clearly\nthat whatever pleases the world is a brief dream.",
   "scattered rhymes",
   "你们这些在零散的诗韵里听见\n我那些叹息之声的人——我曾用它们喂养我的心，\n在我最初的少年迷途中，\n那时的我和如今的我已不全是一个人——\n我在空洞的希望与空洞的悲伤之间\n用种种笔调哭泣、诉说，\n但愿凡是亲身懂得爱的人，\n能给我怜悯，还有宽恕。\n可如今我清楚地看到，我长久以来\n在众人口中成了笑谈，所以常常\n独自为自己感到羞愧；\n我这番痴狂结出的果子是羞愧，\n是悔恨，是清清楚楚地明白：\n世上一切讨人喜欢的，都是短暂的梦。",
   "零散的诗韵"),
 G("it-of-x1", "orlando-furioso", ["it-casa-ariosto"], "Canto I, stanza 1", "第一歌第 1 节", "Project Gutenberg #3747",
   VN("pg", 3747, "Le donne, i cavallier, l'arme, gli amori", 8), "Le donne, i cavallier, l'arme, gli amori",
   "Of ladies, knights, of arms and loves,\nof courtesies and bold deeds I sing,\nthat came about in the time when the Moors crossed\nthe sea from Africa and did France such harm,\nfollowing the wrath and youthful fury\nof Agramante their king, who boasted\nhe would avenge the death of Troiano\non King Charles, the Roman emperor.",
   "ladies, knights, of arms and loves",
   "我歌唱贵妇、骑士、刀兵与爱情，\n歌唱礼节和勇敢的功业，\n那是摩尔人渡过非洲之海、\n给法兰西带来深重灾难的年代，\n他们追随着国王阿格拉曼\n的怒火与少年狂气——他夸口\n要向罗马皇帝查理王\n为特洛亚诺之死报仇。",
   "贵妇、骑士、刀兵与爱情"),
 G("it-gl-x1", "jerusalem-delivered", ["it-sant-onofrio"], "Canto I, stanza 1", "第一歌第 1 节", "Italian Wikisource, Gerusalemme liberata/Canto primo",
   VN("wsit", "ger1", "Canto l'arme pietose", 8), "Canto l'arme pietose",
   "I sing the pious arms and the captain\nwho freed the great sepulchre of Christ.\nMuch he did with wisdom and with hand;\nmuch he suffered in the glorious conquest:\nand in vain Hell rose against him, and in vain\nthe mingled peoples of Asia and Libya took up arms:\nfor Heaven gave him favour, and under the holy\nensigns he brought back his straying companions.",
   "I sing the pious arms",
   "我歌唱虔诚的刀兵，歌唱那位统帅，\n他解放了基督的伟大圣墓。\n他用智慧和双手做成了许多事；\n在光荣的征战中受尽了苦难：\n地狱徒然与他为敌，亚细亚和利比亚\n混杂的民族也徒然拿起了刀兵：\n因为上天眷顾他，他把四散的同伴\n重新召集到神圣的旗帜之下。",
   "我歌唱虔诚的刀兵"),
 G("it-nievo-x1", "confessions-of-an-italian", ["it-colloredo"], "Chapter I, opening", "第 1 章开头", "Italian Wikisource, Le confessioni di un ottuagenario/Cap. I",
   WS("nievo1", "Io nacqui veneziano", "governa misteriosamente il mondo."), "morrò per la grazia di Dio italiano",
   "I was born a Venetian on 18 October 1775, the feast of Luke the Evangelist; and I shall die, by the grace of God, an Italian, whenever that Providence wills it which mysteriously governs the world.",
   "an Italian",
   "我生为威尼斯人，生于 1775 年 10 月 18 日，福音书作者路加的节日；而我将蒙上帝恩典，作为意大利人死去——在那神秘地统治世界的天意愿意的时候。",
   "作为意大利人死去"),
 G("it-mal-x1", "the-house-by-the-medlar-tree", ["it-aci-trezza"], "Chapter I, opening", "第 1 章开头", "Italian Wikisource, I Malavoglia/Capitolo I",
   WS("malav1", "Un tempo i Malavoglia", "come dev'essere."), "Trezza",
   "Once upon a time the Malavoglia had been as many as the stones on the old road to Trezza; there were some even at Ognina and at Aci Castello, all good, honest seafaring folk, quite the opposite of what their nickname suggested, as is only right.",
   "Trezza",
   "从前，马拉沃利亚家的人多得像通往特雷扎的老路上的石子；连奥尼纳和阿奇卡斯泰洛都有他们的人，个个都是善良正派的打鱼人，跟他们那个“坏心眼”的绰号恰恰相反——本来就该这样。",
   "特雷扎"),
 G("it-mdg-x1", "mastro-don-gesualdo", ["it-vizzini"], "Part One, Chapter I, opening", "第一部第 1 章开头", "Italian Wikisource, Mastro-don Gesualdo/Parte prima/Cap I",
   WS("gesu1", "Suonava la messa dell'alba", "gridando:"), "la messa dell'alba",
   "The dawn mass was ringing at San Giovanni; but the little town was still sound asleep, because it had rained for three days and in the sown fields you sank in up to your shins. All of a sudden, in the silence, there was a crash, the shrill little bell of Sant'Agata calling for help, doors and windows banging, people running out in their nightshirts, shouting:",
   "The dawn mass",
   "圣乔万尼教堂敲响了黎明弥撒的钟；可小镇还在酣睡，因为一连下了三天雨，田里的泥一脚踩下去没到小腿肚。突然，寂静中传来一阵轰塌声，圣阿加塔教堂的小钟尖声叫着求救，门窗乒乓乱响，人们穿着睡衣跑出来，喊着：",
   "黎明弥撒"),
 G("it-pia-x1", "the-child-of-pleasure", ["it-palazzo-zuccari"], "Book I, Chapter I, opening", "第一卷第 1 章开头", "Italian Wikisource, Il piacere/I",
   WS("piac1", "L'anno moriva, assai dolcemente.", "attenuato."), "palazzo Zuccari",
   "The year was dying, very gently. The sun of St Sylvester's Day spread over the sky of Rome a veiled warmth, I know not what, very soft, golden, almost springlike. All the streets were as crowded as on Sundays in May. Across Piazza Barberini and Piazza di Spagna a multitude of carriages crossed at speed; and from the two squares the confused, continuous hum, rising to the Trinità de' Monti and the Via Sistina, reached, softened, into the rooms of Palazzo Zuccari.",
   "Palazzo Zuccari",
   "这一年正在死去，死得十分温柔。圣西尔维斯特节的太阳在罗马的天空洒下一种说不出的、蒙着轻纱的暖意，极柔和，金黄，几乎像春天。条条街道都像五月的星期天那样挤满了人。巴尔贝里尼广场和西班牙广场上，无数马车飞驰穿过；两座广场上混杂不息的嘈杂声，升上山上的天主圣三教堂和西斯蒂纳街，减弱了，一直传进祖卡里宫的房间里。",
   "祖卡里宫"),
 G("it-vic-x1", "the-viceroys", ["it-san-nicolo-arena"], "Part One, Chapter 1", "第一部第 1 章", "Italian Wikisource, I Viceré/Parte prima/1",
   WS("vic1", "Sette figliuoli, possiamo contarli", "donna Ferdinanda la zitellona..."), "il Priore di San Nicola",
   "Seven children, we can count them: Prince Giacomo, and Signorina Lucrezia who is at home with him: two; the Prior of San Nicola and the nun at San Placido: four; Donna Chiara, married to the Marchese di Villardita: five; the Cavaliere Ferdinando who lives at the Pietra dell'Ovo: six; and finally the young Count Raimondo, who has Baron Palmi's daughter... Then come the in-laws, the four in-laws: the Duke of Oragua, brother of the late prince; Father Don Blasco, a Benedictine monk too; the Cavaliere Don Eugenio, and Donna Ferdinanda the old maid...",
   "the Prior of San Nicola",
   "七个儿女，咱们数得过来：贾科莫亲王，还有跟他住在家里的卢克蕾齐娅小姐：两个；圣尼科拉修道院的院长和圣普拉奇多修道院的修女：四个；嫁给维拉尔迪塔侯爵的堂娜基娅拉：五个；住在彼得拉德洛沃的费迪南多骑士：六个；最后是娶了帕尔米男爵女儿的小伯爵莱蒙多……然后是姻亲，四个姻亲：已故亲王的弟弟奥拉瓜公爵；也是本笃会修士的堂布拉斯科神父；堂欧金尼奥骑士，还有老姑娘堂娜费迪南达……",
   "圣尼科拉修道院的院长"),
 G("it-mp-x1", "the-late-mattia-pascal", ["it-pirandello-caos"], "Chapter 1, “Premise”", "第 1 章《前言》", "Italian Wikisource, Il fu Mattia Pascal/1",
   PR("wsit", "mattia1", "Una delle poche cose", 4), "mi chiamavo Mattia Pascal",
   "One of the few things, indeed perhaps the only thing, I knew for certain was this: that my name was Mattia Pascal. And I made the most of it. Whenever one of my friends or acquaintances showed he had lost his wits so far as to come to me for advice or a suggestion, I would shrug my shoulders, half close my eyes and answer him:\n\"My name is Mattia Pascal.\"\n\"Thanks, dear fellow. I know that.\"\n\"And you think that's not much?\"",
   "my name was Mattia Pascal",
   "我确实知道的事情没几件，甚至大概只有一件：我叫马蒂亚·帕斯卡尔。我也就借此占点便宜。每当哪个朋友或熟人昏了头，居然跑来向我讨主意、要点建议，我就耸耸肩，眯起眼睛，回答他：\n“我叫马蒂亚·帕斯卡尔。”\n“谢谢你，老兄。这我知道。”\n“你觉得这还不够吗？”",
   "我叫马蒂亚·帕斯卡尔"),
 G("it-six-x1", "six-characters-in-search-of-an-author", ["it-pirandello-caos"], "The characters arrive", "六个角色到来", "Project Gutenberg #18457",
   PR("pg", 18457, "Siamo qua in cerca d'un autore.", 3), "in cerca d'un autore",
   "The Father (coming forward, followed by the others, as far as one of the two little stairways). We're here looking for an author.\nThe Manager (between dazed and angry). An author? What author?\nThe Father. Any one at all, sir.",
   "looking for an author",
   "父亲（走上前来，其他人跟在后面，一直走到一道小台阶前）：我们是来找一位作者的。\n剧团团长（又发愣又恼火）：作者？什么作者？\n父亲：随便哪位都行，先生。",
   "来找一位作者"),
 G("it-uno-x1", "one-no-one-and-one-hundred-thousand", ["it-pirandello-caos"], "Book One, Chapter 1", "第一卷第 1 章", "Italian Wikisource, Uno, nessuno e centomila/Libro primo",
   PR("wsit", "uno1", "Che fai? — mia moglie mi domandò", 6), "da che parte ti pende",
   "\"What are you doing?\" my wife asked, seeing me linger unusually long in front of the mirror.\n\"Nothing,\" I answered, \"just looking here, inside my nose, in this nostril. When I press, I feel a slight pain.\"\nMy wife smiled and said:\n\"I thought you were looking to see which way it leans.\"\nI spun round like a dog whose tail someone has trodden on:\n\"It leans? Mine? My nose?\"",
   "which way it leans",
   "“你在干什么？”妻子见我在镜子前磨蹭得反常，问我。\n“没什么，”我回答她，“我在看这儿，鼻子里头，这个鼻孔。一按，就有点疼。”\n妻子笑了笑，说：\n“我还以为你在看它往哪边歪呢。”\n我像一条被人踩了尾巴的狗那样猛地转过身来：\n“歪？我的？鼻子？”",
   "往哪边歪"),
 G("it-zeno-x1", "zenos-conscience", ["it-svevo-statue"], "Preface, by Doctor S.", "序（S 医生）", "Italian Wikisource, La coscienza di Zeno (1930)/Prefazione",
   WS("zeno0", "Io sono il dottore", "il paziente mi dedica.") + b.GAP + WS("zeno0", "Le pubblico per vendetta", "spero gli dispiaccia."), "Le pubblico per vendetta",
   "I am the doctor of whom this story sometimes speaks in unflattering terms. Anyone who understands psychoanalysis knows where to place the antipathy the patient bears me.\n…\nI am publishing them out of revenge, and I hope he is annoyed.",
   "out of revenge",
   "我就是这个故事里有时被说得不大好听的那位医生。懂精神分析的人都知道，病人对我的反感该归到哪里去。\n…\n我出版这些回忆是为了报复，但愿他看了不高兴。",
   "为了报复"),
 Q("it-ea-x1", "enchanted-april", ["it-portofino"], "Chapter 1, the advertisement in The Times", "第 1 章，《泰晤士报》上的广告", "Project Gutenberg #16389",
   PG(16389, "To Those who Appreciate Wistaria and Sunshine.", "Box 1000, The Times."), "Small mediaeval Italian Castle",
   "献给喜爱紫藤与阳光的人。地中海岸边一座中世纪意大利小城堡，四月整月带家具出租。原有仆人留用。Z，《泰晤士报》1000 号信箱。",
   "中世纪意大利小城堡"),

 S("it-cut-s1", "cuttlefish-bones", ["it-monterosso"],
   "Montale's first collection, published in Turin in 1925. Its title points to the dry, chalky cuttlefish bones the sea leaves on the beach, and the poems speak for a man detached from the life of his times who finds refuge in the solitude of nature.",
   "蒙塔莱的第一部诗集，1925 年在都灵出版。书名指海水留在沙滩上的乌贼骨——那些干枯的钙质残骸；诗里说话的人与他那个时代的生活疏离，在大自然的孤寂里找到了栖身之所。",
   "cuttlefish bones", "乌贼骨", WIT + "Ossi_di_seppia"),
 S("it-all-s1", "l-allegria", ["it-san-martino-carso"],
   "Ungaretti gave the collection its final title in 1931; it grew out of Il porto sepolto (1916) and Allegria di naufragi (1919). Most of the poems were written between 1914 and 1919 out of his experience as a soldier in the First World War, among them 'Mattina' and 'Soldati'.",
   "翁加雷蒂在 1931 年给这部诗集定了名，它的前身是 1916 年的《埋葬的港口》和 1919 年的《沉船的欢乐》。大部分诗写于 1914 到 1919 年，出自他在第一次世界大战中当兵的经历，《早晨》和《士兵》都在其中。",
   "soldier", "当兵", WIT + "L%27allegria"),
 S("it-ts-s1", "the-tartar-steppe", ["it-buzzati-villa"],
   "Lieutenant Giovanni Drogo's first posting is Fort Bastiani, at the edge of the desolate Tartar desert. He sees at once that his life will be wasted there, yet lets every chance to leave slip by, and spends decades on watch for a barbarian horde said to live beyond the desert.",
   "中尉乔瓦尼·德罗戈的第一个驻地是巴斯蒂亚尼要塞，俯临荒凉的鞑靼沙漠。他一眼就看出自己的一生会在这里虚度，却一次次放过离开的机会，几十年守望着据说住在沙漠那边的蛮族大军。",
   "Fort Bastiani", "巴斯蒂亚尼要塞", W + "The_Tartar_Steppe"),
 S("it-mv-s1", "marcovaldo", ["it-calvino-sanremo"],
   "Marcovaldo, an unskilled labourer at the firm of Sbav and Co. in a big industrial city of northern Italy, has a feeling for nature and no love for city life; in each of the twenty stories he is drawn to something that seems natural and beautiful, and it lets him down.",
   "马可瓦尔多是意大利北方一座工业大城里斯巴夫公司的小工，亲近自然，讨厌城市生活；二十个故事里，他每一回都被某样看似自然美好的东西吸引，结果每一回都落了空。",
   "unskilled labourer", "小工", W + "Marcovaldo"),
 S("it-ic-s1", "invisible-cities", ["it-corte-milion"],
   "The book is a conversation between the Mongol emperor Kublai Khan and Marco Polo: Polo describes fifty-five imaginary cities in short prose poems, and between them the two talk about memory, language, time and death.",
   "全书是蒙古皇帝忽必烈汗和马可·波罗的对话：波罗用一篇篇短小的散文诗描述五十五座想象中的城市，两人在其间谈论记忆、语言、时间和死亡。",
   "Kublai Khan", "忽必烈汗", W + "Invisible_Cities"),
 S("it-sd-s1", "the-silent-duchess", ["it-villa-valguarnera"],
   "Marianna, the deaf and mute daughter of a great Palermo family in the early eighteenth century, talks to the world through little written notes. Maraini based her on an ancestor on her mother's side, Marianna Alliata Valguarnera, married off to her own uncle to keep the family estate together; the novel won the Premio Campiello in 1990.",
   "玛丽安娜是十八世纪上半叶巴勒莫一个大家族的女儿，又聋又哑，靠一张张小纸条和世界交谈。马莱伊尼照着母亲一方的祖先玛丽安娜·阿利亚塔·瓦尔瓜尔内拉写了她——为了不让家产外流，她被许配给了自己的叔父。这部小说获得 1990 年坎皮耶洛奖。",
   "deaf and mute", "又聋又哑", WIT + "La_lunga_vita_di_Marianna_Ucr%C3%ACa"),
 S("it-pm-s1", "pereira-maintains", ["it-vecchiano"],
   "Lisbon, summer 1938, under Salazar. Pereira, an old journalist on the Lisboa who has never cared about politics, hires a young man, Monteiro Rossi, to write advance obituaries of great writers; the articles come back so leftist they cannot be printed, and still Pereira is drawn to him.",
   "1938 年夏天，萨拉查治下的里斯本。《里斯本报》的老记者佩雷拉向来不问政治，他雇了年轻人蒙泰罗·罗西给大作家们预写讣告；交来的文章左得没法登，可佩雷拉还是被他吸引。",
   "advance obituaries", "预写讣告", W + "Pereira_Maintains"),
 S("it-acc-s1", "accabadora", ["it-luras"],
   "Murgia's novel brings together two themes, adoption and euthanasia, in a Sardinian village of the 1950s. It won the Premio Dessì and the Mondello Prize, among others.",
   "穆尔贾的这部小说把两个主题——收养与安乐死——放进 1950 年代撒丁岛的一个村子里。它获得了德西奖、蒙德罗奖等多个奖项。",
   "euthanasia", "安乐死", W + "Michela_Murgia"),
 S("it-agr-s1", "a-girl-returned", ["it-arsita"],
   "The narrator, never named, is fourteen when the couple she grew up believing were her parents hand her back, abruptly and without a word of explanation, to the birth family she has never known. The novel is set in Abruzzo between the 1960s and 1970s and won the Premio Campiello.",
   "叙述者始终没有名字。十四岁那年，她一直当作父母的那对夫妇突然把她送回从未见过的亲生家庭，一句解释也没有。小说发生在 1960 到 70 年代的阿布鲁佐，获得了坎皮耶洛奖。",
   "birth family", "亲生家庭", W + "A_Girl_Returned_(novel)"),
 S("it-fl-s1", "family-lexicon", ["it-pizzoli"],
   "An ironic and affectionate chronicle of the author's family from 1920 to 1950, told through their habits and above all the things they kept saying. It runs through Fascism and the persecution of Italy's Jews, the death in custody of her husband Leone Ginzburg, and the early postwar years.",
   "作者以讽刺又深情的笔调，记下自家从 1920 到 1950 年的生活，靠的是一家人的习惯，尤其是他们反复挂在嘴边的那些话。书里经过法西斯时代和意大利犹太人受的迫害，经过她丈夫莱昂内·金兹伯格死于羁押，一直写到战后初年。",
   "the things they kept saying", "挂在嘴边的那些话", W + "Family_Lexicon"),
 S("it-tru-s1", "the-truce", ["it-turin-monumentale"],
   "The sequel to If This Is a Man begins as the Germans abandon Auschwitz and the Red Army arrives. Levi then makes a long, roundabout journey east through Kraków and Katowice, Ukraine and Belarus, and back by train through Hungary, Slovakia, Austria and Germany, reaching home in Turin twenty months after he last saw it.",
   "这部《这是不是个人》的续篇，从德国人撤离奥斯威辛、红军到来写起。随后列维绕了一条漫长的远路：先往东经过克拉科夫和卡托维兹，到了乌克兰和白俄罗斯，再坐火车经匈牙利、斯洛伐克、奥地利和德国回来——回到都灵时，他离家已经二十个月。",
   "Turin", "都灵", W + "The_Truce"),
 S("it-owl-s1", "day-of-the-owl", ["it-racalmuto"],
   "Early on a Saturday in a small Sicilian town, a man running for the bus is shot twice in the back, and the passengers and driver all say they saw nothing. Captain Bellodi of the Carabinieri, a former partisan from Parma, takes the case and follows it from the local boss to a minister in Rome.",
   "西西里小镇一个星期六的清晨，一个赶公共汽车的人背后中了两枪，乘客和司机全都说什么也没看见。来自帕尔马、当过游击队员的宪兵上尉贝洛迪接手此案，一路从本地头目追查到罗马的一位部长。",
   "Bellodi", "贝洛迪", W + "The_Day_of_the_Owl"),
 S("it-ifo-s1", "if-on-a-winters-night", ["it-calvino-sanremo"],
   "You, the reader, keep trying to read a novel called If on a winter's night a traveler, and keep losing it. Each chapter has two halves: the first, in the second person, follows your hunt for the next part of the book; the second is the opening of a quite different novel.",
   "你，读者，一次次想读一本叫《寒冬夜行人》的小说，又一次次把它弄丢。每章分两半：前一半用第二人称写你怎样去找这本书的下文，后一半是另一部截然不同的小说的开头。",
   "second person", "第二人称", W + "If_on_a_winter%27s_night_a_traveler"),
 S("it-rdv-s1", "ragazzi-di-vita", ["it-aniene"],
   "Riccetto, a street boy of Rome's outskirts, drifts through the postwar years from theft to scam and back, while companion after companion dies; he is jailed after trying to steal iron to buy his girlfriend an engagement ring, and goes straight back to the streets when he gets out.",
   "罗马城郊的街头少年里切托，在战后那些年里从偷到骗、又从骗到偷地混着，同伴一个接一个死去；他想偷铁去换钱给女朋友买订婚戒指，结果进了监狱，出来后又回到了街头。",
   "Riccetto", "里切托", W + "Ragazzi_di_vita"),
 S("it-skin-s1", "the-skin-malaparte", ["it-napoli"],
   "A fictionalised account of the Allied occupation of Naples after Italy's defeat, when Malaparte, who narrates the book under his own name, served as a liaison officer with the American army; it is told in vignettes of degradation, prostitution and cruelty.",
   "这是对意大利战败后盟军占领那不勒斯的一段虚构化记述。马拉帕尔泰那时给美军当联络官，书里的叙述者也用他自己的名字；全书由一幅幅堕落、卖淫与残忍的场景组成。",
   "Naples", "那不勒斯", W + "The_Skin_(novel)"),
 S("it-dov-s1", "death-of-virgil", ["it-brindisi"],
   "The novel covers the last eighteen hours of Virgil's life. Gravely ill, he is carried ashore at Brundisium through the crowded streets, looks back on a life that put beauty before people, and decides that the Aeneid must be burned.",
   "小说写维吉尔生命的最后十八个小时。他病得很重，在布林迪西被抬下船，穿过拥挤的街道；他回想自己把美看得比人更重的一生，决定把《埃涅阿斯纪》烧掉。",
   "Brundisium", "布林迪西", W + "The_Death_of_Virgil"),
 S("it-bom-s1", "bomarzo", ["it-bomarzo"],
   "Mujica Láinez's novel is set in the eerie Renaissance town and palace of Bomarzo and concerns its duke, the deformed Pier Francesco Orsini; the author later turned it into the libretto of Alberto Ginastera's opera, first staged in Washington in 1967.",
   "穆希卡·莱内斯的这部小说发生在文艺复兴时代阴森的博马尔佐小城和宫殿，写的是那位身体畸形的公爵皮耶尔·弗朗切斯科·奥尔西尼；作者后来把它改成了希纳斯特拉歌剧的脚本，1967 年在华盛顿首演。",
   "Pier Francesco Orsini", "皮耶尔·弗朗切斯科·奥尔西尼", W + "Bomarzo_(novel)"),
 S("it-jbm-s1", "journey-by-moonlight", ["it-gubbio"],
   "Mihály, from a well-to-do Budapest family, is on his honeymoon in Italy with Erzsi when his past catches up with him: the friends of his youth, János Szepetneki, Ervin, and Tamás and Éva Ulpius, and an adolescent rebelliousness he has tried to bury under respectability.",
   "布达佩斯富裕人家出身的米哈伊带着埃尔日在意大利度蜜月，往事却追上了他：少年时代的朋友——亚诺什·塞派特奈基、埃尔文、塔玛什和埃娃·乌尔皮乌斯，还有他一直想用体面压下去的少年叛逆。",
   "honeymoon", "蜜月", W + "Journey_by_Moonlight"),
]
p = b.data("lines.js"); s = open(p, encoding="utf-8").read()
have = set(re.findall(r'id: "([^"]+)"', s))
assert not have & {e["id"] for e in E}, have & {e["id"] for e in E}
assert len({e["id"] for e in E}) == len(E)
b.append(p, E, "12-05: excerpts for books that had none (Italian and Latin originals with our English and Chinese; scene notes for books in copyright), all draft")
print("added", len(E), "books", len({e["book_id"] for e in E}))
for e in E[:15]: print("--", e["id"]); print(e.get("text_orig", e["text_en"])[:400])
