"""12-06: excerpts for the books pinned to Hungarian places that had none (all of Europe in one go). Petőfi and Jókai:
a passage cut from Hungarian Wikisource, with our own English and Chinese. Books in copyright: a scene note in our own
words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_hu_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("hu")
E = [
 G("hu-nemzetidal-x1", "nemzeti-dal", ["hu-museum"], "Stanza 1", "第一节", "Hungarian Wikisource, Nemzeti dal",
   V("wshu", "nemzeti", "Talpra magyar", 8), "Talpra magyar",
   "On your feet, Hungarians, the homeland calls!\nThe time is here, now or never!\nShall we be slaves or free?\nThat is the question, choose!\nBy the God of the Hungarians\nwe swear,\nwe swear that slaves no longer\nshall we be!",
   "On your feet, Hungarians",
   "起来，匈牙利人，祖国在召唤！\n时候到了，机不可失！\n我们要做奴隶，还是做自由人？\n这就是问题，你们选吧！\n我们以匈牙利人的上帝\n起誓，\n我们起誓：再也不\n做奴隶！",
   "起来，匈牙利人"),
 G("hu-aranyember-x1", "az-arany-ember", ["hu-jokai-villa"], "Part One, 'The Iron Gate', opening", "第一部《铁门》开头",
   "Hungarian Wikisource, Az arany ember",
   P("wshu", "arany", "Egy hegylánc közepén", "az Ister: a Duna."), "a Duna",
   "A mountain chain broken through the middle from its summit to its foot, for four miles; on both sides high, sheer walls of rock rising from six hundred to three thousand feet, and between them the giant river of the old world, the Ister: the Danube.",
   "the Danube",
   "一道山脉从中间被劈开，从山顶一直劈到山脚，绵延四英里；两侧是高耸笔直的石壁，从六百英尺升到三千英尺，中间流着旧世界的巨川——伊斯特河，也就是多瑙河。",
   "多瑙河"),

 S("hu-satantango-s1", "satantango", ["hu-gyula"],
   "Krasznahorkai's first novel (1985): on a run-down, nearly cut-off estate near an unnamed town, the con man Irimiás arrives posing as a saviour, wins almost unlimited power over the people, takes their hard-earned money and scatters them round the country. Its twelve chapters, each a single unbroken paragraph, move like a tango, six steps forward and six back.",
   "卡拉斯诺霍尔卡伊的第一部小说（1985）：在一座无名小城附近、几乎与世隔绝的破败农庄里，骗子伊里米阿什冒充救世主到来，在村民中间获得了几乎无限的权力，拿走了他们辛苦攒下的钱，又把他们分散到全国各地。全书十二章，每章都是一整段不分行的文字，像探戈一样前进六步、再后退六步。",
   "Irimiás", "伊里米阿什", W + "Satantango_(novel)"),
 S("hu-wenckheim-s1", "baron-wenckheims-homecoming", ["hu-gyula"],
   "Baron Béla Wenckheim, a naive, eccentric aristocrat of sixty-four, comes home from exile in Buenos Aires, where he has run up great gambling debts, hoping to find his childhood sweetheart Marika; the townspeople, hearing he is coming, take him for a rich man who will leave his fortune to the town. Ottilie Mulzet's translation won the US National Book Award for Translated Literature in 2019.",
   "六十四岁、天真古怪的贵族贝拉·文克海姆男爵，从流亡地布宜诺斯艾利斯回到故乡——他在那里欠下了大笔赌债——想找回童年的恋人玛丽卡；小城的人听说他要回来，却以为他腰缠万贯，会把财产留给小城。奥蒂莉·穆尔泽的英译本获得 2019 年美国国家图书奖翻译文学奖。",
   "Buenos Aires", "布宜诺斯艾利斯", W + "Baron_Wenckheim%27s_Homecoming"),
 S("hu-embers-s1", "embers", ["hu-attila-ut"],
   "In 1940, in a great old house at the foot of the Carpathians, Henrik, a retired general, receives Konrad, the closest friend of his boyhood at the military academy in Vienna, whom he has not seen for forty-one years; over one night their dinner turns into something like a trial. The Hungarian title means 'The candles burn down to the stump'.",
   "1940 年，在喀尔巴阡山脚下一座古老的大宅里，退役将军亨里克接待康拉德——他少年时在维也纳军校最亲密的朋友，两人已经四十一年没见了。一夜之间，这顿晚餐渐渐变成了一场审判。匈牙利文书名的意思是“蜡烛燃到了尽头”。",
   "forty-one years", "四十一年", W + "Embers_(novel)"),
]
append("hu", E, "12-06 excerpts")
