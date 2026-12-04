"""12-03: Ethiopia (tools/selection/et.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Ethiopian national
list was found and no book has two lines of evidence, so all four are taken as recognised classics (the 12-02 rule):
Verghese's Cutting for Stone (Goodreads 440,000), Mengiste's The Shadow King (Booker shortlist 2020, Goodreads),
Johnson's Rasselas (thegreatestbooks.org 795) and Haddis Alemayehu's Love to the Grave (Haile Selassie I Prize 1969).
Places, with the reason for each:
- Addis Ababa: Cutting for Stone's Missing Hospital; The Shadow King opens in the city in 1974.
- Amba Geshen (real-life model): the mountain where Ethiopian princes were confined, linked to Rasselas's Happy Valley.
- Debre Markos (author's place): Haddis Alemayehu's birthplace; the novel's estates cannot be pinned.
The map (data/et/geo.js) is Natural Earth admin-1 (9 regions and 2 chartered cities, before the new regions of 2020-23),
which matches Ethiopia's outline in the China view.
Usage: python3 -I tools/content/batches/add_et1.py <app_dir> tools/content/batches/coords/add_et1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "et", DATE)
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
    BK("cutting-for-stone", "Cutting for Stone", "双生石", None, "Abraham Verghese", "亚伯拉罕·维基斯", "2009", "en", False, ["Marion Stone", "Shiva Stone", "Missing Hospital", "Sister Mary Joseph Praise", "Thomas Stone"]),
    BK("the-shadow-king", "The Shadow King", "影子王", None, "Maaza Mengiste", "玛扎·门吉斯特", "2019", "en", False, ["Hirut", "Kidane", "Aster", "Ettore", "Minim"]),
    BK("rasselas", "The History of Rasselas, Prince of Abissinia", "阿比西尼亚王子拉塞拉斯传", None, "Samuel Johnson", "塞缪尔·约翰逊", "1759", "en", True, ["Rasselas", "Happy Valley", "Imlac", "Nekayah", "Pekuah"]),
    BK("love-to-the-grave", "Love to the Grave", "爱到坟墓", "ፍቅር እስከ መቃብር", "Haddis Alemayehu", "哈迪斯·阿莱玛耶胡", "1966", "am", False, ["Fikir Eske Mekabir", "Love Unto Crypt", "Seble", "Bezabih", "Fitawrari Meshesha"]),
]
OLD = []

places = [
    b.ORIG("et-addis-ababa", "Addis Ababa", "亚的斯亚贝巴", *C("et-addis-ababa"),
        "Ethiopia's capital, high on the central plateau, founded by Emperor Menelik II in the 1880s. Abraham Verghese grew up in Ethiopia and trained as a doctor in Addis Ababa, and his novel Cutting for Stone (2009), with some 440,000 Goodreads ratings, is centred on an invented mission hospital here. Maaza Mengiste, born in Addis Ababa, opens The Shadow King (2019), shortlisted for the Booker Prize in 2020, in the city in 1974. Neither book has a second line of evidence; Ethiopia has no national list, so both are taken as recognised classics. The photo shows the city. The pin is the city",
        "埃塞俄比亚首都，在中部高原上，19 世纪 80 年代由皇帝孟尼利克二世建立。亚伯拉罕·维基斯在埃塞俄比亚长大，在亚的斯亚贝巴学的医；他的小说《双生石》（2009）在 Goodreads 上有约 44 万人评分，故事围绕这里一家虚构的教会医院展开。生在亚的斯亚贝巴的玛扎·门吉斯特，让《影子王》（2019，2020 年布克奖短名单）从 1974 年的这座城市开场。两本书都没有第二项证据；埃塞俄比亚没有本国名单，所以作为公认的经典破例收入。照片是这座城市。图钉标在城里"),
    b.PROTO("et-amba-geshen", "Amba Geshen: the mountain of the princes", "安巴格申：王子之山", *C("et-amba-geshen"),
        "Mountain with sheer rock walls in the Amhara Region, north-west of Dessie, reached by a single narrow path. For centuries Ethiopian emperors confined their brothers and other male relatives on its summit, often for life, until one was called to the throne; Emperor Na'od, around 1500, is said to have ended the practice, and Muslim forces under Ahmad ibn Ibrahim took the mountain in 1540. Samuel Johnson set Rasselas (1759), 795th on thegreatestbooks.org's list, in a Happy Valley 'in the kingdom of Amhara' where the emperor's children are shut away, and scholars link it to this practice. Ethiopia has no national list, so the book is taken as a recognised classic. No freely licensed photo of the mountain itself was found, so the photo shows the hills around Dessie, the nearest city. The pin is the mountain",
        "阿姆哈拉州德西西北的一座山，四面是陡峭的石壁，只有一条窄路能上去。几百年间，埃塞俄比亚皇帝把自己的兄弟和其他男性亲属关在山顶上，往往一关就是一辈子，直到其中一人被召去继位；据说约 1500 年皇帝纳奥德废止了这个做法；1540 年艾哈迈德·伊本·易卜拉欣率领的穆斯林军队攻下了这座山。塞缪尔·约翰逊的《阿比西尼亚王子拉塞拉斯传》（1759）在 thegreatestbooks.org 排第 795，故事发生在“阿姆哈拉王国”一座关着皇帝子女的“幸福谷”里，学者把它和这个做法联系起来。埃塞俄比亚没有本国名单，所以这本书作为公认的经典破例收入。没有找到这座山本身可以自由使用的照片，所以照片是离它最近的城市德西周围的群山。图钉标在山上"),
    b.PIL("et-debre-markos", "Debre Markos: Haddis Alemayehu's birthplace", "德布雷马科斯：哈迪斯·阿莱玛耶胡的出生地", *C("et-debre-markos"),
        "Town in the Amhara Region, once the capital of the old province of Gojjam. Haddis Alemayehu (1910-2003), a priest's son, was born in the lower part of Debre Markos and later taught there; held prisoner by the Italians, he was freed by the Allies and returned to Ethiopia in 1943, and he went on to serve as foreign minister. His Love to the Grave (1966), the longest Amharic novel written to that time, won the Haile Selassie I Prize for Amharic Literature in 1969 and is counted a classic of Ethiopian literature; it grew still more popular through radio readings under the Derg and became a television series in 2024. Its estates and villages cannot be pinned, so the pin is the author's birthplace. Ethiopia has no national list, so the novel is taken as a recognised classic. The photo shows the town. The pin is the town",
        "阿姆哈拉州的城镇，从前是戈贾姆省的首府。牧师的儿子哈迪斯·阿莱玛耶胡（1910—2003）生在德布雷马科斯城的下城，后来在这里教书；他被意大利人关押，后由盟军解救，1943 年回到埃塞俄比亚，后来当过外交部长。他的《爱到坟墓》（1966）是当时最长的阿姆哈拉语小说，1969 年获海尔·塞拉西一世阿姆哈拉语文学奖，被视为埃塞俄比亚文学的经典；德格时期电台连播让它更加家喻户晓，2024 年又拍成了电视剧。书里的庄园和村子在地图上找不到，所以图钉标在作者的出生地。埃塞俄比亚没有本国名单，所以这部小说作为公认的经典破例收入。照片是这座城镇。图钉标在城里",
        ["love-to-the-grave"]),
]

lines = [
    b.S("et-cs-1", "cutting-for-stone", "et-addis-ababa", "The novel as a whole", "全书",
        "In September 1954, in an operating theatre of Missing, a small mission hospital in Addis Ababa whose name is the local way of saying 'Mission', Sister Mary Joseph Praise, an Indian Carmelite nun, gives birth to conjoined twin boys and dies. Their father, Thomas Stone, the hospital's brilliant English surgeon, flees. Marion and Shiva are separated and raised at Missing by two Indian doctors, Hema and Ghosh, while Ethiopia lurches through coups and revolution. Both become doctors; Marion, the narrator, is forced to flee to America and works as a surgeon in New York, where he at last meets his father. When Marion needs a liver, Shiva gives him part of his; the operation succeeds, but Shiva dies, and Marion goes home to Missing.",
        "1954 年 9 月，在亚的斯亚贝巴一家小小的教会医院“米辛”——这是当地人对 Mission（教会）的念法——的手术室里，印度籍的加尔默罗会修女玛丽·约瑟夫·普雷斯生下一对连体双胞胎男孩后死去。孩子的父亲、医院里才华横溢的英国外科医生托马斯·斯通逃走了。马里昂和湿婆被分开，由两位印度医生赫玛和戈什在米辛医院养大，而埃塞俄比亚在政变和革命中颠簸。兄弟俩都成了医生；讲述者马里昂被迫逃到美国，在纽约当外科医生，终于见到了父亲。马里昂需要换肝，湿婆捐出了自己的一部分肝；手术成功了，湿婆却死了，马里昂回到了米辛。",
        ["Missing"], ["米辛"], "https://en.wikipedia.org/wiki/Cutting_for_Stone ; https://www.penguinrandomhouse.com/books/183598/cutting-for-stone-by-abraham-verghese/9780375714368/readers-guide/ ; https://medhum.med.nyu.edu/view/12940 ; https://www.supersummary.com/cutting-for-stone/summary/ ; https://www.americamagazine.org/node/125769"),
    b.S("et-sk-1", "the-shadow-king", "et-addis-ababa", "The novel as a whole", "全书",
        "1974: in Addis Ababa, a capital on the edge of a new revolt, Hirut waits at the station for Ettore, an Italian photographer, to hand back a box of his photographs of the war. Then 1935: orphaned Hirut is a maid in the household of Kidane, an officer in Emperor Haile Selassie's army, and his wife Aster. As Mussolini's army invades, Kidane mobilises his men, and the women long to do more than nurse the wounded and bury the dead. When the emperor goes into exile, Hirut notices that Minim, a peasant musician, looks just like him; dressed as the emperor he becomes the Shadow King, with Hirut as his guard, and the sight of him rallies the fighters, and inspires women to take up arms.",
        "1974 年，在又一场起义一触即发的首都亚的斯亚贝巴，希露特在车站等意大利摄影师埃托雷，要把一盒他拍的战争照片还给他。故事随后回到 1935 年：成了孤儿的希露特在海尔·塞拉西皇帝军中的军官基达内和他妻子阿斯特家里当女仆。墨索里尼的军队入侵，基达内召集手下，女人们不甘心只照顾伤员、掩埋死者。皇帝流亡以后，希露特发现农民乐手米宁长得和皇帝一模一样；他穿上皇帝的衣服，成了“影子王”，希露特当他的卫兵，他的身影鼓舞了战士，也激励女人们拿起了枪。",
        ["Hirut"], ["希露特"], "https://thebookerprizes.com/the-booker-library/books/the-shadow-king ; https://radio.wpsu.org/post/bookmark-shadow-king-maaza-mengiste ; https://www.librarything.com/work/23294686 ; https://wwnorton.co.uk/books/9780393651096-the-shadow-king ; https://www.thedailystar.net/book-reviews/news/ethiopian-story-war-2008921"),
    b.S("et-ra-1", "rasselas", "et-amba-geshen", "Chapters 1-15 and the conclusion", "第 1—15 章和结尾",
        "Rasselas, fourth son of the emperor of Abyssinia, lives with the other royal children in the Happy Valley, a spacious valley in the kingdom of Amhara walled in by mountains and entered only through a cavern, where every pleasure is provided until the order of succession calls one of them to the throne. Wanting nothing, he is unhappy, and longs to make his own choice of life. The poet Imlac, who has travelled the world, helps him dig a way out through the mountain, and with his sister Nekayah and her attendant Pekuah they go down to Cairo to study every condition of life in search of happiness. They never find it, and in the last chapter, 'in which nothing is concluded', they resolve to return to Abyssinia.",
        "阿比西尼亚皇帝的第四个儿子拉塞拉斯，和其他王室子女一起住在“幸福谷”里：那是阿姆哈拉王国一座宽阔的山谷，四周群山环抱，只有一个山洞可以出入；谷里应有尽有，直到继承的次序把他们中的一个召去登基。什么都不缺的拉塞拉斯反而不快乐，渴望自己选择怎样生活。游历过世界的诗人伊姆拉克帮他从山里挖出一条路，他和妹妹内卡亚、她的侍女佩夸一起来到开罗，考察人生的种种境况，寻找幸福。他们始终没有找到；在“什么也没有结论的结论”这最后一章里，他们决定回阿比西尼亚去。",
        ["Happy Valley"], ["幸福谷"], "https://en.wikipedia.org/wiki/The_History_of_Rasselas,_Prince_of_Abissinia ; https://www.gutenberg.org/ebooks/652 ; https://www.ebsco.com/research-starters/literature-and-writing/rasselas-samuel-johnson ; https://www.everand.com/book/184328641/Rasselas-Prince-of-Abyssinia"),
    b.S("et-lg-1", "love-to-the-grave", "et-debre-markos", "The novel as a whole", "全书",
        "Seble, the beautiful daughter of the nobleman Fitawrari Meshesha and his wife Weyzero Tiruaynet, has stayed unmarried because no suitor is thought noble enough for her. Then Bezabih, the son of poor parents who survived a string of near-fatal illnesses as a child, arrives at the family's home as her tutor, and the two fall in love across the gulf of rank. Alongside their romance runs Meshesha's harsh dealings with his peasant tenants, which end in a revolt: its leader captures the nobleman alive and humiliates him in public. Critics read the novel as a social history of the old feudal order under the pressure of change.",
        "贵族菲塔乌拉里·梅谢沙和妻子提鲁艾奈特夫人的美丽女儿塞布勒一直没有出嫁，因为没有哪个求婚者被认为配得上她的门第。后来，穷人家的儿子贝扎比赫——他小时候几次大病差点没命——来到她家当家庭教师，两人跨过身份的鸿沟相爱了。与他们的爱情并行的，是梅谢沙对佃农的苛刻，最后激起了一场起义：起义的首领活捉了这位贵族，当众羞辱了他。评论家把这部小说读作旧封建秩序在变革压力下的一部社会史。",
        ["Seble"], ["塞布勒"], "https://en.wikipedia.org/wiki/Love_to_the_Grave_(novel) ; https://www.goodreads.com/book/show/25877188 ; https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D753270A912C595DF3CAF2A69DCF76FA/S2052261423000260a.pdf ; https://en.wikipedia.org/wiki/Haddis_Alemayehu"),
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

HEAD = "// Ethiopia, hand-written content (tools/content/batches/add_et1.py, 2026-12-03).\n"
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
