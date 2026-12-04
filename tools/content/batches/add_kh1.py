"""12-04: Cambodia (tools/selection/kh.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Cambodian national list was found and no book set here has two lines of evidence,
so the three books are taken as recognised classics (the 12-02 rule): Loung Ung's memoir First They Killed My Father
(Goodreads about 57,000), André Malraux's The Royal Way (thegreatestbooks.org 7,103) and Marguerite Duras's The Sea
Wall.
Places, with the reason for each:
- Phnom Penh: where the memoir begins, emptied by the Khmer Rouge on 17 April 1975.
- Banteay Srei: the temple Malraux robbed in 1923, the model for The Royal Way (real-life model).
- Prey Nob: the district of Duras's mother's flooded concession, the model for the plain near 'Ram' (real-life model).
The map (data/kh/geo.js) is Natural Earth admin-1: 24 provinces and municipalities (Tbong Khmum, split from Kampong
Cham in 2013, is not drawn separately).
Usage: python3 -I tools/content/batches/add_kh1.py <app_dir> tools/content/batches/coords/add_kh1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "kh", DATE)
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
    BK("first-they-killed-my-father", "First They Killed My Father", "他们先杀了我父亲", None, "Loung Ung", "良·翁", "2000", "en", False, ["First They Killed My Father: A Daughter of Cambodia Remembers", "Loung Ung", "Khmer Rouge"]),
    BK("royal-way", "The Royal Way", "王家大道", "La Voie royale", "André Malraux", "安德烈·马尔罗", "1930", "fr", False, ["La Voie royale", "The Way of the Kings", "Perken", "Claude Vannec"]),
    BK("sea-wall", "The Sea Wall", "抵挡太平洋的堤坝", "Un barrage contre le Pacifique", "Marguerite Duras", "玛格丽特·杜拉斯", "1950", "fr", False, ["Un barrage contre le Pacifique", "A Dam Against the Pacific", "Suzanne", "Monsieur Jo"]),
]
OLD = []

places = [
    b.ORIG("kh-phnom-penh", "Phnom Penh", "金边", *C("kh-phnom-penh"),
        "Capital of Cambodia since 1865, where the Tonlé Sap meets the Mekong. On 17 April 1975 the Khmer Rouge took the city and drove its whole population out into the countryside. Loung Ung, then five, the daughter of a government official, was one of them; her memoir First They Killed My Father (2000) begins here, in the comfortable family life that ends that day. It has about 57,000 Goodreads ratings and was filmed by Angelina Jolie in 2017; Cambodia has no national list, so it is taken as a widely read classic. The photo shows the riverside. The pin is the city",
        "1865 年以来的柬埔寨首都，在洞里萨河与湄公河交汇处。1975 年 4 月 17 日，红色高棉攻占这座城市，把全城居民赶到乡下。当时五岁、父亲是政府官员的良·翁也在其中；她的回忆录《他们先杀了我父亲》（2000）就从这里、从那天戛然而止的安稳家庭生活写起。这本书 Goodreads 上约有 5.7 万人评分，2017 年由安吉丽娜·朱莉拍成电影；柬埔寨没有本国名单，所以作为广为人知的经典破例收入。照片是河滨。图钉标在城里"),
    b.PROTO("kh-banteay-srei", "Banteay Srei", "女王宫", *C("kh-banteay-srei"),
        "Small Hindu temple of pink sandstone north-east of Angkor, finished in 967 and famous for the finest carving in Khmer art. In 1923 the young André Malraux came out to Indochina to take Khmer sculpture and sell it, cut four devatas from the walls here and was arrested; he turned the adventure into his novel The Royal Way (1930), whose heroes set out along the old royal road from Angkor to strip bas-reliefs from a jungle temple. It is 7,103rd on thegreatestbooks.org's list; Cambodia has no national list, so it is taken as a recognised classic. The photo shows the temple. The pin is the temple",
        "吴哥东北的一座粉红砂岩印度教小庙，967 年建成，以高棉艺术中最精美的雕刻著称。1923 年，年轻的安德烈·马尔罗来到印度支那，打算弄走高棉雕像去卖，他从这里的墙上凿下四尊天女像，随后被捕；后来他把这段经历写进小说《王家大道》（1930），书中的主人公沿着从吴哥出发的古老王家大道，去丛林里的一座寺庙剥取浮雕。这本书在 thegreatestbooks.org 排第 7103；柬埔寨没有本国名单，所以作为公认的经典破例收入。照片是这座寺庙。图钉标在寺庙"),
    b.PROTO("kh-prey-nob", "Prey Nob", "普雷诺", *C("kh-prey-nob"),
        "Rural district on the Gulf of Thailand, between Kampot and the old port of Ream. In 1927 Marguerite Duras's mother, a widowed schoolteacher, bought a concession of waste land in Prey Nob, about 80 km from Kampot; the sea flooded it, and the experience gave Duras the story of The Sea Wall (1950), in which a widow's bungalow stands on the marshy plain of 'Kam' near the little port of 'Ram'. Cambodia has no national list, so it is taken as a recognised classic. The photo shows the hills of Ream National Park. The pin is the district",
        "泰国湾边的一个农村县，在贡布和老港口雷姆之间。1927 年，杜拉斯守寡当教师的母亲在距贡布约 80 公里的普雷诺买下一块荒地做租让地；海水淹了这块地，这段经历给了杜拉斯《抵挡太平洋的堤坝》（1950）的故事——小说里，一个寡妇的平房就在“甘”的沼泽平原上，靠近小港“拉姆”。柬埔寨没有本国名单，所以作为公认的经典破例收入。照片是雷姆国家公园的山丘。图钉标在县里"),
]

lines = [
    b.S("kh-ung-1", "first-they-killed-my-father", "kh-phnom-penh", "The memoir as a whole", "全书",
        "Until she is five, Loung Ung lives in Phnom Penh, one of seven children of a high-ranking government official, a clever, mischievous girl her father adores. In April 1975 the Khmer Rouge capture the city and order everyone out. The family flee from village to village, hiding their education and their past, and are worked and starved in the new communes. Soldiers take her father away and he does not come back; later her mother and youngest sister are taken too. To survive, the children split up: her brothers and sisters are sent to labour camps, and Loung walks to a camp where she is trained as a child soldier. When the Vietnamese overthrow the Khmer Rouge in 1979, the surviving siblings slowly find one another again.",
        "五岁以前，良·翁住在金边，是一位高级政府官员七个孩子中的一个，一个聪明调皮、深得父亲宠爱的女孩。1975 年 4 月，红色高棉攻占金边，命令所有人离开。一家人从一个村子逃到另一个村子，隐瞒自己受过教育、隐瞒过去，在新建的公社里挨饿做苦工。士兵把她的父亲带走了，他再也没有回来；后来母亲和最小的妹妹也被带走。为了活下去，孩子们分散开：哥哥姐姐被送进劳动营，良·翁自己走到一个营地，在那里被训练成童兵。1979 年越南军队推翻红色高棉后，活下来的兄弟姐妹才慢慢重新团聚。",
        ["Phnom Penh"], ["金边"], "https://en.wikipedia.org/wiki/First_They_Killed_My_Father ; https://en.wikipedia.org/wiki/Loung_Ung"),
    b.S("kh-royal-1", "royal-way", "kh-banteay-srei", "The novel as a whole", "全书",
        "On a liner from Marseille to Indochina, the young Frenchman Claude Vannec, an amateur of Khmer art, meets Perken, an ageing Danish adventurer who has spent years in the hinterland. They join forces: Claude wants to find temples along the old royal road from Angkor and carry off their bas-reliefs to sell; Perken needs money and wants to find Grabot, an adventurer who has vanished into the unmapped territory of the Moï. In the jungle they cut the carvings from a ruined temple, but their guide abandons them, and, afraid of the colonial authorities, they push on through hostile country, past swamps, insects and spiked traps. Among the Stieng they find Grabot, enslaved and broken, and are besieged. Perken saves them, but a wound in his knee turns septic, and the novel ends with his slow death, far from any doctor.",
        "在从马赛开往印度支那的邮轮上，爱好高棉艺术的年轻法国人克洛德·瓦内克，认识了在内地闯荡多年的丹麦老冒险家佩尔肯。两人联手：克洛德想沿着从吴哥出发的古老王家大道寻找寺庙，把浮雕运走卖掉；佩尔肯需要钱，还想找到消失在地图上没有标出的“莫伊人”地区的冒险家格拉博。他们在丛林里从一座废寺上凿下了雕刻，向导却丢下他们跑了；他们害怕殖民当局，只好穿过充满敌意的地带往前走，一路是沼泽、毒虫和尖竹陷阱。他们在斯丁人中间找到了已被奴役、形同废人的格拉博，随即被围困。佩尔肯救出了大家，膝盖上的伤口却化了脓；小说以他远离任何医生、慢慢死去作结。",
        ["Angkor"], ["吴哥"], W + "The_Royal_Way ; https://fr.wikipedia.org/wiki/Andr%C3%A9_Malraux ; " + W + "Banteay_Srei"),
    b.S("kh-seawall-1", "sea-wall", "kh-prey-nob", "The novel as a whole", "全书",
        "In the south of French Indochina in 1931, a widow lives with her two children, Joseph, twenty, and Suzanne, sixteen, in a bungalow on the marshy plain near the little port of Ram. She played the piano in a cinema for fifteen years to save for this concession, only to find it cannot be farmed: every year the high tides of the sea, which she insists on calling the Pacific, wash away the crops, and the dams she builds against it collapse. Ruined and harassed by corrupt officials, she begins to lose her mind. When their old horse dies, they go down to Ram and meet Monsieur Jo, a rich, ugly young planter with an enormous diamond on his finger, who falls for Suzanne. The mother hopes he will marry her and guards their meetings; he tries to buy Suzanne with presents, a dress, a gramophone, and at last gives her a diamond, which ends his visits.",
        "1931 年，在法属印度支那南部，一个寡妇带着两个孩子——二十岁的约瑟夫和十六岁的苏珊——住在小港“拉姆”附近沼泽平原上的一座平房里。她在电影院弹了十五年钢琴，攒钱买下这块租让地，却发现它根本种不了庄稼：每年大潮都会冲掉庄稼——她执意把那片海叫作太平洋——她筑起来挡海的堤坝也一次次坍塌。她倾家荡产，又受贪官刁难，渐渐失去了理智。老马死后，一家人下山到拉姆，遇见了富有却丑陋、指头上戴着一颗大钻石的年轻种植园主约先生，他迷上了苏珊。母亲盼着他娶女儿，严加看守两人的见面；他用礼物、一条裙子、一台留声机想把苏珊“买”下来，最后送了她一颗钻石，他和这一家的来往也就此结束。",
        ["Ram"], ["拉姆"], "https://fr.wikipedia.org/wiki/Un_barrage_contre_le_Pacifique ; https://fr.wikipedia.org/wiki/Marguerite_Duras"),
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

HEAD = "// Cambodia, hand-written content (tools/content/batches/add_kh1.py, 2026-12-04).\n"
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
