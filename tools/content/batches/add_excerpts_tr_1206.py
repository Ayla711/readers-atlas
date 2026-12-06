"""12-06: excerpts for the books pinned to Turkish places that had none (all of Europe in one go). Rumi's Masnavi: the
opening couplets cut from Persian Wikisource (Nicholson's text), with our own English and Chinese. Ajax (no Greek text
here) and the books in copyright: a scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_tr_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("tr")
WTR = "https://tr.wikipedia.org/wiki/"
sources({"masnavi": "https://fa.wikisource.org/wiki/%D9%85%D8%AB%D9%86%D9%88%DB%8C_%D9%85%D8%B9%D9%86%D9%88%DB%8C"})
E = [
 G("tr-masnavi-x1", "masnavi", ["tr-mevlana"], "Book I, the Song of the Reed, opening", "第一卷《芦笛之歌》开头",
   "Persian Wikisource, Masnavi, Neyname (Nicholson's text)",
   V("wsfa", "neyname", "بشنو از نی", 4), "بشنو از نی",
   "Listen to the reed, how it tells its tale,\ncomplaining of separations:\n'Ever since they cut me from the reed-bed,\nmen and women have wept at my cry.'",
   "Listen to the reed",
   "听这芦笛，它在诉说，\n诉说着一次次的离别：\n“自从我被人从芦苇丛中割下，\n男男女女都随着我的哀鸣哭泣。”",
   "听这芦笛"),

 S("tr-ajax-s1", "ajax-sophocles", ["tr-troy"],
   "At Troy, after Achilles' death, the kings Agamemnon and Menelaus give his armour to Odysseus instead of Ajax, the greatest warrior left. Ajax resolves to kill them, but Athena clouds his mind so that he slaughters the army's cattle and their herdsmen, seeing them as men. Perhaps the earliest of Sophocles' seven surviving tragedies.",
   "在特洛伊，阿喀琉斯死后，阿伽门农和墨涅拉俄斯两位国王把他的铠甲判给了奥德修斯，而不是剩下的最强战士埃阿斯。埃阿斯决意杀死他们，雅典娜却迷乱了他的心智，让他把军中的牛群和牧人当成人，一一屠杀。这也许是索福克勒斯存世七部悲剧中最早的一部。",
   "Achilles' death", "阿喀琉斯死后", W + "Ajax_(play)"),
 S("tr-thistles-s1", "they-burn-the-thistles", ["tr-gokcedam"],
   "The second novel (1969) of Yaşar Kemal's İnce Memed tetralogy, carrying on the story of Memed, the Anatolian village boy who, beaten and abused by the landowner Abdi Agha, fled to the mountains, joined a band of brigands and took his revenge. The first İnce Memed was long the best-known Turkish novel published after the Second World War.",
   "亚沙尔·凯末尔“瘦子麦麦德”四部曲的第二部（1969），接着讲麦麦德的故事：这个安纳托利亚的乡村少年受尽地主阿布迪阿迦的毒打欺凌，逃进山里，入了一伙绿林，向仇人复仇。第一部《瘦子麦麦德》曾长期是二战后最有名的土耳其小说。",
   "Abdi Agha", "阿布迪阿迦", W + "They_Burn_the_Thistles"),
 S("tr-forty-s1", "forty-rules-of-love", ["tr-mevlana"],
   "A novel within a novel (2009): Ella, a housewife, is sent a manuscript called Sweet Blasphemy to assess, and its story of the wandering dervish Shams of Tabriz, who turned the scholar Rumi into a mystic through love, runs alongside her own, with Shams's forty rules of love set out along the way. It sold more than 750,000 copies in Turkey and France.",
   "一部小说套着另一部小说（2009）：家庭主妇埃拉收到一部名为《甜蜜的亵渎》的书稿，要写审读意见。书稿讲的是大不里士的沙姆斯如何以爱把学者鲁米变成一位神秘主义者，它和埃拉自己的故事并行展开，一路写出沙姆斯的四十条爱的法则。这本书在土耳其和法国卖出了七十五万多册。",
   "Sweet Blasphemy", "甜蜜的亵渎", W + "The_Forty_Rules_of_Love"),
 S("tr-whitecastle-s1", "white-castle", ["tr-topkapi"],
   "In seventeenth-century Istanbul a young Italian scholar, taken at sea by the Ottomans, becomes the slave of a scholar called Hoja who looks just like him. Set to teach his master Western science, he is drawn with him into the Sultan's service, for whom they design an enormous iron weapon. A historian, Faruk Darvınoğlu, claims to have found the story in an archive in Gebze.",
   "十七世纪的伊斯坦布尔，一位年轻的意大利学者在海上被奥斯曼人俘获，成了一位人称“霍加”的学者的奴隶——两人长得一模一样。他奉命教主人西方科学，又跟着他一起进入苏丹的宫廷，为苏丹设计一件巨大的铁制武器。一位叫法鲁克·达尔文奥卢的历史学者说，这个故事是他在盖布泽的一处档案里找到的。",
   "Hoja", "霍加", W + "The_White_Castle"),
 S("tr-cevdet-s1", "cevdet-bey", ["tr-nisantasi"],
   "Pamuk's first novel, co-winner of the Milliyet novel contest in 1979 as Darkness and Light and published as Cevdet Bey and His Sons in 1982: three generations of a wealthy Istanbul family living in Nişantaşı, the district where Pamuk grew up. It won the Orhan Kemal Novel Prize in 1983.",
   "帕慕克的第一部小说，1979 年以《黑暗与光明》为题与人并列获得《民族报》小说比赛奖，1982 年以《杰夫代特先生和他的儿子们》出版：写伊斯坦布尔一个富裕家族三代人住在尼尚塔什——帕慕克长大的那个街区——的故事。它获得了 1983 年的奥尔罕·凯末尔小说奖。",
   "three generations", "三代人", W + "Orhan_Pamuk"),
 S("tr-hakkari-s1", "season-in-hakkari", ["tr-hakkari"],
   "Out of the months he spent in 1964 as a soldier-teacher in Pirkanis, a village of Hakkari now called Işıklar, Edgü made a novel that mixes dream and fact: a nameless man who calls himself an exile or a castaway finds himself in 'Pir.' village of 'Hak.' province, where the headman asks him to teach the children to read, write and count, and one winter goes by.",
   "1964 年，埃德居作为兵役教师在哈卡里的皮尔卡尼斯村（今名伊瑟克拉尔）待了几个月；多年后，他把那段经历写成一部梦与现实交织的小说：一个自称流放者或落难者的无名男人，发现自己身在“哈省”的“皮村”，村长请他教孩子们读书、写字、算数，一个冬天就这样过去了。",
   "Pir.", "皮村", WTR + "Hakk%C3%A2ri%27de_Bir_Mevsim"),
]
append("tr", E, "12-06 excerpts")
