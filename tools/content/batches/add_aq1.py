"""12-06: Antarctica (tools/selection/aq.md). On 12-06 the reader asked for Antarctica to be drawn and counted as a
region of its own ("place you visit"), with the expedition narratives as the main content and only the most classic
of the novels and poems. Books: Scott's journals, Shackleton's South, Amundsen's The South Pole, Cherry-Garrard's
The Worst Journey in the World, Mawson's The Home of the Blizzard; and Coleridge's Ancient Mariner, Poe's Pym and
Lovecraft's At the Mountains of Madness. Places, with the reason for each:
- Scott's Hut, Cape Evans: the base of Scott's last expedition (in his journal).
- Discovery Hut, Hut Point: the hut of his first expedition, found full of snow in 1911 (in his journal).
- Cape Crozier: the goal of the Winter Journey (The Worst Journey in the World).
- Mount Erebus: where Lovecraft's expedition lands (in the book).
- Ross Ice Shelf: the Barrier on which Scott's party died (his last entries; the search party in Cherry-Garrard).
- South Pole: Amundsen and Scott; the Ancient Mariner and Pym, both driven towards the pole, are hung here.
- Bay of Whales: Framheim, Amundsen's base.
- Point Wild, Elephant Island: where Shackleton's men waited and were rescued (South).
- Mawson's Huts, Cape Denison: the base of The Home of the Blizzard.
Excerpts are cut from the Project Gutenberg texts (cache/pg/<n>.txt); books still in copyright by the life-plus-70 rule
(Cherry-Garrard d. 1959, Mawson d. 1958) and the translated one (Amundsen) get scene notes in our own words.
The map (data/aq/geo.js) is Natural Earth admin-1: the continent and its islands as one region.
Usage: python3 -I tools/content/batches/add_aq1.py <app_dir> <pg_text_dir> tools/content/batches/coords/add_aq1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, TXD, CO = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3], encoding="utf-8"))
DATE = "2026-12-06"
W = "https://en.wikipedia.org/wiki/"
G = "https://www.gutenberg.org/ebooks/"
b.init(APP, TXD, "aq", DATE)
ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def BK(id, title, zh, orig, author, author_zh, year, lang, pd, src=None, aliases=()):
    a = ALL.get(author) or (author, author_zh, None)
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2]: d["author_orig"] = a[2]
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=src)
    if aliases: d["aliases"] = list(aliases)
    return d

SCOTT, SOUTH, HPL, PYM, RIME = 11579, 5199, 70652, 51060, 151
books = [
    BK("scotts-last-expedition", "Scott's Last Expedition", "斯科特最后的探险", None, "Robert Falcon Scott", "罗伯特·福尔肯·斯科特", "1913", "en", True, G + str(SCOTT), ["Scott's journals", "Captain Scott", "Terra Nova"]),
    BK("south-shackleton", "South", "南方", None, "Ernest Shackleton", "欧内斯特·沙克尔顿", "1919", "en", True, G + str(SOUTH), ["South: The Story of Shackleton's Last Expedition", "Endurance"]),
    BK("the-south-pole-amundsen", "The South Pole", "南极点", "Sydpolen", "Roald Amundsen", "罗阿尔·阿蒙森", "1912", "no", True, G + "4229", ["Sydpolen", "Fram"]),
    BK("worst-journey-in-the-world", "The Worst Journey in the World", "世界上最糟糕的旅程", None, "Apsley Cherry-Garrard", "阿普斯利·谢里-加勒德", "1922", "en", False),
    BK("home-of-the-blizzard", "The Home of the Blizzard", "暴风雪的故乡", None, "Douglas Mawson", "道格拉斯·莫森", "1915", "en", False),
    BK("rime-of-the-ancient-mariner", "The Rime of the Ancient Mariner", "古舟子咏", None, "Samuel Taylor Coleridge", "柯勒律治", "1798", "en", True, G + str(RIME), ["The Ancient Mariner"]),
    BK("arthur-gordon-pym", "The Narrative of Arthur Gordon Pym of Nantucket", "亚瑟·戈登·皮姆的故事", None, "Edgar Allan Poe", "埃德加·爱伦·坡", "1838", "en", True, G + str(PYM), ["Arthur Gordon Pym", "Pym"]),
    BK("at-the-mountains-of-madness", "At the Mountains of Madness", "疯狂山脉", None, "H. P. Lovecraft", "H. P. 洛夫克拉夫特", "1936", "en", True, G + str(HPL)),
]
OLD = []

places = [
    b.ORIG("aq-cape-evans", "Scott's Hut, Cape Evans", "埃文斯角 · 斯科特小屋", *C("aq-cape-evans"),
        "The wooden hut on Ross Island put up in 1911 by Robert Falcon Scott's Terra Nova expedition, and the base from which he set out for the South Pole. Scott's own journal gives its size as 50 feet long by 25 wide. Some of the men of Shackleton's Ross Sea party lived in it again from 1915 to 1917, after their ship Aurora broke adrift. It still stands, with the expedition's stores inside, and is listed as an Antarctic Historic Site (HSM 16). The pin is the hut",
        "罗斯岛上的一座木屋，1911 年由罗伯特·福尔肯·斯科特的“新地”号探险队建成，他就是从这里出发去南极点的。斯科特在日记里写它长 50 英尺、宽 25 英尺。1915 至 1917 年，沙克尔顿罗斯海支队的一部分人在“极光”号被冰带走之后又住进这里。木屋至今还在，里面留着探险队的物资，被列为南极历史遗址（HSM 16）。图钉标在木屋", rough_coast=True),   # Natural Earth's Ross Island coast runs 2 km inside the cape
    b.ORIG("aq-hut-point", "Discovery Hut, Hut Point", "小屋角 · 发现号小屋", *C("aq-hut-point"),
        "The hut at the tip of the Hut Point peninsula on Ross Island, put up in 1902 by Scott's first expedition in the Discovery. It had been made in Sydney and brought south by ship, and was used mainly as a store. When Scott came back in January 1911 he found it filled with snow and ice, and wrote in his journal how much that depressed him. The pin is the hut",
        "罗斯岛小屋角半岛顶端的木屋，1902 年由斯科特第一次探险（“发现”号）建成。木屋在悉尼预制，用船运到南方，主要当仓库用。1911 年 1 月斯科特回到这里，发现屋里塞满了冰雪，他在日记里写下了自己的沮丧。图钉标在木屋"),
    b.ORIG("aq-cape-crozier", "Cape Crozier", "克罗泽角", *C("aq-cape-crozier"),
        "The most easterly point of Ross Island, home to an emperor penguin colony. In the winter of 1911 Edward Wilson, Henry Bowers and Apsley Cherry-Garrard walked here from Cape Evans in the dark to collect emperor penguin eggs, the journey that gives The Worst Journey in the World its title. They set out on 27 June and were back on 1 August. The remains of the stone shelter they built are listed as an Antarctic Historic Site (HSM 21). The pin is the cape",
        "罗斯岛的最东端，有一处帝企鹅繁殖地。1911 年冬天，爱德华·威尔逊、亨利·鲍尔斯和阿普斯利·谢里-加勒德在极夜里从埃文斯角走到这里采集帝企鹅蛋，《世界上最糟糕的旅程》的书名说的就是这一趟。他们 6 月 27 日出发，8 月 1 日回到基地。他们垒的石屋的残迹被列为南极历史遗址（HSM 21）。图钉标在海角"),
    b.ORIG("aq-mount-erebus", "Mount Erebus", "埃里伯斯火山", *C("aq-mount-erebus"),
        "The southernmost active volcano on Earth, 3,792 metres high, on Ross Island. James Clark Ross saw it in eruption on 27 January 1841 and named it and its neighbour Mount Terror after his two ships. It stands over the huts of Scott and Shackleton, and Lovecraft's expedition in At the Mountains of Madness anchors beneath it before flying inland. The pin is the summit",
        "地球上最靠南的活火山，海拔 3792 米，在罗斯岛上。1841 年 1 月 27 日詹姆斯·克拉克·罗斯看见它正在喷发，用自己的两艘船给它和旁边的特罗尔山起了名字。斯科特和沙克尔顿的小屋都在它脚下；洛夫克拉夫特《疯狂山脉》里的探险队也是先在它下面停船，再飞往内陆。图钉标在山顶"),
    b.ORIG("aq-ross-ice-shelf", "Ross Ice Shelf (the Barrier)", "罗斯冰架（大冰障）", *C("aq-ross-ice-shelf"),
        "The largest ice shelf in Antarctica, nearly the size of France; the explorers called it the Barrier because it stopped ships sailing further south. Scott, Wilson and Bowers died on it in late March 1912 on their way back from the Pole. On 12 November 1912 a search party that included Cherry-Garrard found their tent 11 miles south of One Ton Depot. The pin marks the shelf as a whole, not the last camp",
        "南极洲最大的冰架，面积接近法国；探险者叫它“大冰障”，因为船到这里就无法再往南。1912 年 3 月下旬，斯科特、威尔逊和鲍尔斯在从极点返回的路上死在冰架上。1912 年 11 月 12 日，包括谢里-加勒德在内的搜索队在一吨补给站以南 11 英里处找到了他们的帐篷。图钉标的是整片冰架，不是最后的营地"),
    b.ORIG("aq-south-pole", "South Pole", "南极点", *C("aq-south-pole"),
        "Roald Amundsen and four companions were the first to reach the Pole, on 14 December 1911; they left a tent they called Polheim. Scott's party of five arrived on 17 January 1912, thirty-four days later. Two older works of imagination are also hung here because their ships are driven towards the pole: Coleridge's Ancient Mariner, into the southern ice, and Poe's Arthur Gordon Pym, whose story breaks off as his canoe is drawn south. The map's projection stops at 85 degrees south, so the pin is drawn on that line, not at the Pole itself",
        "罗阿尔·阿蒙森和四名同伴在 1911 年 12 月 14 日最先到达极点，留下了一顶他们叫作“极点之家”的帐篷。斯科特一行五人在 1912 年 1 月 17 日到达，晚了三十四天。另有两部更早的想象之作也挂在这里，因为书里的船都被推向南极：柯勒律治的《古舟子咏》驶进了南方的冰海，爱伦·坡的《亚瑟·戈登·皮姆的故事》在小船被吸向南方时戛然而止。这张地图的投影只画到南纬 85 度，所以图钉落在那条线上，不在真正的极点"),
    b.ORIG("aq-bay-of-whales", "Bay of Whales (Framheim)", "鲸湾（弗拉姆之家）", *C("aq-bay-of-whales"),
        "An inlet in the front of the Ross Ice Shelf, named by Ernest Shackleton on 24 January 1908 for the many whales he saw there. Amundsen built his base Framheim here, named after his ship Fram, and started for the Pole from it on 19 October 1911. The bay no longer exists in that form: it was eliminated in 1987 when a 154-kilometre iceberg broke off the shelf. The pin is the site of Framheim, on the ice just inland of the bay",
        "罗斯冰架前缘的一处海湾，1908 年 1 月 24 日由欧内斯特·沙克尔顿命名，因为他在这里看见了很多鲸。阿蒙森在这里建了基地“弗拉姆之家”，以他的船“弗拉姆”号命名，1911 年 10 月 19 日从这里出发去极点。这个海湾如今已不是当年的样子：1987 年一座长 154 公里的冰山从冰架上断开，海湾随之消失。图钉标在弗拉姆之家的位置，在海湾内侧的冰面上", region="AQ"),   # the ice front has moved since 1911: today's shelf edge (Natural Earth) lies 9 km south of the site
    b.ORIG("aq-point-wild", "Point Wild, Elephant Island", "象岛 · 怀尔德角", *C("aq-point-wild"),
        "A spit on the north coast of Elephant Island where twenty-two men of Shackleton's Endurance expedition lived for four and a half months under Frank Wild, after their ship was crushed in the ice. Shackleton left in the James Caird on 24 April 1916 to fetch help and came back in the Chilean vessel Yelcho, commanded by Luis Pardo, on 30 August 1916. A bust of Pardo stands on the point. The first landing on the island, which South describes, was made further east; the party moved here soon after. The pin is the point",
        "象岛北岸的一处沙嘴。沙克尔顿“坚忍”号探险队的船被冰挤碎之后，二十二个人在弗兰克·怀尔德带领下在这里住了四个半月。1916 年 4 月 24 日沙克尔顿乘“詹姆斯·凯尔德”号小艇出发求援，同年 8 月 30 日乘智利船“耶尔乔”号回来，船长是路易斯·帕尔多。岬角上立着帕尔多的胸像。《南方》里写的第一次登岛是在更东边，队伍不久后迁到了这里。图钉标在岬角"),
    b.ORIG("aq-cape-denison", "Mawson's Huts, Cape Denison", "丹尼森角 · 莫森小屋", *C("aq-cape-denison"),
        "The huts of Douglas Mawson's Australasian Antarctic Expedition of 1911 to 1914, on Commonwealth Bay. Mawson called the cape the windiest place on Earth, and named his account of the expedition The Home of the Blizzard. He was the only survivor of the three-man Far Eastern Party: Belgrave Ninnis fell into a crevasse and Xavier Mertz died on the way back. The huts are listed as an Antarctic Historic Site (HSM 77). The pin is the main hut",
        "道格拉斯·莫森的澳大拉西亚南极探险队（1911–1914）在联邦湾边留下的小屋。莫森说这个海角是地球上风最大的地方，并把自己的探险记录取名《暴风雪的故乡》。他是三人“远东队”唯一的幸存者：贝尔格雷夫·宁尼斯掉进了冰裂缝，泽维尔·默茨死在返回的路上。小屋被列为南极历史遗址（HSM 77）。图钉标在主屋"),
]

lines = [
    b.L("aq-scott-1", "scotts-last-expedition", "aq-cape-evans", "Journal, 19 January 1911", "日记，1911 年 1 月 19 日",
        b.prose(SCOTT, "The hut is becoming the most comfortable", "reign supreme."), ["hut"], SCOTT),
    b.L("aq-scott-2", "scotts-last-expedition", "aq-hut-point", "Journal, 15 January 1911", "日记，1911 年 1 月 15 日",
        b.prose(SCOTT, "There was something too depressing in finding the old hut", "was dreadfully heartrending."), ["old hut"], SCOTT),
    b.L("aq-scott-3", "scotts-last-expedition", "aq-south-pole", "Journal, 17 January 1912", "日记，1912 年 1 月 17 日",
        b.prose(SCOTT, "Great God! this is an awful place", "the reward of priority."), ["awful place"], SCOTT),
    b.L("aq-scott-4", "scotts-last-expedition", "aq-ross-ice-shelf", "Journal, 16 or 17 March 1912", "日记，1912 年 3 月 16 日或 17 日",
        b.prose(SCOTT, "He slept through the night before last", "we have not seen him since."), ["blizzard"], SCOTT),
    b.L("aq-scott-5", "scotts-last-expedition", "aq-ross-ice-shelf", "Journal, 29 March 1912 (the last entry)", "日记，1912 年 3 月 29 日（最后一则）",
        b.paras(SCOTT, ("Since the 21st we have had a continuous gale", "the end cannot be far."), ("It seems a pity, but I do not think I can write more.", "write more.")), ["tent"], SCOTT),
    b.L("aq-south-1", "south-shackleton", "aq-point-wild", "Chapter 8, Escape from the Ice", "第 8 章《逃出浮冰》",
        b.prose(SOUTH, "This was the first landing ever made on Elephant", "the first man to sit on Elephant Island."), ["Elephant Island"], SOUTH),
    b.L("aq-south-2", "south-shackleton", "aq-point-wild", "Chapter 11, The Rescue", "第 11 章《营救》",
        b.prose(SOUTH, "I saw a little figure on a surf-beaten rock", "then I heard three cheers."), ["Wild"], SOUTH),
    b.L("aq-madness-1", "at-the-mountains-of-madness", "aq-mount-erebus", "Chapter 1", "第 1 章",
        b.prose(HPL, "In the afternoon we entered McMurdo Sound", "now extinct as a volcano."), ["Mt. Erebus", "McMurdo Sound"], HPL),
    b.L("aq-rime-1", "rime-of-the-ancient-mariner", "aq-south-pole", "Part 1", "第 1 部",
        b.verse_lines(RIME, "And now there came both mist and snow", 12), ["ice"], RIME),
    b.L("aq-pym-1", "arthur-gordon-pym", "aq-south-pole", "Chapter 25 (the last entry, 22 March)", "第 25 章（最后一则，3 月 22 日）",
        b.prose(PYM, "And now we rushed into the embraces of the cataract", "the perfect whiteness of the snow."), ["cataract"], PYM),
    b.S("aq-amundsen-1", "the-south-pole-amundsen", "aq-bay-of-whales", "The winter at Framheim and the start", "弗拉姆之家的冬天与出发",
        "Amundsen lands on the ice of the Bay of Whales and builds the hut he calls Framheim a short way inland from the ship. The party winters there, and on 19 October 1911 five men set off for the Pole with four sledges and fifty-two dogs. They are back at Framheim early on 25 January 1912.",
        "阿蒙森在鲸湾的冰面上登陆，在离船不远的内陆建起他叫作“弗拉姆之家”的小屋。全队在这里过冬；1911 年 10 月 19 日，五个人带着四架雪橇和五十二条狗出发去极点。1912 年 1 月 25 日清晨，他们回到了弗拉姆之家。",
        ["Bay of Whales", "Framheim"], ["鲸湾", "弗拉姆之家"], W + "Amundsen%27s_South_Pole_expedition ; " + W + "Bay_of_Whales ; " + G + "4229"),
    b.S("aq-amundsen-2", "the-south-pole-amundsen", "aq-south-pole", "At the Pole", "在极点",
        "On the afternoon of 14 December 1911 the five men reach the Pole. All of them take hold of the flag and plant it together, and Amundsen names the plateau after King Haakon VII. Before turning north they put up a small tent, which they call Polheim, with the Norwegian flag and the Fram's pennant above it.",
        "1911 年 12 月 14 日下午，五个人到达极点。他们一起握住旗杆，把国旗插下，阿蒙森用哈康七世国王的名字给这片高原命名。掉头北返之前，他们支起一顶小帐篷，叫它“极点之家”，上面挂着挪威国旗和“弗拉姆”号的三角旗。",
        ["Pole", "Polheim"], ["极点", "极点之家"], W + "Amundsen%27s_South_Pole_expedition ; " + W + "South_Pole ; " + G + "4229"),
    b.S("aq-worst-1", "worst-journey-in-the-world", "aq-cape-crozier", "The Winter Journey", "冬季之旅",
        "In the dark of the Antarctic winter Wilson, Bowers and Cherry-Garrard drag their sledges from Cape Evans to Cape Crozier to collect emperor penguin eggs. The temperature falls below minus 77 degrees Fahrenheit and their clothes and sleeping bags freeze solid. At the cape they build a shelter of stone and snow; a storm carries their tent away, and they find it again only by luck. All three come back barely alive, with their eggs.",
        "在南极冬天的黑暗里，威尔逊、鲍尔斯和谢里-加勒德拖着雪橇从埃文斯角走到克罗泽角，去采集帝企鹅蛋。气温降到华氏零下 77 度以下，衣服和睡袋都冻成了硬壳。到了海角，他们用石头和雪垒了一个栖身处；一场风暴卷走了帐篷，全凭运气才找了回来。三个人带着企鹅蛋回到基地时，都只剩一口气。",
        ["Cape Crozier"], ["克罗泽角"], W + "The_Worst_Journey_in_the_World ; " + W + "Terra_Nova_Expedition ; " + W + "Cape_Crozier"),
    b.S("aq-worst-2", "worst-journey-in-the-world", "aq-ross-ice-shelf", "The search journey", "搜寻之旅",
        "The following spring Cherry-Garrard goes south with the search party. On 12 November 1912, 11 miles south of One Ton Depot, they find the tent with the bodies of Scott, Wilson and Bowers and the diaries and letters. They lower the tent over the three men and build a cairn of snow above it, topped with a cross made from skis.",
        "第二年春天，谢里-加勒德随搜索队南下。1912 年 11 月 12 日，在一吨补给站以南 11 英里处，他们找到了那顶帐篷，里面是斯科特、威尔逊和鲍尔斯的遗体，还有日记和信件。他们把帐篷放下盖住三人，在上面堆起一座雪冢，顶上立了一个用滑雪板做的十字架。",
        ["One Ton Depot"], ["一吨补给站"], W + "The_Worst_Journey_in_the_World ; " + W + "Terra_Nova_Expedition"),
    b.S("aq-blizzard-1", "home-of-the-blizzard", "aq-cape-denison", "The hut at Cape Denison", "丹尼森角的小屋",
        "Mawson's party sails into Commonwealth Bay in January 1912 and builds its huts at Cape Denison. The wind there almost never stops, pouring down off the ice cap, and the men learn to live and work in it through the winter; Mawson calls the place the windiest on Earth.",
        "莫森的队伍在 1912 年 1 月驶入联邦湾，在丹尼森角建起小屋。那里的风几乎从不停歇，从冰盖上倾泻而下，队员们学着在风里生活和工作，熬过了冬天；莫森说这是地球上风最大的地方。",
        ["Cape Denison", "Commonwealth Bay"], ["丹尼森角", "联邦湾"], W + "Australasian_Antarctic_Expedition ; " + W + "Cape_Denison ; " + W + "Mawson%27s_Huts"),
    b.S("aq-blizzard-2", "home-of-the-blizzard", "aq-cape-denison", "The Far Eastern journey", "远东之行",
        "Mawson sledges east from Cape Denison with Ninnis and Mertz. Ninnis falls into a crevasse and is lost; Mertz dies on the march back, and Mawson struggles on alone. When he reaches the hut at last, the Aurora has just sailed, and he and the men who stayed to look for him spend another year at the base.",
        "莫森带着宁尼斯和默茨从丹尼森角乘雪橇向东。宁尼斯掉进冰裂缝，再没有上来；默茨死在回程路上，莫森独自挣扎着往回走。等他终于回到小屋，“极光”号刚刚开走，他和留下来找他的几个人又在基地多待了一年。",
        ["Cape Denison"], ["丹尼森角"], W + "Australasian_Antarctic_Expedition ; " + W + "Douglas_Mawson ; " + W + "The_Home_of_the_Blizzard"),
]


def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books, all_places = set(), set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
for f in glob.glob(os.path.join(APP, "data", "*", "places.js")): all_places |= ids_in(f)
new_b, new_p = {x["id"] for x in books}, {x["id"] for x in places}
assert not new_b & all_books, new_b & all_books
assert not new_p & all_places, new_p & all_places
assert new_p == set(CO), new_p ^ set(CO)
for l in lines: assert l["book_id"] in new_b | set(OLD) and l["place_ids"][0] in new_p, l["id"]
assert {l["book_id"] for l in lines} == new_b | set(OLD)
assert len({l["id"] for l in lines}) == len(lines)

HEAD = "// Antarctica, hand-written content (tools/content/batches/add_aq1.py, 2026-12-06).\n"
def write(name, key, entries, extra=""):
    os.makedirs(os.path.dirname(b.data(name)), exist_ok=True)
    with open(b.data(name) + ".new", "w", encoding="utf-8") as fh:
        fh.write(HEAD + extra + "window.RA_DATA = window.RA_DATA || {};\nwindow.RA_DATA." + key + " = [\n"
                 + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n")
    os.replace(b.data(name) + ".new", b.data(name))
if __name__ == "__main__":
    for f in ("books.js", "places.js", "lines.js"):   # the map entry came first (12-06), with these three files empty
        assert not re.search(r'\{ id: "', open(b.data(f), encoding="utf-8").read()), ("already filled", f)
    write("books.js", "books", books)
    write("places.js", "places", places, "// Each place's admin-1 region is worked out from its coordinates by app.js.\n")
    write("lines.js", "lines", lines)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
