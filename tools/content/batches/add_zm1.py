"""12-04: Zambia (tools/selection/zm.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No Zambian national list was found and no book set here has two lines of evidence, so two
books are taken as recognised modern classics (the 12-02 rule): Namwali Serpell's The Old Drift (2019; Arthur C.
Clarke and Anisfield-Wolf awards 2020; thegreatestbooks.org 6,709) and Ellen Banda-Aaku's Patchwork (2011; Penguin
Prize for African Writing 2010).
Places, with the reason for each:
- Livingstone: the town founded when malaria drove the settlers from the Old Drift, where the novel opens.
- Lusaka: Pumpkin's city in Patchwork.
The map (data/zm/geo.js) is Natural Earth admin-1: Zambia's ten provinces.
Usage: python3 -I tools/content/batches/add_zm1.py <app_dir> tools/content/batches/coords/add_zm1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "zm", DATE)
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
    BK("old-drift-serpell", "The Old Drift", "老渡口", None, "Namwali Serpell", "纳姆瓦莉·瑟佩尔", "2019", "en", False, ["Afronauts", "Nkoloso", "Sibilla", "Matha"]),
    BK("patchwork-banda-aaku", "Patchwork", "拼布", None, "Ellen Banda-Aaku", "埃伦·班达-阿库", "2011", "en", False, ["Pumpkin", "Joseph Sakavungo"]),
]
OLD = []

places = [
    b.ORIG("zm-livingstone", "Livingstone and the Old Drift", "利文斯敦与老渡口", *C("zm-livingstone"),
        "Town ten kilometres north of the Zambezi, near Victoria Falls. Above the falls lay the Old Drift, the main crossing of the river, where a British settlement grew up in the 1890s and became the country's first municipality, until malaria, carried by the mosquitoes of the river, drove the settlers to higher ground and Livingstone was founded in 1905. Namwali Serpell, born in Lusaka, took the name and the opening of her first novel, The Old Drift (2019), from this settlement, and a chorus of mosquitoes narrates parts of the book; it won the Arthur C. Clarke Award and the Anisfield-Wolf Book Award in 2020. It is third among thegreatestbooks.org's books set in Zambia (6,709th overall), with about 8,000 Goodreads ratings; Zambia has no national list, so it is taken as a recognised modern classic. The photo shows the Zambezi above Victoria Falls. The pin is Livingstone",
        "赞比西河以北十公里、维多利亚瀑布附近的城市。瀑布上游的“老渡口”曾是渡河的主要地点，19 世纪 90 年代那里兴起了一个英国人的定居点，成了这个国家的第一个自治市；后来河边的蚊子传播疟疾，迫使定居者迁往高处，1905 年建起了利文斯敦。生于卢萨卡的纳姆瓦莉·瑟佩尔用这个定居点为她的第一部长篇《老渡口》（2019）命名并开篇，书中有些段落还由一群蚊子来讲述；这部小说获得 2020 年阿瑟·C. 克拉克奖和安斯菲尔德-沃尔夫图书奖。它在 thegreatestbooks.org 以赞比亚为背景的书里排第三（总榜第 6709），Goodreads 上约有 8000 人评分；赞比亚没有本国名单，所以作为公认的现代经典破例收入。照片是维多利亚瀑布上游的赞比西河。图钉标在利文斯敦"),
    b.ORIG("zm-lusaka", "Lusaka", "卢萨卡", *C("zm-lusaka"),
        "Capital of Zambia, on the central plateau. Ellen Banda-Aaku, who grew up in Zambia and studied in Lusaka, set her first novel, Patchwork (2011), in the Lusaka of the late 1970s, where nine-year-old Pumpkin, the daughter of a rich man's mistress, is torn between her parents' two worlds. It won the Penguin Prize for African Writing in 2010 and was shortlisted for the Commonwealth Book Prize in 2012. Zambia has no national list, so it is taken as a prize-winning modern classic. The photo shows central Lusaka from above. The pin is the city",
        "赞比亚首都，位于中部高原。在赞比亚长大、在卢萨卡读过大学的埃伦·班达-阿库，把她的第一部长篇《拼布》（2011）放在 20 世纪 70 年代末的卢萨卡：九岁的“南瓜”是一个富人情妇的女儿，在父母的两个世界之间被撕扯。这部小说获得 2010 年企鹅非洲写作奖，2012 年入围英联邦图书奖短名单。赞比亚没有本国名单，所以作为获奖的现代经典破例收入。照片是从高处俯瞰卢萨卡市中心。图钉标在城里"),
]

lines = [
    b.S("zm-olddrift-1", "old-drift-serpell", "zm-livingstone", "The novel as a whole", "全书",
        "The novel opens at the Old Drift, the settlement by the Zambezi near Victoria Falls, in the voice of Percy M. Clark, a real Englishman who settled in Northern Rhodesia early in the twentieth century; his careless acts, which first injure a local boy, N'gulube, in a bar and later shoot him by accident, bind three families together for a century. Their three grandmothers are Sibilla, born in Italy and covered from head to foot in hair that never stops growing, who comes to the Zambezi when her husband takes a post at the Kariba Dam; Agnes, Clark's granddaughter, an English tennis prodigy who goes blind; and Matha, a Bemba girl who becomes one of Edward Nkoloso's Afronauts, named in 1964 as the astronaut bound for Mars, and who, after a heartbreak, cannot stop crying. Their children and grandchildren meet in Lusaka, and the story runs on into a near future of embedded devices and tiny solar-powered drones, until the three youngest descendants turn back to the dam, with a swarm of mosquitoes watching over it all.",
        "小说在维多利亚瀑布附近赞比西河边的定居点“老渡口”开场，叙述者是珀西·M. 克拉克——一个 20 世纪初真实定居北罗得西亚的英国人。他的冒失之举——先是在酒吧里害本地男孩恩古卢贝受了伤，后来又开枪误伤了他——把三个家族的命运绑在一起，绵延一个世纪。三位祖母分别是：生在意大利、浑身长满不停生长的毛发的西比拉，丈夫去卡里巴水坝任职，她随之来到赞比西河；克拉克的孙女、英国网球神童阿格尼丝，后来双目失明；本巴族女孩玛莎，成了爱德华·恩科洛索的“非洲宇航员”之一，1964 年被指定为飞往火星的宇航员，失恋后泪流不止。她们的子孙在卢萨卡相遇，故事一直延续到植入式设备和太阳能微型无人机的近未来，直到三个最年轻的后人重新把目光投向那座水坝——而一群蚊子始终在一旁看着这一切。",
        ["Old Drift"], ["老渡口"], W + "The_Old_Drift ; https://www.supersummary.com/the-old-drift/summary/ ; https://www.thenation.com/article/archive/namwali-serpell-the-old-drift-novel-review/tnamp ; https://www.npr.org/2019/04/07/710315354/the-old-drift-takes-the-long-view-of-human-and-mosquito-history ; https://www.dailymaverick.co.za/?p=896782"),
    b.S("zm-patchwork-1", "patchwork-banda-aaku", "zm-lusaka", "The novel as a whole", "全书",
        "Lusaka, 1978. Pumpkin, nine years old and so called because she was a fat, chubby-cheeked baby, is the daughter of Joseph Sakavungo, a rich, power-hungry self-made man and a shameless philanderer, and of his unstable mistress. Pulled between her father's world and her mother's, she has to invent a web of lies to keep up the appearance of a proper family. Narrated by Pumpkin herself, the novel follows her as she grows up and tries to come to terms with who she is and to make a future out of the torn patchwork of her parents' lives, and through her it shows the stigma, the divisions of class and the broken homes of the Lusaka of the late 1970s.",
        "1978 年的卢萨卡。九岁的“南瓜”之所以有这个外号，是因为她小时候是个胖嘟嘟、脸蛋圆圆的婴儿。她的父亲约瑟夫·萨卡温戈白手起家、富有而贪恋权势，又是个毫无顾忌的花心男人；母亲是他情绪不稳的情妇。夹在父亲和母亲的两个世界之间，她不得不编出一张谎言的网，维持一个体面家庭的假象。小说由“南瓜”自己讲述，跟着她长大，看她如何接受自己是谁，如何用父母生活撕裂成的碎布拼出自己的未来；借着她，小说写出了 70 年代末卢萨卡的污名、阶层的分隔和破碎的家庭。",
        ["Lusaka"], ["卢萨卡"], "https://www.buecher.de/artikel/buch/patchwork/68538256 ; https://www.monitor.co.ug/uganda/lifestyle/reviews-profiles/to-co-exist-we-must-love-1503290 ; https://www.schweitzer-online.de/en/buch/Banda-Aaku/Patchwork/9783884234396/A19327203/ ; https://www.foyles.co.uk/book/patchwork/ellen-banda-aaku/9781035900459 ; " + W + "Ellen_Banda-Aaku"),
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

HEAD = "// Zambia, hand-written content (tools/content/batches/add_zm1.py, 2026-12-04).\n"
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
