"""12-06: excerpts for the books pinned to Croatian places that had none (all of Europe in one go). Croatian Tales of
Long Ago: a passage cut from Croatian Wikisource, with our own English and Chinese. Books in copyright: a scene note in
our own words, checked against Wikipedia (the Drndić notes stay with what Wikipedia says about the books). All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_hr_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("hr")
WHR = "https://hr.wikipedia.org/wiki/"
sources({"price-iz-davnine": "https://hr.wikisource.org/wiki/Pri%C4%8De_iz_davnine"})
DD, DDH = W + "Da%C5%A1a_Drndi%C4%87", WHR + "Da%C5%A1a_Drndi%C4%87"
E = [
 G("hr-stribor-x1", "price-iz-davnine", ["hr-ogulin"], "'Stribor's Forest', opening", "《斯特里博尔的森林》开头",
   "Croatian Wikisource, Šuma Striborova",
   P("wshr", "stribor1", "Zašao neki momak u šumu Striborovu", "svakome po zasluzi."), "šumu Striborovu",
   "A young man once wandered into Stribor's Forest, not knowing that the forest was enchanted and that all kinds of wonders happened in it. Good wonders happened there, and wicked ones too, to each according to his deserts.",
   "Stribor's Forest",
   "从前有个小伙子走进了斯特里博尔的森林，他不知道那是一片中了魔法的森林，里面会发生各种各样的奇事。那里有好的奇事，也有坏的奇事——每个人都得到他应得的。",
   "斯特里博尔的森林"),

 S("hr-museum-s1", "muzej-bezuvjetne-predaje", ["hr-zagreb"],
   "A novel about the melancholy of remembering and forgetting, written after Ugrešić left Croatia in 1993: its narrator, a woman in exile, moves among the sights of post-Wall Berlin with images of her war-torn Yugoslavia in her head, forever shifting between the time zones of her past and present.",
   "一部关于记忆与遗忘之忧郁的小说，写于乌格雷希奇 1993 年离开克罗地亚之后：叙述者是一个流亡的女人，她穿行在柏林墙倒后的柏林街景里，脑子里却是战火中的南斯拉夫，不停地在过去和现在的时区之间来回切换。",
   "post-Wall Berlin", "柏林墙倒后的柏林", W + "Dubravka_Ugre%C5%A1i%C4%87"),
 S("hr-leica-s1", "leica-format", ["hr-rijeka"],
   "A novel of 2003 from Drndić's Rijeka years: she had moved here from Belgrade in the early 1990s and taught British literature and creative writing at the university from 1999 to 2011. Celia Hawkesworth's English translation came out in 2015.",
   "德恩迪奇在里耶卡时期写的小说（2003）：她九十年代初从贝尔格莱德搬来这里，1999 到 2011 年在大学教英国文学和创意写作。西莉亚·霍克斯沃思的英译本 2015 年出版。",
   "Rijeka years", "里耶卡时期", DDH),
 S("hr-sonnenschein-s1", "sonnenschein", ["hr-rijeka"],
   "A documentary novel about subjects of the Second World War long kept quiet, and the book that brought Drndić an international readership once it appeared in English as Trieste (2012), translated by Ellen Elias-Bursać and nominated for the Independent Foreign Fiction Prize. In Croatia it won the Kiklop and Fran Galović prizes in 2007.",
   "一部关于二战中长期被掩盖的话题的纪实小说。2012 年埃伦·埃利亚斯-布尔萨奇的英译本以《的里雅斯特》为名出版，入围独立外国小说奖，德恩迪奇由此赢得了国际读者。在克罗地亚，它获得了 2007 年的独眼巨人奖和弗兰·加洛维奇奖。",
   "kept quiet", "长期被掩盖", DDH),
 S("hr-belladonna-s1", "belladonna-drndic", ["hr-rijeka"],
   "Drndić's penultimate novel (2012), which won Croatia's Kiklop prize for prose; Celia Hawkesworth's English translation came out in 2017, the Guardian listed it among the best new European novels in English, and in March 2018 it reached the final of the EBRD Literature Prize.",
   "德恩迪奇的倒数第二部小说（2012），获克罗地亚独眼巨人散文奖；西莉亚·霍克斯沃思的英译本 2017 年出版，《卫报》把它列入译成英文的最佳欧洲新小说，2018 年 3 月它又进入了欧洲复兴开发银行文学奖的决选。",
   "EBRD", "欧洲复兴开发银行", DDH),
 S("hr-eeg-s1", "eeg-drndic", ["hr-rijeka"],
   "Drndić's last novel (2016), published two years before her death in Rijeka; the Guardian's obituary quoted a line from it about history remembering the names of the killers while the names of the victims are forgotten. Celia Hawkesworth translated it into English in 2019.",
   "德恩迪奇的最后一部小说（2016），出版两年后她在里耶卡去世。《卫报》的讣告引了书里的一句话，大意是：历史记住了凶手的名字，受害者的名字却被遗忘。2019 年西莉亚·霍克斯沃思把它译成了英文。",
   "last novel", "最后一部小说", DDH),
]
append("hr", E, "12-06 excerpts")
