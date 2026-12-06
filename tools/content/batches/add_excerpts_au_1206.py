"""12-06: excerpts for the books pinned to Australian places that had none (the rest of the world after Europe).
Henry Handel Richardson: her English, cut from Project Gutenberg, with our Chinese. Books in copyright: a scene note in
our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_au_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("au")
sources({"maurice-guest": PGU + "3727", "getting-of-wisdom": PGU + "3728"})
E = [
 Q("au-guest-x1", "maurice-guest", ["au-fitzroy"], "Part I, chapter I, opening", "第一部第一章开头", "Project Gutenberg 3727, Maurice Guest",
   P("pg", "3727", "One noon in 189-", "grow dark with many figures."), "the new Gewandhaus in\nLeipzig".replace("\n", " "),
   "189- 年的一个中午，一个年轻人站在莱比锡新落成的格万特豪斯音乐厅前，看着那片整洁的、铺着草坪的广场——直到此刻还在阳光下白晃晃、静悄悄的——被许多人影渐渐填满。",
   "莱比锡新落成的格万特豪斯音乐厅"),
 Q("au-wisdom-x1", "getting-of-wisdom", ["au-fitzroy"], "Chapter III", "第三章", "Project Gutenberg 3728, The Getting of Wisdom",
   P("pg", "3728", "Some time afterwards they steamed in", "This was Melbourne."), "This was Melbourne.",
   "过了些时候，火车喷着汽开进站台，停在一片铺着碎石的月台边，石子缝里长着几根草。这就是墨尔本。",
   "这就是墨尔本。"),

 S("au-children-s1", "man-who-loved-children", ["au-sydney"],
   "The Pollits, a badly broken family: Sam Pollit's naive egoism overwhelms his wife Henny and his eldest daughter Louie, while debts and the rift between the parents grow. Sam is largely drawn from Stead's own father, the marine biologist David Stead. Written as a Sydney story, it was moved to Washington, D.C. for American readers, and found its fame only with the 1965 reissue.",
   "波利特一家支离破碎：萨姆·波利特天真的自我中心压得妻子亨妮和大女儿路易喘不过气，债务和夫妻之间的裂痕越来越深。萨姆大体以斯特德自己的父亲、海洋生物学家戴维·斯特德为原型。小说原本写的是悉尼，为了美国读者改到了华盛顿；直到 1965 年再版，它才声名大振。",
   "Sydney", "悉尼", W + "The_Man_Who_Loved_Children"),
 S("au-venus-s1", "transit-of-venus", ["au-sydney"],
   "Two orphaned Australian sisters, Caroline and Grace Bell, emigrate to England in the 1950s; a young astronomer, Ted Tice, falls in love with Caroline and gives the next thirty years of his life to the pursuit of her. It won the National Book Critics Circle Award in 1980.",
   "一对成了孤儿的澳大利亚姐妹，卡罗琳和格蕾丝·贝尔，五十年代移居英国；年轻的天文学家特德·泰斯爱上了卡罗琳，此后三十年都在追求她。小说获 1980 年美国国家书评人协会奖。",
   "Caroline and Grace Bell", "卡罗琳和格蕾丝·贝尔", W + "The_Transit_of_Venus"),
 S("au-fringe-s1", "fringe-of-leaves", ["au-kgari"],
   "Ellen Roxburgh, a young Cornish woman, sails home from Van Diemen's Land in the early 1830s with her older husband on the Bristol Maid; the ship runs aground on a coral reef off what is now Queensland, and Ellen, one of the few survivors, is taken in by the Aboriginal people of the island, then led south by an escaped convict, Jack Chance.",
   "年轻的康沃尔女子埃伦·罗克斯伯勒，十九世纪三十年代初和年长的丈夫乘“布里斯托少女号”从范迪门地返航；船在今昆士兰外海的珊瑚礁上搁浅，埃伦是少数生还者之一，被岛上的原住民收留，后来由一个越狱的囚犯杰克·钱斯领着往南走。",
   "coral reef", "珊瑚礁", W + "A_Fringe_of_Leaves"),
]
append("au", E, "12-06 excerpts")
