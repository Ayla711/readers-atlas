"""12-06: excerpts for the books pinned to Japanese places that had none (the rest of the world after Europe).
Miyazawa and Chiri Yukie: a passage cut from Aozora Bunko, with our own English and Chinese; Hearn: his English, cut from
Project Gutenberg, with our Chinese. Books in copyright: a scene note in our own words, checked against Wikipedia. All
draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_jp_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("jp")
AOZ = "https://www.aozora.gr.jp/cards/"
sources({"night-on-the-galactic-railroad": AOZ + "000081/card456.html", "ainu-shinyoshu": AOZ + "001529/card44909.html",
         "glimpses-of-unfamiliar-japan": PGU + "8130"})
E = [
 G("jp-ginga-x1", "night-on-the-galactic-railroad", ["jp-hanamaki"], "Chapter 1, 'The Afternoon Lesson', opening", "第一章《午后的课》开头",
   "Aozora Bunko, 銀河鉄道の夜",
   P("aozora", "ginga", "「ではみなさんは", "ご承知ですか。」"), "ぼんやりと白いもの",
   "'Now, everyone, this faint white thing that people have called a river, or the trail of spilt milk: do you know what it really is?'",
   "this faint white thing",
   "“那么，同学们，这片朦朦胧胧的白色的东西，有人说它是一条河，也有人说它是牛奶流过的痕迹——你们知道它究竟是什么吗？”",
   "朦朦胧胧的白色的东西"),
 G("jp-ainu-x1", "ainu-shinyoshu", ["jp-chiri"], "Preface, opening", "序言开头", "Aozora Bunko, アイヌ神謡集",
   P("aozora", "ainu", "その昔この広い北海道は", "自由の天地でありました．"), "自由の天地",
   "Long ago this broad land of Hokkaido was the free world of our ancestors.",
   "the free world of our ancestors",
   "很久以前，这片广阔的北海道，是我们祖先自由自在的天地。",
   "祖先自由自在的天地"),
 Q("jp-hearn-x1", "glimpses-of-unfamiliar-japan", ["jp-matsue"], "'In a Japanese Garden', section 1", "《在日本庭园里》第一节",
   "Project Gutenberg 8133, Glimpses of Unfamiliar Japan, Second Series",
   P("pg", "8133", "My new home is a katchiu-yashiki", "coped with tiles."), "the ancient residence of some samurai",
   "我的新家是一座“甲胄屋敷”，从前是某位高级武士的宅邸。它与街道——或者不如说，与沿着城壕延伸的那条路——之间，隔着一道盖着瓦的长长的高墙。",
   "高级武士的宅邸"),

 S("jp-norwegian-s1", "norwegian-wood", ["jp-waseda-murakami"],
   "Tōru Watanabe looks back on his student days in Tokyo at the end of the 1960s, amid the student protests, and on two very different women: the beautiful, troubled Naoko and the lively, outgoing Midori. Murakami drew its first part from his earlier story 'Firefly'.",
   "渡边彻回想自己六十年代末在东京的大学时光——那正是学潮迭起的年代——也回想两个截然不同的女子：美丽却心事重重的直子，和活泼开朗的绿子。小说的第一部分改写自村上早先的短篇《萤》。",
   "Naoko", "直子", W + "Norwegian_Wood_(novel)"),
 S("jp-kinjiki-s1", "forbidden-colors", ["jp-mishima-museum"],
   "Shunsuke, an ageing, cynical and much-honoured novelist, meets the beautiful young Yūichi, who is engaged to a girl from a rich family but confides that he feels no desire for her or for any woman; Shunsuke sets out to make him an instrument of revenge on women. The title, kinjiki, is a euphemism for love between men.",
   "年老、愤世而声名卓著的小说家俊辅遇见了俊美的青年悠一。悠一和一位富家小姐订了婚，却向他吐露自己对她、对任何女人都没有欲望；俊辅于是打算把他塑造成向女性复仇的工具。书名“禁色”是男子之间的爱的委婉说法。",
   "kinjiki", "禁色", W + "Forbidden_Colors"),
 S("jp-kokotsu-s1", "twilight-years", ["jp-ariyoshi-museum"],
   "Akiko Tachibana, who works in a law office and keeps the house, finds after her mother-in-law's sudden death that her father-in-law Shigezō is sinking into dementia, and the care falls almost wholly on her. One of the first Japanese novels to deal with dementia, it was the bestselling book in Japan in 1972 and turned the country's attention to the care of the elderly.",
   "在律师事务所上班、又要操持家务的立花昭子，在婆婆猝然去世后发现公公茂造的痴呆日渐加重，照护的担子几乎全落在了她身上。这是日本最早写认知症的小说之一，1972 年全日本销量第一，让社会开始关注老人照护的问题。",
   "dementia", "认知症", "https://ja.wikipedia.org/wiki/%E6%81%8D%E6%83%9A%E3%81%AE%E4%BA%BA"),
 S("jp-out-s1", "out-kirino", ["jp-kabukicho"],
   "Four women on the night shift of a boxed-lunch factory: when Yayoi, whose husband Kenji has gambled their savings away at baccarat in a hostess club, strangles him, Masako, Yoshie and Kuniko help her get rid of the body. It won the Mystery Writers of Japan Award, and Stephen Snyder's translation was an Edgar nominee in 2004.",
   "便当工厂夜班的四个女工：弥生的丈夫健司在一家陪酒俱乐部玩百家乐，把家里的积蓄全输光了，弥生勒死了他；雅子、良惠和邦子帮她处理掉了尸体。小说获日本推理作家协会奖，斯蒂芬·斯奈德的英译本获 2004 年埃德加奖提名。",
   "night shift", "夜班", W + "Out_(novel)"),
]
append("jp", E, "12-06 excerpts")
