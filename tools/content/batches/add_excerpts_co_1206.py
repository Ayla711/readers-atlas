"""12-06: excerpts for the books pinned to Colombian places that had none (the rest of the world after Europe). Silva:
lines cut from Spanish Wikisource, with our own English and Chinese. Books in copyright: a scene note in our own words,
checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_co_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("co")
sources({"silva-poesias": "https://es.wikisource.org/wiki/Nocturno_(Silva)"})
E = [
 G("co-nocturno-x1", "silva-poesias", ["co-casa-silva"], "'Nocturno', lines 1–3", "《夜曲》，第 1—3 行", "Spanish Wikisource, Nocturno (Silva)",
   V("wses", "nocturno", "Una noche,", 3), "música de alas",
   "One night,\none night all full of perfumes, of murmurs and of the music of wings,\none night,",
   "the music of wings",
   "一个夜晚，\n一个充满了芬芳、低语和翅膀的音乐的夜晚，\n一个夜晚，",
   "翅膀的音乐"),

 S("co-otono-s1", "autumn-of-the-patriarch", ["co-aracataca-ggm"],
   "A 'poem on the solitude of power', in the author's words: in six sections of long paragraphs and winding sentences, each retelling the same story, the life of an eternal Caribbean dictator, drawn from several real ones, among them Franco, Duvalier and Venezuela's Juan Vicente Gómez. García Márquez wrote it in Barcelona.",
   "用作者的话说，这是一首“关于权力之孤独的诗”：全书六个部分，长段落、长句子绵延不断，每一部分都把同一个故事重讲一遍——一个永恒的加勒比独裁者的一生。这个人物糅合了好几个真实的独裁者，其中有佛朗哥、杜瓦利埃和委内瑞拉的胡安·比森特·戈麦斯。加西亚·马尔克斯是在巴塞罗那写成这本书的。",
   "solitude of power", "权力之孤独", W + "The_Autumn_of_the_Patriarch"),
 S("co-peregrinos-s1", "strange-pilgrims", ["co-aracataca-ggm"],
   "Twelve loosely linked stories, written in the 1970s and 80s but published only in 1992, each touching on dislocation and the strangeness of life in a foreign land.",
   "十二个彼此松散相连的短篇，写于七八十年代，直到 1992 年才出版；每一篇都写到漂泊异乡，写到在外国生活的那种怪异。",
   "a foreign land", "外国", W + "Strange_Pilgrims"),
 S("co-memoria-s1", "memories-of-my-melancholy-whores", ["co-aracataca-ggm"],
   "García Márquez's last novel (2004), a short one: an old journalist who has just turned ninety finds love for the first time in his life. Edith Grossman's English translation came out in 2005.",
   "加西亚·马尔克斯的最后一部小说（2004），篇幅不长：一个刚过完九十岁生日的老记者，平生第一次尝到了爱情。伊迪丝·格罗斯曼的英译本 2005 年出版。",
   "ninety", "九十岁", W + "Memories_of_My_Melancholy_Whores"),
 S("co-virgen-s1", "our-lady-of-the-assassins", ["co-medellin"],
   "A Colombian writer in his fifties comes home to Medellín after thirty years away, meaning to die there, and finds the city caught in the violence of the drug cartel wars; he falls for a young man, Alexis, who explains everyday robbery and killing while he tells of the pastoral town he once knew. Barbet Schroeder filmed it in 2000 from Vallejo's own screenplay.",
   "一个五十多岁的哥伦比亚作家离家三十年后回到麦德林，打算死在那里，却发现这座城市深陷毒枭战争的暴力之中。他爱上了年轻人亚历克西斯：他讲自己离开时这座城市的田园模样，亚历克西斯则给他讲日常的抢劫和杀戮。2000 年，巴贝特·施罗德根据巴列霍亲自写的剧本把它拍成了电影。",
   "Medellín", "麦德林", W + "Our_Lady_of_the_Assassins"),
]
append("co", E, "12-06 excerpts")
