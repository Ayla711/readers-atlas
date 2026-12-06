"""12-06: excerpts for the books pinned to Icelandic places that had none (all of Europe in one go). The Prose Edda:
a passage cut from Icelandic Wikisource, with our own English and Chinese. Laxdæla saga and Nonni (no original text
here) and the books in copyright: a scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_is_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("is")
sources({"prose-edda": "https://is.wikisource.org/wiki/Snorra_Edda", "laxdaela-saga": PGU + "17803"})
E = [
 G("is-edda-x1", "prose-edda", ["is-reykholt"], "Gylfaginning, chapter 1", "《欺骗古鲁菲》第一章",
   "Icelandic Wikisource, Snorra Edda/Gylfaginning",
   P("wsis", "gylfa", "Gylfi konungr réð", "hon er nefnd Gefjun."), "eitt plógsland",
   "King Gylfi ruled the lands that are now called Sweden. It is told of him that he gave a wandering woman, as a reward for her entertainment, a ploughland in his kingdom as large as four oxen could turn up in a day and a night. But that woman was of the kin of the Æsir; she is called Gefjun.",
   "a ploughland",
   "古鲁菲王统治着如今叫作瑞典的那片土地。据说，他曾把国中一块耕地赏给一个流浪的女人，作为她让他开心的酬劳——四头牛一天一夜能犁出多大，就给多大。可那女人是阿萨神族的人，她名叫格菲昂。",
   "一块耕地"),

 S("is-laxdaela-s1", "laxdaela-saga", ["is-budardalur"],
   "The saga follows the people of Laxárdalur from the ninth century to the eleventh: Unnr the Deep-Minded, who sails from Norway by way of Scotland, Orkney and the Faroes to claim land at Breiðafjörður, and, generations later, the love triangle of Guðrún Ósvífrsdóttir and the foster-brothers Kjartan and Bolli, whose love for her turns their friendship to enmity. Only Njáls saga survives in more medieval manuscripts.",
   "这部萨迦讲述拉克斯谷的人们从九世纪到十一世纪的故事：“深思的”乌恩从挪威出发，经苏格兰、奥克尼和法罗群岛，到布雷扎峡湾占地定居；几代之后，是古德伦·奥斯维弗斯多蒂尔和一起长大的基亚坦、博利之间的三角恋——两人都爱她，友情由此变成了仇恨。中世纪手抄本存世数量比它多的，只有《尼雅尔萨迦》。",
   "love triangle", "三角恋", W + "Lax%C3%A6la_saga"),
 S("is-nonni-s1", "nonni", ["is-nonnahus"],
   "Jón Sveinsson (1857–1944), who left Iceland in 1870 for France, became a Catholic and a Jesuit, and wrote in German the stories of a boy called Nonni growing up in Akureyri with his brother Ármann, 'Manni'. They are well known in Iceland and parts of Europe and became the television series Nonni and Manni.",
   "约恩·斯韦恩松（1857—1944）1870 年离开冰岛去了法国，皈依天主教，成为耶稣会士。他用德文写下一个叫农尼的男孩和弟弟阿尔曼（“曼尼”）在阿克雷里长大的故事，这些故事在冰岛和欧洲一些地方家喻户晓，后来拍成了电视剧《农尼和曼尼》。",
   "Nonni and Manni", "农尼和曼尼", W + "J%C3%B3n_Sveinsson"),
 S("is-sjalfstaett-s1", "independent-people", ["is-gljufrasteinn"],
   "Bjartur of Summerhouses, after eighteen years as a shepherd for a bailiff he detests, has at last put down the first payment on a croft of his own, land said to be cursed by 'the fiend Kolumkilli' and haunted by the witch Gunnvör, and sets out to live there beholden to no one. Published in two volumes in 1934–35.",
   "“夏屋”的比亚图尔给他厌恶的地方官放了十八年羊，终于付清了自己一块小农场的首期款。据说那块地受过“恶魔科伦基利”的诅咒，女巫贡沃尔的鬼魂也在那里出没；他打算在那里过一种不欠任何人的日子。小说 1934—1935 年分两卷出版。",
   "beholden to no one", "不欠任何人", W + "Independent_People"),
 S("is-advent-s1", "advent-gunnarsson", ["is-skriduklaustur"],
   "Drawn from life: in December 1925, while searching the mountains for the sheep not brought home that autumn, the men turned back one by one in the falling snow until only the old shepherd Benedikt Sigurjónsson, 'Fjalla-Bensi', was left. Gunnarsson made his story into fiction, printed first as 'The Good Shepherd' in a Danish paper in 1931; in America it was a Book of the Month Club choice in 1941.",
   "故事取材于真事：1925 年 12 月，人们上山搜寻那年秋天没赶回家的羊，大雪纷飞，一个接一个地放弃回去了，最后只剩下老牧人本尼迪克特·西居尔约恩松——人称“山里的本西”。贡纳松把他的故事写成小说，最早以《好牧人》为题发表在 1931 年的一份丹麦报纸上；1941 年它在美国入选“每月一书俱乐部”。",
   "Fjalla-Bensi", "山里的本西", "https://da.wikipedia.org/wiki/Gunnar_Gunnarsson"),
 S("is-skibe-s1", "skibe-paa-himlen", ["is-skriduklaustur"],
   "The second book (1925) of The Church on the Mountain, Gunnarsson's autobiographical novel written in Danish in 1923–28; this volume came out in English as Ships of the Sky in 1938.",
   "《山上的教堂》的第二部（1925）。《山上的教堂》是贡纳松 1923—1928 年用丹麦文写的自传体小说；这一部 1938 年以《天空之舟》为名出了英译本。",
   "The Church on the Mountain", "山上的教堂", "https://de.wikipedia.org/wiki/Gunnar_Gunnarsson"),
 S("is-brekkukot-s1", "brekkukotsannall", ["is-reykjavik"],
   "At the start of the twentieth century the orphan Álfgrímur grows up with his adoptive grandparents at Brekkukot, their cottage in Reykjavík, among a small, tolerant company of misfits, and is fascinated by Garðar Hólm, the Icelandic 'world singer' who comes home only now and then.",
   "二十世纪初，孤儿阿尔夫格里米尔跟着收养他的祖父母在雷克雅未克的小屋布雷库科特长大，身边是一小群包容彼此的怪人。他着了迷似的仰慕偶尔才回乡一次的冰岛“世界歌唱家”加尔扎·赫尔姆。",
   "Brekkukot", "布雷库科特", W + "The_Fish_Can_Sing"),
 S("is-grafarthogn-s1", "grafarthogn", ["is-reykjavik"],
   "Human bones turn up buried on a building site at Grafarholt on the edge of Reykjavík, and Detective Erlendur's inquiry uncovers dark secrets from seventy years before, told alongside the story of a woman abused at that time. Bernard Scudder's translation won the Gold Dagger in 2005.",
   "雷克雅未克城边格拉法霍尔特的一处工地挖出了人骨，探长埃伦迪尔一路追查，揭开了七十年前的黑暗秘密；与之并行的，是那个年代一个受虐女人的故事。伯纳德·斯卡德的英译本获得 2005 年的金匕首奖。",
   "Grafarholt", "格拉法霍尔特", W + "Silence_of_the_Grave"),
]
append("is", E, "12-06 excerpts")
