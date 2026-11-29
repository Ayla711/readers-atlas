"""11-29: United States, rule-v2 re-check (tools/selection/us.md), batch 7: Illinois, Wisconsin, Iowa and Minnesota.
New books:
- The Jungle (Upton Sinclair, 1906, public domain): the Union Stock Yard Gate, Chicago; the guide's tour of the packing
  houses in Chapter 3, verbatim from English Wikisource ("The Jungle/Chapter 3"); the page keeps the printed line breaks,
  which are joined here with spaces (the passage has no word broken across lines);
- Main Street (Sinclair Lewis, 1920, public domain in the US): Sauk Centre, the model for Gopher Prairie; the novel's
  foreword, verbatim from English Wikisource ("Main Street (Lewis)", the 1920 Harcourt printing);
- So Long, See You Tomorrow (William Maxwell): Lincoln, Illinois, where it is set; scene note;
- Gilead (Marilynne Robinson): Tabor, Iowa, the model for Gilead; scene note;
- Evicted (Matthew Desmond): Milwaukee; scene note.
Books already in the app that had no line, now given one (user 11-28: the house-only books on an A list get their story place
and a passage), scene notes at the existing places:
- Native Son (Richard Wright) at Bronzeville; The Adventures of Augie March (Saul Bellow) at Humboldt Park.
Coordinates: coords/add_us_v2_1129_7.json.
Usage: python3 -I tools/content/batches/add_us_v2_1129_7.py <app_dir> tools/content/batches/coords/add_us_v2_1129_7.json <wikisource_dir>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
import wikisource as ws

APP, CO, WS = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
DATE = "2026-11-29"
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

def BK(id, title, zh, author, author_zh, year, aliases, **kw):
    d = dict(id=id, title=title, title_zh=zh, title_orig=title, author=author, author_zh=author_zh, year=year, orig_lang="en",
             public_domain=False, source_url=None, author_orig=author, aliases=aliases)
    d.update(kw); return d

def part(title, start, end, join_lines=False):
    """from `start` to the end of `end`; inside one line of the page, or, with join_lines, across the printed line
    breaks of a page that keeps them (joined with spaces; a word broken across lines is refused)"""
    t = ws.text(WS, title)
    i = t.find(start); assert i >= 0, (title, start)
    assert t.find(start, i + 1) < 0, (title, start, "not unique")
    j = t.find(end, i); assert j >= 0, (title, start, end)
    s = t[i:j + len(end)]
    if join_lines:
        assert "-\n" not in s and "\n\n" not in s, (title, start)
        s = s.replace("\n", " ")
    assert "\n" not in s and "  " not in s and "\xa0" not in s and "[" not in s and "&#" not in s, (title, start)
    return s

JG = "The Jungle/Chapter 3"
MS = "Main Street (Lewis)"

books = [
    BK("the-jungle", "The Jungle", "屠场", "Upton Sinclair", "厄普顿·辛克莱", "1906",
       ["The Jungle", "Jurgis Rudkus", "Ona Lukoszaite", "Packingtown", "Union Stock Yards", "Sinclair"],
       public_domain=True, source_url="https://en.wikisource.org/wiki/The_Jungle"),
    BK("main-street", "Main Street", "大街", "Sinclair Lewis", "辛克莱·刘易斯", "1920",
       ["Main Street", "Carol Kennicott", "Carol Milford", "Will Kennicott", "Gopher Prairie", "Lewis"],
       public_domain=True, source_url="https://en.wikisource.org/wiki/Main_Street_(Lewis)"),
    BK("so-long-see-you-tomorrow", "So Long, See You Tomorrow", "再见，明天见", "William Maxwell", "威廉·麦克斯韦尔", "1980",
       ["So Long, See You Tomorrow", "Cletus Smith", "Clarence Smith", "Lloyd Wilson", "Lincoln, Illinois", "Maxwell"]),
    BK("gilead-robinson", "Gilead", "基列家书", "Marilynne Robinson", "玛丽莲·罗宾逊", "2004",
       ["Gilead", "John Ames", "Jack Boughton", "Gilead, Iowa", "Robinson"]),
    BK("evicted-desmond", "Evicted: Poverty and Profit in the American City", "扫地出门：美国城市的贫穷与暴利", "Matthew Desmond", "马修·德斯蒙德", "2016",
       ["Evicted", "Arleen", "Sherrena", "Tobin", "Milwaukee", "Desmond"]),
]

places = [
    b.ORIG("us-stock-yard-gate", "Union Stock Yard Gate, Chicago", "芝加哥 · 联合牲畜场大门", *C("us-stock-yard-gate"),
        "The limestone gate of about 1875, designed by Burnham and Root, on Exchange Avenue at Peoria Street: once the main eastern entrance to the Union Stock Yards and now almost all that is left of them. The yards, opened on Christmas Day 1865 and closed in 1971, were the centre of Chicago's meatpacking. Around them lay Packingtown and the Back of the Yards, where Upton Sinclair's The Jungle (1906) follows the Lithuanian immigrant Jurgis Rudkus. The gate became a National Historic Landmark in 1981",
        "埃克斯坦奇大道和皮奥里亚街路口的一座石灰石大门，约 1875 年由伯纳姆与鲁特设计，当年是联合牲畜场东面的正门，如今几乎是牲畜场留下的唯一遗迹。牲畜场 1865 年圣诞节开张，1971 年关闭，是芝加哥肉类加工业的中心。四周就是“包装城”和“牲畜场后街”，厄普顿·辛克莱的《屠场》（1906）写的就是立陶宛移民尤吉斯·鲁德库斯在这里的遭遇。大门 1981 年被定为国家历史地标"),
    b.ORIG("us-lincoln-il", "Lincoln, Illinois", "伊利诺伊 · 林肯", *C("us-lincoln-il"),
        "The county seat of Logan County in central Illinois and William Maxwell's home town. So Long, See You Tomorrow (1980) is set here: fifty years on, its narrator tells of a murder in the early 1920s that grew out of the dealings between two neighbouring farm families, and of how he failed his school friend Cletus, the murderer's son",
        "伊利诺伊州中部洛根县的县城，也是威廉·麦克斯韦尔的家乡。《再见，明天见》（1980）就发生在这里：五十年后，叙述者讲起二十年代初两户相邻的农家之间结下纠葛、最后酿成的一桩命案，也讲起自己怎样辜负了凶手的儿子、他的同学克莱特斯"),
    b.PROTO("us-sauk-centre", "Sauk Centre, Minnesota", "明尼苏达 · 索克森特", *C("us-sauk-centre"),
        "The prairie town in central Minnesota where Sinclair Lewis grew up, living in his boyhood home, now a museum, from 1889 until he left for school in the East in 1902. Main Street (1920) was inspired by the town as Lewis saw it from that house; it became Gopher Prairie, and townspeople who recognised themselves in it were offended. The town's high-school teams have long been called the Main Streeters",
        "明尼苏达州中部的草原小镇。辛克莱·刘易斯在这里长大，1889 年起住在如今已成为博物馆的少年故居，直到 1902 年去东部上学。《大街》（1920）写的就是他从这座房子里看到的小镇，它在书里成了“地鼠草原镇”，认出了自己的镇民都很恼火。镇上高中的球队很早就被叫作“大街队”"),
    b.PROTO("us-tabor-iowa", "Tabor, Iowa", "艾奥瓦 · 塔博尔", *C("us-tabor-iowa"),
        "A small town in the southwest corner of Iowa that played an important part in the abolition movement: rifles for the free-state fighters in Kansas were stored in the barn of the Reverend John Todd, a conductor on the Underground Railroad, and John Brown spent the winter of 1857–58 here training men for his raid on Harpers Ferry. Marilynne Robinson based the town of Gilead (2004) on Tabor, and the narrator's grandfather loosely on Todd; the photo shows Todd's house",
        "艾奥瓦州西南角的一个小镇，在废奴运动中举足轻重：“地下铁路”的引路人约翰·托德牧师在自家谷仓里藏过运给堪萨斯自由州战士的步枪，约翰·布朗 1857 到 1858 年冬天在这里练兵，准备袭击哈珀斯费里。玛丽莲·罗宾逊《基列家书》（2004）里的基列镇就是照塔博尔写的，叙述者的祖父也大致以托德为原型；照片拍的就是托德的故居"),
    b.ORIG("us-milwaukee", "Milwaukee, Wisconsin", "威斯康星 · 密尔沃基", *C("us-milwaukee"),
        "The city where the sociologist Matthew Desmond spent a year of fieldwork during and after the 2008 financial crisis, following eight families in its poorest neighbourhoods as they struggled to pay rent to their landlords. He chose Milwaukee because he felt it captures a broad national experience. Evicted (2016) won the Pulitzer Prize for General Nonfiction",
        "社会学家马修·德斯蒙德在 2008 年金融危机期间和之后，在这座城市做了一年田野调查，跟着最穷街区里的八户人家，看他们怎样挣扎着付房租。他选密尔沃基，是觉得这座城能代表全国普遍的处境。《扫地出门》（2016）获得了普利策非虚构类奖"),
]

lines = [
    dict(id="jungle-q1", book_id="the-jungle", place_ids=["us-stock-yard-gate"], location="Chapter III", location_zh="第三章",
         text_en=part(JG, "\"They don't waste anything here,\" said the guide,", "you will\nfind there.", join_lines=True),
         highlight_en=["Packingtown", "except the squeal"],
         text_zh="“这里什么也不浪费，”向导说，接着笑着加了一句俏皮话，他乐得让这几位没见过世面的朋友以为是他自己想出来的：“猪身上除了叫声，什么都用上了。”布朗公司办公楼前长着一小片草地，你会知道，这是“包装城”里唯一的一点绿色；同样，这个关于猪和猪叫的笑话，所有向导吃饭的老本，也是你在那里能找到的唯一一点幽默。",
         highlight_zh=["包装城", "除了叫声"], translation="original", status="draft", checked=f"English Wikisource, {JG}, {DATE}"),
    dict(id="mainstreet-q1", book_id="main-street", place_ids=["us-sauk-centre"], location="Foreword", location_zh="卷首语",
         text_en="\n".join([
             part(MS, "This is America—a town of a few thousand,", "little groves."),
             part(MS, "The town is, in our tale, called", "in the Carolina hills.")]),
         highlight_en=["Gopher Prairie", "Main Street"],
         text_zh="这就是美国——一个几千人的小镇，四周是麦田、玉米地、牧场和小树林。\n在我们的故事里，这个小镇叫“明尼苏达州地鼠草原镇”。但它的大街，是天下所有大街的延续。这个故事放在俄亥俄或蒙大拿，放在堪萨斯、肯塔基或伊利诺伊，都会一样；放在纽约州北部或卡罗来纳的山里讲，也不会有多大不同。",
         highlight_zh=["地鼠草原镇", "大街"], translation="original", status="draft", checked=f"English Wikisource, {MS}, {DATE}"),
    b.S("solong-s1", "so-long-see-you-tomorrow", "us-lincoln-il", "Throughout", "全书",
        "Lincoln, Illinois, in the early 1920s. Fifty years later, an elderly narrator who grew up in the town looks back on a murder that happened there. Two neighbouring farm families, the Smiths and the Wilsons, were bound by friendship until an affair between Clarence Smith's wife and Lloyd Wilson broke them apart; it ended with Clarence killing Lloyd and then himself. The narrator, still grieving for his mother, who had died in the epidemic of 1918, had befriended Clarence's son Cletus, and he is haunted by the moment, years afterwards, when he passed Cletus in the corridor of their Chicago high school and said nothing. Based on real events, the novel has been called autobiographical metafiction. It won the William Dean Howells Medal and the National Book Award.",
        "二十年代初的伊利诺伊州林肯镇。五十年后，一位在这里长大的老人回想当年发生在这里的一桩命案。史密斯和威尔逊两户相邻的农家本来交情很好，直到克拉伦斯·史密斯的妻子和劳埃德·威尔逊有了私情，两家就此决裂；最后克拉伦斯杀了劳埃德，又自杀了。叙述者那时还沉浸在母亲 1918 年死于流行病的悲痛里，和克拉伦斯的儿子克莱特斯成了朋友；多年以后在芝加哥的高中走廊里遇见克莱特斯，他却一句话也没说，这一刻让他一辈子耿耿于怀。小说取材于真实事件，被称作“自传式的元小说”，获得了威廉·迪恩·豪威尔斯奖章和美国国家图书奖。",
        ["Lincoln, Illinois"], ["林肯镇"],
        "https://en.wikipedia.org/wiki/So_Long,_See_You_Tomorrow_(novel); https://www.kirkusreviews.com/book-reviews/william-maxwell/so-long-see-you-tomorrow/; https://www.penguinrandomhouse.com/books/109517/so-long-see-you-tomorrow-by-william-maxwell-with-an-introduction-by-ann-patchett/teachers-guide/; https://www.supersummary.com/so-long-see-you-tomorrow/chapters-3-4-summary"),
    b.S("gilead-s1", "gilead-robinson", "us-tabor-iowa", "Throughout", "全书",
        "Gilead, Iowa, 1956. The Reverend John Ames, a Congregationalist minister of seventy-six with a failing heart, writes a long letter to his seven-year-old son, who will have few memories of him. He tells of his grandfather, an abolitionist preacher who fought in the Civil War, and his father, a pacifist preacher disillusioned by violence; of his congregation and his old friend Boughton, the Presbyterian minister; and of his unease when Boughton's prodigal son Jack comes back to town. In the end Ames comes to see Jack's suffering and gives him his blessing before he leaves. Robinson based Gilead on Tabor, Iowa, and the grandfather loosely on the abolitionist minister John Todd. The novel won the Pulitzer Prize in 2005.",
        "1956 年，艾奥瓦州基列镇。七十六岁的公理会牧师约翰·埃姆斯心脏不好，自知时日无多，给七岁的儿子写一封长信，因为儿子将来不会记得多少关于他的事。他写他的祖父，一个参加过南北战争的废奴派牧师；写他的父亲，一个对暴力心灰意冷的和平主义牧师；写他的会众和老朋友、长老会牧师鲍顿；也写鲍顿的浪子杰克回到镇上时他心里的不安。最后，埃姆斯终于看见了杰克的痛苦，在他离开前为他祝福。罗宾逊照艾奥瓦的塔博尔写出了基列镇，祖父则大致以废奴派牧师约翰·托德为原型。小说获得了 2005 年普利策小说奖。",
        ["Gilead, Iowa"], ["基列镇"],
        "https://en.wikipedia.org/wiki/Gilead_(novel); https://en.wikipedia.org/wiki/Tabor,_Iowa"),
    b.S("evicted-s1", "evicted-desmond", "us-milwaukee", "Throughout", "全书",
        "Milwaukee during and after the 2008 financial crisis. Through a year of fieldwork the sociologist Matthew Desmond follows eight families in the city's poorest areas, all struggling to pay rents that swallow most of their meagre income, many of them facing eviction: Arleen, a Black single mother hunting for somewhere to live; Lamar, a Black man who has lost both legs and is in debt while looking after a group of boys; Scott, a white nurse addicted to heroin, renting in a trailer park. Around them are their two landlords, Sherrena and Tobin. Desmond argues that eviction is a cause, not just a condition, of poverty, and calls for a universal housing voucher. The book won the Pulitzer Prize for General Nonfiction in 2017.",
        "2008 年金融危机期间和之后的密尔沃基。社会学家马修·德斯蒙德用一年田野调查，跟着这座城市最穷地段的八户人家：房租吞掉了他们微薄收入的大半，很多人面临被赶出家门。阿琳是黑人单亲妈妈，到处找地方住；拉马尔是失去了双腿的黑人，背着债还照看着一群男孩；斯科特是染上海洛因毒瘾的白人护士，租住在一个拖车公园里。围绕着他们的是两个房东，舍雷娜和托宾。德斯蒙德认为，驱逐不只是贫穷的处境，更是贫穷的成因，并主张实行面向所有人的住房券。这本书获得了 2017 年普利策非虚构类奖。",
        ["Milwaukee"], ["密尔沃基"],
        "https://en.wikipedia.org/wiki/Evicted:_Poverty_and_Profit_in_the_American_City"),
    b.S("nativeson-s1", "native-son", "us-bronzeville", "Books One to Three", "第一至三部",
        "Chicago's South Side in the 1930s. Bigger Thomas, twenty, lives in one rat-infested room with his mother, brother and sister, and feels that every time he thinks of white people something terrible will happen to him. He takes a job as chauffeur to the wealthy Daltons. One night he drives their daughter Mary and her Communist boyfriend Jan around the city; when he helps the drunken Mary to her room and her blind mother comes in, Bigger, afraid of being found there, smothers her with a pillow, then burns her body in the furnace. He flees with his girlfriend Bessie and kills her too, and after a chase over the rooftops the police catch him. At his trial his lawyer Boris Max argues that Bigger is the product of a society that told him from birth who he was supposed to be; Bigger is sentenced to death.",
        "三十年代芝加哥的南区。二十岁的比格·托马斯和母亲、弟弟、妹妹挤在一间爬满老鼠的屋子里，他觉得，每次一想到白人，就会有可怕的事落到自己头上。他到富有的道尔顿家当司机。一天夜里，他开车载着道尔顿家的女儿玛丽和她的共产党男友简在城里兜风；他扶喝醉的玛丽回房间时，她失明的母亲走了进来，比格怕被人发现自己在那里，用枕头捂死了玛丽，又把尸体塞进锅炉烧掉。他带着女友贝茜逃走，又杀了她，最后在屋顶上的一场追逐之后被警察抓住。审判时，他的律师鲍里斯·马克斯说，比格是这个社会的产物，这个社会从他一出生就告诉他，他该是什么样的人；比格被判了死刑。",
        ["South Side"], ["南区"],
        "https://en.wikipedia.org/wiki/Native_Son"),
    b.S("augie-s1", "augie-march", "us-humboldt-park", "Throughout", "全书",
        "Augie March, his brother Simon and their mentally disabled brother George grow up fatherless in the rough parts of Chicago, raised by their mother, who is losing her sight, and a tyrannical old boarder they call Grandma. Augie drifts from one situation to the next, partly by choice and partly by chance: assistant to the slightly corrupt Einhorn, helper in a dog-training parlour and at his brother's coal yard, book thief, organiser for the CIO, nearly adopted by the rich Renlings. He runs off to Mexico with the wild Thea, who wants to hunt lizards with an eagle, comes back to Chicago, joins the merchant navy in the war and marries Stella. The novel won the National Book Award in 1954.",
        "奥吉·马奇、哥哥西蒙和智力有缺陷的弟弟乔治没有父亲，在芝加哥的穷街区长大，带大他们的是视力越来越差的母亲，和一个专横的老房客，他们叫她“奶奶”。奥吉从一种境遇漂到另一种境遇，一半出于自己的选择，一半出于偶然：给有点不干不净的艾因霍恩当助手，在训狗店和哥哥的煤场干活，偷书，替产业工会联合会组织工人，差点被富有的伦林夫妇收养。他跟着野性十足、想用老鹰捉蜥蜴的西娅跑到墨西哥，又回到芝加哥，战时加入商船队，娶了斯特拉。小说获得了 1954 年美国国家图书奖。",
        ["Chicago"], ["芝加哥"],
        "https://en.wikipedia.org/wiki/The_Adventures_of_Augie_March"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books and {"native-son", "augie-march"} <= all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert {"us-bronzeville", "us-humboldt-park"} <= all_places
assert not {l["id"] for l in lines} & all_lines
for l in lines:
    for h in l["highlight_en"]: assert h in l["text_en"], (l["id"], h)
    for h in l.get("highlight_zh", []): assert h in l["text_zh"], (l["id"], h)
if __name__ == "__main__":
    note = "11-29 US rule-v2 re-check, batch 7: Illinois, Wisconsin, Iowa and Minnesota (add_us_v2_1129_7.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
