"""12-01 night: the novels, plays and poems found missing when the first 25 of the Spanish, Italian and German lists on
thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch1_1201.txt) were set
against the atlas. The reader's rule: a book found missing is added at once; for now only novels, plays and poems
(philosophy, history, essays, memoirs and aphorisms are left out).

Spain:  Amadis of Gaul, Guzmán de Alfarache, Góngora's Solitudes, Lorca's Poet in New York (on the US map).
Italy:  If on a Winter's Night a Traveller, Ragazzi di vita, The Skin.
Germany: Doctor Faustus, Joseph and His Brothers, The Glass Bead Game, The Notebooks of Malte Laurids Brigge (on the
        Swiss map, at Rilke's Muzot).
Found to be on the map already under another title: Machado's poems (Campos de Castilla), Lorca's poems (Gypsy
Ballads), Leopardi's poems (Canti), Family Sayings (Family Lexicon).
Each is put on the map in one of three ways, whichever is true to the book: a new place (with a photo), or the book
added to a place in the writer's life or a place of its story that the map already had.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201a.json.

Usage: python3 -I add_gaps_1201a.py <app_dir> <coords.json> [country ...]"""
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

ITW = "https://it.wikipedia.org/wiki/"
DEW = "https://de.wikipedia.org/wiki/"
ESW = "https://es.wikipedia.org/wiki/"

def es():
    books = [BK("amadis-de-gaula", "Amadis of Gaul", "高卢的阿马迪斯", "Amadís de Gaula", "Garci Rodríguez de Montalvo", "1508", "es", True, ["Amadis de Gaula", "Amadís", "Oriana", "阿马迪斯"], "加西·罗德里格斯·德·蒙塔尔沃", "Garci Rodríguez de Montalvo"),
             BK("guzman-de-alfarache", "Guzmán de Alfarache", "古斯曼·德·阿尔法拉切", "Guzmán de Alfarache", "Mateo Alemán", "1599–1604", "es", True, ["Guzman de Alfarache", "The Rogue"], "马特奥·阿莱曼", "Mateo Alemán"),
             BK("soledades", "The Solitudes", "孤独", "Soledades", "Luis de Góngora", "c. 1613", "es", True, ["Soledades", "Solitudes"], "路易斯·德·贡戈拉", "Luis de Góngora")]
    places = [
        PIL("es-medina-del-campo", "Plaza Mayor, Medina del Campo", "坎波城大广场",
            "The great market town of Castile in the fifteenth century, with one of the largest squares in Spain. Garci Rodríguez de Montalvo, who was born here into one of its leading families, reworked the old tales of Amadis into the book printed at Zaragoza in 1508: the knight's loves and wanderings that set off the craze for chivalric romances, and that Don Quixote read until he lost his wits",
            "十五世纪卡斯蒂利亚的大集市城，有西班牙最大的广场之一。加西·罗德里格斯·德·蒙塔尔沃出身于这里的一个望族；他把阿马迪斯的古老故事改写成书，1508 年在萨拉戈萨出版。这位骑士的爱情与游历掀起了骑士小说的热潮，堂吉诃德就是读这类书读得失了心智",
            ["amadis-de-gaula"], W + "Garci_Rodríguez_de_Montalvo ; " + W + "Amadís_de_Gaula ; " + W + "Medina_del_Campo"),
        PIL("es-mezquita-cordoba", "Mosque–Cathedral of Córdoba", "科尔多瓦清真寺－主教座堂",
            "The great mosque of Umayyad Córdoba, with a cathedral raised in its middle after the Christian conquest. Luis de Góngora, poet and priest of this cathedral, was buried in one of its side chapels in 1627. His Solitudes, long poems in the most elaborate Spanish ever written, follow a shipwrecked young man through a pastoral world of shepherds, a wedding and fishermen",
            "倭马亚王朝科尔多瓦的大清真寺，基督徒征服后在它中央建起了主教座堂。诗人路易斯·德·贡戈拉是这座主教座堂的教士，1627 年葬在它的一座侧礼拜堂里。他的长诗《孤独》用的是西班牙语里最繁复华丽的写法，跟着一个遭遇海难的年轻人走进牧人、婚礼和渔夫的田园世界",
            ["soledades"], W + "Luis_de_Góngora ; " + W + "Mosque–Cathedral_of_Córdoba"),
    ]
    return books, places, [], {"es-sevilla": ["guzman-de-alfarache"]}

def it():
    books = [BK("if-on-a-winters-night", "If on a Winter's Night a Traveller", "寒冬夜行人", "Se una notte d'inverno un viaggiatore", "Italo Calvino", "1979", "it", False, ["If on a winter's night a traveler", "the Reader", "Ludmilla"]),
             BK("ragazzi-di-vita", "Ragazzi di vita", "街头少年", "Ragazzi di vita", "Pier Paolo Pasolini", "1955", "it", False, ["The Ragazzi", "Riccetto", "Boys Alive"], "皮埃尔·保罗·帕索里尼", "Pier Paolo Pasolini"),
             BK("the-skin-malaparte", "The Skin", "皮", "La pelle", "Curzio Malaparte", "1949", "it", False, ["La pelle", "Kaputt"], "库尔齐奥·马拉巴特", "Curzio Malaparte")]
    places = [
        ORIG("it-aniene", "The Aniene at Ponte Mammolo, Rome", "罗马蓬特曼莫洛 · 阿涅内河",
             "The river on Rome's north-eastern edge, where the Via Tiburtina crosses it between the postwar borgate of Pietralata and Ponte Mammolo. Pasolini's Ragazzi di vita follows Riccetto and the boys of these outskirts through the years after the war: petty thefts, the bus back to the Tiburtino, the gangs meeting by the Aniene; by the end Riccetto has a job as a labourer with a firm in Ponte Mammolo",
             "罗马东北边缘的河，蒂布尔蒂纳大道在这里过河，两岸是战后的贫民区皮耶特拉拉塔和蓬特曼莫洛。帕索里尼的《街头少年》写里切托和这一带的少年们在战后几年里的日子：小偷小摸，坐公共汽车回蒂布尔蒂诺，一伙伙少年聚在阿涅内河边；到书的末尾，里切托在蓬特曼莫洛的一家公司当了小工",
             ["ragazzi-di-vita"], ITW + "Ragazzi_di_vita ; " + ITW + "Ponte_Mammolo_(ponte)"),
        ORIG("it-napoli", "Naples", "那不勒斯",
             "The city under Vesuvius. Curzio Malaparte's The Skin is set here during the Allied occupation after Italy's defeat in 1943, when Malaparte, in the book as in life, served as a liaison officer with the American army; its vignettes show a starving city selling everything it has, down to its own skin",
             "维苏威火山下的城市。库尔齐奥·马拉巴特的《皮》写的是 1943 年意大利战败后盟军占领下的那不勒斯；马拉巴特在书中和现实中一样，是美军的联络官。书里一段段场景写一座饥饿的城市把能卖的都卖掉，直到卖掉自己的皮",
             ["the-skin-malaparte"], W + "The_Skin_(novel) ; " + W + "Curzio_Malaparte"),
    ]
    return books, places, [], {"it-calvino-sanremo": ["if-on-a-winters-night"]}

def de():
    books = [BK("doctor-faustus", "Doctor Faustus", "浮士德博士", "Doktor Faustus", "Thomas Mann", "1947", "de", False, ["Doktor Faustus", "Adrian Leverkühn", "Serenus Zeitblom", "Pfeiffering", "莱韦屈恩"]),
             BK("joseph-and-his-brothers", "Joseph and His Brothers", "约瑟和他的兄弟们", "Joseph und seine Brüder", "Thomas Mann", "1933–1943", "de", False, ["Joseph und seine Brüder", "The Tales of Jacob", "Young Joseph", "Joseph in Egypt", "Joseph the Provider"]),
             BK("glass-bead-game", "The Glass Bead Game", "玻璃球游戏", "Das Glasperlenspiel", "Hermann Hesse", "1943", "de", False, ["Das Glasperlenspiel", "Magister Ludi", "Joseph Knecht", "Castalia"])]
    places = [
        PROTO("de-polling", "Polling Abbey, Upper Bavaria", "上巴伐利亚 · 波林修道院",
              "The old Augustinian abbey in a village an hour from Munich. In Doctor Faustus the composer Adrian Leverkühn retires to the Schweigestill family's farm at Pfeiffering, an hour from Munich, and writes his last works there; Mann drew Pfeiffering and its old abbey from Polling, and a 'Dr. Faustus' walk now links the places the novel names",
              "慕尼黑一小时车程外村子里的奥古斯丁会老修道院。《浮士德博士》里，作曲家阿德里安·莱韦屈恩隐居到离慕尼黑一小时路程的普法伊费林，住在施魏格施蒂尔家的农庄，在那里写出最后的作品。托马斯·曼照波林和它的老修道院写了普法伊费林，如今有一条“浮士德博士小路”把小说里提到的地方连了起来",
              ["doctor-faustus"], DEW + "Polling_(bei_Weilheim) ; " + DEW + "Kloster_Polling ; " + W + "Doctor_Faustus_(novel)"),
    ]
    return books, places, [], {"de-buddenbrookhaus": ["joseph-and-his-brothers", "doctor-faustus"], "de-hesse-calw": ["glass-bead-game"]}

def ch():
    books = [BK("malte-laurids-brigge", "The Notebooks of Malte Laurids Brigge", "马尔特手记", "Die Aufzeichnungen des Malte Laurids Brigge", "Rainer Maria Rilke", "1910", "de", True, ["Die Aufzeichnungen des Malte Laurids Brigge", "Malte", "布里格手记"])]
    return books, [], [], {"ch-muzot": ["malte-laurids-brigge"], "ch-montagnola": ["glass-bead-game"], "ch-kilchberg": ["doctor-faustus", "joseph-and-his-brothers"]}

def us():
    books = [BK("poeta-en-nueva-york", "Poet in New York", "诗人在纽约", "Poeta en Nueva York", "Federico García Lorca", "1940", "es", True, ["Poeta en Nueva York", "The King of Harlem", "El rey de Harlem"])]
    places = [
        ORIG("us-columbia", "Columbia University, Morningside Heights", "纽约 · 哥伦比亚大学",
             "Federico García Lorca came to New York in 1929 and spent the academic year at Columbia, where he wrote most of the poems of Poet in New York. The stock market crashed that October, and the book turns the city into a nightmare of money, machines and loneliness; 'The King of Harlem' is about the neighbourhood at the foot of the hill",
             "1929 年，费德里科·加西亚·洛尔迦来到纽约，在哥伦比亚大学待了一个学年，《诗人在纽约》的大部分诗都是在这里写的。那年十月股市崩盘，诗集把这座城市写成金钱、机器和孤独的噩梦；《哈莱姆之王》写的是山脚下的那片街区",
             ["poeta-en-nueva-york"], W + "Poet_in_New_York ; " + W + "Columbia_University"),
    ]
    return books, places, [], {"us-harlem": ["poeta-en-nueva-york"]}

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
    for code, fn in (("es", es), ("it", it), ("de", de), ("ch", ch), ("us", us)):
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
        M = "12-01: novels, plays and poems found missing against the Spanish, Italian and German lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201a.py)"
        if books: b.append(b.data("books.js"), books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
