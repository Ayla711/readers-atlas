"""12-02: Indonesia (tools/selection/id.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No national poll or critics' list of the best Indonesian books was found;
the list of record is the government's Sastra Masuk Kurikulum programme (2024: 177 recommended titles chosen by a
panel of academics, writers and teachers), counted as a recommended reading list. Seven books qualify by the rules
(that list plus a prize or Goodreads); all have a place we can confirm. Max Havelaar is already in the atlas (data/nl)
and gets its Indonesian place. All given as scene notes (none of the books is out of copyright in Indonesia except
Max Havelaar, whose Dutch text is already quoted at its Amsterdam place). Places, with the reason for each:
- Wonokromo, Surabaya: Nyai Ontosoroh's farm in This Earth of Mankind.
- Gantung, Belitung: the school of The Rainbow Troops, Andrea Hirata's village.
- Seyegan, Sleman: the students' house in Laut Bercerita.
- Pangandaran (pilgrimage): Halimunda in Beauty Is a Wound is invented; Eka Kurniawan grew up here.
- Prabumulih: one of the settings of Saman.
- Pondok Modern Gontor: the real school behind Pondok Madani in Negeri 5 Menara.
- Bandung: Perahu Kertas.
- Rangkasbitung, Lebak: Max Havelaar.
The map of Indonesia (data/id/geo.js) is built from Natural Earth admin-1: 33 provinces, before North Kalimantan
(2012) and the new provinces of Papua (2022).
Usage: python3 -I tools/content/batches/add_id1.py <app_dir> tools/content/batches/coords/add_id1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "id", DATE)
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

ID = "https://id.wikipedia.org/wiki/"
books = [
    BK("bumi-manusia", "This Earth of Mankind", "人世间", "Bumi Manusia", "Pramoedya Ananta Toer", "普拉姆迪亚·阿南达·杜尔", "1980", "id", False, ["Bumi Manusia", "Buru Quartet", "Minke", "Nyai Ontosoroh", "Annelies"]),
    BK("laskar-pelangi", "The Rainbow Troops", "天虹战队小学", "Laskar Pelangi", "Andrea Hirata", "安德烈亚·希拉塔", "2005", "id", False, ["Laskar Pelangi", "Ikal", "Lintang"]),
    BK("laut-bercerita", "The Sea Speaks His Name", "大海在诉说", "Laut Bercerita", "Leila S. Chudori", "莱拉·S. 楚多里", "2017", "id", False, ["Laut Bercerita", "Biru Laut"]),
    BK("cantik-itu-luka", "Beauty Is a Wound", "美丽是伤痕", "Cantik Itu Luka", "Eka Kurniawan", "埃卡·库尼亚万", "2002", "id", False, ["Cantik Itu Luka", "Dewi Ayu", "Halimunda"]),
    BK("saman-utami", "Saman", "萨曼", None, "Ayu Utami", "阿尤·乌塔米", "1998", "id", False, ["sastra wangi"]),
    BK("negeri-5-menara", "The Land of Five Towers", "五塔之国", "Negeri 5 Menara", "Ahmad Fuadi", "艾哈迈德·富阿迪", "2009", "id", False, ["Negeri 5 Menara", "Pondok Madani", "Alif Fikri"]),
    BK("perahu-kertas", "Paper Boat", "纸船", "Perahu Kertas", "Dewi Lestari", "德维·莱斯塔丽", "2009", "id", False, ["Perahu Kertas", "Dee Lestari", "Kugy", "Keenan"]),
]
OLD = ["max-havelaar"]   # already in the atlas (data/nl)

places = [
    b.ORIG("id-wonokromo", "Wonokromo, Surabaya", "泗水沃诺克罗莫", *C("id-wonokromo"),
        "District of southern Surabaya, East Java, where the Kali Mas branches off its parent river; it has Wonokromo station and the Jagir sluice gate. In Pramoedya Ananta Toer's This Earth of Mankind (1980), first of the Buru Quartet, which he composed as a prisoner on the island of Buru and which the Attorney General banned in 1981, Nyai Ontosoroh runs the Dutchman Herman Mellema's farm, Boerderij Buitenzorg, here at Wonokromo in the years 1898–99. The photo shows the Wonokromo locks in Dutch times. The pin is the district",
        "东爪哇省泗水南部的一个区，泗水的主河道在这里分出卡利马斯河；区里有沃诺克罗莫火车站和贾吉尔水闸。普拉姆迪亚·阿南达·杜尔的《人世间》（1980）是“布鲁岛四部曲”的第一部，是他被关押在布鲁岛时构思写成的，1981 年被总检察长查禁。书里 1898 至 1899 年间，温托索罗姨娘替荷兰人赫尔曼·梅勒马打理的农庄“茂物农场”，就在沃诺克罗莫。照片是荷兰殖民时期的沃诺克罗莫船闸。图钉标在区里"),
    b.ORIG("id-gantung", "Gantung, Belitung", "勿里洞岛甘东", *C("id-gantung"),
        "Village and district of East Belitung on the tin island of Belitung, where Andrea Hirata was born. His first novel The Rainbow Troops (Laskar Pelangi, 2005), written in six months from his childhood memories, sold five million copies; it follows ten pupils of the poor SD Muhammadiyah school in Gantong from 1974. The photo shows the replica of the school. The pin is the village",
        "勿里洞岛东部的村镇，这座岛盛产锡，安德烈亚·希拉塔就生在这里。他的第一部小说《天虹战队小学》（2005）用半年写成，取材自他的童年，卖了五百万册；书里写的是 1974 年起甘东一所穷困的穆罕默迪亚小学里的十个学生。照片是那所学校的复制品。图钉标在村里"),
    b.ORIG("id-seyegan", "Seyegan, Sleman (Yogyakarta)", "日惹斯莱曼的塞耶甘", *C("id-seyegan"),
        "Rural district of Sleman, northwest of the city of Yogyakarta. Leila S. Chudori's Laut Bercerita (2017; in English The Sea Speaks His Name, 2020) begins in 1991 with a group of students who meet in a house in Seyegan. Chudori wrote it with the help of Nezar Patria, a witness of 1998, and it tells of the young activists who disappeared that year. The photo shows a village in Margodadi, Seyegan. The pin is the district",
        "斯莱曼县的乡间，在日惹城西北。莱拉·S. 楚多里的《大海在诉说》（2017；英译本 2020 年出版）从 1991 年写起，一群大学生在塞耶甘的一栋房子里聚会、活动。楚多里写作时请 1998 年事件的亲历者内扎尔·帕特里亚帮忙，书写的是那一年失踪的青年活动人士。照片是塞耶甘马尔戈达迪的一个村子。图钉标在区里"),
    b.PIL("id-pangandaran", "Pangandaran: Eka Kurniawan's home town", "庞岸达兰：埃卡·库尼亚万长大的地方", *C("id-pangandaran"),
        "Fishing town on a narrow isthmus on the south coast of West Java, known for its surf beach; the tsunami of 17 July 2006 killed more than three hundred people here. Eka Kurniawan, born in Tasikmalaya, grew up in Pangandaran. The town of Halimunda in his first novel, Beauty Is a Wound (2002), is invented, so the atlas places the book where he grew up. The photo shows Pangandaran beach. The pin is the town",
        "西爪哇南岸一条窄地峡上的渔镇，以冲浪海滩闻名；2006 年 7 月 17 日的海啸在这里夺去了三百多人的生命。埃卡·库尼亚万生于塔西克马拉亚，在庞岸达兰长大。他的第一部长篇《美丽是伤痕》（2002）里的小城哈里蒙达是虚构的，所以地图把这本书放在他长大的地方。照片是庞岸达兰海滩。图钉标在镇上",
        ["cantik-itu-luka"]),
    b.ORIG("id-prabumulih", "Prabumulih", "普拉布穆利", *C("id-prabumulih"),
        "City in South Sumatra, a centre of oil and gas since the 1920s and known as the Pineapple City. It is one of the settings of Ayu Utami's first novel Saman (1998), which won the Jakarta Arts Council's novel competition, sold more than 100,000 copies and set off the wave of young women writers called sastra wangi. The photo shows Prabumulih station. The pin is the city",
        "南苏门答腊省的城市，1920 年代起就是石油和天然气产地，人称“菠萝城”。阿尤·乌塔米的第一部长篇《萨曼》（1998）有一部分就发生在这里；这本书赢得雅加达艺术委员会的长篇小说征文，卖出十万多册，带起了被称为“芬芳文学”的一批年轻女作家。照片是普拉布穆利火车站。图钉标在城里"),
    b.PROTO("id-gontor", "Pondok Modern Gontor (Pondok Madani)", "贡托尔现代伊斯兰寄宿学校（“马达尼学校”原型）", *C("id-gontor"),
        "Islamic boarding school (pesantren) in Ponorogo regency, East Java, founded in 1926 and known for its discipline and its stress on Arabic and English. Ahmad Fuadi studied here; his novel Negeri 5 Menara (2009), a fictionalised account of those years, calls it Pondok Madani, and it was filmed in 2013. The photo shows the school at dusk. The pin is the school",
        "东爪哇省波诺罗戈县的伊斯兰寄宿学校，1926 年创办，以纪律严格、重视阿拉伯语和英语著称。艾哈迈德·富阿迪在这里读过书；他以这段经历写成的小说《五塔之国》（2009）把它叫作“马达尼学校”，2013 年拍成了电影。照片是黄昏时的学校。图钉标在学校"),
    b.ORIG("id-bandung", "Bandung", "万隆", *C("id-bandung"),
        "Capital of West Java, in a highland basin about 700 m above sea level and ringed by volcanoes; in Dutch times it grew into a resort town for Europeans. Dee Lestari, who grew up and studied here, sets the meeting of the two heroes of Perahu Kertas (2009) at a university in Bandung. The photo shows Gedung Sate, the West Java governor's office. The pin is the city",
        "西爪哇省首府，在海拔约 700 米、火山环绕的高原盆地里；荷兰殖民时期发展成欧洲人的避暑城。在这里长大、读书的德维·莱斯塔丽，把《纸船》（2009）两位主人公的相遇安排在万隆的一所大学。照片是西爪哇省长办公楼“沙爹楼”。图钉标在城里"),
    b.ORIG("id-rangkasbitung", "Rangkasbitung, Lebak", "勒巴克的朗卡斯比通", *C("id-rangkasbitung"),
        "Town in Banten, capital of Lebak regency since 1851. Eduard Douwes Dekker lived and worked here as assistant-resident of Lebak; as Multatuli he made the district the scene of Max Havelaar (1860), the novel that shook Dutch colonial policy. The Multatuli Museum opened in the town in 2018. The photo shows the Multatuli Museum. The pin is the town",
        "万丹省的城镇，1851 年起是勒巴克县的首府。爱德华·道维斯·德克尔曾在这里任勒巴克副驻扎官；他以“穆尔塔图里”为笔名，把这一带写成了《马格斯·哈弗拉尔》（1860）的舞台，这本小说撼动了荷兰的殖民政策。2018 年，城里开了穆尔塔图里博物馆。照片是穆尔塔图里博物馆。图钉标在城里"),
]

lines = [
    b.S("id-bm-1", "bumi-manusia", "id-wonokromo", "The novel as a whole", "全书",
        "Minke, a young Javanese of noble birth and one of the few natives at the Dutch HBS in Surabaya, is dared by a schoolmate to visit Boerderij Buitenzorg at Wonokromo. There he meets Nyai Ontosoroh, a native concubine who herself runs the Dutchman Mellema's farm, and falls in love with her daughter Annelies; in the end the colonial law takes Annelies from them and ships her to the Netherlands.",
        "明凯是爪哇贵族出身的青年，泗水荷兰中学里少有的本地学生。同学跟他打赌，激他去沃诺克罗莫的“茂物农场”。他在那里见到了温托索罗姨娘——这位本地侍妾亲手掌管着荷兰人梅勒马的农场——并爱上了她的女儿安娜丽丝；最后殖民地的法律把安娜丽丝从他们身边夺走，送去了荷兰。",
        ["Boerderij Buitenzorg"], ["茂物农场"], W + "This_Earth_of_Mankind ; https://en.tempo.co/read/918771/4-important-places-mentioned-in-bumi-manusia-novel ; https://ecommons.cornell.edu/server/api/core/bitstreams/2cf689e7-6e97-4278-ba9c-ae3a5b6bf8f4/content"),
    b.S("id-lp-1", "laskar-pelangi", "id-gantung", "The novel as a whole", "全书",
        "In 1974 the little Muhammadiyah primary school in Gantong must find ten pupils or close. Ten arrive, among them the narrator Ikal and Lintang, a fisherman's son from the coast; taught by Muslimah and Harfan in a poor building, they set their hopes against those of the children at the well-equipped school of the state tin company.",
        "1974 年，甘东那所小小的穆罕默迪亚小学必须凑够十个学生，否则就要关门。十个孩子来了，其中有叙述者伊卡尔，还有海边渔夫的儿子林当；他们在简陋的校舍里跟着穆斯里玛和哈凡两位老师念书，和隔壁设备齐全的国营锡矿公司子弟学校的孩子们，各自怀着对未来的希望。",
        ["Lintang"], ["林当"], W + "Laskar_Pelangi ; " + W + "Andrea_Hirata"),
    b.S("id-lb-1", "laut-bercerita", "id-seyegan", "The novel as a whole", "全书",
        "Biru Laut, a student in Yogyakarta, and his friends gather from 1991 in a house in Seyegan to organise against the New Order; in 1998 he is among the activists who vanish. Part of the book is told by his younger sister Asmara Jati, as the family waits for years for an answer that never comes.",
        "日惹的大学生比鲁·劳特和朋友们从 1991 年起在塞耶甘的一栋房子里聚会，组织起来反对“新秩序”政权；1998 年，他成了失踪的活动人士之一。书的一部分由他的妹妹阿斯玛拉·查蒂讲述，一家人年复一年地等待，始终没有等到答案。",
        ["Seyegan"], ["塞耶甘"], ID + "Laut_Bercerita_(novel) ; https://www.gramedia.com/best-seller/?p=94564"),
    b.S("id-cl-1", "cantik-itu-luka", "id-pangandaran", "The novel as a whole", "全书",
        "At the end of colonial rule a strange fate forces the beautiful Dewi Ayu, child of a Dutch father and a native concubine, to become a prostitute; she bears three beautiful daughters, and the novel follows the fall of her family in the town of Halimunda, mixing realism and the surreal, local beliefs and myth.",
        "殖民统治末期，一个离奇的命运迫使美丽的德维·阿尤——荷兰父亲和本地侍妾的女儿——沦为妓女；她生下三个美丽的女儿，小说写的就是这个家族在哈里蒙达小城的败落，把写实与超现实、民间信仰与神话混在一起。",
        ["Dewi Ayu"], ["德维·阿尤"], ID + "Cantik_Itu_Luka ; " + W + "Eka_Kurniawan"),
    b.S("id-sa-1", "saman-utami", "id-prabumulih", "Chapter two", "第二章",
        "In the rubber country of South Sumatra a young Catholic priest tries to protect a community of rubber tappers from a plantation that wants their land. The plantation's hired thugs raze the village and kill those who resist; the priest is captured and tortured, and when the survivors free him he becomes a fugitive, gives up the priesthood and takes the name Saman.",
        "在南苏门答腊的橡胶产区，一位年轻的天主教神父想保护一群割胶人，不让种植园夺走他们的土地。种植园雇来的打手把村子夷为平地，杀害反抗的人；神父被抓去受了酷刑，幸存的村民把他救出来后，他成了逃犯，放弃了神职，改名萨曼。",
        ["rubber tappers"], ["割胶人"], W + "Saman_(novel) ; " + ID + "Saman_(novel)"),
    b.S("id-n5-1", "negeri-5-menara", "id-gontor", "The novel as a whole", "全书",
        "Alif Fikri, just out of school by Lake Maninjau in West Sumatra, wants to go on to the Bandung Institute of Technology, but his parents want him in a religious school, and he ends up at Pondok Madani in Ponorogo, where only English and Arabic may be spoken. Before each evening call to prayer he and his friends, the Sahibul Menara, sit under the mosque tower and see their dreamed-of continents in the clouds.",
        "阿利夫·菲克里刚从西苏门答腊马宁焦湖边的学校毕业，想去考万隆理工学院，父母却要他继续上宗教学校，他于是进了波诺罗戈的马达尼学校，那里只准说英语和阿拉伯语。每天昏礼的宣礼声响起之前，他和几个被称作“塔下之友”的朋友坐在清真寺的宣礼塔下，在云彩里看见各自梦想的大陆。",
        ["Sahibul Menara"], ["塔下之友"], ID + "Negeri_5_Menara ; " + W + "Pondok_Modern_Darussalam_Gontor"),
    b.S("id-pk-1", "perahu-kertas", "id-bandung", "The novel as a whole", "全书",
        "Kugy, small, dreamy and untidy, studies literature and writes fairy tales; Keenan studies economics but would rather paint. They meet as students at a university in Bandung, and each has never met anyone as strange as the other.",
        "库吉个子小、爱幻想、丢三落四，读文学，写童话；基南读经济，心里却只想画画。他们在万隆的一所大学里相遇，彼此都从没见过像对方这样古怪的人。",
        ["Bandung"], ["万隆"], ID + "Perahu_Kertas_(novel)"),
    b.S("id-mh-1", "max-havelaar", "id-rangkasbitung", "The novel as a whole", "全书",
        "Max Havelaar, newly appointed assistant-resident of Lebak, finds the Javanese farmers of the district robbed of their buffaloes and their unpaid labour by the native regent, while the colonial government looks away. His protests are rejected and he resigns. Within the book Multatuli tells the story of Saïdjah and Adinda, a village boy and girl of Lebak destroyed by the same abuses.",
        "马格斯·哈弗拉尔新任勒巴克副驻扎官，发现当地的爪哇农民被本地摄政官抢走水牛、强征无偿劳役，殖民政府却视而不见。他的抗议被驳回，只好辞职。书中还穿插了萨伊查和阿丁达的故事，一对勒巴克的乡村少男少女，毁于同样的压榨。",
        ["Lebak"], ["勒巴克"], W + "Max_Havelaar ; " + W + "Rangkasbitung"),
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

HEAD = "// Indonesia, hand-written content (tools/content/batches/add_id1.py, 2026-12-02).\n"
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
