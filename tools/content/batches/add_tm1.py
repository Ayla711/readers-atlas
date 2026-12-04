"""12-04: Turkmenistan (tools/selection/tm.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No Turkmen national list was found and no book set here has two lines of evidence,
so three books are taken as recognised classics (the 12-02 rule): Andrei Platonov's novella Soul (Dzhan, 1935), Ak
Welsapar's The Tale of Aypi (1988; the first of his books in English) and the poems of Magtymguly (18th century),
credited with creating Turkmen written literature.
Places, with the reason for each:
- Türkmenbaşy, on the Caspian: the novel's fishing village on the Turkmen Caspian shore is unnamed; the pin stands for that coast.
- Sarygamysh Lake: the Sary-Kamysh delta where Chagataev finds the Dzhan (in the book).
- Karakum Desert: the land between the Amu Darya and the Caspian praised in Türkmeniň (in the book); the poet's tomb is in Iran.
The map (data/tm/geo.js) is Natural Earth admin-1: Ahal, Balkan, Daşoguz, Lebap and Mary (Natural Earth's old names
Tashauz and Chardzhou are replaced).
Usage: python3 -I tools/content/batches/add_tm1.py <app_dir> tools/content/batches/coords/add_tm1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "tm", DATE)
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
    BK("soul-platonov", "Soul", "灵魂", "Джан", "Andrei Platonov", "安德烈·普拉东诺夫", "1935", "ru", False, ["Dzhan", "Djan", "Джан"]),
    BK("tale-of-aypi", "The Tale of Aypi", "艾皮传说", "Aýpi hakyndaky rowaýat", "Ak Welsapar", "阿克·韦尔萨帕尔", "1988", "tk", False, ["Aypi", "Legenden om Aypi"]),
    BK("magtymguly-poems", "The Poems of Magtymguly", "马赫图姆库利诗集", None, "Magtymguly", "马赫图姆库利", "18th century", "tk", True, ["Magtymguly Pyragy", "Makhtumkuli", "Türkmeniň", "Fragi"]),
]
OLD = []

places = [
    b.ORIG("tm-turkmenbasy", "Türkmenbaşy, on the Caspian", "里海边的土库曼巴希", *C("tm-turkmenbasy"),
        "Port city on the Caspian Sea in Balkan Province, founded by the Russians in 1869 as the fort of Krasnovodsk and later renamed after President Niyazov; it is the terminus of the Trans-Caspian Railway and Turkmenistan's main seaport. Ak Welsapar's The Tale of Aypi, written in Turkmen in 1988, is set in a small fishing village on the Turkmen shore of the Caspian at the end of the Soviet era. The novel never names the village, so the pin stands for that coast. Welsapar, born in Mary in 1956, wrote reports critical of the government; in 1992 he was placed under house arrest and his books were banned, and he has lived in Sweden since 1994. W. M. Coulson's English translation (2016) was the first of his books in English. Turkmenistan has no national list, so the novel is taken as a recognised work of modern Turkmen fiction. The photo shows the Caspian shore at Türkmenbaşy. The pin is the city",
        "里海边的港口城市，属巴尔坎州，1869 年由俄国人建为克拉斯诺沃茨克要塞，后来以总统尼亚佐夫的称号改名；这里是外里海铁路的终点，也是土库曼斯坦最主要的海港。阿克·韦尔萨帕尔 1988 年用土库曼语写成的《艾皮传说》，背景是苏联末年土库曼里海岸边的一个小渔村。小说没有说出村子的名字，所以图钉代表的是这一段海岸。韦尔萨帕尔 1956 年生于马雷，写过批评政府的报道；1992 年被软禁，作品遭禁，1994 年起定居瑞典。W. M. 库尔森的英译本 2016 年出版，是他第一本译成英文的书。土库曼斯坦没有本国名单，所以这部小说作为公认的土库曼现代小说破例收入。照片是土库曼巴希的里海岸边。图钉标在城里"),
    b.ORIG("tm-sarygamysh", "Sarygamysh Lake", "萨雷卡梅什湖", *C("tm-sarygamysh"),
        "The largest lake in Turkmenistan, in the Sarygamysh basin of Daşoguz Region, about midway between the Caspian and the Aral Sea; a quarter of it lies in Uzbekistan. Until the 17th century it was fed by the Uzboy, a branch of the Amu Darya; today its water comes mainly from a canal off the river and from drainage of irrigated fields. In 1934 Andrei Platonov came to Soviet Turkmenistan with a writers' brigade arranged by Maxim Gorky, and he returned in 1935. The novella Dzhan (Soul), finished after that second journey, sends the economist Nazar Chagataev from Moscow back to the Sary-Kamysh delta to find his lost people. The Soviet press printed only selected chapters, and the full text appeared in 1999. Turkmenistan has no national list, so the novella is taken as a recognised classic. The photo shows shrubs on the lake shore. The pin is the lake",
        "土库曼斯坦最大的湖，在达沙古兹州的萨雷卡梅什盆地，大约位于里海和咸海之间，四分之一的湖面在乌兹别克斯坦境内。17 世纪以前，湖水来自阿姆河的支流乌兹博伊河；如今主要靠一条从阿姆河引水的运河和灌溉田地排出的水。1934 年，安德烈·普拉东诺夫随高尔基组织的作家团来到苏维埃土库曼，1935 年又来了一次。第二次旅行之后写成的中篇小说《灵魂》（《江》），让经济学家纳扎尔·恰加塔耶夫从莫斯科回到萨雷卡梅什三角洲，寻找他失散的族人。苏联报刊当年只登了其中几章，全文直到 1999 年才出版。土库曼斯坦没有本国名单，所以这部中篇作为公认的经典破例收入。照片是湖岸边的灌木。图钉标在湖上"),
    b.ORIG("tm-karakum", "Karakum Desert", "卡拉库姆沙漠", *C("tm-karakum"),
        "The desert that covers about 70 percent of Turkmenistan, some 350,000 km², the 12th largest in the world; its name means \"black sand\". Magtymguly (c. 1724–1807), born in Haji Qushan near Gonbad-e Qabus in what is now Iran and buried at Aq Taqeh in Golestan, is credited with creating Turkmen written literature. His best-known poem, Türkmeniň (\"Of the Turkmen\"), praises the land of his people between the Amu Darya and the Caspian, over whose desert the Turkmen wind blows; most of that land is the Karakum. His tomb lies in Iran, so the poems are placed here, in the land they describe. Turkmenistan has no national list, so his poems are taken as a recognised classic. The photo shows dunes in the Karakum. The pin is the desert's Wikipedia coordinate",
        "覆盖土库曼斯坦约七成国土的沙漠，面积约 35 万平方公里，世界第十二大沙漠，名字的意思是“黑沙”。马赫图姆库利（约 1724–1807）生于今伊朗贡巴德卡武斯附近的哈吉古尚，葬在戈勒斯坦省的阿克塔凯，被认为开创了土库曼书面文学。他最有名的诗《土库曼人的》，赞美阿姆河与里海之间族人的土地，土库曼的风吹过那里的荒漠——这片土地大半就是卡拉库姆。他的墓在伊朗，所以把他的诗放在诗里写到的这片土地上。土库曼斯坦没有本国名单，所以他的诗作为公认的经典破例收入。照片是卡拉库姆的沙丘。图钉标在维基百科给出的沙漠坐标"),
]

lines = [
    b.S("tm-soul-1", "soul-platonov", "tm-sarygamysh", "The novella as a whole", "全书",
        "Nazar Chagataev, the son of a Turkmen mother and a Russian soldier who served in Khiva, finishes his studies at the Moscow Institute of Economics and goes back to Central Asia on a mission to bring socialism to the people he came from: the Dzhan, a small nation of runaways, orphans and outcasts who own nothing but their souls. He crosses the steppe by train and goes down the Amu Darya by boat, and finds them living in the Sary-Kamysh delta. Seeing that he can do little for them there, he leads them on a long and dangerous journey through the Kara-Kum desert towards the Ust-Yurt plateau, before returning to Moscow at the end.",
        "纳扎尔·恰加塔耶夫的母亲是土库曼人，父亲是在希瓦当过兵的俄罗斯人。他从莫斯科经济学院毕业后回到中亚，要把社会主义带给自己出身的族群——“江”，一个由逃亡者、孤儿和被遗弃者组成的小民族，除了灵魂一无所有。他坐火车穿过草原，乘船顺阿姆河而下，在萨雷卡梅什三角洲找到了他们。他发现在那里帮不了他们什么，便带着他们穿过卡拉库姆沙漠，向乌斯秋尔特高原走上一段漫长而危险的旅程，最后回到莫斯科。",
        ["Sary-Kamysh"], ["萨雷卡梅什"], W + "Soul_(novel) ; " + W + "Andrei_Platonov ; https://storymaps.arcgis.com/stories/5681e27ded3d494baa50de58be8147cc"),
    b.S("tm-aypi-1", "tale-of-aypi", "tm-turkmenbasy", "The novel as a whole", "全书",
        "In a small fishing village on the Turkmen shore of the Caspian, near the end of the Soviet era, fishing has been banned and the state has marked the site for an asthma sanatorium; the villagers are to be moved to a town a few hours away. Most of them give in, but the fisherman Araz Ateyev, who has a wife, Ay-Bebek, and two young children, will not give up his fishing or his home. Meanwhile the ghost of Aypi returns to the village: a beautiful woman whom the villagers killed some three hundred years before for welcoming strange men from unknown lands, and whose body was left at the bottom of the sea.",
        "苏联末年，土库曼里海岸边的一个小渔村，捕鱼被禁止了，国家要在这里建一座哮喘疗养院，村民要搬到几小时路程外的一座镇上。大多数人让了步，可渔夫阿拉兹·阿捷耶夫——妻子叫艾-贝贝克，还有两个年幼的孩子——不肯放弃捕鱼，也不肯交出自己的家。与此同时，艾皮的鬼魂回到了村里：大约三百年前，这位美丽的女子因为接待了来自陌生国度的陌生男人，被村民杀死，尸体沉在海底。",
        ["Caspian"], ["里海"], "https://complete-review.com/reviews/centralasia/welsapara.htm ; https://www.librarything.com/work/18832553 ; " + W + "Ak_Welsapar"),
    b.S("tm-mg-1", "magtymguly-poems", "tm-karakum", "Türkmeniň (\"Of the Turkmen\")", "《土库曼人的》",
        "Magtymguly's best-known poem, Türkmeniň (\"Of the Turkmen\"), opens by placing his people's land between the Jeyhun, the Amu Darya, and the Caspian Sea, with the wind of the Turkmen blowing over the desert. Later stanzas praise the green pastures that bloom in every colour and the floods that come down from the mountains, and call on the Turkmen tribes to unite: when their hearts are one and they share one meal from one cloth, the fortune of the Turkmen will rise. Most of the land the poem describes is the Karakum.",
        "马赫图姆库利最有名的诗《土库曼人的》，一开头就把族人的土地放在杰伊洪河（阿姆河）与里海之间，土库曼的风吹过荒漠。后面几节赞美开满各色花朵的绿色牧场和从山上冲下来的洪水，并呼吁土库曼各部落团结：当他们的心合而为一，在同一块餐布上分享同一顿饭，土库曼人的命运就会兴起。诗里写到的这片土地，大半就是卡拉库姆。",
        ["Karakum"], ["卡拉库姆"], W + "Magtymguly_Pyragy ; https://wikisource.org/wiki/Author:Magtymguly_Pyragy"),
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

HEAD = "// Turkmenistan, hand-written content (tools/content/batches/add_tm1.py, 2026-12-04).\n"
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
