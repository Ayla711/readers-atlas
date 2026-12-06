"""12-06: excerpts for the books pinned to Belgian places that had none (all of Europe in one go). Public-domain books:
a passage cut from Project Gutenberg, the Dutch or French original with our own English and Chinese. Books in
copyright, and Van Ostaijen's typographic poems in Occupied City: a scene note in our own words, checked against
Wikipedia. All draft. Run from the repo root: python3 -I tools/content/batches/add_excerpts_be_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("be")
WNL = "https://nl.wikipedia.org/wiki/"
sources({"lion-of-flanders": PGU + "15682", "pallieter": PGU + "11355", "the-blue-bird": PGU + "38849", "bezette-stad": PGU + "31978"})
E = [
 G("be-lion-x1", "lion-of-flanders", ["be-bruges-markt"], "The French lords talk of Bruges", "法国贵族谈论布鲁日", "Project Gutenberg #15682",
   P("pg", 15682, "\"Ha! Ha! Nu weet ik wie het is,\"", "die te Brugge woont?\""), "te Brugge",
   "\"Ha! Ha! Now I know who it is,\" cried De Chatillon. \"Have you never heard tell of a weaver called Pieter Deconinck who lives in Bruges?\"",
   "in Bruges",
   "“哈！哈！现在我知道是谁了，”德·沙蒂永叫道，“你们没听说过住在布鲁日的一个叫彼得·德科宁克的织工吗？”",
   "布鲁日"),
 G("be-pall-x1", "pallieter", ["be-lier"], "“A Fine Morning in May”, opening", "《五月的一个好早晨》开头", "Project Gutenberg #11355",
   P("pg", 11355, "In die eerste Lieve vrouwkensdagen", "ongeduldig naar te wachten."), "de Lente ziek",
   "In those first days of Our Lady's month the Spring was ill. The sun stayed away and only now and then, through a little hole in the clouds, splashed a bundle of light onto the yellow buttercups. The fresh green it had drawn so mightily out of the ground, the trees and the water on every side sat waiting impatiently for it.",
   "the Spring was ill",
   "在圣母月的头几天里，春天病了。太阳躲着不出来，只是偶尔从云层的小洞里，往黄色的毛茛花上泼下一把光。它从四面八方的泥土、树木和水里使劲吸出来的嫩绿，都在那里焦急地等着它。",
   "春天病了"),
 G("be-bluebird-x1", "the-blue-bird", ["be-ghent"], "Act I, the opening stage direction", "第一幕开场的舞台说明", "Project Gutenberg #38849",
   P("pg", 38849, "Au lever du rideau, Tyltyl et Mytyl", "après avoir éteint la lampe."), "Tyltyl et Mytyl",
   "As the curtain rises, Tyltyl and Mytyl are fast asleep in their little beds. Mother Tyl tucks them in one last time, bends over them, watches them sleeping for a moment, and beckons to Daddy Tyl, who puts his head round the half-open door. Mother Tyl lays a finger on her lips to tell him to be quiet, then goes out on the right on tiptoe, after putting out the lamp.",
   "Tyltyl and Mytyl",
   "幕启时，蒂蒂尔和米蒂尔在他们的小床上睡得正香。蒂尔妈妈最后一次给他们掖好被子，俯身看着他们，望了一会儿他们熟睡的样子，又招手叫蒂尔爸爸；爸爸从半开的门缝里探进头来。蒂尔妈妈把一根手指放在嘴唇上，示意他别出声，然后熄了灯，踮着脚从右边出去了。",
   "蒂蒂尔和米蒂尔"),

 S("be-villa-s1", "villa-des-roses", ["be-antwerp"],
   "Elsschot's first novel is set in a family boarding house in Paris called the Villa des Roses, run by the Brulots, and follows the fortunes of its lodgers, its maids and its owners. Madame Brulot, who lost her son at six, keeps a monkey, Chico, in his place.",
   "埃尔斯霍特的第一部小说，故事发生在巴黎一家叫“玫瑰别墅”的家庭公寓里，由布吕洛夫妇经营，写房客、女仆和房东们各自的遭遇。布吕洛太太的儿子六岁就死了，她养了一只叫奇科的猴子来顶替他。",
   "Villa des Roses", "玫瑰别墅", WNL + "Villa_des_Roses_(roman)"),
 S("be-lijmen-s1", "lijmen", ["be-antwerp"],
   "The young, rash Frans Laarmans falls under the spell of Boorman, who makes him give up his pipe, renames him 'Teixeira de Mattos' and hires him as his secretary in a scheme of advertising fraud: 'gluing' firms into paying for publicity in his grandly named World Review.",
   "年轻莽撞的弗兰斯·拉尔曼斯被博尔曼迷住了：博尔曼叫他戒掉烟斗，给他改名“特谢拉·德·马托斯”，雇他当秘书，干起广告诈骗的勾当——把一家家公司“粘”住，让它们花钱在他那名头响亮的《世界杂志》上登广告。",
   "Boorman", "博尔曼", WNL + "Lijmen/Het_been_(roman)"),
 S("be-been-s1", "het-been", ["be-antwerp"],
   "The sequel turns on the leg of Mrs Lauwereyssen, one of Boorman's victims: she has lost it and walks on a wooden one, and Boorman, troubled in conscience over that particular swindle, tries again and again to pay back his debt of honour, only to have her refuse every time.",
   "续篇围绕博尔曼的受害者之一劳韦雷森太太的那条腿展开：她失去了一条腿，装上了木腿；博尔曼为这桩骗局良心不安，一次又一次想还清这笔良心债，却每一次都被她拒绝。",
   "wooden one", "木腿", WNL + "Lijmen/Het_been_(roman)"),
 S("be-dwaal-s1", "het-dwaallicht", ["be-antwerp"],
   "On a rainy November evening in Antwerp, Frans Laarmans, who would rather spend his evenings in the pub than go straight home, meets three dark-skinned 'Afghan' sailors looking for a girl: they show him a card with her name and address, Maria Van Dam, Kloosterstraat 15, and he sets off to help them find her.",
   "安特卫普一个下雨的十一月傍晚，宁可泡酒馆也不愿下班就回家的弗兰斯·拉尔曼斯，遇见三个深肤色的“阿富汗”水手在找一个姑娘：他们给他看一张写着她名字和地址的卡片——玛丽亚·范·达姆，修道院街 15 号——他便领着他们去找她。",
   "Maria Van Dam", "玛丽亚·范·达姆", WNL + "Het_dwaallicht"),
 S("be-bezet-s1", "bezette-stad", ["be-antwerp"],
   "Van Ostaijen wrote these poems in exile in Berlin in the summer of 1920 and published them in 1921, at twenty-five. They turn on the German occupation of his native Antwerp in the First World War, and voice his dejection and a nihilism that longs for a new beginning.",
   "范·奥斯泰恩 1920 年夏天流亡柏林时写下这些诗，1921 年出版，那年他二十五岁。诗集围绕第一次世界大战中德军占领他的故乡安特卫普，表达了他的沮丧，以及一种渴望重新开始的虚无主义。",
   "German occupation", "德军占领", WNL + "Bezette_stad_(dichtbundel)"),
 S("be-oost-s1", "oostakkerse-gedichten", ["be-ghent"],
   "Claus's collection of 1955, which set the tone for all his later work: the tension between an animal, sexual vitalism and a sharp, learned intelligence that plays with motifs and quotations from classical literature. With Lucebert he counts as the leading poet of the Vijftigers.",
   "克劳斯 1955 年的诗集，为他此后的全部创作定下了基调：动物性、性的生命力，与一种机敏博学、玩弄古典文学母题和引文的智性之间的张力。他和卢瑟贝尔一起，被视为“五十年代派”最重要的诗人。",
   "Vijftigers", "五十年代派", WNL + "Hugo_Claus"),
 S("be-pietr-s1", "pietr-the-latvian", ["be-liege"],
   "The first novel in which Inspector Maigret appears fully formed: warned that Pietr the Latvian, an international fraudster and head of the Baltic Gang, is coming to Paris by train, Maigret waits for him at the Gare du Nord, and just as he spots a man matching the description, there is a commotion on the train.",
   "这是梅格雷探长第一次以完整面目出场的小说：得知国际诈骗犯、“波罗的海帮”头目拉脱维亚人彼得要坐火车来巴黎，梅格雷在北站等他；就在他认出一个与描述相符的人时，火车上起了一阵骚动。",
   "Gare du Nord", "北站", W + "Pietr_the_Latvian"),
 S("be-madman-s1", "madman-of-bergerac", ["be-liege"],
   "On the train to the Dordogne to visit a retired colleague, Maigret sees a man jump off near a forest, jumps after him and is shot in the shoulder. In hospital in Bergerac the local officials suspect him of being the madman who has recently murdered two local women.",
   "梅格雷坐火车去多尔多涅看一位退休的老同事，看见一个人在一片树林边跳下车，便跟着跳下去，肩膀上挨了一枪。在贝尔热拉克的医院里，当地官员竟怀疑他就是最近杀害两名当地妇女的那个疯子。",
   "Bergerac", "贝尔热拉克", W + "The_Madman_of_Bergerac"),
 S("be-oldlady-s1", "maigret-old-lady", ["be-liege"],
   "Simenon wrote this Maigret novel between 29 November and 8 December 1949 in Carmel-by-the-Sea, California, and Presses de la Cité published it the next year; in 1958 the magazine Time and Tide credited Maigret's methods and Simenon's gift for a plot that might otherwise not amount to much.",
   "西默农 1949 年 11 月 29 日到 12 月 8 日在加州卡梅尔写成这部梅格雷小说，第二年由城市出版社出版；1958 年《时代与潮流》杂志评论说，情节本身也许平平，全靠梅格雷的办案方法和西默农的才华撑了起来。",
   "Carmel-by-the-Sea", "卡梅尔", W + "Maigret_and_the_Old_Lady"),
 S("be-headless-s1", "maigret-headless-corpse", ["be-liege"],
   "A man's arm is fished out of the Canal Saint-Martin in Paris, then the rest of him, minus his head. Maigret's attention turns to Madame Calas, a strange woman who runs a bistro by the canal with a husband who is said to be away in the country.",
   "巴黎圣马丁运河里捞上来一条男人的胳膊，接着又捞上来他身体的其余部分——只是没有头。梅格雷把注意力转向卡拉太太：一个古怪的女人，和丈夫在运河边开着一家小酒馆，据说丈夫到乡下去了。",
   "Canal Saint-Martin", "圣马丁运河", W + "Maigret_and_the_Headless_Corpse"),
]
append("be", E, "12-06: excerpts for books that had none (Dutch and French originals with our English and Chinese; scene notes), all draft")
for e in E[:3]: print("--", e["id"]); print(e["text_orig"][:300])
