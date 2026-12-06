"""12-06: excerpts for the books pinned to Argentine places that had none (the rest of the world after Europe).
Güiraldes and Arlt: a passage cut from Spanish Wikisource, with our own English and Chinese. Books in copyright: a scene
note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_ar_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("ar")
WSE = "https://es.wikisource.org/wiki/"
sources({"don-segundo-sombra": WSE + "Don_Segundo_Sombra", "seven-madmen": WSE + "Los_siete_locos",
         "flamethrowers-arlt": WSE + "Los_lanzallamas"})
E = [
 G("ar-dss-x1", "don-segundo-sombra", ["ar-guiraldes-museum"], "Chapter I, opening", "第一章开头", "Spanish Wikisource, Don Segundo Sombra",
   P("wses", "dss1", "En las afueras del pueblo", "al campo tranquilo."), "el puente viejo",
   "On the edge of the town, some ten blocks from the main square, the old bridge stretches its arch over the river, joining the orchards to the quiet open country.",
   "the old bridge",
   "在小镇边上，离中心广场大约十个街区的地方，那座老桥把它的拱架在河上，把果园和宁静的原野连在一起。",
   "那座老桥"),
 G("ar-locos-x1", "seven-madmen", ["ar-buenos-aires"], "'The Surprise', opening", "《意外》开头", "Spanish Wikisource, Los siete locos",
   P("wses", "locos1", "Al abrir la puerta de la gerencia", "pero ya era tarde."), "estaba perdido",
   "As he opened the door of the manager's office, glazed with Japanese glass, Erdosain wanted to step back; he understood that he was lost, but by then it was too late.",
   "he was lost",
   "推开那扇镶着日本玻璃的经理室的门时，埃尔多萨因想往后退；他明白自己完了，可已经太晚了。",
   "自己完了"),
 G("ar-lanza-x1", "flamethrowers-arlt", ["ar-buenos-aires"], "The author's preface", "作者序", "Spanish Wikisource, Los lanzallamas",
   P("wses", "lanza1", "Cuando se tiene algo que decir", "en un cuarto infernal."), "en cualquier parte",
   "When you have something to say, you write anywhere. On a roll of newsprint or in a hellish room.",
   "you write anywhere",
   "一个人有话要说的时候，在哪儿都能写。在一卷新闻纸上写，或者在一间地狱般的屋子里写。",
   "在哪儿都能写"),

 S("ar-morel-s1", "invention-of-morel", ["ar-recoleta-cemetery"],
   "A fugitive, a Venezuelan writer sentenced to life in prison, hides on a desert island and starts a diary when tourists arrive and take over the museum on the hill where he used to live; among them is a woman who watches the sunset every day from the western cliff. The novel won Bioy Casares Buenos Aires's First Municipal Prize for Literature in 1941.",
   "一个被判终身监禁的委内瑞拉作家逃到一座荒岛上藏身。一群游客来了，占了他原先住的山顶上的博物馆，他便开始写日记；游客里有个女人，每天都在西边的悬崖上看日落。这部小说为比奥伊·卡萨雷斯赢得了 1941 年布宜诺斯艾利斯市第一届市立文学奖。",
   "watches the sunset", "看日落", W + "The_Invention_of_Morel"),
 S("ar-hacedor-s1", "dreamtigers", ["ar-cafe-tortoni"],
   "Poems, short essays and sketches (1960), divided about evenly between prose and verse, on the limits of what a maker can make; Borges thought it his most personal book. The Spanish title, El hacedor, echoes the Scots word 'makar', a poet.",
   "诗、短文和速写的合集（1960），散文和诗大约各占一半，写的是创造者能创造的东西的边界；博尔赫斯认为这是他最个人化的一本书。西班牙文书名《创造者》呼应的是苏格兰语里的 makar，意思是诗人。",
   "most personal", "最个人化", W + "Dreamtigers"),
 S("ar-mafalda-s1", "mafalda", ["ar-mafalda-statue"],
   "Quino's comic strip, which ran from 1964 to 1973, about a six-year-old girl who reflects the Argentine middle class and progressive youth: she worries about humanity and world peace and takes the world's problems with innocent seriousness. It was hugely popular in Latin America, Spain, Quebec and Asia.",
   "季诺的连环漫画，1964 到 1973 年连载，主角是一个六岁的女孩，反映的是阿根廷的中产阶级和进步青年：她担心全人类和世界和平，天真而认真地对待世界上的种种难题。它在拉丁美洲、西班牙、魁北克和亚洲都极受欢迎。",
   "world peace", "世界和平", W + "Mafalda"),
 S("ar-blowup-s1", "blow-up-cortazar", ["ar-plaza-cortazar"],
   "Stories chosen from three of Cortázar's earlier collections, Bestiario (1951), Final del juego (1956) and Las armas secretas (1959), first published in English as End of the Game and Other Stories (1967). The title story inspired Antonioni's film Blow-Up.",
   "从科塔萨尔早年的三本集子——《动物寓言集》（1951）、《游戏的终结》（1956）和《秘密武器》（1959）——里选出的短篇，英文版 1967 年初版时题为《游戏的终结及其他故事》。同名小说《放大》启发了安东尼奥尼的电影《放大》。",
   "Blow-Up", "放大", W + "Blow-Up_and_Other_Stories"),
 S("ar-rita-s1", "betrayed-by-rita-hayworth", ["ar-general-villegas"],
   "Puig's first novel (1968), set in a small provincial town in Buenos Aires province: the close bond between the boy Toto and his mother and friends, for whom Hollywood films such as Blood and Sand and The Great Waltz become odd models for an inner life that neither religion nor the state can satisfy.",
   "普伊格的第一部小说（1968），故事发生在布宜诺斯艾利斯省的一个外省小镇：男孩托托和母亲、朋友们之间亲密的感情，好莱坞电影如《碧血黄沙》《翠堤春晓》成了他们古怪的情感范本——宗教和国家都满足不了这份内心生活。",
   "Toto", "托托", W + "Betrayed_by_Rita_Hayworth"),
 S("ar-boquitas-s1", "heartbreak-tango", ["ar-general-villegas"],
   "It opens with the death of Juan Carlos Etchepare from tuberculosis. Nélida, once crowned Miss Spring 1936 in a country town of Buenos Aires province and by 1947 married to a dull, poor auctioneer in the capital, still dreams of him; his life is pieced together from confessions, newspaper cuttings, diaries, letters and memories.",
   "小说从胡安·卡洛斯·埃切帕雷死于肺结核开头。内莉达当年在布宜诺斯艾利斯省的乡下小镇当选过“1936 年春天小姐”，到 1947 年已嫁给首都一个乏味又穷的拍卖商，却仍然梦着他；他的一生，是从忏悔、剪报、日记、信件和回忆里一点点拼出来的。",
   "Miss Spring 1936", "1936 年春天小姐", W + "Heartbreak_Tango"),
]
append("ar", E, "12-06 excerpts")
