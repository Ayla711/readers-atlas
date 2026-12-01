"""12-01: the novels, plays and poems found missing when the first 25 of the Hungarian, Peruvian, Chilean and Colombian
lists on thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch3_1201.txt)
were set against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).
Embers and Vallejo's poems are also needed for the batch-3 portraits.

Hungary:  Embers, Baron Wenckheim's Homecoming; Journey by Moonlight (on the Italian map, at Gubbio).
Peru:     Trilce, Human Poems, Spain, Take This Chalice from Me, Captain Pantoja and the Special Service, Red April,
          Aunt Julia and the Scriptwriter, The Feast of the Goat, The Storyteller (the last three at Vargas Llosa's
          birthplace museum: the Feast is set in the Dominican Republic, the other two have no place pinned here);
          The War of the End of the World (on the Brazilian map, at Canudos).
Chile:    Of Love and Shadows, My Tender Matador; 2666 and The Savage Detectives (set in Mexico; on the Spanish map, at
          Blanes, where Bolaño lived from the 1980s until his death).
Colombia: The Autumn of the Patriarch, Strange Pilgrims, Memories of My Melancholy Whores (at the García Márquez house
          in Aracataca), Our Lady of the Assassins.
Not added, because no real place in them could be confirmed here: The Melancholy of Resistance, A Book of Memories,
They Were Counted, The Case Worker, Parallel Stories, The Story of My Wife, War & War, Ida Regénye, Kaddish for an
Unborn Child, Animalinside, Metropole, Helping Verbs of the Heart, The Loser, Fool's Gold; La vida exagerada de Martín
Romaña, No me esperen en abril, The Way to Paradise, The Neighborhood, The Bad Girl, Minimosca; By Night in Chile,
Hell Has No Limits, City of the Beasts, New Islands, Never Did the Fire, E. Luminata, The Fourth World, Zurita,
Maniac, 100 Love Sonnets, Poems of Pablo Neruda; The Adventures and Misadventures of Maqroll, The Snow of the
Admiral, Rosario Tijeras, The Armies, The Secret History of Costaguana, Angosta, Sin remedio, Cartas cruzadas,
December Breeze. Not novels, plays or poems: América Hispánica, A Theology of Liberation, Letters to a Young
Novelist, When We Cease to Understand the World (stories and essays, written in Spanish by a Chilean, listed under its
translator), Marginalia on Casanova. Fatelessness and Aunt Julia (listed twice) are counted once.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201g.json.

Usage: python3 -I add_gaps_1201g.py <app_dir> <coords.json> [country ...]"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
ONLY = sys.argv[3:]
DATE = "2026-12-01"
W = b.W

ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))

def BK(id, title, zh, orig, author, year, lang, pd, aliases=(), author_zh=None, author_orig=None):
    """a book record; an author the atlas already has keeps the spelling and the Chinese name it has there"""
    a = ALL.get(author) or (author, author_zh, author_orig)
    assert a[1], author
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2] or author_orig: d["author_orig"] = a[2] or author_orig
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=None)
    if aliases: d["aliases"] = list(aliases)
    return d

def C(pid):
    c = CO[pid]
    return c["lat"], c["lon"], c["st"], c["su"]
def ORIG(pid, name, zh, en, zhn, ids, src): return b.ORIG(pid, name, zh, *C(pid), en, zhn, book_ids=ids, fact_source=src)
def PIL(pid, name, zh, en, zhn, ids, src): return b.PIL(pid, name, zh, *C(pid), en, zhn, ids, fact_source=src)

EXT = {}

def hu():
    books = [BK("embers", "Embers", "烛烬", "A gyertyák csonkig égnek", "Sándor Márai", "1942", "hu", False, ["A gyertyák csonkig égnek", "Henrik", "Konrád"], "马洛伊·山多尔", "Márai Sándor"),
             BK("baron-wenckheims-homecoming", "Baron Wenckheim's Homecoming", "温克海姆男爵归乡", "Báró Wenckheim hazatér", "László Krasznahorkai", "2016", "hu", False, ["Báró Wenckheim hazatér"])]
    EXT["hu-attila-ut"] = ("Sándor Márai also lived in the Krisztina quarter: he moved here with his wife in 1928, to Mikó utca, when Krisztinaváros counted as a literary neighbourhood and Kosztolányi was one of his neighbours. His Embers (1942) takes place over one night in 1940 in a grand old country house at the foot of the Carpathians, where Henrik, a retired general, receives a friend he has not seen for forty-one years.",
                           "马洛伊·山多尔也住在克里斯蒂娜区：1928 年他和妻子搬到这里的米科街，那时克里斯蒂娜区算得上是文人聚居的街区，科斯托拉尼就是他的邻居之一。他的《烛烬》（1942）发生在 1940 年的一个夜里，喀尔巴阡山脚下一座古老的大宅中，退役将军亨里克招待一位四十一年没见的朋友。")
    EXT["hu-gyula"] = ("His Baron Wenckheim's Homecoming (2016), in which an eccentric aristocrat comes home from exile in Buenos Aires, is set in a small Hungarian town that mirrors Gyula.",
                       "他的《温克海姆男爵归乡》（2016）写一位古怪的贵族从流亡地布宜诺斯艾利斯回到家乡，小说里的匈牙利小城就是照着久洛写的。")
    return books, [], [], {"hu-attila-ut": ["embers"], "hu-gyula": ["baron-wenckheims-homecoming"]}

def it():
    books = [BK("journey-by-moonlight", "Journey by Moonlight", "月光下的旅人", "Utas és holdvilág", "Antal Szerb", "1937", "hu", True, ["Utas és holdvilág", "Mihály", "Ervin"], "瑟尔伯·安陶尔", "Szerb Antal")]
    places = [
        ORIG("it-gubbio", "Gubbio", "古比奥",
             "Medieval hill town in Umbria, in the province of Perugia, its Palazzo dei Consoli standing high over the roofs. In Antal Szerb's Journey by Moonlight (1937), Mihály, a Budapest man on his honeymoon in Italy, is separated from his wife at a station and wanders the country alone; in Gubbio he finds his old friend Ervin, who has become a monk. The pin is the town",
             "翁布里亚大区佩鲁贾省的中世纪山城，执政官宫高高立在屋顶之上。瑟尔伯·安陶尔的《月光下的旅人》（1937）里，布达佩斯人米哈伊在意大利度蜜月，却在一个车站和妻子分开，独自在意大利游荡；他在古比奥找到了已经做了修士的老朋友埃尔文。图钉标在城里",
             ["journey-by-moonlight"], W + "Journey_by_Moonlight ; https://hu.wikipedia.org/wiki/Utas_%C3%A9s_holdvil%C3%A1g ; https://it.wikipedia.org/wiki/Gubbio"),
    ]
    return books, places, [], {}

def pe():
    books = [BK("trilce", "Trilce", "特里尔塞", "Trilce", "César Vallejo", "1922", "es", True, [], "塞萨尔·巴列霍", "César Vallejo"),
             BK("poemas-humanos", "Human Poems", "人类的诗篇", "Poemas humanos", "César Vallejo", "1939", "es", True, ["Poemas humanos", "Poems of César Vallejo"], "塞萨尔·巴列霍", "César Vallejo"),
             BK("spain-take-this-chalice", "Spain, Take This Chalice from Me", "西班牙，请拿走我这只杯子", "España, aparta de mí este cáliz", "César Vallejo", "1939", "es", True, ["España, aparta de mí este cáliz"], "塞萨尔·巴列霍", "César Vallejo"),
             BK("captain-pantoja", "Captain Pantoja and the Special Service", "潘达雷昂上尉与劳军女郎", "Pantaleón y las visitadoras", "Mario Vargas Llosa", "1973", "es", False, ["Pantaleón y las visitadoras", "Pantaleón Pantoja"]),
             BK("red-april", "Red April", "红色四月", "Abril rojo", "Santiago Roncagliolo", "2006", "es", False, ["Abril rojo"], "圣地亚哥·龙卡略洛", "Santiago Roncagliolo"),
             BK("aunt-julia", "Aunt Julia and the Scriptwriter", "胡利娅姨妈与作家", "La tía Julia y el escribidor", "Mario Vargas Llosa", "1977", "es", False, ["La tía Julia y el escribidor", "Pedro Camacho"]),
             BK("feast-of-the-goat", "The Feast of the Goat", "公羊的节日", "La fiesta del Chivo", "Mario Vargas Llosa", "2000", "es", False, ["La fiesta del Chivo", "Trujillo", "Urania Cabral"]),
             BK("the-storyteller-vargas-llosa", "The Storyteller", "叙事人", "El hablador", "Mario Vargas Llosa", "1987", "es", False, ["El hablador", "Saúl Zuratas", "Machiguenga"])]
    places = [
        PIL("pe-santiago-de-chuco", "Santiago de Chuco", "圣地亚哥德丘科",
            "Remote town in the Andes of La Libertad where César Vallejo was born in 1892, the youngest of eleven children; the plot where he was born and lived is now the Casa-Museo César Vallejo. His Trilce (1922) is still counted among the most radically avant-garde books of poetry in Spanish; the poems he left at his death in 1938 were published as Human Poems and Spain, Take This Chalice from Me. The pin is the town",
            "拉利伯塔德大区安第斯山中的偏远小城，塞萨尔·巴列霍 1892 年生在这里，是家里十一个孩子中最小的一个；他出生和生活过的那块地方，如今是塞萨尔·巴列霍故居博物馆。他的《特里尔塞》（1922）至今被看作西班牙语里最激进的先锋诗集之一；他 1938 年去世时留下的诗，后来出版为《人类的诗篇》和《西班牙，请拿走我这只杯子》。图钉标在城里",
            ["trilce", "poemas-humanos", "spain-take-this-chalice"], W + "C%C3%A9sar_Vallejo ; " + W + "Trilce ; https://es.wikipedia.org/wiki/Santiago_de_Chuco"),
        ORIG("pe-iquitos", "Iquitos", "伊基托斯",
             "The largest city of the Peruvian Amazon, east of the Andes, and the largest city in the world off an island that cannot be reached by road: only by river or by air. In Mario Vargas Llosa's comic novel Captain Pantoja and the Special Service (1973), Captain Pantaleón Pantoja is charged with organising a service of prostitutes, the 'visitadoras', for the troops in the barracks of Iquitos. The pin is the city",
             "秘鲁亚马孙地区最大的城市，在安第斯山以东；不在岛上而又不通公路的城市里，它是世界上最大的一座，只能坐船或坐飞机进出。巴尔加斯·略萨的喜剧小说《潘达雷昂上尉与劳军女郎》（1973）里，潘达雷昂·潘托哈上尉奉命为伊基托斯兵营里的士兵组织一支妓女服务队，也就是“劳军女郎”。图钉标在城里",
             ["captain-pantoja"], W + "Iquitos ; " + W + "Captain_Pantoja_and_the_Special_Service"),
        ORIG("pe-ayacucho", "Ayacucho (Huamanga)", "阿亚库乔（瓦曼加）",
             "Andean city known for its thirty-three churches, one for each year of Christ's life, and for a Holy Week counted second only to Seville's. Santiago Roncagliolo's crime novel Red April (2006), winner of the Alfaguara Prize, is set here around the presidential elections and Holy Week of 2000, in the shadow of the armed conflict that had battered the country. The pin is the city",
             "安第斯山区的城市，以三十三座教堂闻名，据说一座代表基督在世的一年；这里的圣周被认为仅次于塞维利亚。圣地亚哥·龙卡略洛获阿尔法瓜拉奖的推理小说《红色四月》（2006）就发生在这里，时间是 2000 年总统大选和圣周前后，那场重创全国的武装冲突的阴影还没有散去。图钉标在城里",
             ["red-april"], W + "Ayacucho ; " + W + "Red_April"),
    ]
    EXT["pe-vargas-llosa-house"] = ("Several of his novels have no place of their own on this map and are kept here: Aunt Julia and the Scriptwriter (1977), drawn from his own life, in which an eighteen-year-old student, Mario, writes news bulletins for a Lima radio station in the 1950s while an eccentric Bolivian, Pedro Camacho, writes its serials; The Storyteller (1987), about Saúl Zuratas, a university student who leaves the city to become a storyteller among the Machiguenga of the Amazon; and The Feast of the Goat (2000), set in the Dominican Republic around the assassination of the dictator Rafael Trujillo.",
                                    "他有几部小说在这张地图上没有自己的地点，就挂在这里：取材于他自己经历的《胡利娅姨妈与作家》（1977），写 20 世纪 50 年代十八岁的大学生马里奥在利马一家电台写新闻稿，而古怪的玻利维亚人佩德罗·卡马乔在同一家电台写广播连续剧；《叙事人》（1987），写大学生萨乌尔·苏拉塔斯离开城市，到亚马孙的马奇根加人中间当了说故事的人；还有《公羊的节日》（2000），写多米尼加共和国独裁者拉斐尔·特鲁希略遇刺前后。")
    return books, places, [], {"pe-vargas-llosa-house": ["aunt-julia", "the-storyteller-vargas-llosa", "feast-of-the-goat"]}

def br():
    books = [BK("war-of-the-end-of-the-world", "The War of the End of the World", "世界末日之战", "La guerra del fin del mundo", "Mario Vargas Llosa", "1981", "es", False, ["La guerra del fin del mundo", "Antônio Conselheiro"])]
    EXT["br-canudos"] = ("The Peruvian Mario Vargas Llosa's The War of the End of the World (1981) is a fictionalised account of the War of Canudos, with the preacher Antônio Conselheiro, who announced that the end of the world was near, at its centre.",
                         "秘鲁作家巴尔加斯·略萨的《世界末日之战》（1981）是对卡努杜斯战争的小说化讲述，中心人物是宣称世界末日将近的布道者安东尼奥·孔塞列罗。")
    return books, [], [], {"br-canudos": ["war-of-the-end-of-the-world"]}

def cl():
    books = [BK("of-love-and-shadows", "Of Love and Shadows", "爱情与阴影", "De amor y de sombra", "Isabel Allende", "1984", "es", False, ["De amor y de sombra", "Irene Beltrán", "Francisco Leal"]),
             BK("my-tender-matador", "My Tender Matador", "我怕，斗牛士", "Tengo miedo torero", "Pedro Lemebel", "2001", "es", False, ["Tengo miedo torero"], "佩德罗·勒梅贝尔", "Pedro Lemebel")]
    places = [
        ORIG("cl-lonquen", "Lonquén", "隆肯",
             "Country town between Talagante and Isla de Maipo, in the Santiago Metropolitan Region. Fifteen men arrested in Isla de Maipo in October 1973 disappeared; on 30 November 1978 their remains were found here in abandoned lime kilns, which were dynamited in 1980. Isabel Allende's Of Love and Shadows (1984), whose lovers are the journalist Irene Beltrán and the photographer Francisco Leal, is set in Lonquén under the dictatorship. The pin is the town",
             "圣地亚哥首都大区里、塔拉甘特和伊斯拉德迈波之间的乡镇。1973 年 10 月，伊斯拉德迈波有十五个男人被捕后失踪；1978 年 11 月 30 日，人们在这里废弃的石灰窑里找到了他们的遗骸，石灰窑在 1980 年被炸毁。伊莎贝尔·阿连德的《爱情与阴影》（1984）以独裁时期的隆肯为背景，一对恋人是记者伊莲娜·贝尔特兰和摄影师弗朗西斯科·莱阿尔。图钉标在镇上",
             ["of-love-and-shadows"], W + "Lonqu%C3%A9n ; https://es.wikipedia.org/wiki/De_amor_y_de_sombra"),
    ]
    EXT["cl-santiago"] = ("Pedro Lemebel's My Tender Matador (2001) is set here in the second half of 1986: a poor travesti falls in love with a young militant of the Manuel Rodríguez Patriotic Front who takes part in the attempt on Pinochet's life.",
                          "佩德罗·勒梅贝尔的《我怕，斗牛士》（2001）发生在 1986 年下半年的圣地亚哥：一个贫穷的易装者爱上了曼努埃尔·罗德里格斯爱国阵线的一个年轻成员，而他参与了刺杀皮诺切特的行动。")
    return books, places, [], {"cl-santiago": ["my-tender-matador"]}

def es():
    books = [BK("2666", "2666", "2666", "2666", "Roberto Bolaño", "2004", "es", False, ["Santa Teresa", "Benno von Archimboldi"]),
             BK("savage-detectives", "The Savage Detectives", "荒野侦探", "Los detectives salvajes", "Roberto Bolaño", "1998", "es", False, ["Los detectives salvajes", "Juan García Madero", "visceral realists"])]
    places = [
        PIL("es-blanes", "Blanes", "布拉内斯",
            "Seaside town in the province of Girona, called the gateway to the Costa Brava, where the Chilean Roberto Bolaño lived from the 1980s until his death in 2003. His two great novels are set in Mexico and are kept here: The Savage Detectives (1998), which opens in Mexico in late 1975 with the seventeen-year-old poet Juan García Madero, and 2666, published the year after his death, whose murders of women in the city of Santa Teresa were inspired by Ciudad Juárez. The pin is the town",
            "赫罗纳省的海滨小城，号称布拉瓦海岸的门户。智利作家罗贝托·波拉尼奥从 20 世纪 80 年代一直住到 2003 年去世。他的两部大书都写墨西哥，就挂在这里：《荒野侦探》（1998），小说从 1975 年末的墨西哥、十七岁的诗人胡安·加西亚·马德罗写起；还有他去世第二年出版的《2666》，书中圣特雷莎城一连串杀害女性的命案，取材于华雷斯城。图钉标在城里",
            ["savage-detectives", "2666"], W + "Roberto_Bola%C3%B1o ; " + W + "2666 ; " + W + "The_Savage_Detectives ; " + W + "Blanes"),
    ]
    return books, places, [], {}

def co():
    books = [BK("autumn-of-the-patriarch", "The Autumn of the Patriarch", "族长的秋天", "El otoño del patriarca", "Gabriel García Márquez", "1975", "es", False, ["El otoño del patriarca"]),
             BK("strange-pilgrims", "Strange Pilgrims", "十二个异乡故事", "Doce cuentos peregrinos", "Gabriel García Márquez", "1992", "es", False, ["Doce cuentos peregrinos"]),
             BK("memories-of-my-melancholy-whores", "Memories of My Melancholy Whores", "苦妓回忆录", "Memoria de mis putas tristes", "Gabriel García Márquez", "2004", "es", False, ["Memoria de mis putas tristes"]),
             BK("our-lady-of-the-assassins", "Our Lady of the Assassins", "杀手圣母", "La virgen de los sicarios", "Fernando Vallejo", "1994", "es", False, ["La virgen de los sicarios"])]
    EXT["co-aracataca-ggm"] = ("The Autumn of the Patriarch (1975), which he called a poem on the solitude of power, tells over and over the endless rule of an archetypal Caribbean tyrant.",
                               "他称为“权力孤独之诗”的《族长的秋天》（1975），一遍又一遍地讲述一个典型的加勒比暴君无穷无尽的统治。")
    EXT["co-medellin"] = ("His earlier Our Lady of the Assassins (1994) also brings a writer back to Medellín after thirty years away, into a city of violence and young hired killers.",
                          "他更早的《杀手圣母》（1994）同样让一个作家在离开三十年后回到麦德林，回到一座充满暴力和少年杀手的城市。")
    return books, [], [], {"co-aracataca-ggm": ["autumn-of-the-patriarch", "strange-pilgrims", "memories-of-my-melancholy-whores"], "co-medellin": ["our-lady-of-the-assassins"]}

def extend(path, pid, en, zh):
    """add a sentence to the end of an existing place's note (en and zh)"""
    out, hit = [], False
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.lstrip().startswith('{ id: "%s",' % pid):
            hit = True
            m = re.search(r'note_en: "((?:[^"\\]|\\.)*)"', line); assert m, pid
            t = m.group(1); dot = t.endswith(".")
            line = line[:m.end(1)] + (" " if dot else ". ") + (en if dot else en.rstrip(".")).replace('"', '\\"') + line[m.end(1):]
            m = re.search(r'note: "((?:[^"\\]|\\.)*)"', line); assert m, pid
            t = m.group(1); dot = t.endswith("。")
            line = line[:m.end(1)] + ("" if dot else "。") + (zh if dot else zh.rstrip("。")).replace('"', '\\"') + line[m.end(1):]
        out.append(line)
    assert hit, pid
    open(path + ".new", "w", encoding="utf-8").write("\n".join(out)); os.replace(path + ".new", path)

def ids(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))

def attach_data(path, pid, new):
    """add book ids to the book_ids of one existing place record (one record per line)"""
    out, hit = [], False
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.lstrip().startswith('{ id: "%s",' % pid):
            hit = True
            m = re.search(r'book_ids: (\[[^\]]*\])', line)
            if m:
                cur = json.loads(m.group(1))
                line = line[:m.start(1)] + json.dumps(cur + [i for i in new if i not in cur], ensure_ascii=False) + line[m.end(1):]
            else:
                k = line.rstrip().rstrip(",")
                assert k.endswith(" }"), pid
                line = k[:-2] + ", book_ids: " + json.dumps(new, ensure_ascii=False) + " }" + ("," if line.rstrip().endswith(",") else "")
        out.append(line)
    assert hit, pid
    open(path + ".new", "w", encoding="utf-8").write("\n".join(out)); os.replace(path + ".new", path)

if __name__ == "__main__":
    known = set()
    for f in glob.glob(f"{APP}/data/*/books.js"): known |= ids(f)
    for code, fn in (("hu", hu), ("it", it), ("pe", pe), ("br", br), ("cl", cl), ("es", es), ("co", co)):
        if ONLY and code not in ONLY: continue
        b.init(APP, "", code, DATE)
        books, places, lines, attach = fn()
        BOOKS = b.data("books.js") if os.path.exists(b.data("books.js")) else f"{APP}/data/sa/books.js"   # South America keeps its books together
        ob, op, ol = ids(BOOKS), ids(b.data("places.js")), ids(b.data("lines.js"))
        nb, np_, nl = {x["id"] for x in books}, {x["id"] for x in places}, {x["id"] for x in lines}
        assert not nb & known and not np_ & op and not nl & ol, (code, nb & known, np_ & op, nl & ol)
        bids, pids = nb | known, np_ | op
        for l in lines: assert l["book_id"] in bids and all(p in pids for p in l["place_ids"]), l["id"]
        for p in places: assert all(i in bids for i in p["book_ids"]), p["id"]
        for pid, new in attach.items(): assert pid in op and all(i in bids for i in new), pid
        covered = {l["book_id"] for l in lines} | {i for p in places for i in p["book_ids"]} | {i for v in attach.values() for i in v}
        assert not nb - covered, (code, nb - covered)
        M = "12-01: novels, plays and poems found missing against the Hungarian, Peruvian, Chilean and Colombian lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201g.py)"
        if books: b.append(BOOKS, books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
