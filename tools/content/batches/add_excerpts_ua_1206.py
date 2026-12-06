"""12-06: excerpts for the books pinned to Ukrainian places that had none (all of Europe in one go). Public-domain books:
a passage cut from Ukrainian, Russian or Polish Wikisource, with our own English and Chinese. Books in copyright: a
scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_ua_1206.py"""
import os, re, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("ua")
sources({"eneida": "https://uk.wikisource.org/wiki/%D0%95%D0%BD%D0%B5%D1%97%D0%B4%D0%B0",
         "old-world-landowners": "https://ru.wikisource.org/wiki/%D0%A1%D1%82%D0%B0%D1%80%D0%BE%D1%81%D0%B2%D0%B5%D1%82%D1%81%D0%BA%D0%B8%D0%B5_%D0%BF%D0%BE%D0%BC%D0%B5%D1%89%D0%B8%D0%BA%D0%B8_(%D0%93%D0%BE%D0%B3%D0%BE%D0%BB%D1%8C)",
         "street-of-crocodiles": "https://pl.wikisource.org/wiki/Sklepy_cynamonowe_(zbi%C3%B3r)"})
E = [
 G("ua-eneida-x1", "eneida", ["ua-kotliarevsky"], "Part I, stanza 1, lines 1–4", "第一部第 1 节，第 1—4 行",
   "Ukrainian Wikisource, Енеїда (Твори, 1922)",
   re.sub(r"^1\.", "", V("wsuk", "eneida1", "1.Еней був", 4)), "парубок моторний",
   "Aeneas was a lively lad,\na Cossack every inch of him,\nquick at every kind of mischief,\nbolder than any vagabond.",
   "a lively lad",
   "埃涅阿斯是个机灵的小伙子，\n浑身上下都是哥萨克的样子，\n干起坏事来样样在行，\n比哪个流浪汉都胆大。",
   "机灵的小伙子"),
 G("ua-starosvet-x1", "old-world-landowners", ["ua-myrhorod"], "Opening", "开头", "Russian Wikisource, Старосветские помещики",
   P("wsru", "starosvet", "Жизнь их скромных владетелей", "сверкающем сновидении."), "так тиха, так тиха",
   "The life of their modest owners is so quiet, so quiet, that for a moment you forget yourself and think that passions, desires and the restless offspring of the evil spirit that trouble the world do not exist at all, and that you have only seen them in some brilliant, glittering dream.",
   "so quiet, so quiet",
   "它们那些本分的主人日子过得那么安静，那么安静，让人一时间忘乎所以，以为那些搅乱世界的激情、欲望和恶魔的种种不安分的产物根本就不存在，你只是在一场灿烂耀眼的梦里见过它们。",
   "那么安静，那么安静"),
 G("ua-krokodyli-x1", "street-of-crocodiles", ["ua-drohobych"], "'The Street of Crocodiles', opening", "《鳄鱼街》开头",
   "Polish Wikisource, Sklepy cynamonowe",
   P("wspl", "krokodyli", "Mój ojciec przechowywał", "mapę naszego miasta."), "mapę naszego miasta",
   "In the bottom drawer of his deep desk my father kept an old and beautiful map of our city.",
   "map of our city",
   "我父亲在他那张深深的书桌最底下的抽屉里，收着一张我们城市的古老而美丽的地图。",
   "我们城市的"),

 S("ua-odessa-s1", "odessa-stories", ["ua-moldavanka"],
   "Four stories set in Odessa in the last days of the Russian Empire and the Revolution, printed in magazines from 1921 to 1924 and collected in 1931, about a band of Jewish gangsters in the Moldavanka led by Benya Krik, the King, who is loosely based on Mishka Yaponchik.",
   "四个故事，背景是俄罗斯帝国末日和革命年代的敖德萨，1921 到 1924 年陆续刊在杂志上，1931 年结集。故事写摩尔达万卡区的一伙犹太帮派分子，头领是人称“国王”的别尼亚·克里克，这个人物大致以米什卡·亚蓬奇克为原型。",
   "Benya Krik", "别尼亚·克里克", W + "Odessa_Stories"),
 S("ua-kaminsky-s1", "dancing-in-odessa", ["ua-moldavanka"],
   "Ilya Kaminsky was born in Odessa in 1977 to a Jewish family, lost most of his hearing at four, began writing poems there as a teenager, and came to the United States with his family in 1993, when they were granted asylum. Dancing in Odessa, written in English, is with Deaf Republic the book he is best known for.",
   "伊利亚·卡明斯基 1977 年生在敖德萨一个犹太家庭，四岁时几乎失去听力，少年时在那里开始写诗；1993 年全家获得庇护，移居美国。用英文写成的《在敖德萨跳舞》和《聋人共和国》是他最为人知的两本诗集。",
   "lost most of his hearing", "失去听力", W + "Ilya_Kaminsky"),
 S("ua-sobor-s1", "sobor-honchar", ["ua-samar"],
   "In the invented village of Zachiplianka in southern Ukraine, people struggle to save a disused church from Soviet industrialisation and the plans to pull it down. Prompted by the protests against the demolition of the Trinity Cathedral here, the novel was banned soon after it came out in 1968 and was not formally republished until 1987–88.",
   "在乌克兰南部一个虚构的村子扎奇普良卡，人们努力保住一座废弃的教堂，不让它在苏联的工业化中被拆掉。小说的起因是当年反对拆毁这里的圣三一大教堂的抗议；1968 年出版后不久就被禁，直到 1987—1988 年才正式再版。",
   "banned", "被禁", W + "The_Cathedral_(Honchar_novel)"),
]
append("ua", E, "12-06 excerpts")
