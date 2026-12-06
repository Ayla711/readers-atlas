"""12-06: excerpts for the books pinned to Finnish places that had none (all of Europe in one go). Public-domain books:
a passage cut from Finnish Wikisource or Project Gutenberg, with our own English and Chinese. Books in copyright: a scene
note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_fi_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("fi")
sources({"helkavirsia": PGU + "13129", "tyomiehen-vaimo": "https://fi.wikisource.org/wiki/Ty%C3%B6miehen_vaimo"})
E = [
 G("fi-kal-x1", "kalevala", ["fi-paikkari"], "Poem 1, lines 1–5", "第一篇第 1—5 行", "Finnish Wikisource, Kalevala - Ensimmäinen runo",
   V("wsfi", "kal1", "Mieleni minun tekevi", 5), "Mieleni minun tekevi",
   "My mind is moved, my brain is thinking\nthat I should set off singing, start to speak,\nreel off a song of our kin, sing a song of our kind.\nThe words are melting in my mouth, the speeches dropping,\nhurrying onto my tongue, scattering on my teeth.",
   "My mind is moved",
   "我的心里有了意，我的脑子在思量，\n要动身去歌唱，要开口来吟诵，\n唱一支家族的歌，唱一支同胞的歌。\n话语在我嘴里融化，言辞纷纷落下，\n争着涌上我的舌头，在我的牙齿间散开。",
   "我的心里有了意"),
 G("fi-helka-x1", "helkavirsia", ["fi-paltaniemi"], "“Ihalempi”, opening", "《伊哈莱姆比》开头", "Project Gutenberg #13129",
   V("pg", 13129, "Tuo oli tytti Päivölässä", 6), "Ihalempi",
   "There was a girl in Päivölä,\nIhalempi, her mother's maiden,\na strawberry of the good lands,\nthe fruit of the Lord's groves;\nshe went out with the herd in summer,\nthe girl did not come back.",
   "Ihalempi",
   "派伏拉有个姑娘，\n伊哈莱姆比，妈妈的闺女，\n好地方的一颗草莓，\n主的林子里结的果子；\n夏天她跟着牲口出去，\n姑娘再也没有回来。",
   "伊哈莱姆比"),
 G("fi-tyo-x1", "tyomiehen-vaimo", ["fi-kuopio"], "Act One, the opening stage direction", "第一幕开场的舞台说明", "Finnish Wikisource, Työmiehen vaimo: Ensimmäinen näytös",
   P("wsfi", "tyo1", "Riston ja Johannan häähuone.", "Esirippu nousee."), "Morsian ulos!",
   "Risto and Johanna's wedding room. On the right a door to a side room, on the left a window. At the back a door to the porch. Someone shouts: 'Bride, come out!' The curtain rises.",
   "Bride, come out!",
   "里斯托和约翰娜的婚房。右边是通往侧屋的门，左边是窗。后面是通往门廊的门。有人喊：“新娘出来！”幕启。",
   "新娘出来！"),

 S("fi-ffm-s1", "finn-family-moomintroll", ["fi-moomin"],
   "Moomintroll, Sniff and Snufkin find the Hobgoblin's top hat on a mountaintop, not knowing what it can do: an eggshell dropped into it turns into five little clouds they ride, and Moomintroll, hiding in it during hide-and-seek, comes out changed beyond recognition.",
   "姆明、嗅嗅和史力奇在山顶上捡到了魔法师的高帽子，却不知道它的魔力：丢进去的一个蛋壳变成了五朵小云，让他们骑着玩；姆明玩捉迷藏时躲进帽子里，出来后竟变得谁也认不出了。",
   "top hat", "高帽子", W + "Finn_Family_Moomintroll"),
 S("fi-flood-s1", "moomins-great-flood", ["fi-moomin"],
   "Moominmamma and Moomintroll travel through a dark forest looking for Moominpappa, who has gone off with the Hattifatteners. A little creature, later named Sniff, joins them, and when a giant serpent attacks in a swamp they are saved by Tulippa, a girl with shining blue hair who steps out of a glowing tulip.",
   "姆明妈妈和姆明穿过一片黑森林，寻找跟着哈蒂法特纳人出走的姆明爸爸。一个小家伙加入了他们（后来他叫嗅嗅）；他们在沼泽里遭到一条大蛇袭击，从一朵发光的郁金香里走出来的蓝发姑娘图丽芭救了他们。",
   "Tulippa", "图丽芭", W + "The_Moomins_and_the_Great_Flood"),
 S("fi-comet-s1", "comet-in-moominland", ["fi-moomin"],
   "A few weeks after the flood, the Moomins are settling into Moominvalley when Sniff finds a mysterious path in the forest; following it, he and Moomintroll meet the Silk Monkey and come to a beach, where Moomintroll dives for pearls.",
   "洪水过后几周，姆明一家正在姆明谷安顿下来。嗅嗅在森林里发现了一条神秘的小路；他和姆明顺着它走，遇见了丝猴，来到一片海滩，姆明在那里潜水采珍珠。",
   "Silk Monkey", "丝猴", W + "Comet_in_Moominland"),
 S("fi-winter-s1", "moominland-midwinter", ["fi-moomin"],
   "While the rest of the family sleep through their winter hibernation, Moomintroll wakes and cannot get back to sleep. He finds a world he never knew, where the sun does not rise and the ground is covered in cold, white, wet powder, and meets Too-ticky, a wise spirit who sings mysterious songs.",
   "全家都在冬眠，姆明却醒了，怎么也睡不着。他发现了一个从未见过的世界：太阳不升起来，地上铺满了又冷又白又湿的粉末；他遇见了图提基——一个唱着神秘歌谣的聪明精灵。",
   "Too-ticky", "图提基", W + "Moominland_Midwinter"),
 S("fi-tales-s1", "tales-from-moominvalley", ["fi-moomin"],
   "Nine stories, among them 'The Spring Tune', a conversation between the very private Snufkin and a small creepy-crawly, and the title story of the Swedish edition, 'The Invisible Child'.",
   "九个故事，其中有《春天的曲子》——非常注重自己天地的史力奇与一只小爬虫的一段对话，以及瑞典文版的同名故事《隐形的孩子》。",
   "The Invisible Child", "隐形的孩子", W + "Tales_from_Moominvalley"),
 S("fi-pappa-s1", "moominpappa-at-sea", ["fi-moomin"],
   "Restless in Moominvalley, Moominpappa takes his family off to a lighthouse in the sea. The island turns out to be bleak and lonely, home only to an unfriendly fisherman, and Pappa cannot get the lighthouse lamp working.",
   "姆明爸爸在姆明谷待得心烦，带着全家去海上找一座灯塔。那座岛原来荒凉孤寂，只住着一个不友好的渔夫，而爸爸怎么也修不好灯塔的灯。",
   "lighthouse", "灯塔", W + "Moominpappa_at_Sea"),
 S("fi-nov-s1", "moominvalley-in-november", ["fi-moomin"],
   "In the last days of autumn several characters each feel something change in themselves and set out for Moominvalley to visit the Moomins: first Toft, a little orphan living alone in a boat under a tarpaulin, then the tidy Fillyjonk.",
   "秋天的最后几天，好几个角色各自感到心里起了变化，动身去姆明谷拜访姆明一家：先是独自住在一条蒙着油布的船里的小孤儿托夫特，然后是爱整洁的菲莉琼克。",
   "Toft", "托夫特", W + "Moominvalley_in_November"),
 S("fi-hare-s1", "year-of-the-hare", ["fi-kittila"],
   "Kaarlo Vatanen, a frustrated journalist, nearly kills a hare with his car and on an impulse walks out of his job, his marriage and city life, taking to the road and the wilderness with the hare he has nursed back to health.",
   "失意的记者卡尔洛·瓦塔宁开车差点撞死一只野兔，一时冲动，抛下工作、婚姻和城市生活，带着这只被他养好了伤的兔子，走上了大路，走进了荒野。",
   "hare", "野兔", W + "The_Year_of_the_Hare_(novel)"),
]
append("fi", E, "12-06: excerpts for books that had none (Finnish originals with our English and Chinese; scene notes), all draft")
for e in E[:3]: print("--", e["id"]); print(e["text_orig"][:300])
