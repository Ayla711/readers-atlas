"""12-06: excerpts for the books pinned to Spanish places that had none (all of Europe in one go). Public-domain books
with a text here: a passage cut from Spanish or French Wikisource, with our own English and Chinese. Amadis of Gaul
(only Montalvo's prologue is on Wikisource) and the books in copyright: a scene note in our own words, checked against
Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_es_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("es")
WSE, WES = "https://es.wikisource.org/wiki/", "https://es.wikipedia.org/wiki/"
sources({"guzman-de-alfarache": WSE + "Vida_del_p%C3%ADcaro_Guzm%C3%A1n_de_Alfarache",
         "vida-es-sueno": WSE + "La_vida_es_sue%C3%B1o", "soledades": WSE + "Soledad_Primera",
         "manuscript-found-in-saragossa": "https://fr.wikisource.org/wiki/Dix_journ%C3%A9es_de_la_vie_d%E2%80%99Alphonse_Van_Worden"})
E = [
 G("es-guzman-x1", "guzman-de-alfarache", ["es-sevilla"], "Part One, Book I, chapter 1", "第一部第一卷第一章",
   "Spanish Wikisource, Vida del pícaro Guzmán de Alfarache",
   P("wses", "guzman1", "También es verdad que esta murmuración", "como a componer otras cosas."), "en Sevilla",
   "It is true, too, that this gossip had a cause, and it began like this: a partner of his in Seville had made off with a great sum of his money, and he was coming after him, as much to repair what he could of the loss as to settle other matters.",
   "in Seville",
   "这闲话倒也不是没来由的。事情是这样起的：他在塞维利亚的一个合伙人卷走了他一大笔钱，他便追了过来，一来想尽量挽回损失，二来也要料理别的事情。",
   "在塞维利亚"),
 G("es-saragossa-x1", "manuscript-found-in-saragossa", ["es-sierra-morena"], "First Day, opening", "第一天开头",
   "French Wikisource, Dix journées de la vie d'Alphonse Van Worden (1814)",
   P("wsfr", "potocki1", "Le comte d", "avoient assassinés"), "Sierra-Moréna",
   "Count Olavide had not yet founded his colonies of foreigners in the Sierra Morena; that chain of frowning mountains which divides Andalusia from La Mancha was then inhabited only by smugglers, bandits and a few gypsies, who were said to eat the travellers they had murdered.",
   "the Sierra Morena",
   "那时奥拉维德伯爵还没有在莫雷纳山里建起外国人的移民村；这道把安达卢西亚和拉曼恰隔开的、峭拔阴沉的山脉，当时只住着走私贩、土匪，还有几个吉卜赛人——据说他们会吃掉自己杀害的旅人。",
   "莫雷纳山"),
 G("es-vida-x1", "vida-es-sueno", ["es-plaza-santa-ana"], "Act II, end: Segismundo", "第二幕结尾：塞希斯蒙多",
   "Spanish Wikisource, La vida es sueño",
   V("wses", "vida2", "¿Qué es la vida? — Un frenesí.", 6), "toda la vida es sueño",
   "What is life? A frenzy.\nWhat is life? An illusion,\na shadow, a fiction,\nand the greatest good is small:\nfor all of life is a dream,\nand dreams themselves are dreams.",
   "all of life is a dream",
   "人生是什么？一场癫狂。\n人生是什么？一场幻象，\n一道影子，一段虚构，\n最大的福分也微不足道：\n因为整个人生都是梦，\n而梦本身也只是梦。",
   "整个人生都是梦"),
 G("es-soledades-x1", "soledades", ["es-mezquita-cordoba"], "First Solitude, lines 1–6", "第一孤独，第 1—6 行",
   "Spanish Wikisource, Soledad Primera",
   V("wses", "soledad1", "Era del año la estación florida", 6, skip=lambda l: False), "la estación florida",
   "It was the flowering season of the year\nin which the false abductor of Europa\n(the half-moon the weapons of his brow,\nand the Sun all the rays of his hair),\nshining honour of the sky,\nin fields of sapphire grazes on stars,",
   "the flowering season of the year",
   "正是一年中百花盛开的时节，\n那个假扮的、劫走欧罗巴的劫掠者\n（他额上的兵器是半弯月亮，\n他的毛发是太阳全部的光芒），\n天空的耀眼荣光，\n在蓝宝石的原野上啃食群星，",
   "百花盛开的时节"),

 S("es-amadis-s1", "amadis-de-gaula", ["es-medina-del-campo"],
   "The landmark chivalric romance: born in secret of King Perión of Gaula and Elisena, the infant Amadís is cast adrift on a raft, raised by the knight Gandales in Scotland, and sets out on fantastic adventures to discover who he is, hounded by the wizard Arcaláus and protected by Urganda the Unknown. The earliest surviving printed text is Montalvo's, in four books, Zaragoza 1508.",
   "这部划时代的骑士传奇里，高卢国王佩里翁和埃莉塞娜私下生下了阿马迪斯；婴儿被放在木筏上漂走，由骑士甘达莱斯在苏格兰养大，后来为弄清自己的身世踏上种种奇幻的冒险——巫师阿卡拉乌斯一路迫害他，“无名的”乌尔甘达暗中护佑他。现存最早的印本出自蒙塔尔沃之手，分四卷，1508 年在萨拉戈萨出版。",
   "on a raft", "木筏", W + "Amad%C3%ADs_de_Gaula"),
 S("es-detectives-s1", "savage-detectives", ["es-blanes"],
   "Two poets of the 1970s, the Chilean Arturo Belano, Bolaño's alter ego, and the Mexican Ulises Lima, go looking for Cesárea Tinajero, a forgotten poet of the 1920s. The long middle part is told by more than forty narrators across twenty years, 1976 to 1996. It won the Herralde Prize in 1998 and the Rómulo Gallegos Prize in 1999.",
   "七十年代的两位诗人——智利人阿图罗·贝拉诺（波拉尼奥的化身）和墨西哥人乌利塞斯·利马——去寻找二十年代一位被遗忘的女诗人塞萨雷娅·蒂纳赫罗。篇幅最长的中间部分由四十多个叙述者讲述，横跨 1976 到 1996 二十年。它获得了 1998 年的埃拉尔德奖和 1999 年的罗慕洛·加列戈斯奖。",
   "Cesárea Tinajero", "塞萨雷娅·蒂纳赫罗", W + "The_Savage_Detectives"),
 S("es-2666-s1", "2666", ["es-blanes"],
   "Bolaño's last novel, published in 2004, the year after his death, more than 1,100 pages in five parts. They turn around an elusive German writer and the unsolved murders of hundreds of young, poor women in Santa Teresa, a border city modelled on Ciudad Juárez.",
   "波拉尼奥的最后一部小说，在他去世后第二年、2004 年出版，原文一千一百多页，分五部。五部都围绕着一位行踪难觅的德国作家，以及圣特雷莎——一座以华雷斯城为原型的边境城市——里数百名贫穷年轻女子遇害、至今未破的案子。",
   "Santa Teresa", "圣特雷莎", W + "2666"),
 S("es-nave-s1", "la-nave-de-los-locos", ["es-deia"],
   "Peri Rossi's most important novel (1984) is an experimental pastiche of travel writing: its misfit hero, Equis, drifts through deliberately vague places, one of them a concentration camp in an unnamed country. It is an allegory of exile, and its title comes from the medieval legend of the Ship of Fools.",
   "佩里·罗西最重要的小说（1984），是一部仿游记的实验作品：格格不入的主人公“叉”（Equis）漂流过一个个刻意模糊的地方，其中有一座不知在哪个国家的集中营。这是一个关于流亡的寓言，书名来自中世纪“愚人船”的传说。",
   "allegory of exile", "流亡的寓言", W + "Cristina_Peri_Rossi"),
]
append("es", E, "12-06 excerpts")
