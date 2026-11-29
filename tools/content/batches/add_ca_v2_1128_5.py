"""11-28: Canada, rule-v2 re-check (tools/selection/ca.md), batch 5: the West.
- 419 (Will Ferguson): Calgary, where Henry Curtis's car goes over the edge and his daughter Laura lives;
- A Tale for the Time Being (Ruth Ozeki): Whaletown on Cortes Island, where the novelist Ruth lives and Ozeki herself lives;
- Monkey Beach (Eden Robinson): Kitamaat Village, the Haisla community Lisamarie grows up in;
- Obasan (Joy Kogawa): Slocan, the ghost town where Naomi's family is interned in the war (Granton, Alberta, is invented);
- The Jade Peony (Wayson Choy): Vancouver's Chinatown;
- The Outlander (Gil Adamson): the Frank Slide, the 1903 rockslide at Frank, Alberta, that overtakes the last third of the novel;
- The Stone Angel (Margaret Laurence): Neepawa, the model of Manawaka; the stone angel in its Riverside Cemetery is the book's
  emblem; the existing Margaret Laurence Home also gets the book in its book_ids;
- The Temptations of Big Bear (Rudy Wiebe): the Frog Lake Massacre site, one of the novel's six parts ("Frog Lake, April 1 and 2,
  1885").
All are in copyright: scene notes, no quotation. Coordinates: coords/add_ca_v2_1128_5.json (en.wikipedia).
Usage: python3 -I tools/content/batches/add_ca_v2_1128_5.py <app_dir> tools/content/batches/coords/add_ca_v2_1128_5.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-11-28"
b.init(APP, "", "ca", DATE)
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
    BK("419-ferguson", "419", "419", "Will Ferguson", "威尔·弗格森", "2012",
       ["419", "Laura Curtis", "Henry Curtis", "Winston", "Nnamdi", "Amina"]),
    BK("tale-for-the-time-being", "A Tale for the Time Being", "给此刻之人的故事", "Ruth Ozeki", "露丝·尾关", "2013",
       ["A Tale for the Time Being", "Nao", "Ruth", "Jiko", "Whaletown"]),
    BK("monkey-beach", "Monkey Beach", "猴子海滩", "Eden Robinson", "伊登·罗宾逊", "2000",
       ["Monkey Beach", "Lisamarie Hill", "Jimmy Hill", "Ma-ma-oo", "Kitamaat"]),
    BK("obasan", "Obasan", "姨妈", "Joy Kogawa", "乔伊·科加娃", "1981",
       ["Obasan", "Naomi Nakane", "Aunt Emily", "Slocan", "Granton"]),
    BK("the-jade-peony", "The Jade Peony", "玉牡丹", "Wayson Choy", "崔维新", "1995",
       ["The Jade Peony", "Poh-Poh", "Jook-Liang", "Sekky", "Chinatown"]),
    BK("the-outlander-adamson", "The Outlander", "化外之人", "Gil Adamson", "吉尔·亚当森", "2007",
       ["The Outlander", "Mary Boulton", "the widow", "Ridgerunner", "Frank Slide"]),
    BK("the-stone-angel", "The Stone Angel", "石头天使", "Margaret Laurence", "玛格丽特·劳伦斯", "1964",
       ["The Stone Angel", "Hagar Shipley", "Manawaka"]),
    BK("temptations-of-big-bear", "The Temptations of Big Bear", "大熊的诱惑", "Rudy Wiebe", "鲁迪·维贝", "1973",
       ["The Temptations of Big Bear", "Big Bear", "Wandering Spirit", "Frog Lake"]),
]

places = [
    b.ORIG("ca-calgary", "Calgary", "卡尔加里", *C("ca-calgary"),
        "The oil city where the Bow and Elbow rivers meet, at the edge of the Alberta foothills. Will Ferguson's Giller-winning 419 (2012) opens here on a winter night, when a car goes over an embankment and kills Henry Curtis, a retired schoolteacher ruined by a Nigerian email scam; his daughter Laura, a Calgary editor, leaves the city to find the man who scammed him",
        "弓河和埃尔博河交汇处的石油城，在阿尔伯塔山麓的边上。威尔·弗格森获吉勒奖的《419》（2012）就从这里一个冬夜开场：一辆车冲下路堤，车里的退休教师亨利·柯蒂斯死了，他被尼日利亚的电邮骗局骗得倾家荡产；女儿劳拉是卡尔加里的编辑，她离开这座城，去找骗了父亲的那个人"),
    b.ORIG("ca-whaletown", "Whaletown, Cortes Island", "科尔特斯岛 · 鲸镇", *C("ca-whaletown"),
        "The ferry landing and scattered settlement on Cortes Island, across from Desolation Sound off the British Columbia coast. Ruth Ozeki, who lives here, set the Canadian half of A Tale for the Time Being (2013) on the island: the novelist Ruth finds a Japanese girl's diary washed up on its shore",
        "不列颠哥伦比亚海外科尔特斯岛上的渡轮码头和零散村落，与荒凉湾隔水相望。住在这里的露丝·尾关，把《给此刻之人的故事》（2013）加拿大的那一半放在了这座岛上：小说家露丝在岛上的海滩捡到一个日本女孩的日记"),
    b.ORIG("ca-kitamaat", "Kitamaat Village", "基塔马特村", *C("ca-kitamaat"),
        "The Haisla community at the head of the Douglas Channel on the north coast of British Columbia, across the water from the town of Kitimat. Eden Robinson, who is Haisla and Heiltsuk and comes from here, set her first novel, Monkey Beach (2000), in Kitamaat and along the channel, down to the beach famed for sasquatch sightings",
        "不列颠哥伦比亚北部海岸道格拉斯水道尽头的海斯拉人社区，与基蒂马特镇隔水相望。伊登·罗宾逊有海斯拉和海尔楚克血统，她的家乡就在这里，她把第一部小说《猴子海滩》（2000）放在基塔马特和这条水道上，一直写到那片以大脚怪出没闻名的海滩"),
    b.ORIG("ca-slocan", "Slocan, British Columbia", "不列颠哥伦比亚 · 斯洛坎", *C("ca-slocan"),
        "Village at the south end of Slocan Lake in the West Kootenays, an old mining town that became one of the camps for Japanese Canadians removed from the coast in the Second World War; Joy Kogawa was among the children who went to school here. In her Obasan (1981) Naomi, her brother Stephen and their aunt are sent to the ghost town of Slocan before being moved on to a beet farm in Alberta",
        "西库特尼斯斯洛坎湖南端的村子，原是矿镇，第二次世界大战时成了安置被逐离海岸的日裔加拿大人的营地之一；乔伊·科加娃小时候就在这里上学。她的《姨妈》（1981）里，娜奥米、哥哥斯蒂芬和姨妈被送到鬼镇斯洛坎，后来又被转到阿尔伯塔的甜菜农场"),
    b.ORIG("ca-vancouver-chinatown", "Chinatown, Vancouver", "温哥华唐人街", *C("ca-vancouver-chinatown"),
        "Canada's largest Chinatown, around Pender Street on the east side of downtown Vancouver. Wayson Choy grew up here, and his The Jade Peony (1995) tells of the Chen children growing up in its streets in the 1930s and 1940s under the eye of their grandmother, Poh-Poh",
        "加拿大最大的唐人街，以温哥华市中心东侧的片打街为中心。崔维新在这里长大，他的《玉牡丹》（1995）写陈家几个孩子二十世纪三四十年代在这些街巷里长大，背后一直是祖母“婆婆”的目光"),
    b.ORIG("ca-frank-slide", "Frank Slide, Crowsnest Pass", "弗兰克滑坡（克罗斯内斯特山口）", *C("ca-frank-slide"),
        "The field of limestone boulders left when part of Turtle Mountain fell on the coal town of Frank, Alberta, at 4:10 a.m. on 29 April 1903, burying the eastern edge of the town; the site is little changed, with an interpretive centre in sight of the mountain. In Gil Adamson's The Outlander (2007) the slide overtakes the last third of the story of Mary Boulton, a young widow on the run in the Rockies that year",
        "1903 年 4 月 29 日凌晨 4 点 10 分，海龟山的一部分崩塌，砸向阿尔伯塔的煤矿镇弗兰克，埋掉了镇子东缘，留下这片石灰岩巨石场；遗址几乎原样保留，望得见山的地方有一座解说中心。吉尔·亚当森的《化外之人》（2007）里，这场滑坡压在了故事的最后三分之一上：那一年，年轻的寡妇玛丽·博尔顿正在落基山里逃亡"),
    b.PROTO("ca-neepawa", "Neepawa, Manitoba", "马尼托巴 · 尼帕瓦", *C("ca-neepawa"),
        "Manawaka, the prairie town of Margaret Laurence's five Manawaka books, beginning with The Stone Angel (1964). Laurence grew up in Neepawa and is buried in its Riverside Cemetery, where the stone angel of the Davidson memorial is taken as the original of the angel that gives the book its title",
        "玛格丽特·劳伦斯五部“马纳瓦卡”小说里的草原小镇马纳瓦卡，第一部就是《石头天使》（1964）。劳伦斯在尼帕瓦长大，葬在镇上的河畔公墓；公墓里戴维森纪念碑上的石头天使，被认为就是书名里那尊天使的原型"),
    b.ORIG("ca-frog-lake", "Frog Lake Massacre site", "弗罗格湖屠杀遗址", *C("ca-frog-lake"),
        "The site of the small settlement of Frog Lake, now in Alberta, where on 2 April 1885, during the North-West Rebellion, Cree men of Big Bear's band led by the war chief Wandering Spirit killed nine officials, clergy and settlers; a cairn stands in the cemetery with some of their graves. Rudy Wiebe's The Temptations of Big Bear (1973) gives one of its six parts to these days, “Frog Lake, April 1 and 2, 1885”",
        "弗罗格湖小定居点的旧址，今属阿尔伯塔。1885 年 4 月 2 日西北叛乱期间，大熊部落的克里族男子在战争首领游魂的带领下，在这里杀死了九名官员、神职人员和定居者；墓地里立着一座石冢，旁边是其中几人的坟。鲁迪·维贝的《大熊的诱惑》（1973）六部中的一部就写这两天：《弗罗格湖，1885 年 4 月 1 日和 2 日》"),
]

lines = [
    b.S("419-s1", "419-ferguson", "ca-calgary", "Opening and Part One", "开篇及第一部",
        "On a snowy night in Calgary a car goes over an embankment and kills its only occupant, Henry Curtis, a retired schoolteacher. The police find that he had spent long solitary hours online and had been drawn into a Nigerian advance-fee fraud, a “419” scam, that left the family destitute; they tell his daughter Laura, a lonely editor, that nothing can be done. Laura goes through his files, finds the one scammer she can identify, Winston, and flies to Lagos to confront him. Woven through her story are those of Nnamdi, a fisherman's son from the oil country of the Niger Delta, and Amina, a pregnant woman walking south out of the Sahel, until all three meet in Lagos.",
        "卡尔加里一个下雪的夜里，一辆车冲下路堤，车上唯一的人、退休教师亨利·柯蒂斯死了。警方发现，他曾一个人长时间泡在网上，卷进了一场尼日利亚的预付款诈骗，也就是“419”骗局，全家因此一贫如洗；他们告诉他的女儿、孤独的编辑劳拉，这事没有办法。劳拉翻遍父亲的文件，找到唯一能认出的骗子温斯顿，飞到拉各斯去找他算账。和她的故事交织在一起的，是尼日尔三角洲产油区一个渔民的儿子纳姆迪，和一个从萨赫勒一路往南走的孕妇阿米娜；最后三人在拉各斯相遇。",
        ["Calgary"], ["卡尔加里"],
        "https://en.wikipedia.org/wiki/419_(novel); https://reviewcanada.ca/magazine/2012/06/dear-sir-or-madam/; https://quillandquire.com/review/419/; https://spectator.com/?p=196946; https://www.librarything.com/work/12490900; https://beta.theglobeandmail.com/arts/books-and-media/419-by-will-ferguson/article4223582/"),
    b.S("timebeing-s1", "tale-for-the-time-being", "ca-whaletown", "Ruth's chapters", "露丝的各章",
        "Ruth, a novelist who has moved from Manhattan to Cortes Island to be with her husband Oliver, an environmental artist, and cannot write there, finds a Hello Kitty lunchbox washed up on the beach, perhaps debris from the 2011 tsunami in Japan. Inside is the diary of Nao, a sixteen-year-old girl in Tokyo, uprooted from California, bullied at school, with a father in despair, who means to record the life of her great-grandmother Jiko, a Buddhist nun over a hundred years old, before she ends her own. Ruth is drawn into the diary and tries to find out what became of Nao, until the two worlds meet in a curious way.",
        "露丝是一位小说家，为了和丈夫、环境艺术家奥利弗在一起，从曼哈顿搬到科尔特斯岛，却在岛上写不出东西。她在海滩上捡到一个冲上岸的 Hello Kitty 饭盒，也许是 2011 年日本海啸的漂流物。饭盒里是娜奥的日记：一个十六岁的东京女孩，从加州被连根拔起，在学校受欺负，父亲陷在绝望里；她打算在结束自己生命之前，写下曾祖母慈子的一生，那是一位一百多岁的佛教尼姑。露丝被日记吸引，想查出娜奥后来怎样了，直到两个世界以一种奇妙的方式交汇。",
        ["Cortes Island"], ["科尔特斯岛"],
        "https://en.wikipedia.org/wiki/A_Tale_for_the_Time_Being; https://www.pressreader.com/canada/national-post-national-edition/20130323/282626030131101; https://www.avocadodiaries.com/2021/05/a-tale-for-time-being-by-ruth-ozeki.html; https://en.wikipedia.org/wiki/Whaletown"),
    b.S("monkeybeach-s1", "monkey-beach", "ca-kitamaat", "Throughout", "全书",
        "The Coast Guard tells the Hill family that Jimmy, the younger son, a former champion swimmer, and his skipper have been reported missing at sea with their fishing boat. While the family waits in Kitamaat, the Haisla village on the Douglas Channel, twenty-year-old Lisamarie, who has seen spirits since childhood, remembers growing up there: her grandmother Ma-ma-oo, keeper of the old ways, and her bond with Jimmy. Then she takes her speedboat alone down the Douglas Channel toward Monkey Beach, the shore famed for b'gwus, sasquatch, near where Jimmy was last seen, and where the spirit world calls her from among the trees.",
        "海岸警卫队告诉希尔一家：小儿子吉米，一个曾经的游泳冠军，和他的船长连同渔船一起在海上失踪了。全家在道格拉斯水道边的海斯拉村子基塔马特等消息，二十岁、从小就看得见鬼魂的丽萨玛丽回想起在这里长大的日子：守着老规矩的祖母玛-玛-乌，还有她和吉米之间的情分。随后她独自开着快艇顺道格拉斯水道而下，驶向猴子海滩：那片以“布格乌斯”也就是大脚怪闻名的海岸，吉米最后就是在那一带被人看见的，树林里的灵界也在那里呼唤她。",
        ["Kitamaat", "Douglas Channel"], ["基塔马特", "道格拉斯水道"],
        "https://en.wikipedia.org/wiki/Monkey_Beach; https://books.apple.com/us/book/id906181898; https://www.litcharts.com/lit/monkey-beach/summary; https://goodreads.com/book/show/292706.Monkey_Beach; https://www.straight.com/node/25576"),
    b.S("obasan-s1", "obasan", "ca-slocan", "Throughout", "全书",
        "1972: Naomi Nakane, a thirty-six-year-old schoolteacher in Alberta, goes back to Granton when her uncle dies, to stay with her widowed aunt, Obasan, who meets every grief with silence. A parcel of letters and journals from her other aunt, the outspoken activist Emily, brings back what Naomi lived through as a child in the war: her mother's departure for Japan, the family's removal from Vancouver, and the years in the ghost town of Slocan, living in a shack among other uprooted Japanese Canadians, before they were moved on again to an uninsulated hut on a sugar-beet farm on the prairie. At last Naomi learns what happened to her mother in Nagasaki.",
        "1972 年，阿尔伯塔三十六岁的教师中根娜奥米在姨父去世后回到格兰顿，陪伴守寡的姨妈。姨妈面对一切悲伤都只是沉默。另一位姨妈、敢说敢言的活动家艾米莉寄来一包信件和日记，把娜奥米带回了她童年经历的那场战争：母亲去了日本，一家人被赶出温哥华，在鬼镇斯洛坎和其他被连根拔起的日裔加拿大人一起住在棚屋里过了几年，又被转到草原上一座甜菜农场，住进不挡风寒的小屋。最后，娜奥米终于知道了母亲在长崎的遭遇。",
        ["Slocan"], ["斯洛坎"],
        "https://en.wikipedia.org/wiki/Obasan; https://www.kirkusreviews.com/book-reviews/joy-kogawa-2/obasan/; https://www.cmreviews.ca/cm/vol21/no29/obasan.html; https://www.encyclopedia.com/arts/educational-magazines/obasan; https://www.ebsco.com/research-starters/literature-and-writing/obasan-analysis-setting; https://assets.litcharts.com/lit/obasan/summary"),
    b.S("jadepeony-s1", "the-jade-peony", "ca-vancouver-chinatown", "Throughout", "全书",
        "Three children of the Chen family tell in turn of growing up in Vancouver's Chinatown in the 1930s and 1940s: Jook-Liang, the only sister, who dreams of being Shirley Temple and makes a friend of the elderly Wong Suk; Jung-Sum, the middle brother; and Sekky, the youngest. Over them all stands their grandmother Poh-Poh, the Old One, who keeps the old ways of China alive in a family that is learning to be Canadian. The war with Japan and the bombing of Pearl Harbor bring suspicion of their Japanese neighbours, and after Poh-Poh dies the children must work out for themselves how much of the old world to keep.",
        "陈家三个孩子轮流讲述他们二十世纪三四十年代在温哥华唐人街长大的经历：唯一的姐妹莲莲，梦想成为秀兰·邓波儿，和年老的黄叔交了朋友；哥哥崇三；最小的弟弟石龙。站在他们所有人身后的是祖母“婆婆”，在一个正学着做加拿大人的家里守着中国的老规矩。与日本的战争和珍珠港事件，让人们对日本邻居起了猜疑；婆婆去世后，孩子们得自己想清楚，旧世界的东西要留下多少。",
        ["Chinatown", "Vancouver"], ["唐人街", "温哥华"],
        "https://en.wikipedia.org/wiki/The_Jade_Peony"),
    b.S("outlander-s1", "the-outlander-adamson", "ca-frank-slide", "Throughout, and the last third", "全书，尤其是最后三分之一",
        "1903. Mary Boulton, nineteen, has just become a widow by her own hand, and runs west across the wilderness with bloodhounds and her husband's two vengeful brothers on her trail. Half-mad with fear and hunger, she meets a series of outsiders on her way into the Rockies, among them the reclusive mountain man known as the Ridgerunner, with whom she shares a brief romance. She comes at last to Frank, Alberta, in the Crowsnest Pass, and soon after the slide brings down Turtle Mountain on the town, her pursuers catch up with her.",
        "1903 年。十九岁的玛丽·博尔顿刚刚亲手让自己成了寡妇，她向西穿越荒野逃亡，身后是猎犬，还有她丈夫那两个一心复仇的兄弟。又怕又饿、几近癫狂的她，在进入落基山的路上遇见了一个又一个化外之人，其中有人称“山脊游侠”的孤僻山民，和她有过一段短暂的恋情。最后她来到克罗斯内斯特山口的阿尔伯塔小镇弗兰克；海龟山崩塌压向小镇之后不久，追她的人赶了上来。",
        ["Frank", "Crowsnest Pass"], ["弗兰克", "克罗斯内斯特山口"],
        "https://quillandquire.com/review/the-outlander/; https://www.bookpage.com/reviews/5710-gil-adamson-no-country-for-young-widows-fiction/; https://bookbrowse.com/reviews/index.cfm/book_number/2120; https://thecanadianencyclopedia.ca/en/article/gillian-gil-adamson; https://www.everand.com/book/163650310/The-Outlander-A-Novel; https://houseofanansi.com/collections/all/products/the-outlander"),
    b.S("stoneangel-s1", "the-stone-angel", "ca-neepawa", "Throughout", "全书",
        "Hagar Shipley, ninety, proud and difficult, fights her son Marvin and his wife Doris, who want to put her in a nursing home, and as she resists, her life comes back to her. She grew up in Manawaka and married Bram Shipley against her father's will, favoured her younger son John and left her husband taking John with her, and could not weep when John died. Near the end she runs away alone into the woods, where a chance meeting with another wanderer at last breaks open her buried grief, and she tells Marvin he was the better son.",
        "九十岁的哈格尔·希普利骄傲又难缠，她的儿子马文和儿媳多丽丝想把她送进养老院，她拼命抗拒，一生也在抗拒中回到她眼前。她在马纳瓦卡长大，违背父亲的意愿嫁给了布拉姆·希普利，偏爱小儿子约翰，带着约翰离开了丈夫，约翰死时却哭不出来。临终前，她独自逃进树林，和另一个流浪者的偶然相遇终于让她埋了一辈子的悲伤决堤；她告诉马文，他才是那个更好的儿子。",
        ["Manawaka"], ["马纳瓦卡"],
        "https://en.wikipedia.org/wiki/The_Stone_Angel; https://en.wikipedia.org/wiki/Neepawa"),
    b.S("bigbear-s1", "temptations-of-big-bear", "ca-frog-lake", "Part Four, “Frog Lake, April 1 and 2, 1885”, and throughout", "第四部《弗罗格湖，1885 年 4 月 1 日和 2 日》，及全书",
        "The Plains Cree chief Big Bear, alone among the great chiefs, refuses in 1876 to sign Treaty 6 and choose a reserve, holding out for a better treaty as the buffalo vanish and his people starve. Wiebe builds the novel from many voices, Cree, missionary, captive and official, around the silence of the history books. In the spring of 1885, as the North-West Rebellion breaks out, Big Bear's war chief Wandering Spirit leads the young men in killing nine whites at Frog Lake; the band flees, Big Bear gives himself up and is tried, and the book ends with his death in January 1888. It won the Governor General's Award in 1973.",
        "1876 年，大平原克里族首领大熊是诸位大首领中唯一拒绝签署第六号条约、拒绝选定保留地的人；野牛一天天消失，族人在挨饿，他仍坚持要一份更好的条约。维贝用许多声音来写这部小说，克里人、传教士、俘虏和官员，围着史书的沉默一层层铺开。1885 年春，西北叛乱爆发，大熊的战争首领游魂带着年轻人在弗罗格湖杀死了九个白人；部落逃散，大熊投降并受审，全书结束于他 1888 年 1 月的死。此书获 1973 年总督奖。",
        ["Frog Lake"], ["弗罗格湖"],
        "https://penguinrandomhouse.ca/books/190292/the-temptations-of-big-bear-by-rudy-wiebe; https://iaia.ecampus.com/temptations-big-bear-revised-wiebe-rudy/bk/9780771034541; https://blackwells.co.uk/bookshop/product/9780676972191; https://cbra.library.utoronto.ca/items/show/1427; https://en.wikipedia.org/wiki/Frog_Lake_Massacre; https://en.wikipedia.org/wiki/Big_Bear"),
]

EDITS = [('book_ids: ["the-diviners"], note_en: "The brick house where Margaret Laurence lived',
          'book_ids: ["the-diviners", "the-stone-angel"], note_en: "The brick house where Margaret Laurence lived')]
def edit_notes(path):
    s = open(path, encoding="utf-8").read()
    for a, c in EDITS:
        assert s.count(a) == 1, a
        s = s.replace(a, c)
    open(path + ".new", "w", encoding="utf-8").write(s); os.replace(path + ".new", path)

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert not {l["id"] for l in lines} & all_lines
if __name__ == "__main__":
    note = "11-28 Canada rule-v2 re-check, batch 5: the West (add_ca_v2_1128_5.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    edit_notes(b.data("places.js"))
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
