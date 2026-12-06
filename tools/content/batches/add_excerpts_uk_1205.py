"""12-05: excerpts for the UK books that had none (the reader asked 12-05 to fill the books with no excerpts, the
biggest gaps first, translated and marked draft). Public-domain books: a passage cut from the Project Gutenberg text
(never typed; the editors' line numbers dropped), with our own Chinese. Books still in copyright, and Hedd Wyn's Welsh
Yr Arwr (an awdl in strict metre we cannot translate reliably): a scene note in our own words in both languages
(kind: scene), checked against the Wikipedia article in fact_source. All status draft. Books pinned only to film
locations (Harry Potter 3–6, A Game of Thrones, Bridget Jones's Diary, A Clockwork Orange) cannot carry excerpts and
are left out, as are books with no place in the UK.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_uk_1205.py"""
import os, sys, re
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); import batchlib as b
ROOT = os.getcwd()
b.init(ROOT, os.path.join(ROOT, "cache/pg"), "uk", "2026-12-05")
W = "https://en.wikipedia.org/wiki/"
D = ", 2026-12-05"
P = b.prose
def VN(book, start, n):
    ls = [re.sub(r"\s+_?\d+$", "", b.norm(l.strip())).strip() for l in b.flat(book)[0].split("\n")]
    ls = [l for l in ls if l]
    i = [k for k, l in enumerate(ls) if start in l][0]
    return "\n".join(ls[i:i + n])

def Q(id, book, places, loc, loc_zh, pg, text, hl, zh, hl_zh):
    assert hl in text, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=text, highlight_en=[hl],
                text_zh=zh, highlight_zh=[hl_zh], translation="original", status="draft", checked=f"Project Gutenberg #{pg}" + D)
def S(id, book, places, en, zh, hl, hl_zh, src, loc="The book", loc_zh="全书"):
    assert hl in en, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, kind="scene", book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=en, text_zh=zh,
                highlight_en=[hl], highlight_zh=[hl_zh], status="draft", fact_source=src)

E = [
 Q("uk-pr-x1", "peter-rabbit", ["hill-top-sawrey"], "Opening", "开头", 14838,
   P(14838, "'Now my dears,' said old Mrs. Rabbit", "by Mrs. McGregor.'"), "Mr. McGregor's garden",
   "“好了，我的宝贝们，”一天早上，兔妈妈说，“你们可以到田里去，也可以到小路上去，可千万别进麦格雷戈先生的菜园：你们的爸爸就是在那儿出了事；他被麦格雷戈太太做成了馅饼。”",
   "麦格雷戈先生的菜园"),
 Q("uk-roi-x1", "revolt-of-islam", ["albion-house"], "Dedication, “To Mary”, stanza 1", "献词《致玛丽》第 1 节", 4800,
   VN(4800, "So now my summer-task is ended, Mary,", 9), "my summer-task is ended",
   "于是，我这一夏的工作完成了，玛丽，\n我回到你身边，回到我心灵的家；\n就像仙境里某位得胜的骑士，\n为他的女王赢回明亮的战利品，装点她那魔法的殿堂；\n请你也别嫌弃：在我的名声\n成为人世长夜里众星中的一颗之前——\n倘若它真能冲破与生俱来的幽暗——\n我愿把它那未卜的前程\n同你可爱的名字连在一起，你这爱与光的孩子。",
   "这一夏的工作完成了"),
 Q("uk-pl-x1", "paradise-lost", ["milton-cottage"], "Book I, lines 1–6", "第一卷第 1—6 行", 26,
   VN(26, "Of Man's first disobedience, and the fruit", 6), "Of Man's first disobedience",
   "人类最初的违命，那禁树的\n果子，它致命的一尝\n给世界带来了死亡和我们一切的悲苦，\n还失去了伊甸，直到一位更伟大的人\n来救赎我们，夺回那幸福的居所——\n歌唱吧，天上的缪斯，你曾在何烈山或西奈山",
   "人类最初的违命"),
 Q("uk-dr-x1", "dramatic-romances", ["st-marylebone-church"], "“The Italian in England” (first printed as “Italy in England”), lines 1–6", "《意大利人在英国》（初版题为《英国的意大利》）第 1—6 行", 4253,
   VN(4253, "That second time they hunted me", 6), "That second time they hunted me",
   "那是他们第二次追捕我，\n从山岭到平原，从海岸到海上，\n奥地利四处放出\n她的猎犬，跑遍了乡野，\n热烘烘地紧咬着我的踪迹——\n我在那条干涸、长满青苔的古老引水渠里",
   "第二次追捕我"),
 Q("uk-ts-x1", "tristram-shandy", ["shandy-hall"], "Volume I, Chapter 1", "第一卷第 1 章", 1079,
   P(1079, "I WISH either my father or my mother", "the reader is likely to see me."), "my father or my mother",
   "我真希望我的父亲或者母亲，或者干脆他们俩——他们本来同样有这份责任——在生我的时候能留点神；要是他们好好想过当时做的事关系有多大：不仅关系到一个有理性的生命的产生，而且很可能关系到他身体的健全和体质，或许还有他的天分和心性；甚至——就他们所知，也说不定——连他整个家族的命运，都要看当时占上风的是什么脾气和心情——要是他们好好掂量过这一切，再照着去做，我真心相信，我在世上的样子会和读者将要看到的大不相同。",
   "我的父亲或者母亲"),
 Q("uk-fr-x1", "french-revolution", ["carlyles-house"], "Volume I, Book V, Chapter VI, “Storm and Victory”", "第一卷第五部第 6 章《风暴与胜利》", 1301,
   P(1301, "But, to the living and the struggling", "This day ye must do or die."), "Fourteenth morning",
   "然而，对活着的、挣扎着的人们来说，一个新的早晨——十四日的早晨——破晓了。在这座心烦意乱的城市的每一个屋顶下，都有一出并非没有悲剧意味的戏剧的症结，正挤向它的结局。忙乱和准备，战栗和威胁；老人眼里落下的泪！今天，我的儿子们，你们要像男子汉一样。为了你们父辈所受的冤屈，为了你们子孙应有的权利！暴政正带着红色的怒火逼近：除了靠你们自己的双手，再没有别的救援。今天，你们不成功，便成仁。",
   "十四日的早晨"),
 Q("uk-son-x1", "shakespeares-sonnets", ["shakespeare-birthplace"], "Sonnet 18", "第 18 首", 1041,
   VN(1041, "Shall I compare thee to a summer's day?", 14), "Shall I compare thee to a summer's day?",
   "我能否把你比作夏日？\n你比夏日更可爱，也更温和：\n狂风会摇落五月娇嫩的花蕾，\n夏日的租期又太过短暂：\n有时天上的眼睛照得太热，\n他金色的面容又常被遮暗，\n一切美好终有一天会凋零，\n或因偶然，或因自然的变化而失去修饰：\n但你永恒的夏日不会褪色，\n你拥有的美也不会失去，\n死神也不能夸口你在他的阴影里徘徊，\n因为你在不朽的诗行里与时间同长：\n只要人还能呼吸，眼睛还能看，\n这诗就活着，它也给你生命。",
   "我能否把你比作夏日？"),
 Q("uk-nos-x1", "nostromo", ["conrad-grave"], "Part First, Chapter I, opening", "第一部第 1 章开头", 2021,
   P(2021, "In the time of Spanish rule", "ox-hides and indigo."), "Sulaco",
   "在西班牙统治的年代，以及此后的许多年里，苏拉科城——橘园的繁茂美丽见证着它的古老——在商业上从来不过是一个沿海港口，做着相当大宗的本地生意，买卖牛皮和靛蓝。",
   "苏拉科城"),

 S("uk-yra-s1", "yr-arwr", ["yr-ysgwrn"],
   "Hedd Wyn sent his awdl to the 1917 National Eisteddfod under the pen name Fleur de Lys. At the chairing in Birkenhead Park the trumpets sounded three times for the winner to stand, and then the Archdruid announced that he had been killed in action six weeks before; the empty chair was draped in black and sent to his parents.",
   "赫德·温用笔名“鸢尾花”把这首长诗寄去参加 1917 年的全国诗歌节。在伯肯黑德公园的授椅仪式上，号角三次召唤获胜者起立，然后大德鲁伊宣布：他已在六周前阵亡。空椅子蒙上黑布，送到了他的父母家。",
   "draped in black", "蒙上黑布", W + "Hedd_Wyn"),
 S("uk-mt-s1", "the-mousetrap", ["st-martins-theatre"],
   "A young couple, Mollie and Giles Ralston, open their newly converted guesthouse, Monkswell Manor in Berkshire, just as the radio reports a murder in Paddington. Their guests arrive, one of them unexpected, and the snow closes in.",
   "年轻夫妇莫莉和贾尔斯·罗尔斯顿刚把伯克郡的蒙克斯韦尔庄园改成客栈开张，收音机里就在播报帕丁顿的一桩谋杀案。客人们陆续来了，其中一位不请自来，大雪也随之封住了路。",
   "Monkswell Manor", "蒙克斯韦尔庄园", W + "The_Mousetrap"),
 S("uk-umw-s1", "under-milk-wood", ["dylan-thomas-boathouse"],
   "The play opens at night, while the people of the little Welsh seaside town of Llareggub sleep, and the narrating voices let us into their dreams: blind Captain Cat dreams of his drowned shipmates, Mog Edwards and Myfanwy Price dream of each other. Then morning comes, and the town wakes.",
   "戏一开场是夜里，威尔士海边小镇拉雷格布的人们都睡着了，叙述的声音领我们走进他们的梦：瞎眼的老船长卡特梦见淹死的老伙伴，莫格·爱德华兹和米凡薇·普赖斯梦见彼此。然后早晨来了，小镇醒了过来。",
   "Llareggub", "拉雷格布", W + "Under_Milk_Wood"),
 S("uk-ss-s1", "shell-seekers", ["lelant"],
   "Penelope Keeling, in her sixties and just home from hospital after what seems to have been a heart attack, looks back over her life and her grown-up children. At the centre of it is a painting by her artist father, The Shell Seekers, given to her as a wedding present.",
   "六十多岁的佩内洛普·基林似乎犯了一次心脏病，刚出院回家，回望自己的一生和几个成年的孩子。这一切的中心，是她画家父亲的一幅画《拾贝人》，那是她的结婚礼物。",
   "The Shell Seekers", "《拾贝人》", W + "The_Shell_Seekers"),
 S("uk-mft-s1", "magic-faraway-tree", ["green-hedges"],
   "In an enchanted wood stands the Faraway Tree, so tall that its top reaches into the clouds and so wide that little houses are carved into its trunk. Three children who live nearby make friends with the folk of the tree and climb to the magic lands that come to rest at the top.",
   "魔法森林里长着一棵“远方树”，高得树梢伸进云里，粗得树干里凿着一间间小屋。住在附近的三个孩子和树上的居民交了朋友，常常爬上树顶，去那些停靠在那里的魔法国度。",
   "Faraway Tree", "远方树", W + "The_Faraway_Tree"),
 S("uk-ccf-s1", "cold-comfort-farm", ["the-lady-offices"],
   "Orphaned Flora Poste, who has every accomplishment except earning her own living, goes to live with her distant relatives at Cold Comfort Farm, near the Sussex village of Howling, and sets about tidying up the gloomy Starkadders and their household.",
   "父母双亡的弗洛拉·波斯特样样在行，就是不会自己挣钱。她投奔远亲，住进萨塞克斯郡豪林村附近的冷舒农场，着手整顿那一家阴沉沉的斯塔卡德人和他们的家。",
   "Cold Comfort Farm", "冷舒农场", W + "Cold_Comfort_Farm"),
 S("uk-kat-s1", "katherine-seton", ["lincoln-cathedral"],
   "The true story of Katherine de Roet, daughter of a minor Flemish herald, whose sister was betrothed to Geoffrey Chaucer. She marries Sir Hugh Swynford of Lincolnshire, and after his death becomes the mistress of John of Gaunt, Duke of Lancaster, bearing him four children who are given the name Beaufort.",
   "这是凯瑟琳·德·罗埃的真实故事：她是佛兰德一个小纹章官的女儿，姐姐许配给了杰弗里·乔叟。她嫁给林肯郡的休·斯温福德爵士，丈夫死后成了兰开斯特公爵冈特的约翰的情人，为他生了四个孩子，孩子们都姓博福特。",
   "John of Gaunt", "冈特的约翰", W + "Katherine_(Seton_novel)"),
 S("uk-pti-s1", "passage-to-india", ["forster-kings"],
   "Adela Quested and the elderly Mrs Moore come to the Indian city of Chandrapore, where Adela is to decide whether to marry Mrs Moore's son Ronny, the magistrate. One evening Mrs Moore meets Dr Aziz, a young Muslim doctor, in a mosque, and they part as friends.",
   "阿黛拉·奎斯蒂德和年迈的穆尔太太来到印度的昌德拉普尔城，阿黛拉要在这里决定是否嫁给穆尔太太的儿子、地方法官罗尼。一天晚上，穆尔太太在清真寺里遇见年轻的穆斯林医生阿齐兹，两人分手时已成了朋友。",
   "Chandrapore", "昌德拉普尔", W + "A_Passage_to_India"),
 S("uk-mra-s1", "murder-of-roger-ackroyd", ["greenway"],
   "Dr James Sheppard, who tells the story, is called to certify the death of the wealthy widow Mrs Ferrars in the village of King's Abbot. That evening Roger Ackroyd of Fernly Park asks him to dinner because he urgently needs to talk to him.",
   "讲故事的詹姆斯·谢泼德医生，被叫去为金斯阿伯特村富有的寡妇费勒斯太太开具死亡证明。当天晚上，弗恩利庄园的罗杰·艾克罗伊德请他去吃饭，说有要紧的事非跟他谈不可。",
   "King's Abbot", "金斯阿伯特村", W + "The_Murder_of_Roger_Ackroyd"),
 S("uk-lotf-s1", "lord-of-the-flies", ["bishop-wordsworths"],
   "During a wartime evacuation a British plane comes down on a deserted island, and the only survivors are boys. Fair-haired Ralph finds a conch with Piggy, blows it to call the others together, and is elected chief; he sets them three aims: have fun, survive, and keep a signal fire burning.",
   "战时撤离途中，一架英国飞机坠落在无人岛上，活下来的只有一群男孩。金发的拉尔夫和“猪崽子”找到一只海螺，吹响它把大家召集起来，被选为首领；他给大家定了三个目标：玩得开心，活下去，让求救的烟火一直烧着。",
   "a conch", "一只海螺", W + "Lord_of_the_Flies"),
 S("uk-utv-s1", "under-the-volcano", ["ripe-churchyard"],
   "The novel follows Geoffrey Firmin, an alcoholic British consul, through one Day of the Dead in November 1938 in the Mexican city of Quauhnahuac, under the two volcanoes Popocatépetl and Iztaccíhuatl.",
   "小说跟随酗酒的英国领事杰弗里·弗明，度过 1938 年 11 月墨西哥城市夸纳瓦克的一个亡灵节；城市上方压着波波卡特佩特和伊斯塔西瓦特尔两座火山。",
   "Day of the Dead", "亡灵节", W + "Under_the_Volcano"),
 S("uk-gn-s1", "golden-notebook", ["langham-street"],
   "The writer Anna Wulf keeps four notebooks, black for Africa, red for the Communist Party, yellow for a novel in progress and blue for everyday life, and tries to bring them together in a fifth, golden one; between them runs a short realist novel, Free Women.",
   "作家安娜·伍尔夫有四本笔记：黑色写非洲，红色写共产党，黄色写一部正在写的小说，蓝色写日常生活；她想把它们合进第五本——金色的笔记。笔记之间穿插着一部现实主义的短篇小说《自由女性》。",
   "a fifth, golden one", "金色的笔记", W + "The_Golden_Notebook"),
 S("uk-jh-s1", "judith-hearne", ["belfast"],
   "Judith Hearne, a lonely Catholic spinster in middle age who spent her youth looking after a domineering aunt, gives piano lessons and is losing her pupils. In her new rooming house she is drawn to the landlady's brother, James Madden, back from America, who mistakes her for a woman of means.",
   "朱迪丝·赫恩是个孤独的中年天主教老姑娘，年轻时一直照顾专横的姑妈，如今靠教钢琴过活，学生却越来越少。在新搬进的寄宿公寓里，她被房东太太从美国回来的弟弟詹姆斯·马登吸引，而马登误以为她手头宽裕。",
   "James Madden", "詹姆斯·马登", W + "The_Lonely_Passion_of_Judith_Hearne"),
 S("uk-bc-s1", "bloody-chamber", ["carter-107-the-chase"],
   "Carter retells fairy tales. In the title story, after Bluebeard, a teenage girl marries an older, rich French Marquis whose three earlier wives all died mysteriously; he gives her a ruby choker and takes her to his castle.",
   "卡特重写了一组童话。同名的那一篇改自《蓝胡子》：一个十几岁的女孩嫁给年长富有的法国侯爵，他前三任妻子都死得不明不白；他送她一条红宝石项圈，把她带回了自己的城堡。",
   "Bluebeard", "《蓝胡子》", W + "The_Bloody_Chamber"),
]
p = b.data("lines.js"); s = open(p, encoding="utf-8").read()
have = set(re.findall(r'id: "([^"]+)"', s))
assert not have & {e["id"] for e in E}, have & {e["id"] for e in E}
assert len({e["id"] for e in E}) == len(E)
b.append(p, E, "12-05: excerpts for books that had none (Gutenberg quotes with our Chinese; scene notes for books in copyright), all draft")
print("added", len(E), "books", len({e["book_id"] for e in E}))
for e in E[:8]: print("--", e["id"]); print(e["text_en"][:500])
