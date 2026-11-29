"""11-28: United States, rule-v2 re-check (tools/selection/us.md), batch 5: Louisiana, Mississippi and Alabama.
New books (in copyright, scene notes, no quotation):
- A Confederacy of Dunces (John Kennedy Toole): the D. H. Holmes clock on Canal Street, New Orleans, where the novel opens
  and where Ignatius's statue now stands; coordinates from Wikidata (the former Holmes store, now the Hyatt French Quarter
  Hotel), as neither Wikipedia article gives one;
- Salvage the Bones (Jesmyn Ward): DeLisle, Mississippi, the town Ward calls Bois Sauvage (Britannica; NPR). Commons has no
  photo of DeLisle itself, so the place shows the beach at nearby Bay St. Louis after Hurricane Katrina, and says so.
Books already in the app that had no line, now given one (user 11-28: the house-only books on an A list get their story place
and a passage), all scene notes:
- The Moviegoer (Walker Percy) at the existing Gentilly place;
- As I Lay Dying and Light in August (William Faulkner) at the existing Oxford place (the model for Jefferson). As I Lay Dying
  (1930) has been in the US public domain since 1 January 2026, but the only transcription on English Wikisource is of a 1987
  printing, so no text is quoted here;
- Looking for Alaska (John Green) at the existing Indian Springs School place.
Held back: Roll of Thunder, Hear My Cry (its Spokane County, Mississippi is invented, and no source ties it to a real place).
Coordinates: coords/add_us_v2_1128_5.json.
Usage: python3 -I tools/content/batches/add_us_v2_1128_5.py <app_dir> tools/content/batches/coords/add_us_v2_1128_5.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-11-28"
b.init(APP, "", "us", DATE)
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]

def append(path, entries, marker):
    s = open(path, encoding="utf-8").read()
    i = s.rstrip().rfind("];")
    head = s[:i].rstrip()
    sep = "\n" if head.endswith("[") else ",\n"
    s = head.rstrip(",") + sep + "  // —— " + marker + " ——\n" + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n"
    open(path + ".new", "w", encoding="utf-8").write(s); os.replace(path + ".new", path)

def BK(id, title, zh, author, author_zh, year, aliases):
    return dict(id=id, title=title, title_zh=zh, title_orig=title, author=author, author_zh=author_zh, year=year, orig_lang="en",
                public_domain=False, source_url=None, author_orig=author, aliases=aliases)

books = [
    BK("confederacy-of-dunces", "A Confederacy of Dunces", "笨蛋联盟", "John Kennedy Toole", "约翰·肯尼迪·图尔", "1980",
       ["A Confederacy of Dunces", "Ignatius J. Reilly", "Ignatius Reilly", "Myrna Minkoff", "Burma Jones", "Levy Pants", "Night of Joy", "Toole"]),
    BK("salvage-the-bones", "Salvage the Bones", "拾骨", "Jesmyn Ward", "杰丝米妮·瓦德", "2011",
       ["Salvage the Bones", "Esch Batiste", "Skeetah", "China", "Bois Sauvage", "Hurricane Katrina", "Ward"]),
]

places = [
    b.ORIG("us-holmes-clock", "D. H. Holmes clock, Canal Street, New Orleans", "新奥尔良 · 运河街霍姆斯大钟", *C("us-holmes-clock"),
        "The clock on the 800 block of Canal Street, for more than a century the main shopping street of New Orleans, on the building of the D. H. Holmes department store, now the Hyatt French Quarter Hotel. John Kennedy Toole's A Confederacy of Dunces (1980) opens here, with Ignatius J. Reilly in his green hunting cap waiting under the D. H. Holmes clock for his mother; a bronze statue of him in that pose now stands under the clock",
        "运河街 800 号街区的那座大钟，挂在当年 D. H. 霍姆斯百货公司的楼上，这栋楼如今是凯悦法国区酒店；一百多年里，运河街一直是新奥尔良的主要购物街。约翰·肯尼迪·图尔的《笨蛋联盟》（1980）就从这里开场：伊格内修斯·J. 赖利戴着绿色猎帽，站在霍姆斯的大钟下等母亲；如今大钟下立着一尊他这副模样的铜像"),
    b.PROTO("us-delisle", "DeLisle, Mississippi", "密西西比 · 德莱尔", *C("us-delisle"),
        "A small unincorporated community on the Mississippi Gulf Coast, north of Bayou DeLisle in Harrison County, where Jesmyn Ward's family has lived for generations and where she grew up. In her novels she calls it Bois Sauvage, French for “wild wood”; Salvage the Bones (2011) follows a family there through Hurricane Katrina. The photo shows the beach at Bay St. Louis, a few miles away, in October 2005, after the storm",
        "密西西比州墨西哥湾沿岸的一个小社区，在哈里森县德莱尔河湾北边。杰丝米妮·瓦德一家世世代代住在这里，她也在这里长大。她在小说里把它叫作“布瓦索瓦日”，法语的意思是“野林”；《拾骨》（2011）写的就是这里的一家人怎样熬过卡特里娜飓风。照片拍的是几英里外圣路易斯湾镇的海滩，2005 年 10 月，飓风刚过"),
]

lines = [
    b.S("confederacy-s1", "confederacy-of-dunces", "us-holmes-clock", "Chapter One, opening, and throughout", "第一章开头及全书",
        "New Orleans in the early 1960s. Ignatius J. Reilly, thirty, overweight and unemployed, with a master's degree in medieval history, lives with his mother and despises the modern world, guided by Boethius and Fortune's Wheel. Waiting for her under the D. H. Holmes clock on Canal Street, in a green hunting cap and a plaid flannel shirt, he is accosted by Patrolman Mancuso, who has been told to round up suspicious characters; in the uproar mother and son escape into the Night of Joy bar, and afterwards she crashes the car. To pay for the damage Ignatius has to work: at the Levy Pants factory, where he throws away files and tries to stir the workers into revolt, then pushing a hot-dog cart through the French Quarter dressed as a pirate. When his mother arranges to have him taken to a mental hospital, his college friend Myrna Minkoff arrives from New York, and they drive away past the ambulance coming for him. Published eleven years after Toole's death, the novel won the Pulitzer Prize in 1981.",
        "六十年代初的新奥尔良。伊格内修斯·J. 赖利三十岁，身材肥胖，没有工作，有中世纪史硕士学位，和母亲住在一起，厌恶整个现代世界，信奉波伊提乌和“命运之轮”。他戴着绿色猎帽、穿着格子法兰绒衬衫，站在运河街霍姆斯的大钟下等母亲，被奉命抓“可疑分子”的巡警曼库索盯上；一场混乱之后，母子俩躲进了“欢乐之夜”酒吧，母亲随后又撞了车。为了赔钱，伊格内修斯只好去做工：先在利维裤业公司，把一抽屉一抽屉的文件扔掉，还想鼓动工人造反；后来推着热狗车，扮成海盗在法国区里转悠。母亲安排把他送进精神病院时，他的大学朋友默娜·明科夫从纽约赶来，两人开车离去，迎面驶过来接他的救护车。小说在图尔死后十一年才出版，1981 年获得普利策小说奖。",
        ["D. H. Holmes clock", "Canal Street"], ["霍姆斯的大钟", "运河街"],
        "https://en.wikipedia.org/wiki/A_Confederacy_of_Dunces; https://en.wikipedia.org/wiki/Canal_Street,_New_Orleans"),
    b.S("salvage-s1", "salvage-the-bones", "us-delisle", "Throughout", "全书",
        "Bois Sauvage, a small town on the Mississippi Gulf Coast, in the late summer of 2005. Fifteen-year-old Esch Batiste lives with her father and three brothers; their mother died giving birth to the youngest, Junior. Esch finds she is pregnant by Manny, a family friend who is dating another girl; her brother Skeetah devotes himself to his pit bull China and her new puppies, and settles a quarrel with Manny through a dog fight that China wins. Then Hurricane Katrina strikes: as the water rises the family is driven into the attic and onto the roof, and swims for a house on higher ground; China and her puppies are lost. After the storm the town is levelled, Manny refuses to own the baby, and Skeetah still hopes that China will come back. Ward, who lived through Katrina, modelled Bois Sauvage on her home town, DeLisle. The novel won the National Book Award in 2011.",
        "2005 年夏末，密西西比墨西哥湾沿岸的小镇布瓦索瓦日。十五岁的埃斯奇·巴蒂斯特和父亲、三个兄弟住在一起；母亲在生最小的弟弟朱尼尔时死了。埃斯奇发现自己怀了曼尼的孩子，曼尼是家里的朋友，却在和别的女孩交往；哥哥斯基塔一心扑在他的比特犬“中国”和它刚生的小狗身上，还和曼尼约了一场斗狗来了结争执，“中国”赢了。接着卡特里娜飓风来了：水不断上涨，一家人被逼进阁楼、爬上屋顶，又游向高处的一座房子；“中国”和小狗们被水冲走了。风暴过后，小镇被夷为平地，曼尼不肯认这个孩子，斯基塔仍盼着“中国”会回来。瓦德自己经历过卡特里娜，布瓦索瓦日的原型就是她的家乡德莱尔。小说获得了 2011 年美国国家图书奖。",
        ["Bois Sauvage", "DeLisle"], ["布瓦索瓦日", "德莱尔"],
        "https://en.wikipedia.org/wiki/Salvage_the_Bones; https://www.britannica.com/biography/Jesmyn-Ward; https://www.npr.org/2017/08/31/547271081/writing-mississippi-jesmyn-ward-salvages-stories-of-thesilenced; https://gulfnews.com/culture/books/black-girls-are-silenced-and-misunderstood-1.2225710"),
    b.S("moviegoer-s1", "moviegoer", "us-gentilly", "Throughout", "全书",
        "Jack “Binx” Bolling, a young stockbroker in postwar New Orleans, is a week short of his thirtieth birthday. Wounded in the Korean War and adrift ever since, he lives quietly in the middle-class suburb of Gentilly, away from his aunt Emily's old family world, and finds more reality in the movies than in his own routine. In the week before Mardi Gras he sets out on what he calls the search, a search for meaning and perhaps for God, which anyone, he thinks, would undertake who was not sunk in the everydayness of his own life. He wanders the French Quarter, goes to Chicago and travels the Gulf Coast, pressed all the while by friends, family, women and work to decide who he is. The novel won the National Book Award.",
        "二战后的新奥尔良，年轻的股票经纪人杰克·“宾克斯”·博林再过一周就满三十岁。他在朝鲜战争中负过伤，从此一直漂着，悄悄住在中产郊区让蒂伊，远离姑妈埃米莉那个老派的家族圈子，在电影里找到的真实比在自己的日常生活里还多。狂欢节前的一周，他踏上了自己所说的“寻找”，寻找意义，也许是寻找上帝；在他看来，任何人只要不陷在自己生活的日常性里，都会去做这样的寻找。他在法国区游荡，去了芝加哥，又沿着墨西哥湾海岸走了一趟，一路上朋友、家人、女人和工作都在逼他说清自己是谁。小说获得了美国国家图书奖。",
        ["Gentilly"], ["让蒂伊"],
        "https://en.wikipedia.org/wiki/The_Moviegoer"),
    b.S("aslaydying-s1", "as-i-lay-dying", "oxford-mississippi", "Throughout", "全书",
        "Addie Bundren is dying on the family farm in Yoknapatawpha County, Faulkner's imaginary county in Mississippi, while her eldest son Cash builds her coffin outside her window. When she dies, her husband Anse and their five children set out to carry her body by wagon to her home town, Jefferson, to be buried as she wished. Fifteen narrators tell the nine-day trek in fifty-nine short chapters: a flooded river that washes away the mules, a barn fire, Cash's broken leg set in a cast of concrete, and the smell of the coffin as they reach Jefferson. Once Addie is buried, Darl is taken away to the state asylum for setting the fire, and Anse gets new teeth and a new wife. Faulkner modelled Jefferson on Oxford, where he lived.",
        "艾迪·本德伦在约克纳帕塔法县的自家农场上奄奄一息，那是福克纳虚构的密西西比的一个县；长子卡什就在她窗外给她打棺材。她一死，丈夫安斯和五个孩子便赶着马车，要把她的遗体运回她的家乡杰斐逊安葬，这是她的遗愿。十五个叙述者用五十九个短章讲述这九天的跋涉：涨水的河冲走了骡子，谷仓起了火，卡什摔断了腿，用水泥糊了个“石膏”，进杰斐逊时棺材已经臭不可闻。艾迪下葬后，达尔因为放火被送进州立疯人院，安斯则装上了新假牙，娶了新老婆。福克纳笔下杰斐逊镇的原型，就是他住了一辈子的牛津。",
        ["Jefferson"], ["杰斐逊"],
        "https://en.wikipedia.org/wiki/As_I_Lay_Dying; https://en.wikipedia.org/wiki/Oxford,_Mississippi"),
    b.S("lightaugust-s1", "light-in-august", "oxford-mississippi", "Throughout", "全书",
        "Lena Grove, young and pregnant, walks and hitches four weeks from Alabama to Jefferson, Mississippi, looking for Lucas Burch, the father of her child, who has promised to send for her; there he calls himself Joe Brown. In Jefferson the shy, decent Byron Bunch falls in love with her. The other strand follows Joe Christmas, a mill hand and bootlegger who looks white but believes he has Black ancestry and lives as an outcast between both worlds. When his lover Joanna Burden is found murdered in her burning house, the town hunts him; he is caught, breaks free on the way to court and runs to the house of the disgraced minister Gail Hightower, where the vigilante Percy Grimm shoots him. Hightower has earlier delivered Lena's baby. Jefferson is modelled on Oxford, Faulkner's home town.",
        "年轻的莉娜·格罗夫怀着身孕，从亚拉巴马一路步行、搭车，走了四个星期来到密西西比的杰斐逊，寻找孩子的父亲卢卡斯·伯奇；他答应过派人来接她，到了这里却改名叫乔·布朗。在杰斐逊，腼腆正派的拜伦·邦奇爱上了她。另一条线写乔·克里斯默斯：他在锯木厂干活，也私贩烈酒，皮肤白皙，却相信自己有黑人血统，在黑白两个世界之间都是局外人。他的情人乔安娜·伯登被发现死在着火的宅子里，全镇都来追捕他；他被抓住，在押往法庭的路上挣脱，逃进身败名裂的前牧师盖尔·海托华家里，被私刑分子珀西·格里姆开枪打死。此前，海托华刚帮莉娜接生了孩子。杰斐逊镇的原型就是福克纳的家乡牛津。",
        ["Jefferson"], ["杰斐逊"],
        "https://en.wikipedia.org/wiki/Light_in_August; https://en.wikipedia.org/wiki/Oxford,_Mississippi"),
    b.S("lookingalaska-s1", "looking-alaska", "us-indian-springs", "Throughout", "全书",
        "Miles Halter, a Florida boy who collects famous last words, leaves home for his junior year at Culver Creek, a boarding school in Alabama, to seek what Rabelais called the Great Perhaps. His roommate, “the Colonel”, nicknames him Pudge and introduces him to Alaska Young, clever, beautiful and unpredictable, who sets him a riddle from Bolívar's last words: how to get out of the labyrinth. Months of friendship, pranks against the rich “Weekday Warriors” and late-night talk ends one night when Alaska, drunk and distraught after a phone call, drives away and is killed on the road. Miles and the Colonel spend the rest of the year trying to understand what happened, and what they owed her. John Green based Culver Creek on Indian Springs School, where he was a student.",
        "迈尔斯·霍尔特是个爱收集名人遗言的佛罗里达男孩，他离开家，到亚拉巴马的卡尔弗溪寄宿学校读高中三年级，去寻找拉伯雷所说的“伟大的或许”。室友“上校”给他起了个外号“胖子”，又把他介绍给阿拉斯加·杨：她聪明、美丽、捉摸不定，拿玻利瓦尔的遗言给他出了个谜，怎样走出迷宫。几个月的友情、对有钱的“平日勇士”们的恶作剧和深夜长谈，在一个夜里戛然而止：阿拉斯加接了一个电话后醉醺醺、心烦意乱地开车离去，死在了路上。此后，迈尔斯和上校用剩下的一年去弄明白到底发生了什么，自己又欠了她什么。约翰·格林是照他读过的印第安斯普林斯学校写出卡尔弗溪的。",
        ["Culver Creek"], ["卡尔弗溪"],
        "https://en.wikipedia.org/wiki/Looking_for_Alaska"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books and {"moviegoer", "as-i-lay-dying", "light-in-august", "looking-alaska"} <= all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert {"us-gentilly", "oxford-mississippi", "us-indian-springs"} <= all_places
assert not {l["id"] for l in lines} & all_lines
if __name__ == "__main__":
    note = "11-28 US rule-v2 re-check, batch 5: Louisiana, Mississippi and Alabama (add_us_v2_1128_5.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
