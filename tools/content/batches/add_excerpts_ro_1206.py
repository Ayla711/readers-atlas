"""12-06: excerpts for the books pinned to Romanian places that had none (all of Europe in one go). Public-domain books:
a passage cut from Romanian Wikisource, with our own English and Chinese. Books in copyright: a scene note in our own
words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_ro_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("ro")
WSR, WRO = "https://ro.wikisource.org/wiki/", "https://ro.wikipedia.org/wiki/"
sources({"padurea-spanzuratilor": WSR + "P%C4%83durea_sp%C3%A2nzura%C8%9Bilor", "la-medeleni": WSR + "La_Medeleni",
         "craii-de-curtea-veche": WSR + "Craii_de_Curtea-Veche"})
E = [
 G("ro-luceafarul-x1", "luceafarul", ["ro-ipotesti"], "Lines 1–8", "第 1—8 行", "Romanian Wikisource, Luceafărul",
   V("wsro", "luceafarul", "A fost odată ca-n povești", 8), "O prea frumoasă fată",
   "Once upon a time, as in the tales,\nonce as never was,\nof great imperial kin\nthere was a most beautiful girl.\nAnd she was her parents' only one\nand splendid in all things,\nas the Virgin is among the saints\nand the moon among the stars.",
   "a most beautiful girl",
   "从前，像童话里那样，\n从前，像从来没有过那样，\n出身于显赫的帝王之家，\n有一位美丽无比的姑娘。\n她是父母唯一的孩子，\n样样都出众，\n就像圣母在众圣之中，\n就像月亮在群星之间。",
   "美丽无比的姑娘"),
 G("ro-padurea-x1", "padurea-spanzuratilor", ["ro-ghimes"], "Book One, chapter 1, opening", "第一卷第一章开头",
   "Romanian Wikisource, Pădurea spânzuraților",
   P("wsro", "padurea", "Sub cerul cenușiu de toamnă", "cu arbori arămii."), "spânzurătoarea nouă",
   "Under the grey autumn sky, like a huge bell of misted glass, the new and defiant gallows, planted at the edge of the village, stretched its arm with the noose towards the black plain, pricked here and there with copper-coloured trees.",
   "the new and defiant gallows",
   "秋天灰色的天空像一口巨大的、蒙着雾气的玻璃钟；钉在村边那座崭新而挑衅的绞架，把挂着绞索的胳膊伸向黑色的原野，原野上零零星星点缀着几棵铜色的树。",
   "崭新而挑衅的绞架"),
 G("ro-medeleni-x1", "la-medeleni", ["ro-medeleni"], "The Fickle Border, chapter I, opening", "《不定的边界》第一章开头",
   "Romanian Wikisource, Hotarul nestatornic",
   P("wsro", "medeleni1", "Doi țărani salutară", "epicul vânt al gloriei."), "viitorul stăpân al moșiei",
   "Two peasants greeted the future master of the estate with an archaic solemnity. The sweep of their vast hats wrapped Dănuț in the epic wind of glory.",
   "the future master of the estate",
   "两个农民以一种古老的庄重，向这座庄园未来的主人致意。他们那宽大的帽子一挥，把达努茨裹进了荣耀的史诗之风里。",
   "庄园未来的主人"),
 G("ro-craii-x1", "craii-de-curtea-veche", ["ro-curtea-veche"], "Part I, 'Întâmpinarea crailor'", "第一部《迎接浪子们》",
   "Romanian Wikisource, Craii de Curtea-Veche",
   P("wsro", "craii", "Se deschise vorba despre Curtea-Veche", "locuințe ale vechilor domnitori."), "biserica cu turlă verde",
   "Talk turned to the Old Court, whose very memory would have perished but for the church with the green spire that bears its name. With his well-known expertise, Pașadia laid out for us more or less all that was known about those dwellings of the old princes.",
   "the church with the green spire",
   "话头转到了老宫廷。要不是那座带绿色尖顶、沿用它名字的教堂，连对它的记忆都早已消失了。帕沙迪亚以他那出了名的学识，把人们所知道的关于古代君王那些居所的一切，差不多都给我们讲了一遍。",
   "带绿色尖顶"),

 S("ro-nostalgia-s1", "nostalgia-cartarescu", ["ro-bucharest"],
   "The prologue, 'The Roulette Player', has an old and perhaps dying writer recall the Bucharest of before the war and the impossible story of a homeless young man at the centre of ever more absurd games that draw in the capital's rich. First printed in 1989 as The Dream, after the censors had mangled it, and in full as Nostalgia in 1993.",
   "序篇《轮盘赌徒》里，一位年迈、也许已濒死的作家回忆战前的布加勒斯特，讲起一个无家可归的年轻人那明摆着不可能的故事：他站在一场比一场荒诞的赌局中央，引来首都的富人们围观。小说 1989 年以《梦》为名初版，已被审查删改得面目全非；1993 年才以《怀旧》为名出了完整版。",
   "The Roulette Player", "轮盘赌徒", WRO + "Nostalgia_(roman)"),
 S("ro-orbitor-s1", "orbitor", ["ro-bucharest"],
   "Cărtărescu's novel in three volumes, The Left Wing (1996), The Body (2002) and The Right Wing (2007); Sean Cotter's English translation of the first volume, Blinding, came out in 2013.",
   "卡尔塔雷斯库的三卷本小说：《左翼》（1996）、《身体》（2002）和《右翼》（2007）。肖恩·科特翻译的第一卷英译本《炫目》2013 年出版。",
   "three volumes", "三卷本", W + "Blinding_(novel)"),
 S("ro-solenoid-s1", "solenoid-cartarescu", ["ro-bucharest"],
   "Presented as the manuscript of an unnamed writer in 1980s Romania who says he will never publish it: born in Bucharest in 1956, a failed poet mocked at a student workshop, he now teaches at a school and begins by describing the lice he caught from his pupils. Cărtărescu says he wrote it in a single draft without revision.",
   "小说假托八十年代罗马尼亚一位无名作家的手稿，他说自己永远不会发表它：他 1956 年生在布加勒斯特，大学写作坊上读诗被人嘲笑，从此当不成诗人，如今在学校教书；手稿一开头写的就是他从学生身上染来的虱子。卡尔塔雷斯库说，这本书他一稿写成，没有修改。",
   "lice", "虱子", W + "Solenoid_(novel)"),
 S("ro-intunecare-s1", "intunecare", ["ro-bucharest"],
   "Radu Comșa, a young Bucharest lawyer from a modest Moldavian village family, engaged to his patron Vardaru's daughter Luminița, spends a last day of peace at the sea in the summer of 1916; then Romania enters the war, and the novel follows him and a 'lost generation' through it and into the disillusion of the 1920s.",
   "拉杜·科姆沙出身摩尔多瓦乡下的寻常人家，在布加勒斯特当年轻律师，和东家瓦尔达鲁的女儿卢米尼察订了婚。1916 年夏天，他和瓦尔达鲁一家在海边度过了最后一个和平的日子；随后罗马尼亚参战，小说跟着他和“迷惘的一代”穿过战争，一直走进二十年代的幻灭。",
   "lost generation", "迷惘的一代", WRO + "%C3%8Entunecare_(roman)"),
]
append("ro", E, "12-06 excerpts")
