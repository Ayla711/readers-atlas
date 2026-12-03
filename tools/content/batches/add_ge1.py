"""12-02: Georgia (tools/selection/ge.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No national poll or critics' list of the best Georgian books was found (the
Georgian National Book Center's catalogue of 2015 presents authors for translation, not a ranking), so by the rules no
book qualifies. On 12-02 the reader decided that for every country in this position the atlas takes a handful of
recognised classics as exceptions, without asking each time. Taken: The Knight in the Panther's Skin, The Right Hand
of the Grand Master, Host and Guest, Data Tutashkhia, The Eighth Life (written in German) and Lermontov's Mtsyri.
All given as scene notes. Places, with the reason for each:
- Rustavi, Aspindza (pilgrimage): the Meskhetian village tradition names as Rustaveli's home.
- Svetitskhoveli Cathedral, Mtskheta: the cathedral whose building is the story of The Right Hand of the Grand Master.
- Chargali (pilgrimage): Vazha-Pshavela's village and museum.
- Tbilisi: The Eighth Life opens here; Data Tutashkhia has no single place and goes to Amirejibi's city.
- Jvari Monastery, Mtskheta: the monastery where the Aragvi and the Kura meet, scene of Mtsyri.
The map (data/ge/geo.js) is Natural Earth admin-1, which matches Georgia's outline in the China view, Abkhazia and
South Ossetia included, as China recognises Georgia's borders.
Usage: python3 -I tools/content/batches/add_ge1.py <app_dir> tools/content/batches/coords/add_ge1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ge", DATE)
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
    BK("knight-in-the-panthers-skin", "The Knight in the Panther's Skin", "虎皮武士", "ვეფხისტყაოსანი", "Shota Rustaveli", "绍塔·鲁斯塔韦利", "12th century", "ka", True, ["Vepkhistkaosani", "The Man in the Panther's Skin", "Tariel", "Avtandil", "Nestan-Darejan"]),
    BK("right-hand-of-the-grand-master", "The Right Hand of the Grand Master", "大师的右手", "დიდოსტატის კონსტანტინეს მარჯვენა", "Konstantine Gamsakhurdia", "康斯坦丁·加姆萨胡尔季阿", "1939", "ka", False, ["The Hand of the Great Master", "Konstantine Arsakidze", "Shorena"]),
    BK("host-and-guest", "Host and Guest", "主人与客人", "სტუმარ-მასპინძელი", "Vazha-Pshavela", "瓦扎-普沙韦拉", "1893", "ka", True, ["Joqola", "Zviadauri"]),
    BK("data-tutashkhia", "Data Tutashkhia", "达塔·图塔什希阿", "დათა თუთაშხია", "Chabua Amirejibi", "查布阿·阿米列吉比", "1975", "ka", False, ["Mushni Zarandia"]),
    BK("the-eighth-life", "The Eighth Life (for Brilka)", "第八种人生", "Das achte Leben (Für Brilka)", "Nino Haratischwili", "妮诺·哈拉季什维利", "2014", "de", False, ["Das achte Leben", "Stasia", "Niza", "Brilka"]),
    BK("mtsyri", "Mtsyri (The Novice)", "童僧", "Мцыри", "Mikhail Lermontov", "莱蒙托夫", "1839", "ru", True, ["The Novice", "Mtsyri"]),
]
OLD = []

places = [
    b.PIL("ge-rustavi-aspindza", "Rustavi, Meskheti: Shota Rustaveli's home village", "梅斯赫季的鲁斯塔维：鲁斯塔韦利的故乡", *C("ge-rustavi-aspindza"),
        "Village in Aspindza municipality in the southern region of Meskheti, not the industrial city of the same name near Tbilisi. In the prologue of The Knight in the Panther's Skin the poet calls himself 'a certain Rustveli', 'of Rustavi', and folk tradition and the 17th-century royal poet Archil II name this village as his home. Rustaveli, born about 1160, was close to Queen Tamar and possibly her treasurer; his name survives on a fresco in the Monastery of the Holy Cross in Jerusalem. The photo shows the village. The pin is the village",
        "南部梅斯赫季地区阿斯平扎市的一个村子，不是第比利斯附近那座同名的工业城市。《虎皮武士》序诗里，诗人自称“某位鲁斯特韦利”，意思是“鲁斯塔维人”；民间传说和 17 世纪的王室诗人阿尔奇尔二世都说他的家乡就是这个村子。鲁斯塔韦利约生于 1160 年，是塔玛尔女王的近臣，可能做过她的司库；耶路撒冷的圣十字修道院至今保留着写有他名字的壁画。照片是村子。图钉标在村里",
        ["knight-in-the-panthers-skin"]),
    b.ORIG("ge-svetitskhoveli", "Svetitskhoveli Cathedral, Mtskheta", "姆茨赫塔斯韦蒂茨霍韦利大教堂", *C("ge-svetitskhoveli"),
        "Cathedral in Mtskheta, the old capital of the Kingdom of Iberia, on a site going back to the 4th century; the present building was completed between 1010 and 1029 by the architect Arsukisdze, and it is part of a UNESCO World Heritage Site. Konstantine Gamsakhurdia's The Right Hand of the Grand Master (1939; filmed in 1969) tells the partly legendary story of its rebuilding by the young architect, called Konstantine Arsakidze in the book. The photo shows the cathedral within its walls. The pin is the cathedral",
        "姆茨赫塔的大教堂，姆茨赫塔是伊比利亚王国的旧都；教堂所在地的历史可以追溯到 4 世纪，现在的建筑由建筑师阿尔苏基斯泽在 1010 至 1029 年间建成，属于联合国教科文组织世界遗产。康斯坦丁·加姆萨胡尔季阿的《大师的右手》（1939；1969 年拍成电影）讲的就是年轻建筑师重建这座教堂、半是传说的故事，书里管他叫康斯坦丁·阿尔萨基泽。照片是围墙内的大教堂。图钉标在教堂"),
    b.PIL("ge-chargali", "Chargali: Vazha-Pshavela's village", "恰尔加利：瓦扎-普沙韦拉的故乡", *C("ge-chargali"),
        "Small village in the mountainous Pshavi province of eastern Georgia where Vazha-Pshavela, the pen name of Luka Razikashvili, was born into a family of clergymen in 1861; a museum and memorial to him opened here in 1961. His poem Host and Guest (1893), called a masterpiece of Georgian literature, was filmed by Tengiz Abuladze in 1967. The photo shows Vazha-Pshavela's house. The pin is the village",
        "格鲁吉亚东部山区普沙维的小村，瓦扎-普沙韦拉（本名卢卡·拉兹卡什维利）1861 年生在这里的一个神职人员家庭；1961 年村里建了纪念他的博物馆和纪念碑。他的长诗《主人与客人》（1893）被誉为格鲁吉亚文学的杰作，1967 年由腾吉兹·阿布拉泽拍成电影。照片是瓦扎-普沙韦拉的故居。图钉标在村里",
        ["host-and-guest"]),
    b.ORIG("ge-tbilisi", "Tbilisi", "第比利斯", *C("ge-tbilisi"),
        "Capital of Georgia on the Kura, founded in the 5th century by Vakhtang I of Iberia. Nino Haratischwili, born and raised here, opens The Eighth Life (2014, written in German) in 1900 in the house of a confectioner in Tiflis. Chabua Amirejibi was born here in 1921 and died here in 2013; his Data Tutashkhia, the novel of an outlaw of the Russian Empire's Georgia, is placed in his city. The photo shows the old town on the Kura. The pin is the city",
        "格鲁吉亚首都，在库拉河畔，5 世纪由伊比利亚国王瓦赫坦一世建城。生长于此的妮诺·哈拉季什维利，把《第八种人生》（2014，用德文写成）的开头放在 1900 年梯弗里斯一位糕点师的家里。查布阿·阿米列吉比 1921 年生在这里，2013 年也死在这里；他写沙俄治下格鲁吉亚一个绿林好汉的《达塔·图塔什希阿》，地图把它放在他的城市。照片是库拉河边的老城。图钉标在城里"),
    b.ORIG("ge-jvari", "Jvari Monastery, Mtskheta", "姆茨赫塔季瓦里修道院", *C("ge-jvari"),
        "Monastery on a rocky height at the confluence of the Mtkvari (Kura) and the Aragvi, overlooking Mtskheta, part of a UNESCO World Heritage Site since 1994. Lermontov's poem Mtsyri (1839) is set in a monastery where the Aragvi and the Kura meet; his biographer says he got the story at Mtskheta from an old monk, the last of a closed monastery. The photo shows the monastery on its height. The pin is the monastery",
        "在穆特克瓦里河（库拉河）与阿拉格维河交汇处的岩石高地上，俯瞰姆茨赫塔，1994 年列入联合国教科文组织世界遗产。莱蒙托夫的长诗《童僧》（1839）就发生在阿拉格维河与库拉河交汇处的一座修道院；据他的传记作者说，这个故事是他在姆茨赫塔从一位老修士那里听来的，老修士是一座已关闭的修道院里最后的一个人。照片是高地上的修道院。图钉标在修道院"),
]

lines = [
    b.S("ge-kp-1", "knight-in-the-panthers-skin", "ge-rustavi-aspindza", "The poem as a whole", "全诗",
        "In a fictional 'India' and 'Arabia', two heroes, Avtandil and Tariel, become sworn friends and set out together to find Nestan-Darejan, the woman Tariel loves. The faraway lands are an allegory of Queen Tamar's Georgia in its Golden Age, and Nestan-Darejan an image of the queen herself, whom Rustaveli says in the prologue he wrote the poem to praise.",
        "在虚构的“印度”和“阿拉伯”，两位英雄阿夫坦迪尔和塔里埃尔结为挚友，一同出发去寻找塔里埃尔所爱的涅斯坦-达列然。这些远方的国度是塔玛尔女王治下黄金时代格鲁吉亚的寓言，涅斯坦-达列然就是女王本人的化身；鲁斯塔韦利在序诗里说，他写这首诗正是为了赞颂女王。",
        ["Avtandil and Tariel"], ["阿夫坦迪尔和塔里埃尔"], W + "The_Knight_in_the_Panther%27s_Skin ; " + W + "Shota_Rustaveli"),
    b.S("ge-rh-1", "right-hand-of-the-grand-master", "ge-svetitskhoveli", "The novel as a whole", "全书",
        "In the 1010s King George I distrusts his chief architect Parsman 'the Persian' and gives the rebuilding of Svetitskhoveli to the young Konstantine Arsakidze. Konstantine grew up with Shorena, daughter of a rebellious duke; the king, who likes to go hunting dressed as a poor man, falls in love with her too, while she and Konstantine begin a secret affair.",
        "1010 年代，国王格奥尔基一世信不过他的首席建筑师“波斯人”帕尔斯曼，把重建斯韦蒂茨霍韦利的重任交给了年轻的康斯坦丁·阿尔萨基泽。康斯坦丁和一位叛乱公爵的女儿绍列娜一起长大；喜欢扮成穷人出去打猎的国王也爱上了她，而她和康斯坦丁却暗中相恋。",
        ["Svetitskhoveli"], ["斯韦蒂茨霍韦利"], W + "The_Right_Hand_of_the_Grand_Master ; " + W + "Svetitskhoveli_Cathedral"),
    b.S("ge-hg-1", "host-and-guest", "ge-chargali", "The poem as a whole", "全诗",
        "Two hunters meet by chance in a damp forest while chasing deer: Joqola, a Muslim Kist, and Zviadauri, a Christian Khevsur, from peoples at feud. Joqola takes his new companion home to share the kill. When the village, outraged that he shelters an enemy, demands that he hand his guest over, Joqola refuses, keeping to the old law of hospitality.",
        "两个猎人追鹿时在潮湿的林中偶遇：穆斯林的基斯特人约科拉，和信基督教的赫夫苏尔人兹维阿道里，两人的民族世代有仇。约科拉请新结识的伙伴回家分享猎物。村里人得知他收留了仇敌，群情激愤，要他交出客人，约科拉恪守古老的待客之道，断然拒绝。",
        ["Joqola"], ["约科拉"], W + "Host_and_Guest ; " + W + "Vazha-Pshavela"),
    b.S("ge-dt-1", "data-tutashkhia", "ge-tbilisi", "The novel as a whole", "全书",
        "Data Tutashkhia, an outlaw of the Russian imperial period, spends years eluding the Tsarist police, who are led by his own cousin and double, the cool and dutiful Mushni Zarandia. The story is told by a Russian gendarme, Count Szeged, who keeps handing the tale to others who knew Data; in the course of the book Data comes to believe that evil can be overcome only by force.",
        "沙俄时期的绿林好汉达塔·图塔什希阿多年来躲避沙皇警察的追捕，带队追他的正是他的表兄弟兼“另一个自己”——冷静而尽职的穆什尼·扎兰迪亚。故事由俄国宪兵塞格德伯爵讲述，他不断把话头交给其他认识达塔的人；在这个过程中，达塔逐渐相信，只有靠武力才能战胜邪恶。",
        ["Mushni Zarandia"], ["穆什尼·扎兰迪亚"], W + "Data_Tutashkhia ; " + W + "Chabua_Amirejibi"),
    b.S("ge-el-1", "the-eighth-life", "ge-tbilisi", "The novel as a whole", "全书",
        "In 1900, in the house of a well-to-do family in Tiflis, a confectioner invents the recipe for an irresistible hot chocolate that will run through the whole book. His daughters Stasia and Christine look forward to bright futures, until the First World War and the Revolution break in; Stasia's great-granddaughter Niza tells the story of the century for her young niece Brilka.",
        "1900 年，梯弗里斯一户富裕人家里，身为糕点师的父亲调出了一种让人无法抗拒的热巧克力的配方，它将贯穿全书。他的女儿斯塔西娅和克里斯蒂娜原本前途光明，直到第一次世界大战和革命爆发；斯塔西娅的曾孙女尼扎把这个世纪的故事讲给年幼的侄女布里尔卡听。",
        ["hot chocolate"], ["热巧克力"], "https://de.wikipedia.org/wiki/Das_achte_Leben_(F%C3%BCr_Brilka)"),
    b.S("ge-mt-1", "mtsyri", "ge-jvari", "The poem as a whole", "全诗",
        "A highland boy, taken prisoner by a Russian general, falls ill on the road and is left with the monks of a monastery where the Aragvi and the Kura meet. He grows up among them but never gets used to it; at last he runs away into the mountains, fights a wild cat, and, brought back dying, tells an old monk of his few days of freedom.",
        "一个山民的孩子被俄国将军俘虏，途中病倒，被留给阿拉格维河与库拉河交汇处一座修道院的修士照看。他在修士中间长大，却始终无法习惯；终于他逃进山里，与一头野兽搏斗，被抬回来时已奄奄一息，向一位老修士讲述了自己那几天自由的日子。",
        ["Aragvi and the Kura"], ["阿拉格维河与库拉河"], W + "The_Novice_(poem) ; " + W + "Jvari_Monastery"),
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

HEAD = "// Georgia, hand-written content (tools/content/batches/add_ge1.py, 2026-12-02).\n"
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
