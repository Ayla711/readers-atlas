"""12-01: the books found missing when the first 25 of Poland's national list on thegreatestbooks.org (read 12-01 in the
live site) were set against the atlas, while the Polish literary portrait was being written. The reader's rule:
a book found missing is added at once.

Eight books. Six go on Poland's map; Bruno Schulz's stories go on Ukraine's (Drohobych, his town, is in Ukraine now) and
Jan Potocki's novel on Spain's (it happens in the Sierra Morena). Quo Vadis also gets a place in Rome, where it is set.
Places in a writer's life that the map already had now list the book too (Oblęgorek for Quo Vadis; Reymont's heart is
in the same Warsaw church as Chopin's, so The Peasants is listed there as well).
Not added from the same list: The Painted Bird (no real place is named in it), The Captive Mind (essays), Pharaoh
(ancient Egypt, no place confirmed), and the aphorism and poetry collections that have no place of their own.

All notes are in our own words, no quotations; the facts are from the pages named in fact_source.
Coordinates: coords/add_pl_1201.json (Wikipedia article coordinates).

Usage: python3 -I add_pl_1201.py <app_dir> <coords.json> [country ...]"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
ONLY = sys.argv[3:]
DATE = "2026-12-01"
W, PLW = b.W, "https://pl.wikipedia.org/wiki/"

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
def PROTO(pid, name, zh, en, zhn, ids, src): return b.PROTO(pid, name, zh, *C(pid), en, zhn, book_ids=ids, fact_source=src)
def PIL(pid, name, zh, en, zhn, ids, src): return b.PIL(pid, name, zh, *C(pid), en, zhn, ids, fact_source=src)

def pl():
    books = [BK("pl-solaris", "Solaris", "索拉里斯星", "Solaris", "Stanisław Lem", "1961", "pl", False, ["Kris Kelvin", "Kelvin", "索拉里斯"], "斯坦尼斯瓦夫·莱姆", "Stanisław Lem"),
             BK("pl-quo-vadis", "Quo Vadis", "你往何处去", "Quo vadis. Powieść z czasów Nerona", "Henryk Sienkiewicz", "1896", "pl", True, ["Quo vadis, Domine", "Lygia", "Ligia", "Marcus Vinicius", "Petronius", "Nero", "君往何方"]),
             BK("pl-popiol-i-diament", "Ashes and Diamonds", "灰烬与钻石", "Popiół i diament", "Jerzy Andrzejewski", "1948", "pl", False, ["Popiol i diament", "Maciek Chełmicki", "Szczuka", "灰烬与钻石"], "耶日·安杰耶夫斯基", "Jerzy Andrzejewski"),
             BK("pl-bieguni", "Flights", "云游", "Bieguni", "Olga Tokarczuk", "2007", "pl", False, ["Bieguni", "Runners", "Ludwika Jędrzejewicz"]),
             BK("pl-koniec-i-poczatek", "The End and the Beginning", "结束与开始", "Koniec i początek", "Wisława Szymborska", "1993", "pl", False, ["Koniec i poczatek", "Cat in an Empty Apartment", "Kot w pustym mieszkaniu"], "维斯瓦娃·辛波斯卡", "Wisława Szymborska"),
             BK("pl-poczatek", "The Beautiful Mrs Seidenman", "美丽的塞登曼夫人", "Początek", "Andrzej Szczypiorski", "1986", "pl", False, ["The Beautiful Mrs. Seidenman", "Poczatek", "The Beginning", "Irma Seidenman"], "安杰伊·什奇皮奥尔斯基", "Andrzej Szczypiorski")]
    places = [
        PIL("pl-salwator-cemetery", "Salwator Cemetery, Kraków", "克拉科夫萨尔瓦托尔公墓",
            "A small hillside cemetery in Zwierzyniec, west of the Salwator church, with views over Kraków. Stanisław Lem, who came to the city from Lwów after the war and stayed for the rest of his life, was buried here in 2006. His Solaris (1961) sends the psychologist Kris Kelvin to a research station hovering over the ocean of an alien planet, an ocean that may be a mind",
            "兹维日涅茨区萨尔瓦托尔教堂西边山坡上的一座小公墓，可以俯瞰克拉科夫。斯坦尼斯瓦夫·莱姆战后从利沃夫迁到这座城市，此后一直住在这里，2006 年葬在此处。他的《索拉里斯星》（1961）把心理学家克里斯·凯尔文送上一座悬浮在外星海洋上空的研究站：那片海洋，也许本身就是一个心智",
            ["pl-solaris"], PLW + "Cmentarz_Salwatorski ; " + W + "Stanisław_Lem ; " + W + "Solaris_(novel)"),
        ORIG("pl-holy-cross-warsaw", "Holy Cross Church, Warsaw", "华沙圣十字教堂",
             "The Baroque church on Krakowskie Przedmieście. In 1849 Chopin's sister Ludwika Jędrzejewicz brought his heart home from Paris, and in 1882 the urn was set into a pillar here; the heart of Władysław Reymont, author of The Peasants, was later laid in another. In Flights, Olga Tokarczuk tells Ludwika's journey with the heart across Europe as one of the book's travel stories",
             "克拉科夫郊区街上的巴洛克教堂。1849 年，肖邦的姐姐卢德维卡·英德热耶维奇把他的心脏从巴黎带回华沙；1882 年，盛着心脏的瓮被砌进这里的一根柱子。后来，《农民》的作者莱蒙特的心脏也安放在另一根柱子里。托卡尔丘克的《云游》里有一篇，写的就是卢德维卡带着弟弟的心穿越欧洲的这一路",
             ["pl-bieguni", "pl-chlopi"], W + "Holy_Cross_Church,_Warsaw ; " + W + "Flights_(novel)"),
        PIL("pl-rakowicki", "Rakowicki Cemetery, Kraków", "克拉科夫拉科维茨基公墓",
            "Kraków's great old cemetery, opened in 1803. Wisława Szymborska, who lived in the city until her death in 2012, wished her ashes to be put in the family grave here, and the funeral was a secular one. The End and the Beginning (1993), her first book after 1989, holds the title poem on the clearing-up that every war leaves behind, and 'Cat in an Empty Apartment', her farewell to her companion Kornel Filipowicz",
            "克拉科夫最大的老公墓，1803 年启用。维斯瓦娃·辛波斯卡在这座城市一直住到 2012 年去世；按她的遗愿，骨灰安放在这里的家族墓中，葬礼是世俗的。《结束与开始》（1993）是她 1989 年之后出的第一本诗集，收有同名诗：每场战争过后，总得有人来收拾；还有《空屋里的猫》，写给她的伴侣科尔内尔·菲利波维奇的告别",
            ["pl-koniec-i-poczatek"], PLW + "Wisława_Szymborska ; " + PLW + "Koniec_i_początek ; " + W + "Rakowicki_Cemetery"),
        PROTO("pl-ostrowiec", "Ostrowiec Świętokrzyski", "奥斯特罗维茨-圣十字",
              "The industrial town in the Świętokrzyskie hills. Ashes and Diamonds takes place in a town called Ostrowiec over a few days from 5 May 1945, as the war in Europe ends: the young Home Army soldier Maciek Chełmicki is ordered to kill Szczuka, the new communist district secretary. Andrzejewski built the story on a real killing, of the communist Jan Foremniak in this town in January 1945",
              "圣十字山区的一座工业城镇。《灰烬与钻石》的故事发生在一座名叫奥斯特罗维茨的小城，时间是 1945 年 5 月 5 日起的几天，欧洲的战争正要结束：年轻的家乡军战士马切克·海乌米茨基奉命刺杀新上任的共产党区委书记什丘卡。安杰耶夫斯基依据的是一桩真事：1945 年 1 月，共产党人扬·福雷姆尼亚克在这座城里被杀",
              ["pl-popiol-i-diament"], W + "Ashes_and_Diamonds ; " + PLW + "Jan_Foremniak"),
        ORIG("pl-szucha", "Mausoleum of Struggle and Martyrdom, Szucha Avenue, Warsaw", "华沙舒赫大道 · 斗争与殉难纪念馆",
             "Number 25 Szucha Avenue, the prewar ministry building that was the Gestapo's headquarters in occupied Warsaw; its cellar cells are kept as a museum. The Beautiful Mrs Seidenman is set in the city in 1943: Irma Seidenman, a young Jewish doctor's widow living on false papers, is recognized in the street by an informer and handed to the Gestapo, and a chain of friends and strangers works to get her out in the hours that follow",
             "舒赫大道 25 号，战前的政府部门大楼，德占时期成了华沙盖世太保的总部；地下室的囚室如今作为博物馆保留下来。《美丽的塞登曼夫人》写的是 1943 年的华沙：年轻的犹太医生遗孀伊尔玛·塞登曼靠假证件生活，在街上被一个告密者认出，交到了盖世太保手里；接下来的几十个小时里，朋友和陌生人一环接一环地设法把她救出来",
             ["pl-poczatek"], PLW + "Mauzoleum_Walki_i_Męczeństwa_w_Warszawie ; https://www.hachette.co.uk/titles/andrzej-szczypiorski-6/the-beautiful-mrs-seidenman/9781474622646"),
    ]
    return books, places, [], {"pl-oblegorek": ["pl-quo-vadis"]}

def it():
    places = [
        ORIG("it-quo-vadis", "Domine Quo Vadis church (Santa Maria in Palmis), Appian Way, Rome", "罗马阿庇亚古道 · “主往何处去”教堂",
             "A small church on the Appian Way, about 800 metres beyond the Porta San Sebastiano, where the old story says Peter, fleeing Rome, met Christ and asked him where he was going. Sienkiewicz's Quo Vadis, set in Nero's Rome from about AD 64, tells that meeting near its end; a modern column with his bust stands beside the church",
             "阿庇亚古道上的一座小教堂，在圣塞巴斯蒂安门外约八百米。古老的传说讲，彼得逃离罗马时在这里遇见基督，问他：主啊，你往何处去？显克维奇的《你往何处去》写的是约公元 64 年起尼禄统治下的罗马，快结尾时讲了这次相遇；教堂边立着一根现代的石柱，上面是显克维奇的胸像",
             ["pl-quo-vadis"], W + "Santa_Maria_in_Palmis ; " + W + "Quo_Vadis_(novel)"),
    ]
    return [], places, [], {}

def ua():
    books = [BK("street-of-crocodiles", "The Street of Crocodiles", "鳄鱼街", "Sklepy cynamonowe", "Bruno Schulz", "1934", "pl", True, ["The Cinnamon Shops", "Cinnamon Shops", "Sklepy cynamonowe", "肉桂色铺子"], "布鲁诺·舒尔茨", "Bruno Schulz")]
    places = [
        PROTO("ua-drohobych", "Market Square, Drohobych", "德罗霍贝奇 · 集市广场",
              "Bruno Schulz was born in this Galician town in 1892, taught drawing at its school, and was shot by a Gestapo officer in its ghetto in 1942. The stories of The Cinnamon Shops, known in English as The Street of Crocodiles, turn a small provincial town much like Drohobych, his father's cloth shop and the family in it, into myth",
              "布鲁诺·舒尔茨 1892 年生在这座加利西亚小城，在城里的中学教绘画，1942 年在犹太隔离区被一名盖世太保军官枪杀。《肉桂色铺子》（英译本名为《鳄鱼街》）里的故事，把一座很像德罗霍贝奇的外省小城、父亲的布店和店里的一家人，写成了神话",
              ["street-of-crocodiles"], W + "Bruno_Schulz ; " + PLW + "Sklepy_cynamonowe ; " + W + "Drohobych"),
    ]
    return books, places, [], {}

def es():
    books = [BK("manuscript-found-in-saragossa", "The Manuscript Found in Saragossa", "萨拉戈萨手稿", "Manuscrit trouvé à Saragosse", "Jan Potocki", "1805–1815", "fr", True, ["Manuscrit trouve a Saragosse", "Rękopis znaleziony w Saragossie", "Alphonse van Worden", "Venta Quemada"], "扬·波托茨基", "Jan Potocki")]
    places = [
        ORIG("es-sierra-morena", "Sierra Morena", "莫雷纳山脉",
             "The long range that divides the Andalusian plain from the Meseta. Cervantes sends Don Quixote and Sancho into it to hide from the Holy Brotherhood, and there the knight does his penance for Dulcinea. In Jan Potocki's The Manuscript Found in Saragossa, written in French around 1800, the young Walloon Guard officer Alphonse van Worden crosses these mountains on his way to Madrid, and for sixty-six days the stories and ghosts he meets here will not let him go",
             "把安达卢西亚平原和梅塞塔高原隔开的长长山脉。塞万提斯让堂吉诃德和桑丘躲进这里，躲避神圣友爱团，骑士还在山里为杜尔西内娅苦修。扬·波托茨基约在 1800 年前后用法文写成的《萨拉戈萨手稿》里，瓦隆卫队的年轻军官阿方斯·范·沃登去马德里时穿过这片山，此后六十六天，他在这里遇到的故事和鬼魂一直缠着他不放",
             ["manuscript-found-in-saragossa", "don-quixote"], W + "Sierra_Morena ; " + W + "The_Manuscript_Found_in_Saragossa"),
    ]
    return books, places, [], {}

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
    for code, fn in (("pl", pl), ("it", it), ("ua", ua), ("es", es)):
        if ONLY and code not in ONLY: continue
        b.init(APP, "", code, DATE)
        books, places, lines, attach = fn()
        ob, op, ol = ids(b.data("books.js")), ids(b.data("places.js")), ids(b.data("lines.js"))
        nb, np_, nl = {x["id"] for x in books}, {x["id"] for x in places}, {x["id"] for x in lines}
        assert not nb & known and not np_ & op and not nl & ol, (code, nb & known, np_ & op, nl & ol)
        bids, pids = nb | known, np_ | op
        for l in lines: assert l["book_id"] in bids and all(p in pids for p in l["place_ids"]), l["id"]
        for p in places: assert all(i in bids for i in p["book_ids"]), p["id"]
        for pid, new in attach.items(): assert pid in op and all(i in bids for i in new), pid
        covered = {l["book_id"] for l in lines} | {i for p in places for i in p["book_ids"]} | {i for v in attach.values() for i in v}
        assert not nb - covered, (code, nb - covered)
        M = "12-01: books found missing against Poland's list on thegreatestbooks.org (tools/content/batches/add_pl_1201.py)"
        if books: b.append(b.data("books.js"), books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
