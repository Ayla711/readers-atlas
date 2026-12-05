"""12-04: El Salvador (tools/selection/sv.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No Salvadoran national list was found and no book set here has two lines of
evidence (thegreatestbooks.org's El Salvador page is mostly non-fiction), so three books are taken as recognised
classics (the 12-02 rule): Horacio Castellanos Moya's Revulsion (1997), Manlio Argueta's One Day of Life (1980) and
Javier Zamora's memoir Solito (2022).
Places, with the reason for each:
- San Salvador: the bar where Vega rants (in the book).
- Chalatenango: where Lupe Guardado lives (in the book).
- La Herradura: the fishing town Zamora leaves at nine (in the book); coordinates from Spanish Wikipedia and Wikidata,
  because the English Wikipedia point for San Luis La Herradura lies 33 km inland.
The map (data/sv/geo.js) is Natural Earth admin-1: the fourteen departments.
Usage: python3 -I tools/content/batches/add_sv1.py <app_dir> tools/content/batches/coords/add_sv1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sv", DATE)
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
    BK("revulsion-castellanos-moya", "Revulsion: Thomas Bernhard in San Salvador", "厌恶：托马斯·伯恩哈德在圣萨尔瓦多", "El asco: Thomas Bernhard en San Salvador", "Horacio Castellanos Moya", "奥拉西奥·卡斯特利亚诺斯·莫亚", "1997", "es", False, ["El asco", "Revulsion"]),
    BK("one-day-of-life", "One Day of Life", "生命中的一天", "Un día en la vida", "Manlio Argueta", "曼利奥·阿圭塔", "1980", "es", False, ["Un día en la vida", "Un dia en la vida"]),
    BK("solito-zamora", "Solito", "独自", None, "Javier Zamora", "哈维尔·萨莫拉", "2022", "en", False, ["Solito: A Memoir"]),
]
OLD = []

places = [
    b.ORIG("sv-sansalvador", "San Salvador", "圣萨尔瓦多", *C("sv-sansalvador"),
        "Capital and largest city of El Salvador, in the highlands among volcanoes and prone to earthquakes. Horacio Castellanos Moya, born in Tegucigalpa in 1957 and raised in El Salvador from the age of four, wrote Revulsion (1997) as a parody of Thomas Bernhard's tirades against Salzburg, turned on San Salvador: a single paragraph of some eighty pages in which an art historian back from Montreal rants against everything in the city. A week after it came out in El Salvador the author began to receive death threats, and he went into exile again. Roberto Bolaño called it Castellanos Moya's darkest book and perhaps his best. El Salvador has no national list, so the novel is taken as a recognised modern classic. The photo shows rooftops of the historic centre. The pin is the city",
        "萨尔瓦多的首都和最大城市，坐落在火山环绕的高地上，地震频繁。奥拉西奥·卡斯特利亚诺斯·莫亚 1957 年生于特古西加尔巴，四岁起在萨尔瓦多长大；他的《厌恶》（1997）仿照托马斯·伯恩哈德痛骂萨尔茨堡的笔法，把矛头对准圣萨尔瓦多：全书只有一段，八十来页，写一个从蒙特利尔回来的艺术史教授对这座城里的一切破口大骂。书在萨尔瓦多出版一周后，作者开始收到死亡威胁，不得不再次流亡。罗贝托·波拉尼奥称它是卡斯特利亚诺斯·莫亚最阴暗、也许也是最好的书。萨尔瓦多没有本国名单，所以这部小说作为公认的现代经典破例收入。照片是历史中心的屋顶。图钉标在城里"),
    b.ORIG("sv-chalatenango", "Chalatenango", "查拉特南戈", *C("sv-chalatenango"),
        "Town in the hills of northern El Salvador, capital of the department of the same name, known locally as \"Chalate\". Manlio Argueta, born in San Miguel in 1935 and in exile in Costa Rica from 1972, sets One Day of Life (1980) among the peasants around Chalatenango in the years just before the civil war, which began the year the book appeared. The government banned it for its account of abuses by the paramilitary ORDEN; it is his best-known work and has been translated into more than a dozen languages. El Salvador has no national list, so the novel is taken as a recognised classic. The photo shows hills near the town, at Los Zapotes. The pin is the town",
        "萨尔瓦多北部山区的小城，同名省份的首府，当地人叫它“查拉特”。曼利奥·阿圭塔 1935 年生于圣米格尔，1972 年起流亡哥斯达黎加；他的《生命中的一天》（1980）写的是内战前夕查拉特南戈周围的农民，书出版的那一年内战爆发。因为写了准军事组织“民族民主组织”的暴行，政府查禁了这本书；它是阿圭塔最有名的作品，译成了十几种语言。萨尔瓦多没有本国名单，所以这部小说作为公认的经典破例收入。照片是城边洛斯萨波特斯的山丘。图钉标在城里"),
    b.ORIG("sv-herradura", "La Herradura", "拉埃拉杜拉", *C("sv-herradura"),
        "Small fishing town on the Pacific coast in the department of La Paz, in the district of San Luis La Herradura. Javier Zamora, born in El Salvador in 1990, grew up here with his grandparents after his parents left for the United States; in 1999, aged nine, he set out from La Herradura with a coyote on a journey of some 3,000 miles through Guatemala and Mexico and across the Sonoran Desert to join them in California. Solito (2022), the memoir in which he tells it in the voice of his nine-year-old self, became a bestseller and has more than 90,000 ratings on Goodreads. El Salvador has no national list, so the memoir is taken as a recognised modern work. The photo shows fishing boats at the port. The pin is the town",
        "太平洋海岸的小渔镇，属拉巴斯省圣路易斯拉埃拉杜拉区。哈维尔·萨莫拉 1990 年生于萨尔瓦多，父母去美国后，他和祖父母在这里长大；1999 年，九岁的他跟着一个蛇头从拉埃拉杜拉出发，走了大约三千英里，穿过危地马拉、墨西哥和索诺拉沙漠，到加利福尼亚和父母团聚。他用九岁时的口吻讲述这段经历的回忆录《独自》（2022）成了畅销书，在 Goodreads 上有九万多人评分。萨尔瓦多没有本国名单，所以这部回忆录作为公认的现代作品破例收入。照片是港口的渔船。图钉标在镇上"),
]

lines = [
    b.S("sv-rev-1", "revulsion-castellanos-moya", "sv-sansalvador", "The novel as a whole", "全书",
        "From five to seven one evening, on the terrace of a bar in San Salvador where he has persuaded the barman to play Tchaikovsky, Edgardo Vega talks and his old schoolfriend Moya listens without a word. Vega, who teaches art history in Montreal, has come back after eighteen years only for his mother's funeral and to sell her house, and his prized possession is his Canadian passport. Over two whiskies and some mineral water he rages against everything the country has to offer, its politics, its culture and its artists, and against the city of San Salvador itself, where this bar is the only place he can stand.",
        "一天傍晚五点到七点，在圣萨尔瓦多一家酒吧的露台上——他说动了酒保放柴可夫斯基——埃德加多·维加一直在说，他的老同学莫亚一言不发地听着。维加在蒙特利尔教艺术史，离开十八年后回来，只是为了母亲的葬礼和卖掉她的房子，他最宝贵的东西是那本加拿大护照。就着两杯威士忌和一点矿泉水，他痛骂这个国家所能提供的一切——它的政治、它的文化、它的艺术家——还有圣萨尔瓦多这座城本身，在这里他唯一受得了的地方，就是这家酒吧。",
        ["San Salvador"], ["圣萨尔瓦多"], "https://pen.org/fouling-ones-own-nest-on-translating-horacio-castellanos-moya/ ; https://www.nyjournalofbooks.com/book-review/revulsion-thomas-bernhard ; https://publishersweekly.com/9780811225397 ; https://electricliterature.com/like-a-buster-keaton-movie-or-a-time-bomb/"),
    b.S("sv-odl-1", "one-day-of-life", "sv-chalatenango", "The novel as a whole", "全书",
        "Guadalupe \"Lupe\" Guardado, a middle-aged peasant woman who lives near Chalatenango, spends the day doing what she can to keep her family going, while her husband José works for a rich landowner. José has become a leader of the Christian farmers' organisation and, fearing persecution, often stays \"in the hills\" after work. Their son Justino has already been killed by the authorities and their son-in-law Helio has disappeared; her granddaughter Adolfina brings news of a protest at the cathedral and of students massacred on a bus. At the end of the day the authorities bring a man who has been badly beaten to the house; Lupe recognises him as José, and, as he once told her to, denies knowing him, and he is taken away.",
        "瓜达卢佩·“卢佩”·瓜尔达多是住在查拉特南戈附近的一个中年农妇，整天想尽办法维持一家人的生计，丈夫何塞则在一个有钱的地主家干活。何塞成了基督教农民组织的领头人，因为怕遭迫害，下工后常常留在“山里”。他们的儿子胡斯蒂诺已经被当局杀害，女婿埃利奥失踪了；外孙女阿道菲娜带回消息：大教堂前有人抗议，一辆公共汽车上的学生遭到屠杀。这一天快结束时，当局把一个被打得很惨的人带到家里；卢佩认出他是何塞，却照他从前的嘱咐，说不认识他，他就被带走了。",
        ["Chalatenango"], ["查拉特南戈"], W + "One_Day_of_Life ; https://es.wikipedia.org/wiki/Un_d%C3%ADa_en_la_vida"),
    b.S("sv-sol-1", "solito-zamora", "sv-herradura", "The memoir as a whole", "全书",
        "Being the child of migrants is nothing unusual in La Herradura, where relatives regularly disappear north with the local coyote, Don Dago. Nine-year-old Javier, who has lived with his grandparents since his mother followed his father to California, can only imagine rushing into his parents' arms. In the spring of 1999 he leaves La Herradura, his grandfather taking him as far as the border of Guatemala and Mexico; then Don Dago vanishes, and Javier crosses Mexico by bus, boat and on foot in the care of strangers, until, some nine weeks after leaving home and with a group of strangers who look after him, he crosses the Sonoran Desert into Arizona.",
        "在拉埃拉杜拉，做移民的孩子一点也不稀奇，亲戚们时常跟着当地的蛇头唐达戈消失在北方。九岁的哈维尔自从母亲跟着父亲去了加利福尼亚，就一直和祖父母住在一起，他满心想着扑进父母怀里。1999 年春天，他离开拉埃拉杜拉，祖父陪他走到危地马拉和墨西哥的边境；随后唐达戈不见了，哈维尔在陌生人的照看下，坐汽车、乘船、徒步穿过墨西哥，离家大约九个星期后，在一群照看他的陌生人陪伴下，穿过索诺拉沙漠进入亚利桑那。",
        ["La Herradura"], ["拉埃拉杜拉"], "https://kirkusreviews.com/book-reviews/javier-zamora/solito-zamora/print ; https://commonwealmagazine.org/node/38365 ; https://www.christiancentury.org/review/books/migration-through-child-s-eyes ; https://www.npr.org/2022/10/21/1130581338/solito-a-childs-story-of-migration"),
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

HEAD = "// El Salvador, hand-written content (tools/content/batches/add_sv1.py, 2026-12-04).\n"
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
