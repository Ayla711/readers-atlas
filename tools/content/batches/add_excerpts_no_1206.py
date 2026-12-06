"""12-06: excerpts for the books pinned to Norwegian places that had none (all of Europe in one go). Public-domain books
with a text here: a passage cut from Norwegian Wikisource, with our own English and Chinese. Books in copyright, and the
public-domain books with no usable Norwegian text here (Hedda Gabler, The Master Builder, The Trumpet of Nordland, The
District Governor's Daughters): a scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_no_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("no")
WSN, WNO = "https://no.wikisource.org/wiki/", "https://no.wikipedia.org/wiki/"
sources({"a-dolls-house": WSN + "Et_Dukkehjem", "growth-of-the-soil": WSN + "Markens_Gr%C3%B8de",
         "hedda-gabler": PGU + "4093", "master-builder": PGU + "4070"})
E = [
 G("no-dukkehjem-x1", "a-dolls-house", ["no-ibsen-museum"], "Act III, the last lines", "第三幕，最后几行",
   "Norwegian Wikisource, Et Dukkehjem",
   V("wsno", "dukke3", "HELMER. Nora, - kan jeg aldri", 6), "et ekteskap",
   "HELMER. Nora, can I never be more than a stranger to you?\nNORA (takes her bag). Oh, Torvald, then the most wonderful thing of all would have to happen.\nHELMER. Tell me what that most wonderful thing is!\nNORA. Then both you and I would have to change so that... Oh, Torvald, I don't believe in anything wonderful any more.\nHELMER. But I will believe in it. Tell me! Change so that...?\nNORA. So that our living together could become a marriage. Goodbye.",
   "a marriage",
   "海尔茂：娜拉，难道我对你来说永远只能是个陌生人吗？\n娜拉（拿起她的手提包）：唉，托伐，那得发生一件最奇妙的事才行。\n海尔茂：告诉我，那件最奇妙的事是什么！\n娜拉：那得你和我都变成这样，让……唉，托伐，我已经不再相信什么奇妙的事了。\n海尔茂：可我愿意相信。你说呀！变成什么样，让……？\n娜拉：让我们俩的共同生活能成为一段婚姻。再见。",
   "婚姻"),
 G("no-synnove-x1", "synnove-solbakken", ["no-aulestad"], "Chapter 1, opening", "第一章开头",
   "Norwegian Wikisource, Synnøve Solbakken",
   P("wsno", "synnove1", "I en stor dal", "kaller da hint sted en solbakke."), "solbakke",
   "In a big valley there may be a high place open on every side, which the sun lights with its rays from the time it rises until it sets. And those who live closer under the mountains and see the sun less often call that place a sunny hill.",
   "a sunny hill",
   "在一条大山谷里，也许会有一处四面开阔的高地，太阳从升起到落下，一直把光照在它上面。住得更靠近山脚、难得见到太阳的人，就把那个地方叫作“向阳坡”。",
   "向阳坡"),
 G("no-markens-x1", "growth-of-the-soil", ["no-hamsun"], "Part One, opening", "第一部开头",
   "Norwegian Wikisource, Markens Grøde",
   P("wsno", "markens1", "Den lange, lange Sti", "Det var ingen Sti før ham."), "Den lange, lange Sti",
   "The long, long path over the bogs and into the forests, who trod it out? The man, the human being, the first who was here. There was no path before him.",
   "The long, long path",
   "那条长长的、长长的小路，穿过沼泽，伸进森林——是谁踩出来的？是那个男人，是人，是第一个到这里来的人。在他之前，这里没有路。",
   "长长的、长长的小路"),

 S("no-hedda-s1", "hedda-gabler", ["no-ibsen-museum"],
   "Hedda, a general's daughter, has just come back from her honeymoon to a villa in Kristiania, married to the earnest young scholar George Tesman, whom she never loved. Then his rival Eilert Løvborg, her former lover, reappears. The play premiered in Munich on 31 January 1891, with Ibsen backstage.",
   "将军的女儿海达刚度完蜜月，回到克里斯蒂安尼亚的一座别墅。她嫁给了认真的年轻学者乔治·泰斯曼，却从没爱过他。这时，泰斯曼的对手、海达旧日的情人艾勒特·乐务博格又出现了。这部戏 1891 年 1 月 31 日在慕尼黑首演，易卜生就在后台。",
   "Kristiania", "克里斯蒂安尼亚", W + "Hedda_Gabler"),
 S("no-solness-s1", "master-builder", ["no-ibsen-museum"],
   "Halvard Solness, a middle-aged master builder in a small Norwegian town, is visited by Hilda Wangel, 23, who reminds him that ten years earlier, when she was thirteen, he promised her 'a kingdom'. Published in December 1892, it was first staged in Berlin in January 1893.",
   "哈尔沃·索尔尼斯是挪威一个小城里人到中年的建筑师傅。二十三岁的希尔达·房格尔来找他，提醒他十年前、她十三岁时，他许过她“一个王国”。剧本 1892 年 12 月出版，1893 年 1 月在柏林首演。",
   "a kingdom", "一个王国", W + "The_Master_Builder"),
 S("no-trompet-s1", "nordlands-trompet", ["no-alstahaug"],
   "A topographical poem in which the priest-poet Petter Dass portrays the landscape and nature of the north: the midnight sun and the weather, the birds and animals, the trades, the puffin-catching with Lundehunds, and the Saltstraumen.",
   "一首地志诗。诗人兼牧师彼得·达斯在诗里描绘北方的风景和自然：午夜太阳和天气，鸟兽，各种营生，带着帕芬犬捕海鹦，还有萨尔特斯特拉文海峡的急流。",
   "midnight sun", "午夜太阳", WNO + "Nordlands_Trompet"),
 S("no-amtmand-s1", "amtmandens-dottre", ["no-eidsvoll"],
   "Sofie, the district governor's youngest daughter, has watched two of her elder sisters married off to men they did not love and made very unhappy, and swears it will never happen to her. She falls for the family tutor Georg Kold, but in the end makes a sensible marriage with the much older widowed dean Rein.",
   "地方长官最小的女儿索菲眼看着两个姐姐被嫁给她们并不爱的男人，过得非常不幸，于是发誓这种事绝不会落到自己头上。她爱上了家庭教师格奥尔格·科尔德，最后却同年纪大她许多、丧妻的教长赖因结了一门理智的婚。",
   "did not love", "并不爱", WNO + "Amtmandens_D%C3%B8tre"),
 S("no-isslottet-s1", "the-ice-palace", ["no-vinje"],
   "Eleven-year-old Siss and the quiet newcomer Unn meet once and part awkwardly. Next day Unn skips school to see the ice palace frozen around a nearby waterfall, loses her way in its seventh room and falls asleep. Vesaas won the Nordic Council's Literature Prize for it in 1964.",
   "十一岁的西丝和新来的、安静的乌恩见了一面，分开时很尴尬。第二天，乌恩逃学去看附近瀑布冻成的冰宫，在第七个房间里迷了路，睡着了。维索斯凭这部小说获得 1964 年北欧理事会文学奖。",
   "seventh room", "第七个房间", W + "The_Ice_Palace_(novel)"),
 S("no-fuglane-s1", "the-birds-vesaas", ["no-vinje"],
   "Mattis, mentally disabled, lives with his sister Hege, and people call him 'Simple Simon'. Hege urges him to become a ferryman; his only passenger, Jørgen, lodges with them and becomes Hege's lover, and Mattis, afraid of being left behind, rows out onto the lake and drowns.",
   "智力有缺陷的马蒂斯和姐姐赫格住在一起，人们叫他“傻西蒙”。赫格劝他去当摆渡人；他唯一的乘客约尔根住进了他们家，成了赫格的情人。马蒂斯害怕被丢下，划船到湖上，淹死了。",
   "ferryman", "摆渡人", W + "The_Birds_(novel)"),
 S("no-kontiki-s1", "kon-tiki", ["no-kon-tiki"],
   "Heyerdahl's own account of crossing the Pacific on a balsa-wood raft. First published in Norway on 2 November 1948, it sold out in fifteen days, and by 1961 had been translated into at least 55 languages.",
   "海尔达尔亲笔记述乘轻木筏横渡太平洋的经历。1948 年 11 月 2 日在挪威首次出版，十五天就卖光了；到 1961 年，它至少已被译成 55 种语言。",
   "balsa-wood raft", "轻木筏", W + "The_Kon-Tiki_Expedition"),
 S("no-septology-s1", "septology", ["no-strandebarm"],
   "Seven parts in three volumes (2019–2021), written as a single stream-of-consciousness sentence: the last seven days of Asle, a widowed painter in a Norwegian coastal village, who rescues a drunken namesake from the snow in Bjørgvin and dies at his neighbour Asleik's sister's house before Christmas dinner. Each day ends with a prayer.",
   "七部分，分三卷出版（2019—2021），通篇是一个意识流的长句：写挪威海边一个村子里丧妻的画家阿斯勒生命中最后七天——他在比约格文把一个醉倒在雪里、和他同名的画家救起，最后死在邻居阿斯莱克的姐姐家里，没等到圣诞晚餐。每一天都以一段祈祷结束。",
   "single stream-of-consciousness sentence", "一个意识流的长句", W + "Septology"),
]
append("no", E, "12-06 excerpts")
