"""11-28: United States, rule-v2 re-check (tools/selection/us.md), batch 6: Georgia, Florida and Virginia.
New books (in copyright, scene notes, no quotation):
- The Heart Is a Lonely Hunter (Carson McCullers): Columbus, Georgia; the novel never names its mill town, which is based on
  McCullers's home town (EBSCO; Oprah's Book Club; McCullers's own notes, per Charlotte Magazine);
- Deliverance (James Dickey): Carters Lake, the dammed Coosawattee River, which en.wikipedia ("Coosawattee River", "Carters
  Lake", "Deliverance" (film)) gives as the model for the Cahulawassee; the "Chattooga River" article names the Chattooga,
  where the film was shot, and the place note says so;
- The Yearling (Marjorie Kinnan Rawlings): the Big Scrub in the Ocala National Forest, where the novel is set; coordinates are
  those of the forest, as the Big Scrub has none of its own;
- The Confessions of Nat Turner (William Styron): Courtland, Virginia, the town of Jerusalem in 1831.
Books already in the app that had no line, now given one (user 11-28: the house-only books on an A list get their story place
and a passage):
- The Souls of Black Folk (W. E. B. Du Bois, 1903): Chapter V, "Of the Wings of Atalanta", the night over Atlanta and Stone Hall,
  verbatim from English Wikisource ("The Souls of Black Folk/Chapter 5", the first edition), at the existing Fountain Hall
  (Stone Hall) place;
- The Red Badge of Courage (Stephen Crane, 1895, public domain): a scene note at the existing Chancellorsville place, as English
  Wikisource has no transcription of the text and Gutenberg cannot be reached.
Held back: Tobacco Road (Erskine Caldwell); en.wikipedia says the precise setting is unclear (near Augusta, but in an invented
county with an invented county seat).
Coordinates: coords/add_us_v2_1128_6.json.
Usage: python3 -I tools/content/batches/add_us_v2_1128_6.py <app_dir> tools/content/batches/coords/add_us_v2_1128_6.json <wikisource_dir>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
import wikisource as ws

APP, CO, WS = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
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

def part(title, start, end):
    """from `start` to the end of `end`, inside one line of the page"""
    t = ws.text(WS, title)
    i = t.find(start); assert i >= 0, (title, start)
    assert t.find(start, i + 1) < 0, (title, start, "not unique")
    j = t.find(end, i); assert j >= 0, (title, start, end)
    s = t[i:j + len(end)]
    assert "\n" not in s and "  " not in s and "\xa0" not in s and "[" not in s and "&#" not in s, (title, start)
    return s

SB = "The Souls of Black Folk/Chapter 5"

books = [
    BK("heart-lonely-hunter", "The Heart Is a Lonely Hunter", "心是孤独的猎手", "Carson McCullers", "卡森·麦卡勒斯", "1940",
       ["The Heart Is a Lonely Hunter", "John Singer", "Mick Kelly", "Biff Brannon", "Jake Blount", "Dr. Copeland", "McCullers"]),
    BK("deliverance-dickey", "Deliverance", "解救", "James Dickey", "詹姆斯·迪基", "1970",
       ["Deliverance", "Ed Gentry", "Lewis Medlock", "Bobby Trippe", "Drew Ballinger", "Cahulawassee River", "Dickey"]),
    BK("yearling", "The Yearling", "鹿苑长春", "Marjorie Kinnan Rawlings", "玛乔丽·金南·罗林斯", "1938",
       ["The Yearling", "Jody Baxter", "Penny Baxter", "Flag", "Big Scrub", "Rawlings"]),
    BK("confessions-nat-turner", "The Confessions of Nat Turner", "奈特·特纳的自白", "William Styron", "威廉·斯泰伦", "1967",
       ["The Confessions of Nat Turner", "Nat Turner", "Thomas Gray", "Jerusalem", "Southampton", "Styron"]),
]

places = [
    b.PROTO("us-columbus-ga", "Columbus, Georgia", "佐治亚 · 哥伦布", *C("us-columbus-ga"),
        "The cotton-mill city on the Chattahoochee River, founded in 1828, where Carson McCullers was born in 1917 and grew up; her childhood home now houses the Carson McCullers Center for Writers and Musicians. The Heart Is a Lonely Hunter (1940) never names its Georgia mill town, but the town is based on Columbus, and in notes for an autobiography she never finished McCullers suggested that it was set there",
        "查塔胡奇河边的纺织城，1828 年建城。卡森·麦卡勒斯 1917 年生在这里，在这里长大；她童年的家如今是卡森·麦卡勒斯作家与音乐家中心。《心是孤独的猎手》（1940）从没说出那座佐治亚纺织小城的名字，但它就是照哥伦布写的；麦卡勒斯在没写完的自传笔记里也暗示过，故事发生在这里"),
    b.PROTO("us-carters-lake", "Carters Lake (the dammed Coosawattee River), Georgia", "佐治亚 · 卡特斯湖（被拦起来的库萨沃蒂河）", *C("us-carters-lake"),
        "The reservoir in the mountains of north Georgia formed when the U.S. Army Corps of Engineers dammed the Coosawattee River in the 1970s, flooding a stretch of dangerous whitewater rapids. James Dickey used the Coosawattee as the basis for the Cahulawassee River of Deliverance (1970), the wild river four men canoe just before it is dammed. The 1972 film was shot mostly on the Chattooga River, which some sources also name as Dickey's model",
        "佐治亚北部山区的一座水库：上世纪七十年代，美国陆军工程兵团在库萨沃蒂河上筑坝，把一段险滩密布的激流淹在了水下。詹姆斯·迪基的《解救》（1970）里，四个男人赶在大坝落成前划独木舟漂流的那条野河“卡胡拉瓦西河”，就是以库萨沃蒂河为蓝本的。1972 年的电影主要在查图加河上拍摄，也有资料说迪基写的是查图加河"),
    b.ORIG("us-big-scrub", "The Big Scrub, Ocala National Forest, Florida", "佛罗里达 · 奥卡拉国家森林“大灌丛”", *C("us-big-scrub"),
        "A wild tract of Florida scrub some forty miles long, now mostly within the Ocala National Forest. Marjorie Kinnan Rawlings, who lived a few miles to the north at Cross Creek, stayed with settler families here and based The Yearling (1938) on their lives; the Baxters' farm lies in the backwoods of the Big Scrub. The homestead in the book and the film's location are now in the forest, where the Yearling Trail, near the Juniper Prairie Wilderness, passes the old home sites",
        "佛罗里达一片长约四十英里的荒野灌木林，如今大半在奥卡拉国家森林里。住在北边几英里外克罗斯溪的玛乔丽·金南·罗林斯，曾在这里的拓荒人家借住，《鹿苑长春》（1938）就取材于他们的生活；巴克斯特一家的农场就在“大灌丛”的深处。书里那户人家的宅地和电影的拍摄地如今都在森林里，杜松草原荒野附近的“鹿苑长春步道”会经过当年的屋址"),
    b.ORIG("us-courtland", "Courtland (formerly Jerusalem), Virginia", "弗吉尼亚 · 考特兰（旧称耶路撒冷）", *C("us-courtland"),
        "The county seat of Southampton County, incorporated in 1791 as the town of Jerusalem, the county's only town through the eighteenth century. In August 1831 Nat Turner's rebels set out to attack Jerusalem; the county's planters took refuge here, the militia made Vaughn's tavern its base, and Turner and others were tried and executed here. William Styron's The Confessions of Nat Turner (1967) tells the rising from Turner's point of view, as he waits in jail for his execution",
        "南安普顿县的县城，1791 年以“耶路撒冷镇”之名设镇，整个十八世纪都是县里唯一的镇子。1831 年 8 月，奈特·特纳带领起义的奴隶向耶路撒冷进发；全县的种植园主逃到这里避难，州民兵以沃恩酒馆为大本营，特纳和其他起义者后来也在这里受审、被处死。威廉·斯泰伦的《奈特·特纳的自白》（1967）从特纳的视角讲述这场起义，开篇时他正在狱中等待行刑"),
]

lines = [
    dict(id="souls-q1", book_id="souls-black-folk", place_ids=["us-fountain-hall"], location="Chapter V, Of the Wings of Atalanta", location_zh="第五章《论阿塔兰忒的翅膀》",
         text_en=part(SB, "When night falls on the City of a Hundred Hills,", "yonder comes Hippomenes!"),
         highlight_en=["City of a Hundred Hills", "Stone Hall"],
         text_zh="当夜幕降临这座百丘之城，一阵风从海上聚起，低声絮语着向西吹来。随着它的召唤，昏昏欲睡的工厂冒出的烟扑向这座强大的城市，像一块棺罩把它盖住；而那边的大学里，星星在斯通楼上闪烁。人们说，那片灰色的薄雾是阿塔兰忒的长袍，她正停在她的金苹果前。快跑，我的姑娘，快跑，希波墨涅斯追来了！",
         highlight_zh=["百丘之城", "斯通楼"], translation="original", status="draft", checked=f"English Wikisource, {SB}, {DATE}"),
    b.S("heart-s1", "heart-lonely-hunter", "us-columbus-ga", "Throughout", "全书",
        "A mill town in Georgia in the late 1930s. John Singer, a deaf engraver, has lived for years with his friend Spiros Antonapoulos, also deaf; when Antonapoulos is committed to an asylum far away, Singer takes a room in the Kellys' house. Four lonely people come to him and pour out their longings, each sure that he understands: Mick Kelly, a tomboy who loves music and dreams of a piano of her own; Jake Blount, a drunken labour agitator; Biff Brannon, the watchful owner of a diner; and Dr. Benedict Mady Copeland, an idealistic Black physician. Singer, who answers none of them, thinks only of Antonapoulos and visits him in the asylum, where his friend hardly responds. After Singer's death the four are left on their own, and Blount leaves town. McCullers based the town on her native Columbus.",
        "三十年代末佐治亚的一座纺织小城。聋人雕刻匠约翰·辛格和同样聋哑的朋友斯皮罗斯·安东纳普洛斯一起住了好些年；安东纳普洛斯被送进远方的疯人院后，辛格在凯利家租了间屋子。四个孤独的人常来找他，倾吐各自的渴望，每个人都相信他懂自己：爱音乐、梦想有一架自己钢琴的假小子米克·凯利，酗酒的工运煽动者杰克·布朗特，冷眼旁观的小饭馆老板比夫·布兰农，还有满怀理想的黑人医生本尼迪克特·梅迪·科普兰。辛格一句也不回答，心里只想着安东纳普洛斯，到疯人院去看他，朋友却几乎毫无反应。辛格死后，四个人又只剩下自己，布朗特离开了小城。麦卡勒斯照她的家乡哥伦布写出了这座小城。",
        ["mill town", "Columbus"], ["纺织小城", "哥伦布"],
        "https://en.wikipedia.org/wiki/The_Heart_Is_a_Lonely_Hunter; https://www.ebsco.com/research-starters/literature-and-writing/heart-lonely-hunter-analysis-setting; https://www.oprah.com/oprahsbookclub/novel-carsons-hometown-of-columbus-georgia; https://www.charlottemagazine.com/?p=12644"),
    b.S("deliverance-s1", "deliverance-dickey", "us-carters-lake", "Throughout", "全书",
        "Four middle-aged men from a large Georgia city, Ed Gentry, the narrator, a graphic artist; Lewis Medlock, a survivalist; Bobby Trippe and Drew Ballinger, set out on a weekend canoe trip down the Cahulawassee River in the wilderness of north Georgia, a last chance before the river is dammed for a reservoir. On the second day two armed mountain men attack Ed and Bobby in the woods; Lewis kills one with an arrow, and the four bury the body. In a gorge that evening Drew falls from his canoe and is lost, both canoes capsize and Lewis breaks his leg; Ed climbs the cliff in the dark to kill the rifleman he believes is hunting them. The survivors reach the town of Aintry with a story that hides what happened. Back in the city, Ed knows that the river, now dammed, exists only in his mind.",
        "四个来自佐治亚一座大城市的中年男人：讲述者、平面设计师埃德·金特里，热衷野外求生的刘易斯·梅德洛克，还有博比·特里普和德鲁·巴林杰，周末去佐治亚北部荒野的卡胡拉瓦西河上划独木舟，这条河就要筑坝蓄水，这是最后的机会。第二天，两个持枪的山民在林子里袭击了埃德和博比；刘易斯一箭射死了其中一个，四人把尸体埋了。当晚在一处峡谷里，德鲁从独木舟上落水失踪，两条船都翻了，刘易斯摔断了腿；埃德摸黑爬上悬崖，要去杀掉他认定正在追杀他们的那个持枪人。幸存的人到了艾因特里镇，编了一套话掩盖真相。回到城里，埃德知道，那条如今已被拦起来的河，只存在于他的心里了。",
        ["Cahulawassee River"], ["卡胡拉瓦西河"],
        "https://en.wikipedia.org/wiki/Deliverance_(novel); https://en.wikipedia.org/wiki/Coosawattee_River; https://en.wikipedia.org/wiki/Carters_Lake; https://en.wikipedia.org/wiki/Deliverance; https://en.wikipedia.org/wiki/Chattooga_River"),
    b.S("yearling-s1", "yearling", "us-big-scrub", "Throughout", "全书",
        "In the years after the Civil War, young Jody Baxter lives with his parents, Ora and Penny, on a small farm in the backwoods of the Big Scrub in Florida, and longs for a pet. His friend is Fodder-wing, the disabled youngest son of the rough Forrester clan next door. When a rattlesnake bites Penny, he shoots a doe to draw out the venom with its liver, and Jody adopts her orphaned fawn, which Fodder-wing, before he dies, had wanted to call Flag. Through flood, plague among the animals and the hunt for the old bear Slewfoot, Flag grows and becomes more destructive, until he eats the family's corn and Jody is made to shoot him. Jody runs away in a broken-down canoe, is rescued by a mail boat, and comes home to his father, who tells him he is no longer a child. The novel won the Pulitzer Prize in 1939.",
        "南北战争结束后的那些年，少年乔迪·巴克斯特和父母奥拉、彭尼住在佛罗里达“大灌丛”深处的一座小农场上，一心想要一只小动物作伴。他的朋友是隔壁粗野的福雷斯特家最小的儿子、残疾的“饲草翅”。父亲被响尾蛇咬了，开枪打死一头母鹿，用它的肝吸出蛇毒，乔迪便收养了失去母亲的小鹿；“饲草翅”生前说过，要给鹿起名叫“旗儿”。洪水、牲畜瘟疫、追猎老熊“歪脚”接连而来，旗儿慢慢长大，也越来越能闯祸，直到它吃光了家里的玉米，乔迪不得不亲手开枪打死它。乔迪划着一条破独木舟出走，被邮船救起，回到家，父亲对他说，他已经不再是个孩子了。小说获得了 1939 年普利策奖。",
        ["Big Scrub"], ["大灌丛"],
        "https://en.wikipedia.org/wiki/The_Yearling; https://en.wikipedia.org/wiki/Ocala_National_Forest"),
    b.S("natturner-s1", "confessions-nat-turner", "us-courtland", "Throughout", "全书",
        "November 1831. Nat Turner, an enslaved preacher, sits in a Virginia jail awaiting execution for leading a rebellion that left dozens of white people dead, along with many of his own closest friends. The lawyer Thomas Gray urges him to confess, and Nat looks back on his life in flashbacks: a first master who taught him to read and promised him freedom, then sale after sale to cruel owners, years as a skilled carpenter and preacher under the farmer Travis, visions in the woods that convince him he must lead a holy war, and his uneasy friendship with Margaret Whitehead, a slaveholding widow's daughter who opposes slavery. In late August 1831 the rising begins, aimed at the town of Jerusalem, and goes wrong almost at once. Styron drew on Gray's 1831 pamphlet of Turner's confessions, but does not always follow the record; the novel won the Pulitzer Prize in 1968 and was sharply criticised by many Black readers and writers.",
        "1831 年 11 月，身为奴隶的传道人奈特·特纳关在弗吉尼亚的监狱里等待行刑：他领导的起义杀死了几十个白人，也让他许多最亲近的朋友丧了命。律师托马斯·格雷劝他“招供”，奈特在一段段回忆里回顾自己的一生：第一个主人教他读书写字，还许诺给他自由，他却一再被转卖给残暴的主人；后来在农场主特拉维斯手下做了多年木匠和传道人；在树林里看到的异象让他确信，自己要领导一场圣战；他和蓄奴寡妇的女儿、反对奴隶制的玛格丽特·怀特黑德之间，有一段令他不安的友情。1831 年 8 月底，起义爆发，目标是耶路撒冷镇，却几乎一开始就乱了套。斯泰伦依据的是格雷 1831 年出版的特纳供词小册子，但并不总是忠于史实；小说获得 1968 年普利策奖，也受到许多黑人读者和作家的尖锐批评。",
        ["Jerusalem"], ["耶路撒冷"],
        "https://en.wikipedia.org/wiki/The_Confessions_of_Nat_Turner; https://en.wikipedia.org/wiki/Courtland,_Virginia"),
    b.S("redbadge-s1", "red-badge", "us-chancellorsville", "Throughout", "全书",
        "On a cold day a regiment of Union recruits, the fictional 304th New York, waits for battle beside a river. Private Henry Fleming, a teenager who enlisted against his mother's wishes with romantic ideas of war, wonders whether he will stand or run. In the first fight the regiment holds, but when the enemy charges again Henry flees. In the woods he comes upon a decaying corpse, falls in with a column of wounded men and watches his friend Jim Conklin die of a wound in the side; then a panicked soldier clubs him on the head with a rifle. Back with his regiment, his comrades take the gash for a bullet wound, his red badge of courage. In the fighting that follows he becomes the regiment's flag-bearer and leads a charge. Crane, born after the war, is believed to have based the unnamed battle on Chancellorsville.",
        "一个寒冷的日子，一团北军新兵，即虚构的纽约第 304 步兵团，在一条河边等待开战。十几岁的二等兵亨利·弗莱明不顾母亲反对、怀着对战争的浪漫想象参了军，他担心自己到时候是坚守还是逃跑。第一仗团里守住了阵地，可敌人再次冲锋时，亨利跑了。他在树林里撞见一具腐烂的尸体，又混进一队伤兵，眼看着朋友吉姆·康克林肋部中弹死去；接着一个惊慌的士兵用枪托砸破了他的头。回到团里，战友们以为那道伤口是子弹擦伤的，那就是他的“红色英勇勋章”。在接下来的战斗里，他当上了团里的旗手，带头冲锋。克莱恩生于战后，一般认为书中那场没有名字的战役写的就是钱斯勒斯维尔战役。",
        ["Chancellorsville"], ["钱斯勒斯维尔"],
        "https://en.wikipedia.org/wiki/The_Red_Badge_of_Courage"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books and {"souls-black-folk", "red-badge"} <= all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert {"us-fountain-hall", "us-chancellorsville"} <= all_places
assert not {l["id"] for l in lines} & all_lines
for l in lines:
    for h in l["highlight_en"]: assert h in l["text_en"], (l["id"], h)
    for h in l.get("highlight_zh", []): assert h in l["text_zh"], (l["id"], h)
if __name__ == "__main__":
    note = "11-28 US rule-v2 re-check, batch 6: Georgia, Florida and Virginia (add_us_v2_1128_6.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
