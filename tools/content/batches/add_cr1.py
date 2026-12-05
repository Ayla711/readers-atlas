"""12-04: Costa Rica (tools/selection/cr.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No Costa Rican national "best books" list was found and thegreatestbooks.org would
not load, so four books are taken as recognised classics (the 12-02 rule): Michael Crichton's Jurassic Park (1990;
over a million Goodreads ratings), Fernando Contreras Castro's Única mirando al mar (1993; recommended reading in
Costa Rican secondary schools), José León Sánchez's La isla de los hombres solos (1963) and Carlos Luis Fallas's
Mamita Yunai (1941).
Places, with the reason for each:
- Cabo Blanco Absolute Natural Reserve: the beach where the novel opens (in the book).
- Río Azul, La Unión: the dump where the novel is set (in the book); the pin is the district.
- San Lucas Island: the penal colony of the novel (in the book); it lies off the Natural Earth coastline, so its
  region is given as Puntarenas.
- Talamanca: where the narrator goes to watch over the election in part one (in the book).
The map (data/cr/geo.js) is Natural Earth admin-1: the seven provinces.
Usage: python3 -I tools/content/batches/add_cr1.py <app_dir> tools/content/batches/coords/add_cr1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "cr", DATE)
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
    BK("jurassic-park", "Jurassic Park", "侏罗纪公园", None, "Michael Crichton", "迈克尔·克莱顿", "1990", "en", False, ["Jurassic Park (novel)"]),
    BK("unica-mirando-al-mar", "Única Looking at the Sea", "望海的乌妮卡", "Única mirando al mar", "Fernando Contreras Castro", "费尔南多·孔特雷拉斯·卡斯特罗", "1993", "es", False, ["Única mirando al mar", "Unica mirando al mar"]),
    BK("isla-hombres-solos", "The Island of Lonely Men", "孤独男人之岛", "La isla de los hombres solos", "José León Sánchez", "何塞·莱昂·桑切斯", "1963", "es", False, ["La isla de los hombres solos", "God Was Looking the Other Way"]),
    BK("mamita-yunai", "Mamita Yunai", "尤奈妈妈", None, "Carlos Luis Fallas", "卡洛斯·路易斯·法利亚斯", "1941", "es", False, ["Calufa", "Mamita Yunai: el infierno de las bananeras"]),
]
OLD = []

places = [
    b.ORIG("cr-caboblanco", "Cabo Blanco Absolute Natural Reserve", "卡沃布兰科绝对自然保护区", *C("cr-caboblanco"),
        "Nature reserve on the southern tip of the Nicoya Peninsula, near Montezuma, Cabuya and Malpaís, with about 12.7 km² of forest and 17.9 km² of sea. It was created in 1963 after a campaign by Nils Olof Wessberg and was the country's first major conservation project. Michael Crichton's Jurassic Park (1990) opens here: an American family on holiday drive their Land Rover through the reserve, on the west coast of Costa Rica, looking for an empty beach, and on the sand a small creature that walks on its hind legs bites their daughter. The island where the dinosaurs are bred, Isla Nublar, is invented. With more than a million ratings on Goodreads the novel is the best-known book set in Costa Rica; the country has no national list, so it is taken as a recognised popular classic. The photo shows a beach at Cabo Blanco. The pin is the reserve",
        "尼科亚半岛南端的自然保护区，靠近蒙特苏马、卡武亚和马尔派斯，陆地约 12.7 平方公里，海域约 17.9 平方公里。保护区 1963 年在尼尔斯·奥洛夫·韦斯贝里推动下设立，是哥斯达黎加第一个大型保护项目。迈克尔·克莱顿的《侏罗纪公园》（1990）就从这里开篇：一家美国人来度假，开着路虎穿过哥斯达黎加西海岸的这片保护区，想找一处没人的海滩；在沙滩上，一只用后腿走路的小动物咬伤了他们的女儿。培育恐龙的努布拉岛是虚构的。这部小说在 Goodreads 上有一百多万人评分，是以哥斯达黎加为背景最知名的书；哥斯达黎加没有本国名单，所以作为公认的通俗经典破例收入。照片是卡沃布兰科的一处海滩。图钉标在保护区"),
    b.ORIG("cr-rioazul", "Río Azul, La Unión", "拉乌尼翁的里奥阿苏尔", *C("cr-rioazul"),
        "District of the canton of La Unión in Cartago Province, south-east of San José. An open-air dump for the rubbish of the Greater Metropolitan Area was set up here by law in 1973, when the district was still farmland; it was closed in 2007 after 34 years, and for all that time hundreds of people made a living from what was dumped there. Fernando Contreras Castro's first novel, Única mirando al mar (1993), is set among these scavengers, the buzos (\"divers\"), at a time when the dump was about to close. It soon became a best-seller and is recommended reading in Costa Rican secondary schools; Elaine S. Brooks's English translation, Única Looking at the Sea, appeared in 2017. The country has no national list, so the novel is taken as a recognised modern classic. The photo shows rubbish burning on a hillside near Río Azul. The pin is the district",
        "卡塔戈省拉乌尼翁县的一个区，在圣何塞东南。1973 年，这里依法设立了一座露天垃圾场，接收首都大都会区的垃圾，那时这个区还是一片农田；垃圾场 2007 年关闭，前后运营了 34 年，这些年里有好几百人靠扔在这里的东西过活。费尔南多·孔特雷拉斯·卡斯特罗的第一部小说《望海的乌妮卡》（1993）就写这些拾荒的人——“潜水员”，故事发生在垃圾场即将关闭的时候。小说很快成为畅销书，是哥斯达黎加中学的推荐读物；伊莱恩·S. 布鲁克斯的英译本 2017 年出版。哥斯达黎加没有本国名单，所以这部小说作为公认的现代经典破例收入。照片是里奥阿苏尔附近山坡上焚烧的垃圾。图钉标在这个区"),
    b.ORIG("cr-sanlucas", "San Lucas Island", "圣卢卡斯岛", *C("cr-sanlucas"),
        "Island of about 4.6 km² in the Gulf of Nicoya, some 8 km from the port of Puntarenas. From 1873 to 1991 it held a notoriously brutal prison; after it closed the island became a wildlife refuge, and in 2020 it was declared Costa Rica's thirtieth national park, with the old prison buildings kept as a historic site. José León Sánchez, sentenced at 19 for the 1950 robbery of the Basilica of Los Ángeles in Cartago, in which a guard died, served years of his sentence here and learned to read and write in prison. His novel La isla de los hombres solos, written in pencil on the paper of cement sacks, draws on his own experience and on the testimony of other prisoners; it became one of the best-selling books of Latin American literature, and in 2017 he received the Magón National Prize for Culture. The country has no national list, so the novel is taken as a recognised classic. The photo shows the island's main pier and the old prison buildings. The pin is the island",
        "尼科亚湾里一座约 4.6 平方公里的岛，离蓬塔雷纳斯港约 8 公里。1873 至 1991 年，这里是一座以残酷闻名的监狱；监狱关闭后，岛成了野生动物保护区，2020 年被定为哥斯达黎加第三十座国家公园，旧监狱的建筑作为历史遗址保留下来。何塞·莱昂·桑切斯 19 岁时因 1950 年卡塔戈天使圣母大教堂的抢劫案被判刑（案中一名看守身亡），在这里服了多年刑，在狱中学会了读书写字。他的小说《孤独男人之岛》用铅笔写在水泥袋纸上，取材于他自己的经历和其他犯人的讲述，成为拉丁美洲文学中最畅销的书之一；2017 年他获得马贡国家文化奖。哥斯达黎加没有本国名单，所以这部小说作为公认的经典破例收入。照片是岛上的主码头和旧监狱建筑。图钉标在岛上", region="CR-P"),
    b.ORIG("cr-talamanca", "Talamanca", "塔拉曼卡", *C("cr-talamanca"),
        "Canton in the south of Limón Province, on the Caribbean side, bordering Panama along the Sixaola River; its head town is Bribri, and much of it is indigenous Bribri and Cabécar land. Carlos Luis Fallas (\"Calufa\", 1909–1966) worked as a young man for the United Fruit Company on its banana plantations in Limón, and at one election he went to Talamanca as an election watcher for the Bloque de Obreros y Campesinos. Mamita Yunai (1941), his first novel, grew out of the report he wrote for his party; its first part follows the narrator to Talamanca to watch over a vote everyone knows will be rigged. The novel went unnoticed until Pablo Neruda drew attention to it and a Chilean edition appeared in 1949; it is counted a classic of Costa Rican literature and has been translated into Chinese, Russian, German and English, among other languages. The country has no national list, so the novel is taken as a recognised classic. The photo shows the Sixaola River on the border with Panama. The pin is the canton",
        "利蒙省南部的一个县，在加勒比海一侧，沿锡克绍拉河与巴拿马接壤；县城是布里布里，县内很大一部分是布里布里人和卡贝卡尔人的土著保留地。卡洛斯·路易斯·法利亚斯（人称“卡卢法”，1909–1966）年轻时在利蒙给联合果品公司的香蕉种植园做工；有一次大选，他作为工农联盟的监票员去了塔拉曼卡。他的第一部小说《尤奈妈妈》（1941）就脱胎于他交给党的那份报告；小说第一部分跟着叙述者来到塔拉曼卡，监督一场人人都知道会被操纵的投票。小说起初无人注意，直到巴勃罗·聂鲁达为它奔走，1949 年在智利重版；它被视为哥斯达黎加文学的经典，译成了中文、俄文、德文、英文等多种语言。哥斯达黎加没有本国名单，所以这部小说作为公认的经典破例收入。照片是与巴拿马交界的锡克绍拉河。图钉标在县里"),
]

lines = [
    b.S("cr-jp-1", "jurassic-park", "cr-caboblanco", "First iteration: \"Almost Paradise\"", "第一次迭代：《几乎是天堂》",
        "On a July morning in 1989, Mike Bowman, a real-estate developer from Dallas on holiday with his wife Ellen and their daughter Tina, drives a Land Rover through the Cabo Blanco Biological Reserve on the west coast of Costa Rica, looking for a deserted beach. On the sand Tina wanders off in search of a three-toed sloth for the list of animals she is keeping for school, and a small lizard-like creature that walks upright on its hind legs bites her. Marty Guitierrez, an American biologist working in Costa Rica, thinks it was a basilisk lizard, but Tina's drawing shows something else; later he goes back to the beach at Cabo Blanco to look, and the trail leads to an island off the coast where dinosaurs have been brought back to life.",
        "1989 年 7 月的一个早晨，达拉斯的房地产商迈克·鲍曼带着妻子埃伦和女儿蒂娜来度假，开着路虎穿过哥斯达黎加西海岸的卡沃布兰科生物保护区，想找一处没人的海滩。在沙滩上，蒂娜跑开去找三趾树懒，好记在她为学校作业列的动物清单上，一只用后腿直立行走、像蜥蜴的小动物咬伤了她。在哥斯达黎加工作的美国生物学家马蒂·古铁雷斯认为是双冠蜥，可蒂娜画的却是另一种东西；后来他回到卡沃布兰科的海滩查看，线索引向海岸外的一座岛——那里的恐龙被重新带回了世上。",
        ["Cabo Blanco"], ["卡沃布兰科"], W + "Jurassic_Park_(novel) ; https://www.randomhousebooks.com/books/33501 ; https://www.sparknotes.com/lit/jurassicpark/section1/ ; https://litcharts.com/lit/jurassic-park/first-iteration-almost-paradise"),
    b.S("cr-um-1", "unica-mirando-al-mar", "cr-rioazul", "The novel as a whole", "全书",
        "Mondolfo Moya Garro, a night watchman tired of life, throws himself into a rubbish truck and ends up at the dump of Río Azul. There Única Oconitrillo, a teacher who has lost her job, takes him in to live in her shack, one of the hundreds of makeshift homes on the dump, and he becomes Momboñombo Moñagallo, one more of the buzos who live by eating or selling what the capital throws away. With Única and her adopted son, El Bacán, he forms a family among the scavengers, until the news that the Río Azul dump is to close, and that they will not be allowed to work or live at the new one, threatens the only livelihood they have.",
        "夜班看守蒙多尔福·莫亚·加罗厌倦了生活，纵身跳进一辆垃圾车，结果被拉到了里奥阿苏尔的垃圾场。在那里，被学校解雇的教师乌妮卡·奥科尼特里略收留了他，让他住进自己的棚屋——垃圾场上几百处临时住所中的一处；他成了“蒙博尼翁博·莫尼亚加约”，和其他“潜水员”一样，靠吃或卖首都扔掉的东西过活。他和乌妮卡、她收养的儿子“巴坎”在拾荒者中间组成了一个家，直到传来里奥阿苏尔垃圾场要关闭的消息，而他们也不准在新的垃圾场干活和居住，这唯一的生计眼看就要断了。",
        ["Río Azul"], ["里奥阿苏尔"], "https://es.wikipedia.org/wiki/%C3%9Anica_mirando_al_mar ; https://www.goodreads.com/book/show/2160363 ; https://dialnet.unirioja.es/descarga/articulo/5475899.pdf ; https://blackwells.co.uk/bookshop/product/9781944884291"),
    b.S("cr-ihs-1", "isla-hombres-solos", "cr-sanlucas", "The novel as a whole", "全书",
        "The novel tells of life in the penal colony on San Lucas Island in the Gulf of Nicoya, through a man convicted, as he maintains, wrongfully, and sent to the island for long years. On arrival the prisoners are fitted with an iron shackle weighing several kilos, which covers the ankle in sores and leads to gangrene and infection; the brutal violence of prison life surrounds them, and the sea cuts the island off from the mainland. Out of this the book makes the record, in its publisher's words, of a humiliated and offended man in search of freedom.",
        "小说写尼科亚湾圣卢卡斯岛流放监狱里的生活，主人公是一个自称被冤枉判刑、被送上岛关押多年的人。犯人一上岛就被戴上几公斤重的铁镣，脚踝磨出溃疮，引发坏疽和感染；包围他们的是监狱生活里残酷的暴力，大海又把岛与大陆隔开。正如出版社的介绍所说，这本书由此成为一个受屈辱、受伤害的人寻求自由的记录。",
        ["San Lucas Island"], ["圣卢卡斯岛"], "https://es.wikipedia.org/wiki/Isla_San_Lucas ; https://thegreatestbooks.org/books/50635 ; https://www.lecturalia.com/libro/35201/la-isla-de-los-hombres-solos ; https://www.goodreads.com/book/show/5521074"),
    b.S("cr-my-1", "mamita-yunai", "cr-talamanca", "Part one: \"Politiquería en el Tisingal de la leyenda\"", "第一部《传说中的蒂辛加尔的政治把戏》",
        "José Francisco Sibaja, \"Sibajita\", an activist of the Bloque de Obreros y Campesinos, is sent by his party from Limón to Talamanca to watch over a vote that everyone knows will be rigged. It is a journey into indigenous country where hardly anyone speaks Spanish, and he has to struggle just to find the polling station and reach it, against the obstacles the local authorities put in his way. Unable to stop the fraud, he at least manages to cut it down by negotiating, through the policeman Leví Montealegre, with the government's man, the commander of the Sixaola guard; and the novel goes on to the misery of the workers on the banana plantations of the United Fruit Company, the \"Yunai\".",
        "工农联盟的活动分子何塞·弗朗西斯科·西巴哈（“小西巴哈”）受党派遣，从利蒙前往塔拉曼卡，去监督一场人人都知道会被操纵的投票。这是一趟深入土著地区的旅程，那里几乎没人说西班牙语；他光是找到投票站、赶到那里就费尽周折，地方当局还处处设障。他阻止不了舞弊，但通过警察莱维·蒙特阿莱格雷和政府代表——锡克绍拉缉私队的指挥官——谈判，至少让舞弊的规模大大缩小；小说接着写联合果品公司（“尤奈”）香蕉种植园里工人的苦难。",
        ["Talamanca"], ["塔拉曼卡"], "https://es.wikipedia.org/wiki/Mamita_Yunai ; " + W + "Carlos_Luis_Fallas ; https://repositorio.una.ac.cr/server/api/core/bitstreams/3ff982bc-e4ea-4c1d-bd94-5d48042f71fd/content"),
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

HEAD = "// Costa Rica, hand-written content (tools/content/batches/add_cr1.py, 2026-12-04).\n"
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
