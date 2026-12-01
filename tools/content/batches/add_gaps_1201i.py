"""12-01: the novels, plays and poems found missing when the first 25 of the Dutch, Belgian and Ukrainian lists on
thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch3_1201.txt) were set
against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).

Netherlands: Return to Oegstgeest (Oegstgeest), Mary of Nijmegen (Nijmegen), The Spanish Brabanter, The Freeloader,
             Little Titans (Amsterdam), Lucifer (Vondel's monument in the Vondelpark).
Belgium:     The Strange Case of Peter the Lett, The Madman of Bergerac, Maigret and the Old Lady, Maigret and the
             Headless Corpse (Simenon's Liège); Villa des Roses, Soft Soap, The Leg, Will o' the Wisp, Occupied City
             (Antwerp); The Oostakker Poems, The Blue Bird (Ghent).
Ukraine:     Odessa Stories and Dancing in Odessa (Moldavanka, Odesa), The Cathedral (Samar), Old World Landowners
             (Myrhorod). Babel and Gogol wrote in Russian and count as Russian writers (docs/selection-rubric.md section
             13), but their books set here belong on Ukraine's map.
Not added, because no real place in them could be confirmed here: Beatrijs, Charles and Elegast, The Romance of
Walewein, The Forbidden Kingdom, The Garden Where the Brass Band Played, The Quest; Houtekiet, Elias, The Deadbeats;
On Sunday Morning She Gathered Herbs, Fieldwork in Ukrainian Sex, The Mysterious Portrait, The Moscoviad,
Voroshilovgrad, Carbide, The Orphanage, Grey Bees, Vita Nostra, Mesopotamia. Not novels, plays or poems: The Waning of
the Middle Ages, Ideal Marriage, On the Fabric of the Human Body, the Tintin albums (comics), The Gates of Europe, Life
Went On Anyway, Maybe Esther, Looking at Women Looking at War, Ordinary People Don't Carry Machine Guns, Chernobyl, The
Ukraine.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201i.json.

Usage: python3 -I add_gaps_1201i.py <app_dir> <coords.json> [country ...]"""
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

def nl():
    books = [BK("terug-naar-oegstgeest", "Return to Oegstgeest", "回到乌赫斯特海斯特", "Terug naar Oegstgeest", "Jan Wolkers", "1965", "nl", False, ["Terug naar Oegstgeest"]),
             BK("mariken-van-nieumeghen", "Mary of Nijmegen", "尼姆根的玛丽肯", "Mariken van Nieumeghen", "Anonymous", "c. 1515", "nl", True, ["Mariken van Nieumeghen", "Moenen"], "佚名", "Anonymous"),
             BK("spaanschen-brabander", "The Spanish Brabanter", "西班牙的布拉班特人", "Spaanschen Brabander Jerolimo", "Gerbrand Adriaensz. Bredero", "1618", "nl", True, ["Spaanschen Brabander", "Jerolimo", "Robbeknol"], "布雷德罗", "Gerbrand Adriaenszoon Bredero"),
             BK("de-uitvreter", "The Freeloader", "食客", "De uitvreter", "Nescio", "1911", "nl", True, ["De uitvreter"], "内修", "Nescio"),
             BK("titaantjes", "Little Titans", "小泰坦们", "Titaantjes", "Nescio", "1915", "nl", True, ["Titaantjes"], "内修", "Nescio"),
             BK("lucifer-vondel", "Lucifer", "路西法", "Lucifer", "Joost van den Vondel", "1654", "nl", True)]
    places = [
        ORIG("nl-oegstgeest", "Oegstgeest", "乌赫斯特海斯特",
             "Town beside Leiden in South Holland, with a small fifteenth-century church, St Willibrord's, the Green Church; Jan Wolkers was born here. Return to Oegstgeest (1965), Wolkers's autobiographical novel, goes back to the town of his childhood. The pin is the town",
             "南荷兰省紧挨莱顿的小城，有一座十五世纪的小教堂圣威利布罗德“绿教堂”；扬·沃尔克斯生在这里。沃尔克斯的自传体小说《回到乌赫斯特海斯特》（1965）写的就是回到他童年的这座小城。图钉标在城里",
             ["terug-naar-oegstgeest"], W + "Jan_Wolkers ; " + W + "Oegstgeest"),
        ORIG("nl-nijmegen", "Grote Markt, Nijmegen", "奈梅亨大市场",
             "The market square of Nijmegen, one of the oldest cities in the Netherlands, on the Waal near the German border. In the early sixteenth-century miracle play Mary of Nijmegen, Mariken, who lives near the city with her uncle the priest, goes to the market here, falls in with the devil Moenen, and spends seven years with him in 's-Hertogenbosch and Antwerp before she is released. Her statue stands on this square",
             "奈梅亨的市场广场。奈梅亨在瓦尔河边、靠近德国边境，是荷兰最古老的城市之一。十六世纪初的奇迹剧《尼姆根的玛丽肯》里，住在城外神父叔叔家的玛丽肯到这里赶集，遇上魔鬼莫能，跟他在斯海尔托亨博斯和安特卫普过了七年，最后才得解脱。她的雕像就立在这个广场上",
             ["mariken-van-nieumeghen"], W + "Mariken_van_Nieumeghen ; https://nl.wikipedia.org/wiki/Mariken_van_Nieumeghen ; " + W + "Nijmegen"),
    ]
    EXT["nl-amsterdam"] = ("Bredero's comedy The Spanish Brabanter (1618), set fifty years earlier, in 1577, is a string of lively scenes of Amsterdam street life, in which the street boy Robbeknol becomes the servant of a penniless braggart; and Nescio, born here in 1882, is remembered for his novellas The Freeloader and Little Titans.",
                           "布雷德罗的喜剧《西班牙的布拉班特人》（1618）把时间放在五十年前的 1577 年，是一连串生动的阿姆斯特丹街头场景：靠乞讨过活的街头少年罗贝克诺尔给一个穷得叮当响的吹牛大王当了仆人；1882 年生在这里的内修，以中篇《食客》和《小泰坦们》传世。")
    return books, places, [], {"nl-amsterdam": ["spaanschen-brabander", "de-uitvreter", "titaantjes"], "nl-vondelpark": ["lucifer-vondel"]}

def be():
    books = [BK("pietr-the-latvian", "The Strange Case of Peter the Lett", "拉脱维亚人彼得", "Pietr le Letton", "Georges Simenon", "1931", "fr", False, ["Pietr the Latvian", "Maigret"], "乔治·西默农", "Georges Simenon"),
             BK("madman-of-bergerac", "The Madman of Bergerac", "贝尔热拉克的疯子", "Le Fou de Bergerac", "Georges Simenon", "1932", "fr", False, ["Maigret"], "乔治·西默农", "Georges Simenon"),
             BK("maigret-old-lady", "Maigret and the Old Lady", "梅格雷与老妇人", "Maigret et la Vieille Dame", "Georges Simenon", "1950", "fr", False, ["Maigret"], "乔治·西默农", "Georges Simenon"),
             BK("maigret-headless-corpse", "Maigret and the Headless Corpse", "梅格雷与无头尸", "Maigret et le Corps sans tête", "Georges Simenon", "1955", "fr", False, ["Maigret"], "乔治·西默农", "Georges Simenon"),
             BK("villa-des-roses", "Villa des Roses", "玫瑰别墅", "Villa des Roses", "Willem Elsschot", "1913", "nl", False),
             BK("lijmen", "Soft Soap", "粘合", "Lijmen", "Willem Elsschot", "1924", "nl", False, ["Lijmen"]),
             BK("het-been", "The Leg", "腿", "Het been", "Willem Elsschot", "1938", "nl", False, ["Het been"]),
             BK("het-dwaallicht", "Will o' the Wisp", "鬼火", "Het dwaallicht", "Willem Elsschot", "1946", "nl", False, ["Het dwaallicht"]),
             BK("bezette-stad", "Occupied City", "被占领的城市", "Bezette stad", "Paul van Ostaijen", "1921", "nl", True, ["Bezette stad"], "保罗·范奥斯泰延", "Paul van Ostaijen"),
             BK("oostakkerse-gedichten", "The Oostakker Poems", "奥斯塔克诗抄", "De Oostakkerse gedichten", "Hugo Claus", "1955", "nl", False, ["De Oostakkerse gedichten"]),
             BK("the-blue-bird", "The Blue Bird", "青鸟", "L'Oiseau bleu", "Maurice Maeterlinck", "1908", "fr", True, ["L'Oiseau bleu", "Tyltyl", "Mytyl"], "莫里斯·梅特林克", "Maurice Maeterlinck")]
    places = [
        PIL("be-liege", "Liège (Simenon's birthplace)", "列日（西默农出生地）",
            "City on the Meuse in the east of Belgium, where Georges Simenon was born in 1903, at 26 rue Léopold (now number 24), and grew up before he left for France in 1922. Here are kept the Maigret novels found missing from the map: Pietr the Latvian (1931), The Madman of Bergerac (1932), Maigret and the Old Lady (1950) and Maigret and the Headless Corpse (1955). The pin is the city",
            "比利时东部默兹河畔的城市，乔治·西默农 1903 年生在这里的利奥波德街 26 号（今 24 号），在这里长大，1922 年才去了法国。地图上缺的几部梅格雷探案就挂在这里：《拉脱维亚人彼得》（1931）、《贝尔热拉克的疯子》（1932）、《梅格雷与老妇人》（1950）和《梅格雷与无头尸》（1955）。图钉标在城里",
            ["pietr-the-latvian", "madman-of-bergerac", "maigret-old-lady", "maigret-headless-corpse"], W + "Georges_Simenon ; " + W + "Li%C3%A8ge"),
    ]
    EXT["be-antwerp"] = ("Willem Elsschot was born here in 1882, to a family of bakers; besides Cheese, his short novels include Villa des Roses (1913), set in a run-down English-owned guest house in Paris, Soft Soap (Lijmen, 1924), written, he said, to get his disgust with advertising out of his system, The Leg (1938) and Will o' the Wisp (1946). Paul van Ostaijen, also born in Antwerp, published his poems Occupied City in 1921.",
                         "威廉·埃尔斯霍特 1882 年生在这里一个面包师家庭；除了《奶酪》，他的中篇还有写巴黎一家破败的英国人开的寄宿旅馆的《玫瑰别墅》（1913）、他说是为了把对广告业的厌恶一吐为快而写的《粘合》（1924），以及《腿》（1938）和《鬼火》（1946）。同样生在安特卫普的保罗·范奥斯泰延，1921 年出版了诗集《被占领的城市》。")
    return books, places, [], {"be-antwerp": ["villa-des-roses", "lijmen", "het-been", "het-dwaallicht", "bezette-stad"], "be-ghent": ["oostakkerse-gedichten", "the-blue-bird"]}

def ua():
    books = [BK("odessa-stories", "Odessa Stories", "敖德萨故事", "Одесские рассказы", "Isaac Babel", "1931", "ru", False, ["The Odessa Tales", "Benya Krik", "Moldavanka"], "伊萨克·巴别尔", "Исаак Бабель"),
             BK("dancing-in-odessa", "Dancing in Odessa", "在敖德萨跳舞", None, "Ilya Kaminsky", "2004", "en", False, ["Dancing in Odesa"], "伊利亚·卡明斯基", "Ilya Kaminsky"),
             BK("sobor-honchar", "The Cathedral", "大教堂", "Собор", "Oles Honchar", "1968", "uk", False, ["Sobor", "Zachiplianka"], "奥列斯·冈察尔", "Олесь Гончар"),
             BK("old-world-landowners", "The Old World Landowners", "旧式地主", "Старосветские помещики", "Nikolai Gogol", "1835", "ru", True, ["Old-World Landowners", "Mirgorod"])]
    places = [
        ORIG("ua-moldavanka", "Moldavanka, Odesa", "莫尔达万卡，敖德萨",
             "Old district of Odesa. Isaac Babel, born in Odesa, set his Odessa Stories here: published in magazines between 1921 and 1924 and collected in 1931, they follow a band of Jewish gangsters led by Benya Krik, the King, loosely based on Mishka Yaponchik. Ilya Kaminsky, born in Odesa in 1977, wrote his book of poems Dancing in Odessa (2004) in English. The pin is the district",
             "敖德萨的老城区。生在敖德萨的伊萨克·巴别尔把《敖德萨故事》写在这里：这些小说 1921 至 1924 年陆续刊在杂志上，1931 年结集，写的是以“国王”别尼亚·克里克为首的一帮犹太黑帮，原型大致是米什卡·亚蓬奇克。1977 年生在敖德萨的伊利亚·卡明斯基，用英语写了诗集《在敖德萨跳舞》（2004）。图钉标在这个区",
             ["odessa-stories", "dancing-in-odessa"], W + "Odessa_Stories ; " + W + "Moldavanka ; " + W + "Ilya_Kaminsky"),
        ORIG("ua-samar", "Holy Trinity Cathedral, Samar", "萨马尔圣三一大教堂",
             "City in central Ukraine, called Novomoskovsk until 2024, famous for its Holy Trinity Cathedral, built of wood without a single nail in 1778 by Yakym Pohrybniak. Oles Honchar's novel The Cathedral (1968), about the people of an invented village who try to save its disused church, was prompted by protests against plans to destroy this cathedral, in which Honchar took part. The pin is the city",
             "乌克兰中部的城市，2024 年以前叫新莫斯科夫斯克，以圣三一大教堂闻名：这座木教堂 1778 年由亚基姆·波赫里布尼亚克建成，没用一根钉子。奥列斯·冈察尔的长篇《大教堂》（1968）写一个虚构村庄的人们设法保住村里一座废弃的教堂；促成这部小说的，是当年反对拆毁这座大教堂的抗议，冈察尔本人也参与其中。图钉标在城里",
             ["sobor-honchar"], W + "The_Cathedral_(Honchar_novel) ; " + W + "Samar,_Ukraine"),
    ]
    return books, places, [], {"ua-myrhorod": ["old-world-landowners"]}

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
    for code, fn in (("nl", nl), ("be", be), ("ua", ua)):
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
        M = "12-01: novels, plays and poems found missing against the Dutch, Belgian and Ukrainian lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201i.py)"
        if books: b.append(BOOKS, books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
