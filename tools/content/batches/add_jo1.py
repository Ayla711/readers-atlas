"""12-03: Jordan (tools/selection/jo.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No Jordanian national list was found; as for Egypt, Lebanon, Iraq and Syria,
the Arab Writers Union's 105 best Arabic novels of the 20th century (A1), Banipal's 100 best Arabic novels (A2) and
The National's most important Arabic novels of the 20th and 21st centuries (A3) count as A lists, and the pan-Arab
prizes (the International Prize for Arabic Fiction, the Naguib Mahfouz Medal, the Al-Nahar award) count as C, as in
the Egyptian, Algerian and Syrian tables. Five books qualify: Sultana and Confessions of a Silencer (A1, A3), You as
of Today (A3, Al-Nahar award 1968), Notebooks of the Bookseller (A3, IPAF 2021), Velvet (A2, A3, Mahfouz Medal 2017).
Abdul Rahman Munif's memoir Story of a City is taken as a classic under the 12-02 rule for countries without a national
list. All given as scene notes. Places, with the reason for each:
- Ma'in (pilgrimage): Ghalib Halasa's village; Sultana's village is unnamed.
- As-Salt (pilgrimage): Mu'nis al-Razzaz's birthplace; his novel's country is unnamed.
- Tafilah (pilgrimage): Tayseer Sboul's town; his hero's Arab cities are unnamed.
- Amman: Notebooks of the Bookseller.  - Downtown Amman: Story of a City.  - Baqa'a camp: Velvet.
The map (data/jo/geo.js) is Natural Earth admin-1 (12 governorates), which matches Jordan's outline in the China view.
Usage: python3 -I tools/content/batches/add_jo1.py <app_dir> tools/content/batches/coords/add_jo1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "jo", DATE)
ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def BK(id, title, zh, orig, author, author_zh, year, lang, pd, aliases=()):
    a = ALL.get(author) or (author, author_zh, None)
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2]: d["author_orig"] = a[2]
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=None)
    if aliases: d["aliases"] = list(aliases)
    return d


books = [
    BK("sultana-halasa", "Sultana", "苏尔塔娜", "سلطانة", "Ghalib Halasa", "加利卜·哈勒萨", "1987", "ar", False, ["Sultanah", "Jeries", "Amira"]),
    BK("confessions-of-a-silencer", "Confessions of a Silencer", "消音器的自白", "اعترافات كاتم صوت", "Mu'nis al-Razzaz", "穆尼斯·拉扎兹", "1986", "ar", False, ["I'tirafat katim sawt", "Murad"]),
    BK("you-as-of-today", "You as of Today", "从今天起的你", "أنت منذ اليوم", "Tayseer Sboul", "泰西尔·苏布勒", "1968", "ar", False, ["You as of Today My Homeland", "Anta mundhu al-yawm", "Arabi"]),
    BK("notebooks-of-the-bookseller", "Notebooks of the Bookseller", "书商的笔记本", "دفاتر الوراق", "Jalal Barjas", "贾拉勒·巴尔贾斯", "2020", "ar", False, ["The Bookseller's Notebooks", "Dafatir al-Warraq", "Ibrahim"]),
    BK("velvet-habayeb", "Velvet", "丝绒", "مخمل", "Huzama Habayeb", "胡扎玛·哈巴耶布", "2016", "ar", False, ["Mukhmal", "Hawwa", "Munir", "Sitt Qamar"]),
    BK("story-of-a-city", "Story of a City: A Childhood in Amman", "一座城市的传记：四十年代的安曼", "سيرة مدينة: عمان في الأربعينات", "Abdul Rahman Munif", "阿卜杜勒-拉赫曼·穆尼夫", "1994", "ar", False, ["Sirat madina", "Amman in the Forties"]),
]
OLD = []

places = [
    b.PIL("jo-main", "Ma'in, Madaba: Ghalib Halasa's village", "马代巴省马因：加利卜·哈勒萨的村子", *C("jo-main"),
        "Mostly Christian village in Madaba governorate, south-west of Amman. Ghalib Halasa (1932–1989) was born here, went to the Christian Mutran boarding school, joined the Communist Party at university and was exiled from Jordan in 1955, at 22; he lived in Iraq, Egypt, Lebanon and Syria, died in Damascus, and only then was brought home. His novel Sultana (1987), 40th on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century and on The National's list of the most important Arabic novels of that century, moves between a Jordanian village and the boarding school in the capital in the 1950s; it was banned in Jordan until after his death. The novel's village is not named, so the pin is the author's. The photo is an old photograph of the village from the Matson Collection. The pin is the village",
        "马代巴省一个居民多为基督徒的村子，在安曼西南。加利卜·哈勒萨（1932—1989）生在这里，读的是基督教的穆特兰寄宿学校，上大学时加入共产党，1955 年 22 岁时被逐出约旦，此后辗转伊拉克、埃及、黎巴嫩和叙利亚，死在大马士革，遗体这才运回故乡。他的小说《苏尔塔娜》（1987）在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 40，也进了《国民报》“20 世纪最重要的阿拉伯语小说”名单，故事在 20 世纪 50 年代的一个约旦村庄和首都的寄宿学校之间来回；这部书在约旦一直禁到他去世以后。小说里的村子没有名字，所以图钉标在作者的村子。照片是马特森收藏里这个村子的一张老照片。图钉标在村里",
        ["sultana-halasa"]),
    b.PIL("jo-salt", "As-Salt: Mu'nis al-Razzaz's birthplace", "萨尔特：穆尼斯·拉扎兹的出生地", *C("jo-salt"),
        "Hill town north-west of Amman, with an old city of stone houses on its slopes. Mu'nis al-Razzaz (1951–2002) was born here, grew up in Amman in a family of Arab nationalists, studied in Baghdad and died in Amman. His Confessions of a Silencer (1986), 56th on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century and on The National's list of the most important Arabic novels of that century, is set in an unnamed Arab country, so the pin is the author's birthplace. The photo shows the old city of Salt. The pin is the town",
        "安曼西北的山城，山坡上是一片石头房子的老城。穆尼斯·拉扎兹（1951—2002）生在这里，在安曼一个阿拉伯民族主义者的家庭里长大，在巴格达读书，在安曼去世。他的《消音器的自白》（1986）在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 56，也进了《国民报》“20 世纪最重要的阿拉伯语小说”名单，故事发生在一个没有点名的阿拉伯国家，所以图钉标在作者的出生地。照片是萨尔特老城。图钉标在城里",
        ["confessions-of-a-silencer"]),
    b.PIL("jo-tafilah", "Tafilah: Tayseer Sboul's town", "塔菲拉：泰西尔·苏布勒的家乡", *C("jo-tafilah"),
        "Town in the hills of southern Jordan. Tayseer Sboul (1939–1973) was born here, went to school in Zarqa and Amman, studied law in Damascus and later worked in radio. His short novel You as of Today (1968), written after the defeat of 1967, won the Al-Nahar Award for the best Arabic novel that year and brought the Arab world's attention to Jordanian writers; it is on The National's list of the most important Arabic novels of the 20th century. Its hero wanders the streets of unnamed Arab cities, so the pin is the author's town. The photo shows Tafilah. The pin is the town",
        "约旦南部山区的小城。泰西尔·苏布勒（1939—1973）生在这里，在扎尔卡和安曼上学，在大马士革读法律，后来在电台工作。他写于 1967 年战败之后的中篇小说《从今天起的你》（1968）获当年《白天报》最佳阿拉伯语小说奖，让阿拉伯世界注意到了约旦作家，也进了《国民报》“20 世纪最重要的阿拉伯语小说”名单。主人公在没有点名的阿拉伯城市街头游荡，所以图钉标在作者的家乡。照片是塔菲拉。图钉标在城里",
        ["you-as-of-today"]),
    b.ORIG("jo-amman", "Amman", "安曼", *C("jo-amman"),
        "Capital of Jordan, built over its hills. Jalal Barjas's Notebooks of the Bookseller (2020), set in Amman and Moscow between 1947 and 2019, won the International Prize for Arabic Fiction in 2021 and is The National's Jordanian pick among the most important Arabic novels of the 21st century. Barjas, born in 1970 in a village near Madaba, worked as an aeronautical engineer. The photo shows Amman from Citadel Hill. The pin is the city",
        "约旦首都，建在一座座山丘上。贾拉勒·巴尔贾斯的《书商的笔记本》（2020）故事发生在 1947 到 2019 年的安曼和莫斯科，2021 年获阿拉伯小说国际奖，是《国民报》“21 世纪最重要的阿拉伯语小说”里选的约旦作品。巴尔贾斯 1970 年生在马代巴附近的村子，当过航空工程师。照片是从城堡山望见的安曼。图钉标在城里"),
    b.ORIG("jo-downtown-amman", "Downtown Amman", "安曼老城区", *C("jo-downtown-amman"),
        "The old commercial centre of Amman, in the valley below the city's hills. Abdul Rahman Munif (1933–2004), the author of Cities of Salt, was born in Amman to a merchant family from Najd and spent his first eighteen years there. His memoir Story of a City: A Childhood in Amman (1994) recalls Amman in the 1940s, when it was little more than a large village centred on its stream, the market round the Husseini Mosque and the Roman theatre. The photo shows old buildings in downtown Amman. The pin is downtown",
        "安曼山谷里的老商业中心。《盐的城市》的作者阿卜杜勒-拉赫曼·穆尼夫（1933—2004）生在安曼一个来自内志的商人家庭，在这里度过了人生头十八年。他的回忆录《一座城市的传记：四十年代的安曼》（1994）写 20 世纪 40 年代的安曼：那时它还只比一个大村子大一点，围着一条溪流、侯赛尼清真寺周围的市场和罗马剧场展开。照片是安曼老城区的老房子。图钉标在老城区"),
    b.ORIG("jo-baqaa", "Baqa'a refugee camp", "巴卡难民营", *C("jo-baqaa"),
        "Palestinian refugee camp north-west of Amman, the largest camp for the refugees displaced by the war of 1967. Huzama Habayeb's Velvet (2016), which won the Naguib Mahfouz Medal for Literature in 2017 and is on Banipal's list of the 100 best Arabic novels (2018), is set mostly in the camp in the 1960s and 70s. Habayeb is a Palestinian writer whose family were refugees, and she drew on people she knew in Baqa'a. The photo shows the camp's shelters in 1969. The pin is the camp",
        "安曼西北的巴勒斯坦难民营，是收容 1967 年战争难民的最大营地。胡扎玛·哈巴耶布的《丝绒》（2016）获 2017 年纳吉布·马哈福兹文学奖章，进了 Banipal 杂志“100 部最佳阿拉伯语小说”（2018），故事大多发生在 20 世纪 60、70 年代的这座难民营。哈巴耶布是难民家庭出身的巴勒斯坦作家，写作时借鉴了她在巴卡认识的人。照片是 1969 年难民营里的棚屋。图钉标在难民营"),
]

lines = [
    b.S("jo-su-1", "sultana-halasa", "jo-main", "The novel as a whole", "全书",
        "Jeries looks back on his adolescence in 1950s Jordan, torn between his village and his boarding school in the capital. At the centre of his memories are Sultana and her daughter Amira, village women who use their sexual power and defy the customs around them; a scandal and a conspiracy, mixed up with smuggling, extortion and the communist politics of the time, leave him to choose between his ideals and his love, and in the end drive him out of Jordan.",
        "杰里斯回忆自己 20 世纪 50 年代在约旦度过的少年时代，在村子和首都的寄宿学校之间左右为难。他记忆的中心是苏尔塔娜和她的女儿阿米拉，两个村里的女人敢于运用自己的魅力，跟周围的习俗对着干；一桩丑闻和一场阴谋，夹着走私、勒索和当时的共产党政治，逼他在理想和爱情之间做选择，最后把他赶出了约旦。",
        ["Jordan"], ["约旦"], "https://leila-arabicliterature.com/?p=2652 ; https://www.jadaliyya.com/Details/23907/Sultana-A-Chapter-from-a-Novel-by-Ghalib-Halasa ; https://en.wikipedia.org/wiki/Ghalib_Halasa"),
    b.S("jo-cs-1", "confessions-of-a-silencer", "jo-salt", "The novel as a whole", "全书",
        "A former political leader, Murad, is kept under house arrest with his family, watched by guards, not by a foreign enemy but by the movement he once belonged to. Alongside the voices of the household runs the confession of the 'silencer', a hired killer, who pours out his story to a young woman to ease his conscience, not knowing that she is deaf, while she does not know that he killed the man she loved.",
        "前政治领袖穆拉德和家人被软禁在家，由卫兵看守，看管他的不是外敌，而是他自己曾经所属的运动。和这一家人的声音交织在一起的，是“消音器”的自白：一个职业杀手为了让良心好过些，向一个年轻姑娘倾诉自己的故事，他不知道她是聋子，她也不知道是他杀了她爱的人。",
        ["house arrest"], ["软禁"], "https://www.marefa.org/اعترافات_كاتم_صوت_(رواية) ; https://www.abjjad.com/review/2355134464 ; https://www.abjjad.com/review/1974140940"),
    b.S("jo-yt-1", "you-as-of-today", "jo-tafilah", "The novel as a whole", "全书",
        "Arabi, whose name means simply 'Arab', drifts through the streets of Arab cities in the aftermath of the 1967 war, a flâneur looking at the society and politics around him with growing disgust. The short novel, told by two narrators, borrows themes and techniques from T. S. Eliot's poems to portray a defeated generation.",
        "主人公叫阿拉比，意思就是“阿拉伯人”。1967 年战争之后，他在一座座阿拉伯城市的街头游荡，像个闲逛者，越来越厌恶地打量着身边的社会和政治。这部由两个叙述者讲述的中篇小说，借用了 T. S. 艾略特诗歌的主题和手法，画出了战败的一代人。",
        ["Arab cities"], ["阿拉伯城市"], "https://jjmll.yu.edu.jo/index.php/jjmll/article/download/697/158/3535 ; https://www.forewordreviews.com/reviews/you-as-of-today-my-homeland-review.pdf ; https://en.wikipedia.org/wiki/Tayseer_Sboul"),
    b.S("jo-nb-1", "notebooks-of-the-bookseller", "jo-amman", "The novel as a whole", "全书",
        "Ibrahim, a bookseller and voracious reader in Amman, loses his book kiosk and ends up living on the street. Suffering from schizophrenia, he begins to take on the identities of the heroes of the novels he has read and, in their guise, to commit burglary, theft and murder. Through his notebooks and those of others, such as Leila and Yousef, the story reaches back to 1947 and across to Moscow.",
        "易卜拉欣是安曼的书商，也是个如饥似渴的读者。他丢了自己的书报亭，流落街头。他患有精神分裂症，开始把自己当成读过的小说里的主人公，借着他们的身份入室盗窃、偷东西，甚至杀人。通过他和莱拉、优素福等人的笔记本，故事一直追溯到 1947 年，也延伸到了莫斯科。",
        ["Amman"], ["安曼"], "https://publishingperspectives.com/2021/05/jordans-jalal-barjas-wins-the-2021-international-prize-for-arabic-fiction-covid19/ ; https://www.khaleejtimes.com/news/uae-notebooks-of-the-bookseller-wins-2021-international-prize-for-arabic-fiction ; https://jordantimes.com/node/343131"),
    b.S("jo-vv-1", "velvet-habayeb", "jo-baqaa", "The novel as a whole", "全书",
        "Hawwa, born and raised in the Baqa'a camp, survives a hard life and an abusive family. Apprenticed at thirteen to Sitt Qamar, a Syrian seamstress in the city, she rides the cramped bus out of the camp to the workshop and learns to sew; years later, in the camp's narrow, watchful world, she finds a late love with Munir.",
        "哈娃在巴卡难民营出生长大，熬过了艰难的日子和一个对她施暴的家。十三岁时，母亲把她送到城里的叙利亚裁缝卡玛尔太太那里当学徒，她每天挤上破旧的公共汽车出营去作坊，学会了缝纫；多年以后，在难民营那个逼仄、处处有人盯着的小世界里，她和穆尼尔有了一段迟来的爱情。",
        ["Baqa'a"], ["巴卡"], "https://www.aucegypt.edu/news/stories/palestinian-novelist-huzama-habayeb-awarded-2017-naguib-mahfouz-medal-literature ; https://arablit.org/2017/12/11/naguib-mahfouz-medal-for-literature-to-huzama-habayeb-for-a-new-kind-of-palestinian-novel/ ; https://jordantimes.com/node/343623 ; https://wordswithoutborders.org/book-review/huzama-habayeb-velvet-challenges-myths-of-motherhood-and-exile"),
    b.S("jo-sc-1", "story-of-a-city", "jo-downtown-amman", "The memoir as a whole", "全书",
        "Munif remembers Amman in the 1940s, a small city by its stream: its doctors and medical customs, trade, schools and the games children played in the street, feast days and funerals. He went first to a Qur'an school and then to an elementary school next to the headquarters of Glubb Pasha, the British commander of the Arab Legion; the Second World War is felt from a distance, ordinary people side with the Axis against the British, and the decade ends with the loss of Palestine.",
        "穆尼夫回忆 20 世纪 40 年代的安曼，一座傍着溪流的小城：城里的医生和行医的老习惯、买卖、学校、孩子们在街上玩的游戏、节日和葬礼。他先上了古兰经学堂，后来进了一所紧挨着阿拉伯军团英国司令格拉布帕夏司令部的小学；第二次世界大战从远处传来，普通人因为反英而站在轴心国一边，这十年以巴勒斯坦的丧失收尾。",
        ["Amman"], ["安曼"], "https://www.7iber.com/2007/05/review-story-of-a-city/ ; https://newleftreview.org/issues/ii37/articles/sabry-hafez-an-arabian-master ; https://margins.app/story-of-a-city/w/e8415122bf774942847fd3f8d97e1318"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
new_b, new_p = {x["id"] for x in books}, {x["id"] for x in places}
assert not new_b & all_books, new_b & all_books
assert all(o in all_books for o in OLD)
assert new_p == set(CO), new_p ^ set(CO)
for l in lines: assert l["book_id"] in new_b | set(OLD) and l["place_ids"][0] in new_p, l["id"]
assert {l["book_id"] for l in lines} == new_b | set(OLD)

HEAD = "// Jordan, hand-written content (tools/content/batches/add_jo1.py, 2026-12-03).\n"
def write(name, key, entries, extra=""):
    os.makedirs(os.path.dirname(b.data(name)), exist_ok=True)
    with open(b.data(name) + ".new", "w", encoding="utf-8") as fh:
        fh.write(HEAD + extra + "window.RA_DATA = window.RA_DATA || {};\nwindow.RA_DATA." + key + " = [\n"
                 + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n")
    os.replace(b.data(name) + ".new", b.data(name))
if __name__ == "__main__":
    for f in ("books.js", "places.js", "lines.js"):
        assert not os.path.exists(b.data(f)), ("already there", f)
    write("books.js", "books", books)
    write("places.js", "places", places, "// Each place's admin-1 region is worked out from its coordinates by app.js.\n")
    write("lines.js", "lines", lines)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
