"""12-06: excerpts for the last countries outside Europe with a book or two still without one (South Africa, Chile,
Nigeria, Canada, Algeria, Egypt, New Zealand, Morocco). Mansfield's 'Bliss': her English, cut from Project Gutenberg,
with our Chinese. Books in copyright: a scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_world_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
WES, WFR = "https://es.wikipedia.org/wiki/", "https://fr.wikipedia.org/wiki/"
init("nz")
sources({"bliss-mansfield": PGU + "44385"})
B = {}
B["za"] = [
 S("za-conservationist-s1", "the-conservationist", ["za-johannesburg"],
   "Under apartheid Mehring, a rich white businessman dissatisfied with his life, his ex-wife gone to America and his liberal son Terry critical of his ways, buys on a whim a 400-acre farm outside the city and tries to explain the purchase to himself as a search for something higher. Joint winner of the Booker Prize in 1974.",
   "种族隔离时期，富有的白人商人梅林对自己的生活并不满意：前妻去了美国，思想自由的儿子特里看不惯他的做派。他一时兴起在城外买下一座四百英亩的农场，又试图说服自己，这是在寻找某种更高的意义。小说是 1974 年布克奖的两部获奖作品之一。",
   "400-acre farm", "四百英亩的农场", W + "The_Conservationist"),
 S("za-julys-s1", "julys-people", ["za-johannesburg"],
   "In an imagined civil war in which black South Africans have overthrown apartheid by force, the Smaleses, a liberal white family, flee Johannesburg to the home village of their black servant, July. The censors let the book pass, though its South African publisher was later raided by the Security Branch.",
   "在一场想象中的内战里，南非黑人用武力推翻了种族隔离；思想开明的白人斯梅尔斯一家逃出约翰内斯堡，躲进他们的黑人仆人朱莱的家乡村子。审查机构放过了这本书，但它的南非出版社后来遭到安全警察的搜查。",
   "July", "朱莱", W + "July%27s_People"),
 S("za-boyhood-s1", "boyhood-coetzee", ["za-worcester"],
   "The first volume of Coetzee's fictionalised memoir (1997), followed by Youth and Summertime: his years growing up in South Africa, above all the troubled time in Worcester, with glances back at happier days in a big house in Rosebank, Cape Town.",
   "库切虚构化回忆录的第一卷（1997），后面接着《青春》和《夏日》：写他在南非长大的岁月，主要是在伍斯特那段不顺心的日子，间或回望在开普敦罗斯班克一座大房子里度过的快乐时光。",
   "Worcester", "伍斯特", W + "Boyhood:_Scenes_from_Provincial_Life"),
 S("za-bloodknot-s1", "the-blood-knot", ["za-gqeberha"],
   "Two brothers, Morris and Zachariah, raised by the same black mother but with different fathers: Morris is fair enough to pass for white and once did, and has come back to share Zachariah's small, wretched shack in the coloured quarter of Port Elizabeth. First performed once in Johannesburg in 1961, with Fugard and Zakes Mokae as the brothers.",
   "一对兄弟，莫里斯和扎卡赖亚，同一个黑人母亲带大，父亲却不是同一个：莫里斯肤色浅，能冒充白人，也确实冒充过；如今他回来，和扎卡赖亚一起挤在伊丽莎白港有色人种区一间寒酸的小棚屋里。1961 年在约翰内斯堡只演了一场首演，富加德和扎克斯·莫卡伊分饰兄弟俩。",
   "Port Elizabeth", "伊丽莎白港", W + "Blood_Knot"),
]
B["cl"] = [
 S("cl-desolacion-s1", "desolacion", ["cl-mistral-tomb"],
   "Gabriela Mistral's first masterpiece, published in New York in 1922 by the Instituto de las Españas at the initiative of Federico de Onís, from poems mostly written ten years before. The poem that gives it its name appeared in a Traiguén newspaper in 1910, out of the grief over Romelio Ureta, who had killed himself the year before.",
   "加夫列拉·米斯特拉尔的第一部杰作，1922 年由西班牙研究所在纽约出版，是所长费德里科·德·奥尼斯倡议的；集子里的诗大多写于十年前。与书同名的那首诗 1910 年发表在特赖关的一份报纸上，写的是她为前一年自杀的罗梅利奥·乌雷塔而生的悲痛。",
   "Federico de Onís", "费德里科·德·奥尼斯", WES + "Gabriela_Mistral"),
 S("cl-torero-s1", "my-tender-matador", ["cl-santiago"],
   "Santiago, spring 1986: in a poor neighbourhood full of leftists, under the dictatorship, the 'Queen of the Corner', a travesti in her forties, rents a run-down house and falls for Carlos, a guerrilla of the Manuel Rodríguez Patriotic Front who is taking part in the attempt to kill Pinochet. Pinochet and his wife appear in the novel too.",
   "1986 年春天的圣地亚哥：独裁统治下，一个住满左派的穷街区里，四十多岁的变装者“街角女王”租下一间破房子，爱上了卡洛斯——曼努埃尔·罗德里格斯爱国阵线的游击队员，正参与刺杀皮诺切特的计划。皮诺切特和他的妻子也在小说里出场。",
   "Queen of the Corner", "街角女王", W + "My_Tender_Matador"),
 S("cl-sombra-s1", "of-love-and-shadows", ["cl-lonquen"],
   "Under the dictatorship Irene, a magazine journalist, and Francisco, a photographer, look into the case of Evangelina Ranquileo, a girl of Los Riscos said to work small miracles, and go to a mine in search of bodies hidden by the military; they find her there with many others. Allende wrote it in exile in Venezuela.",
   "独裁统治下，杂志记者伊雷内和摄影师弗朗西斯科追查洛斯里斯科斯一个据说能显小奇迹的姑娘埃万赫利娜·兰基莱奥的下落，来到一座矿井寻找被军方藏匿的尸体，在那里找到了她，还有许多其他人。阿连德是在委内瑞拉流亡时写下这本书的。",
   "a mine", "矿井", WES + "De_amor_y_de_sombra"),
]
B["ng"] = [
 S("ng-anthills-s1", "anthills-of-the-savannah", ["ng-ogidi"],
   "In the imaginary West African country of Kangan, a Sandhurst-trained officer known as 'His Excellency' has seized power in a coup; three friends, among them Chris Oriko, the Commissioner for Information, and Beatrice Okoh of the Ministry of Finance, live through his rule. Achebe's fifth novel came twenty-one years after his fourth and was shortlisted for the Booker in 1987.",
   "在虚构的西非国家康甘，一个受过桑德赫斯特训练、人称“阁下”的军官发动政变上台；三个朋友——其中有新闻专员克里斯·奥里科和财政部的比阿特丽斯·奥科——经历着他的统治。这是阿契贝的第五部小说，距上一部已隔二十一年，1987 年入围布克奖决选。",
   "His Excellency", "阁下", W + "Anthills_of_the_Savannah"),
 S("ng-secondclass-s1", "second-class-citizen", ["ng-lagos"],
   "Emecheta's second novel (1974), the one she was best known for, drawn like her first on her own life; with In the Ditch it was later published in one volume. She was born in Lagos in 1944 and has been called the first successful black woman novelist living in Britain after 1948.",
   "埃梅切塔的第二部小说（1974），也是她最为人知的一部，和第一部一样取材于她自己的经历；后来它和《在沟里》合成一卷出版。她 1944 年生于拉各斯，被称为 1948 年以后旅居英国、第一位取得成功的黑人女小说家。",
   "her own life", "自己的经历", W + "Buchi_Emecheta"),
 S("ng-brideprice-s1", "the-bride-price", ["ng-ibusa"],
   "In Lagos the Igbo girl Aku-nna and her brother Nna-nndo say goodbye to their father, who tells them he is going to hospital for a few hours; he dies three weeks later, and their mother, Ma Blackie, takes them back to Ibuza. Emecheta dedicated the book to her own mother.",
   "在拉各斯，伊博族女孩阿库-娜和弟弟娜-恩多跟父亲道别，父亲说要去医院几个小时；三个星期后他死了，母亲“布莱基妈妈”把他们带回了伊布扎。埃梅切塔把这本书献给了自己的母亲。",
   "Ibuza", "伊布扎", W + "The_Bride_Price"),
]
B["ca"] = [
 S("ca-runaway-s1", "ca-runaway", ["ca-wingham"],
   "Eight stories (2004), among them the title story of a woman trapped in a bad marriage, and three, 'Chance', 'Soon' and 'Silence', that follow a single woman, Juliet Henderson. It won that year's Giller Prize.",
   "八个短篇（2004），其中有写一个女人困在不幸婚姻里的同名小说，还有《机缘》《不久》《沉默》三篇，写的是同一个女人朱丽叶·亨德森。它获得了当年的吉勒奖。",
   "Juliet Henderson", "朱丽叶·亨德森", W + "Runaway_(book)"),
 S("ca-hateship-s1", "ca-hateship", ["ca-wingham"],
   "Munro's collection of 2001. Its story 'The Bear Came Over the Mountain' became Sarah Polley's film Away from Her (2006), after which the book was reissued under that title; the title story was filmed as Hateship, Loveship in 2014.",
   "门罗 2001 年的小说集。其中《熊从山那边来》被萨拉·波莉拍成电影《柳暗花明》（2006），这本书随后以电影的名字再版；同名小说 2014 年也拍成了电影。",
   "Away from Her", "柳暗花明", W + "Hateship,_Friendship,_Courtship,_Loveship,_Marriage"),
]
B["dz"] = [
 S("dz-meursault-s1", "meursault-contre-enquete", ["dz-belcourt"],
   "Camus left the man Meursault kills in The Stranger nameless, 'the Arab'; Daoud gives him a name, Musa, and tells the story again through his brother Harun. First published in Algeria by Barzakh in 2013, then in France in 2014.",
   "加缪在《局外人》里没有给被默尔索杀死的那个人起名字，只叫他“阿拉伯人”；达乌德给了他一个名字——穆萨，并借他的弟弟哈伦之口把故事重讲了一遍。小说 2013 年先由阿尔及利亚的巴尔扎赫出版社出版，2014 年在法国再版。",
   "Musa", "穆萨", W + "The_Meursault_Investigation"),
 S("dz-nedjma-s1", "nedjma", ["dz-constantine"],
   "In colonial Algeria four young men, Mustapha, Lakhdar, Rachid and Mourad, fall in love with Nedjma, the daughter of an Algerian and a Frenchwoman. The novel (1956) is set in a mythical world, that of Keblout, chief of the tribe the main characters descend from.",
   "殖民时期的阿尔及利亚，四个年轻人——穆斯塔法、拉赫达尔、拉希德和穆拉德——都爱上了内吉玛，一个阿尔及利亚男人和一个法国女人的女儿。小说（1956）置身于一个神话般的世界：凯布卢特的世界，他是主人公们所属部落的首领。",
   "Nedjma", "内吉玛", WFR + "Nedjma_(roman)"),
]
B["eg"] = [
 S("eg-fountain-s1", "fountain-and-tomb", ["eg-mahfouz-museum"],
   "Seventy-seven short autobiographical stories (1975) set in a Cairo neighbourhood in the 1920s, a time of social unrest in Egypt.",
   "七十七个自传性质的短篇（1975），背景是二十年代开罗的一个街区，那正是埃及社会动荡的年代。",
   "Seventy-seven", "七十七个", W + "Stories_from_Our_Neighbourhood"),
 S("eg-miramar-s1", "miramar", ["eg-alexandria"],
   "Alexandria in the 1960s, in the Pension Miramar, kept by the Greek Mariana: the residents' dealings all turn on the servant Zohra, a beautiful peasant girl from Beheira who has left her village life behind. Filmed in 1969.",
   "六十年代的亚历山大港，希腊女人玛丽安娜开的米拉玛尔公寓：房客们之间的来来往往，都围绕着女仆佐赫拉——一个离开了布海拉乡村生活的美丽农家姑娘。1969 年拍成了电影。",
   "Pension Miramar", "米拉玛尔公寓", W + "Miramar_(novel)"),
]
B["nz"] = [
 Q("nz-bliss-x1", "bliss-mansfield", ["nz-mansfield-house"], "'Bliss', opening", "《幸福》开头", "Project Gutenberg 44385, Bliss and Other Stories",
   P("pg", "44385", "Although Bertha Young was thirty", "at nothing, simply."), "she wanted to run instead of walk",
   "伯莎·扬虽然已经三十岁了，却还是会有这样的时刻：她想跑，而不是走；想在人行道上一上一下地跳着舞步，想滚铁环，想把什么东西往天上一抛再接住，或者站着不动，笑——什么也不为——就是什么也不为。",
   "她想跑，而不是走"),
 S("nz-tangi-s1", "tangi", ["nz-waituhi"],
   "The first novel published by a Māori writer (1973); it won first prize at the Goodman Fielder Wattie Book Awards in 1974. In 2005 Ihimaera published a revised version of it, with a new sequel, The Return, as The Rope of Man.",
   "第一部由毛利作家出版的长篇小说（1973），获 1974 年古德曼·菲尔德·瓦蒂图书奖一等奖。2005 年，伊希马埃拉出版了它的修订版，连同新写的续篇《归来》，合为《人之绳》。",
   "first novel", "第一部", W + "Witi_Ihimaera"),
]
B["ma"] = [
 S("ma-passe-s1", "le-passe-simple", ["ma-fez"],
   "Driss, a young man sent to a French school in Morocco, becomes an eager admirer of the West, while his father, 'the Lord', revered as a learned Muslim and a successful merchant, rules a household full of hidden violence; the son turns into a rejected rebel. The novel (1954) caused an uproar in Morocco and France alike.",
   "年轻的德里斯被送进摩洛哥的法国学校，成了西方文明热切的崇拜者；他的父亲“老爷”是受人敬重的穆斯林学者和成功的商人，却把一个暗藏暴力的家牢牢攥在手里。儿子最终变成一个被家庭抛弃的叛逆者。小说（1954）在摩洛哥和法国都引起了轩然大波。",
   "the Lord", "老爷", W + "The_Simple_Past"),
]
for cc, E in B.items():
    init(cc); append(cc, E, "12-06 excerpts")
