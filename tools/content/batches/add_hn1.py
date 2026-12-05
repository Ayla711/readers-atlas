"""12-04: Honduras (tools/selection/hn.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Honduran national list was found and no book set here has two lines of evidence, so
three books are taken as recognised classics (the 12-02 rule): O. Henry's Cabbages and Kings (1904; first among books
set in Honduras on thegreatestbooks.org), Paul Theroux's The Mosquito Coast (1981) and Ramón Amaya Amador's Prisión
verde (1950).
Places, with the reason for each:
- Trujillo: the model for the novel's coast town of Coralio, where O. Henry stayed in 1896 (real-life model); the
  Wikipedia point falls 1.8 km off the Natural Earth coastline, so its region is given as Colón.
- La Ceiba: where the Fox family lands and Allie buys Jeronimo (in the book).
- Olanchito: Amaya Amador's birthplace, where his manuscripts, ashes and writing table are kept (pilgrimage).
The map (data/hn/geo.js) is Natural Earth admin-1: the eighteen departments.
Usage: python3 -I tools/content/batches/add_hn1.py <app_dir> tools/content/batches/coords/add_hn1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "hn", DATE)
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
    BK("cabbages-and-kings", "Cabbages and Kings", "白菜与国王", None, "O. Henry", "欧·亨利", "1904", "en", True, ["Anchuria", "Coralio"]),
    BK("mosquito-coast", "The Mosquito Coast", "蚊子海岸", None, "Paul Theroux", "保罗·索鲁", "1981", "en", False, ["Allie Fox"]),
    BK("prision-verde", "Green Prison", "绿色监狱", "Prisión verde", "Ramón Amaya Amador", "拉蒙·阿马亚·阿马多尔", "1950", "es", False, ["Prisión verde", "Prision verde"]),
]
OLD = []

places = [
    b.PROTO("hn-trujillo", "Trujillo", "特鲁希略", *C("hn-trujillo"),
        "Town on a bluff above the Bay of Trujillo on the Caribbean coast, capital of the department of Colón; Columbus landed here in 1502, his first landfall on the Central American mainland, and the Spanish town dates from the 1520s. In 1896 William Sydney Porter, indicted for embezzling bank funds in Texas, fled to Honduras and spent about seven months there, mostly in Trujillo, holed up in a hotel. Out of that stay came his first book, Cabbages and Kings (1904), published as O. Henry: its coast town of Coralio is based on Trujillo and its republic of Anchuria on Honduras, and in it he coined the phrase \"banana republic\". It is the first of the books thegreatestbooks.org sets in Honduras (6,243rd overall); Honduras has no national list, so it is taken as a recognised classic. The photo shows the Bay of Trujillo from the mountain. The pin is the town",
        "加勒比海岸边一座建在特鲁希略湾峭壁上的小城，科隆省首府；1502 年哥伦布在这里登陆，这是他第一次踏上中美洲大陆，西班牙人的城镇始建于 16 世纪 20 年代。1896 年，因在得克萨斯挪用银行资金被起诉的威廉·西德尼·波特逃到洪都拉斯，在那里待了大约七个月，大部分时间躲在特鲁希略的一家旅馆里。这段经历催生了他以欧·亨利为笔名出版的第一本书《白菜与国王》（1904）：书中的海滨小城科拉里奥以特鲁希略为原型，安楚里亚共和国以洪都拉斯为原型，“香蕉共和国”一词也出自这本书。它在 thegreatestbooks.org 以洪都拉斯为背景的书中排第一（总榜第 6243）；洪都拉斯没有本国名单，所以作为公认的经典破例收入。照片是从山上俯瞰特鲁希略湾。图钉标在城里", region="HN-CL"),
    b.ORIG("hn-laceiba", "La Ceiba", "拉塞瓦", *C("hn-laceiba"),
        "Port city on the north coast, capital of the department of Atlántida and one of the most important cities in Honduras; it was officially founded in 1877 and named after a giant ceiba tree that grew near the old dock. In Paul Theroux's The Mosquito Coast (1981), the inventor Allie Fox, sick of America, brings his family here on a banana boat from Baltimore; in La Ceiba he buys a tiny settlement called Jeronimo from a drunk German, and from here they set off by launch for the Aguán River and the jungle. The novel won the James Tait Black Memorial Prize and was the Yorkshire Post Novel of the Year, and it has more than 14,000 ratings on Goodreads; Honduras has no national list, so it is taken as a recognised modern classic. The photo shows the city hall on the main avenue. The pin is the city",
        "北部海岸的港口城市，阿特兰蒂达省首府，洪都拉斯最重要的城市之一；1877 年正式建城，得名于老码头边一棵巨大的木棉树（西班牙语“ceiba”）。在保罗·索鲁的《蚊子海岸》（1981）里，厌倦了美国的发明家阿利·福克斯带着全家从巴尔的摩搭上一艘运香蕉的船来到这里；他在拉塞瓦从一个醉醺醺的德国人手里买下一个叫赫罗尼莫的小定居点，一家人从这里坐汽艇出发，前往阿关河和丛林。这部小说获得詹姆斯·泰特·布莱克纪念奖，是《约克郡邮报》年度小说，在 Goodreads 上有一万四千多人评分；洪都拉斯没有本国名单，所以作为公认的现代经典破例收入。照片是大街上的市政厅。图钉标在城里"),
    b.PIL("hn-olanchito", "Olanchito, Ramón Amaya Amador's town", "拉蒙·阿马亚·阿马多尔的故乡奥兰奇托", *C("hn-olanchito"),
        "Town in the department of Yoro, in the banana country of the Aguán valley, founded in 1530. Ramón Amaya Amador was born here in 1916; he worked as a primary-school teacher and as a sprayer of pesticide in the banana fields before becoming a journalist, and he fled political persecution to Guatemala in 1944. His novel Prisión verde (Green Prison), first published in Mexico in 1950, is his best-known work, one of the classic novels of the banana plantations, and has been called the most persecuted book in the country. He died in a plane crash in Czechoslovakia in 1966, and in 1991 his work was declared a treasure of the national culture. His manuscripts, books and ashes are kept in Olanchito, and a small museum shows the table at which he wrote Prisión verde. Honduras has no national list, so the novel is taken as a recognised classic. The photo shows the town's San Jorge municipal stadium with the hills behind. The pin is the town",
        "约罗省的一座小城，位于阿关河谷的香蕉产区，建于 1530 年。拉蒙·阿马亚·阿马多尔 1916 年生于此地；他当过小学教师，在香蕉园里打过农药，后来做了记者，1944 年为躲避政治迫害逃往危地马拉。他的小说《绿色监狱》1950 年在墨西哥首次出版，是他最有名的作品、香蕉种植园小说的经典之一，被称为这个国家受迫害最多的书。1966 年他在捷克斯洛伐克死于空难，1991 年他的作品被宣布为国家文化瑰宝。他的手稿、藏书和骨灰都保存在奥兰奇托，一座小博物馆里陈列着他写《绿色监狱》时用的那张桌子。洪都拉斯没有本国名单，所以这部小说作为公认的经典破例收入。照片是城里的圣豪尔赫市立体育场和后面的山。图钉标在城里",
        ["prision-verde"]),
]

lines = [
    b.S("hn-ck-1", "cabbages-and-kings", "hn-trujillo", "The Proem: By the Carpenter", "序：木匠说",
        "\"They will tell you in Anchuria, that President Miraflores, of that volatile republic, died by his own hand in the coast town of Coralio.\" From this rumour the book unfolds in loosely linked stories, set in Coralio and its republic, which come together only at the end. In one of them, \"The Admiral\", Anchuria, whose whole economy rests on its fruit, is called \"a small maritime banana republic\": the first appearance of a phrase that has been used ever since for countries ruled in the interest of foreign fruit companies.",
        "“在安楚里亚，人们会告诉你，那个反复无常的共和国的总统米拉弗洛雷斯，是在海滨小城科拉里奥自尽的。”这本书就从这个传言出发，展开一组发生在科拉里奥和它所在的共和国里、彼此松散相连的故事，直到最后才汇到一起。其中一篇《海军上将》把全部经济都靠水果的安楚里亚称为“一个小小的海上香蕉共和国”——这个说法由此第一次出现，此后一直被用来指那些为外国水果公司利益所左右的国家。",
        ["Coralio"], ["科拉里奥"], "https://www.gutenberg.org/ebooks/2777 ; " + W + "Cabbages_and_Kings_(novel)"),
    b.S("hn-mc-1", "mosquito-coast", "hn-laceiba", "Parts one and two: \"Banana Boat\" and \"The Ice-House at Jeronimo\"", "第一、二部《香蕉船》《赫罗尼莫的冰屋》",
        "Allie Fox, a brilliant inventor with nine patents and six pending, has grown so disgusted with consumerism, schooling and culture in the United States, and so sure a world war is coming, that he moves his family from Hatfield, Massachusetts, to the Mosquito Coast of Honduras. They give away their pick-up in Baltimore and board a banana boat to La Ceiba, where Allie buys a tiny settlement called Jeronimo from a drunk German. Taking over the launch from its captain, Mr Haddy, he steers it up the Aguán River to Jeronimo, where, with the help of the local Creoles and Zambus, he turns the overgrown clearing into a thriving community and builds a huge ice-making machine he calls Fat Boy.",
        "阿利·福克斯是个才华横溢的发明家，手握九项专利，还有六项在申请。他对美国的消费主义、教育和文化厌恶至极，又认定世界大战就要来了，于是带着全家从马萨诸塞州的哈特菲尔德搬到洪都拉斯的蚊子海岸。他们在巴尔的摩送掉了皮卡，登上一艘运香蕉的船前往拉塞瓦；阿利在那里从一个醉醺醺的德国人手里买下了一个叫赫罗尼莫的小定居点。他从船长哈迪先生手里夺过汽艇的掌控权，把船开上阿关河，到了赫罗尼莫；在当地克里奥尔人和桑博人的帮助下，他把这片荒草丛生的空地变成了一个兴旺的社区，还造了一台巨大的制冰机，取名“胖小子”。",
        ["La Ceiba"], ["拉塞瓦"], W + "The_Mosquito_Coast_(novel)"),
    b.S("hn-pv-1", "prision-verde", "hn-olanchito", "The novel as a whole", "全书",
        "Prisión verde follows a group of campeños, the labourers of the banana plantations, at Culuco, a banana camp on the north coast that has since disappeared. All day they toil in the plantations, and at nightfall, their legs shaking with tiredness, they leave the green prison of the banana groves only to shut themselves in the meagre prison of the company barracks. Hunger, sickness and the poison they spray wear them down, the fruit company and the government stand together against them, and among them men emerge who try to bring the workers together. Amaya Amador wrote the book from what he had lived in the banana fields; the table he wrote it on is kept in a small museum in Olanchito.",
        "《绿色监狱》写的是一群“坎佩尼奥”——香蕉种植园里的工人——在北部海岸一个如今已经消失的香蕉营地库卢科的生活。他们整天在种植园里劳作，天黑时拖着累得发抖的双腿，走出香蕉林这座绿色的监狱，又把自己关进公司工棚这座贫瘠的监狱。饥饿、疾病和他们喷洒的毒药一点点把他们耗尽，水果公司和政府站在一起与他们作对，而他们中间也出现了想把工人团结起来的人。阿马亚·阿马多尔是根据自己在香蕉园里的亲身经历写成这本书的；他写书用的那张桌子如今保存在奥兰奇托的一座小博物馆里。",
        ["Culuco", "Olanchito"], ["库卢科", "奥兰奇托"], "https://vlex.com.co/vid/retorno-prision-verde-857239830 ; https://www.latribuna.hn/2024/05/05/en-el-108-aniversario-de-su-nacimiento-prision-verde-y-amaya-amador-una-ruta-singular/ ; https://www.redalyc.org/journal/393/39369750008/39369750008.pdf ; https://www.laprensa.hn/espectaculos/aqui-empuno-su-pluma-amaya-amador-BELP674522"),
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

HEAD = "// Honduras, hand-written content (tools/content/batches/add_hn1.py, 2026-12-04).\n"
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
