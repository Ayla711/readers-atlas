"""12-06: excerpts for the books pinned to Irish places that had none (all of Europe in one go). Le Fanu's two books:
their English opening cut from Project Gutenberg, with our own Chinese. Finnegans Wake (no downloadable text here) and
the books in copyright: a scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_ie_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("ie")
sources({"carmilla": PGU + "10007", "uncle-silas": PGU + "14851"})
E = [
 Q("ie-carmilla-x1", "carmilla", ["ie-mount-jerome"], "Chapter I, opening", "第一章开头", "Project Gutenberg 10007, Carmilla",
   P("pg", "10007", "In Styria, we", "goes a great way."), "inhabit a castle",
   "我们住在施蒂利亚，虽然算不上什么显赫人家，却住着一座城堡。在世界的那一角，一点小小的收入就很经用。",
   "住着一座城堡"),
 Q("ie-silas-x1", "uncle-silas", ["ie-mount-jerome"], "Chapter I, opening", "第一章开头", "Project Gutenberg 14851, Uncle Silas",
   P("pg", "14851", "It was winter", "in a sombre old room."), "a very dark night",
   "那是冬天——大约是十一月的第二个星期——大风一阵阵摇得窗子咔咔作响，在我们家高高的树木和爬满常春藤的烟囱之间哀号、轰鸣——那是一个非常黑的夜晚；一炉旺火烧得正欢，好圆的煤块和噼啪作响的干柴混在一起，烧在一座地道的老壁炉里，在一间阴沉的老房间里。",
   "非常黑的夜晚"),

 S("ie-wake-s1", "finnegans-wake", ["ie-howth-head"],
   "The book is a cycle: it ends in the middle of a sentence and begins by finishing it, and that first sentence ends at 'Howth Castle and Environs', which sets the book in Dublin and its surroundings. The phrase also carries the initials of the hero, HCE, 'Here Comes Everybody'. Published in instalments as 'Work in Progress' from 1924, it took its final title only on publication on 4 May 1939.",
   "这本书首尾相接成一个圆：它在一句话的半中间结束，开头又把那句话说完；而开头那句话的落脚处，正是“霍斯堡及周边”——这就把全书放在了都柏林一带。这几个词同时藏着主人公名字的首字母 HCE，也就是“人人皆来”。它从 1924 年起以“进行中的作品”为名分批刊出，直到 1939 年 5 月 4 日成书时才公开了最终的书名。",
   "Howth Castle and Environs", "霍斯堡及周边", W + "Finnegans_Wake"),
 S("ie-policeman-s1", "third-policeman", ["ie-newman-house"],
   "In rural Ireland a nameless narrator, a one-legged devotee of the eccentric scholar de Selby, lets John Divney, who runs the family farm and pub, draw him into robbing and killing a local man, Mathers, to pay for his book on de Selby. Written in 1939–40 and turned down, it stayed in a drawer, the author claiming he had lost it, and came out only in 1967, the year after his death.",
   "在爱尔兰乡下，一个不知名的叙述者——装着一条木腿、痴迷于古怪学者德·塞尔比的人——被替他打理家里农场和酒馆的约翰·迪夫尼拉下水，去抢劫并杀害当地人马瑟斯，好凑钱出版他研究德·塞尔比的书。小说写于 1939—1940 年，被退稿后一直锁在抽屉里，作者声称弄丢了；直到他去世后的第二年，1967 年，才得以出版。",
   "de Selby", "德·塞尔比", W + "The_Third_Policeman"),
 S("ie-godot-s1", "waiting-for-godot", ["ie-trinity"],
   "Vladimir and Estragon meet by a leafless tree and wait for a man called Godot, though they are not sure they have ever met him or that he will come; Pozzo passes with his slave Lucky on a rope. Beckett wrote it in French in 1948–49 as En attendant Godot; it was first staged in 1953, and the English is his own.",
   "弗拉季米尔和爱斯特拉冈在一棵光秃秃的树旁碰面，等一个叫戈多的人——他们说不准是否见过他，也说不准他会不会来；波卓牵着拴在绳子上的奴隶幸运儿从这里经过。贝克特 1948—1949 年用法文写下《等待戈多》，1953 年首演；英文本出自他本人之手。",
   "a leafless tree", "光秃秃的树", W + "Waiting_for_Godot"),
 S("ie-molloy-s1", "molloy", ["ie-trinity"],
   "First of Beckett's trilogy, written in French in Paris and published in 1951. Molloy writes in his mother's room, not knowing how he came there or when she died, and tells of a journey to find her; in the second part the agent Jacques Moran is sent out to look for Molloy.",
   "贝克特三部曲的第一部，在巴黎用法文写成，1951 年出版。莫洛伊在母亲的房间里写作，不知道自己是怎么到那儿的，也不知道母亲是什么时候死的；他讲起自己去找母亲的一段旅程。第二部分里，密探雅克·莫朗被派去寻找莫洛伊。",
   "his mother's room", "母亲的房间", W + "Molloy_(novel)"),
 S("ie-malone-s1", "malone-dies", ["ie-trinity"],
   "The second novel of the trilogy, finished in the summer of 1948 and published in French in 1951. Malone, an old man lying naked in bed in an asylum or a hospital, he is not sure which, has kept an exercise book, a pencil and a brimless hat, and passes the time writing about his own state and the story of a boy called Sapo.",
   "三部曲的第二部，1948 年夏天写完，1951 年用法文出版。马龙是个老人，赤身躺在床上，不知道那是疯人院还是医院；他留下了一个练习本、一支铅笔和一顶没有帽檐的帽子，一边写自己的处境，一边写一个叫萨波的男孩的故事。",
   "exercise book", "练习本", W + "Malone_Dies"),
 S("ie-unnamable-s1", "the-unnamable", ["ie-trinity"],
   "The last of the trilogy, begun after Beckett had spent three months on Waiting for Godot and finished in 1950; published in French in 1953 and in his English in 1958. Each narrator of the trilogy turns out to be an alias of the next, until nothing is left but a voice.",
   "三部曲的最后一部。贝克特花了三个月写完《等待戈多》之后才动笔，1950 年完成；1953 年以法文出版，1958 年出了他自己的英译本。三部曲里每一个叙述者最后都成了下一个的化名，直到只剩下一个声音。",
   "a voice", "一个声音", W + "The_Unnamable_(novel)"),
 S("ie-heart-s1", "death-of-the-heart", ["ie-farahy"],
   "After her mother dies, Portia Quayne, an awkward sixteen-year-old who has grown up in cheap lodgings round Europe, comes to London to live for a year with her half-brother Thomas and his wife Anna, and falls in love with Eddie, a friend of Anna's. Bowen called it a 'pre-war' novel.",
   "母亲死后，十六岁、生性笨拙、一直跟着母亲在欧洲各地的廉价寓所里长大的波西娅·奎恩来到伦敦，要在同父异母的哥哥托马斯和嫂子安娜家住一年；她爱上了安娜的朋友埃迪。鲍恩称它为一部“战前”小说。",
   "pre-war", "战前", W + "The_Death_of_the_Heart"),
]
append("ie", E, "12-06 excerpts")
