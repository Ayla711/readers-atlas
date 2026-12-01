"""12-01: the novels, plays and poems found missing when the first 25 of the Argentine and Brazilian lists on
thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch2_1201.txt) were set
against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).

Argentina: Dreamtigers, The Seven Madmen, The Flamethrowers, The Invention of Morel, Blow-Up and Other Stories,
           Betrayed by Rita Hayworth, Heartbreak Tango, Bomarzo (on the Italian map, at the Sacro Bosco), Trust (on
           the US map, on Wall Street).
Brazil:    Near to the Wild Heart, The Hen, Tent of Miracles, The Obscene Madame D, São Bernardo, The Sad End of
           Policarpo Quaresma.
Not added, because no real place in them could be confirmed here: The Witness (Saer), Fever Dream, January, A Cup of
Rage, Sergeant Getúlio, Zero, Crônica da Casa Assassinada, O Guarani. Labyrinths and The Garden of Forking Paths are
selections from and a story of Ficciones, which is on the map; Os Nacionalismos Africanos is not literature.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201e.json.

Usage: python3 -I add_gaps_1201e.py <app_dir> <coords.json> [country ...]"""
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

EXT = {}

def ar():
    books = [BK("dreamtigers", "Dreamtigers", "诗人", "El hacedor", "Jorge Luis Borges", "1960", "es", False, ["El hacedor", "The Maker", "Borges and I"]),
             BK("seven-madmen", "The Seven Madmen", "七个疯子", "Los siete locos", "Roberto Arlt", "1929", "es", True, ["Los siete locos", "Erdosain", "the Astrologer"], "罗伯托·阿尔特", "Roberto Arlt"),
             BK("flamethrowers-arlt", "The Flamethrowers", "喷火器", "Los lanzallamas", "Roberto Arlt", "1931", "es", True, ["Los lanzallamas", "Erdosain"], "罗伯托·阿尔特", "Roberto Arlt"),
             BK("invention-of-morel", "The Invention of Morel", "莫雷尔的发明", "La invención de Morel", "Adolfo Bioy Casares", "1940", "es", False, ["La invención de Morel", "Faustine"], "阿道弗·比奥伊·卡萨雷斯", "Adolfo Bioy Casares"),
             BK("blow-up-cortazar", "Blow-Up and Other Stories", "放大及其他故事", None, "Julio Cortázar", "1959–1966", "es", False, ["End of the Game", "Las babas del diablo", "House Taken Over", "Axolotl"]),
             BK("betrayed-by-rita-hayworth", "Betrayed by Rita Hayworth", "丽塔·海华丝的背叛", "La traición de Rita Hayworth", "Manuel Puig", "1968", "es", False, ["La traición de Rita Hayworth", "Toto", "Coronel Vallejos"]),
             BK("heartbreak-tango", "Heartbreak Tango", "伤心探戈", "Boquitas pintadas", "Manuel Puig", "1969", "es", False, ["Boquitas pintadas", "Juan Carlos Etchepare", "Coronel Vallejos"])]
    EXT["ar-buenos-aires"] = ("Roberto Arlt's The Seven Madmen (1929) and its sequel The Flamethrowers (1931) follow Erdosain, a humiliated debt collector, through this city into the plots of a secret society led by the Astrologer.",
                              "罗伯托·阿尔特的《七个疯子》（1929）和续篇《喷火器》（1931）跟着受尽屈辱的收账员埃尔多萨因穿过这座城市，卷进“占星家”领导的秘密会社的阴谋。")
    EXT["ar-recoleta-cemetery"] = ("Adolfo Bioy Casares, born in the Recoleta neighbourhood, is buried here too; his The Invention of Morel (1940) leaves a fugitive on a deserted island where people he can see never notice him.",
                                   "生在雷科莱塔街区的阿道弗·比奥伊·卡萨雷斯也葬在这里；他的《莫雷尔的发明》（1940）把一个逃犯留在荒岛上，他看得见的那些人却始终看不见他。")
    return books, [], [], {"ar-cafe-tortoni": ["dreamtigers"], "ar-buenos-aires": ["seven-madmen", "flamethrowers-arlt"], "ar-recoleta-cemetery": ["invention-of-morel"],
                           "ar-plaza-cortazar": ["blow-up-cortazar"], "ar-general-villegas": ["betrayed-by-rita-hayworth", "heartbreak-tango"]}

def it():
    books = [BK("bomarzo", "Bomarzo", "博马尔佐", "Bomarzo", "Manuel Mujica Láinez", "1962", "es", False, ["Pier Francesco Orsini", "Vicino Orsini"], "曼努埃尔·穆希卡·拉伊内斯", "Manuel Mujica Láinez")]
    places = [
        ORIG("it-bomarzo", "Sacro Bosco (Park of the Monsters), Bomarzo", "博马尔佐圣林（怪兽公园）",
             "A wooded valley below the Orsini castle in northern Lazio, filled in the sixteenth century with grotesque sculptures cut from the rock: an ogre's gaping mouth, giants, a leaning house. The Argentine Manuel Mujica Láinez made the deformed duke who built it, Pier Francesco Orsini, the narrator of his novel Bomarzo (1962)",
             "拉齐奥北部奥尔西尼城堡下的一片林谷，十六世纪时摆满了从岩石里凿出的怪诞雕像：张着大嘴的食人魔、巨人、一座歪斜的房子。阿根廷作家曼努埃尔·穆希卡·拉伊内斯让建造这座园子的畸形公爵皮耶尔·弗朗切斯科·奥尔西尼来讲述他的长篇《博马尔佐》（1962）",
             ["bomarzo"], W + "Gardens_of_Bomarzo ; " + W + "Bomarzo_(novel)"),
    ]
    return books, places, [], {}

def us():
    books = [BK("trust-diaz", "Trust", "信任", None, "Hernan Diaz", "2022", "en", False, ["Andrew Bevel", "Benjamin Rask", "Bonds"], "埃尔南·迪亚斯", "Hernan Diaz")]
    EXT["us-wall-street"] = ("Hernan Diaz's Trust (2022), set mostly in New York, tells the story of a financier whose fortune survives the crash of 1929 four times over, each version contradicting the last.",
                             "埃尔南·迪亚斯的《信任》（2022）大部分发生在纽约，同一个金融家在 1929 年股灾中毫发无损的故事讲了四遍，每一遍都推翻上一遍。")
    return books, [], [], {"us-wall-street": ["trust-diaz"]}

def br():
    books = [BK("near-to-the-wild-heart", "Near to the Wild Heart", "濒临狂野的心", "Perto do Coração Selvagem", "Clarice Lispector", "1943", "pt", False, ["Perto do Coração Selvagem", "Joana"]),
             BK("a-hen-lispector", "The Hen", "母鸡", "Uma galinha", "Clarice Lispector", "1960", "pt", False, ["A Hen", "Uma galinha"]),
             BK("tent-of-miracles", "Tent of Miracles", "奇迹之篷", "Tenda dos Milagres", "Jorge Amado", "1969", "pt", False, ["Tenda dos Milagres", "Pedro Archanjo"]),
             BK("obscene-madame-d", "The Obscene Madame D", "淫秽的D夫人", "A Obscena Senhora D", "Hilda Hilst", "1982", "pt", False, ["A Obscena Senhora D", "Hillé"], "希尔达·希尔斯特", "Hilda Hilst"),
             BK("sao-bernardo", "São Bernardo", "圣贝尔纳多", "São Bernardo", "Graciliano Ramos", "1934", "pt", False, ["Paulo Honório", "Madalena"]),
             BK("policarpo-quaresma", "The Sad End of Policarpo Quaresma", "波利卡波·夸雷斯马的悲惨结局", "Triste Fim de Policarpo Quaresma", "Lima Barreto", "1915", "pt", True, ["Triste Fim de Policarpo Quaresma"], "利马·巴雷托", "Lima Barreto")]
    places = [
        PIL("br-casa-do-sol", "Casa do Sol, Campinas", "坎皮纳斯 · 太阳之家",
            "The house on the outskirts of Campinas that Hilda Hilst built to devote her life to writing, and where she lived from 1966 until her death in 2004, inviting artists and writers to stay; it is now the seat of the Instituto Hilda Hilst. The Obscene Madame D (1982) is the long monologue of Hillé, a woman who withdraws from the world after her companion's death and argues with God",
            "希尔达·希尔斯特在坎皮纳斯郊外盖的房子，为的是把一生交给写作。她从 1966 年住到 2004 年去世，常邀艺术家和作家来住；如今是希尔达·希尔斯特研究所所在地。《淫秽的 D 夫人》（1982）是伊莱的长篇独白：伴侣死后，她退出人世，同上帝争辩",
            ["obscene-madame-d"], W + "Hilda_Hilst ; https://pt.wikipedia.org/wiki/Casa_do_Sol"),
    ]
    EXT["br-rio-de-janeiro"] = ("Lima Barreto's The Sad End of Policarpo Quaresma (1915) opens here too: a naive patriot of the city's suburbs who petitions for Tupi to be made the national language.",
                                "利马·巴雷托的《波利卡波·夸雷斯马的悲惨结局》（1915）也从这里开始：城郊一个天真的爱国者，上书要求把图皮语定为国语。")
    return books, places, [], {"br-clarice-statue": ["near-to-the-wild-heart", "a-hen-lispector"], "br-jorge-amado-foundation": ["tent-of-miracles"],
                               "br-graciliano-ramos-house": ["sao-bernardo"], "br-rio-de-janeiro": ["policarpo-quaresma"]}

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
    for code, fn in (("ar", ar), ("it", it), ("us", us), ("br", br)):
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
        M = "12-01: novels, plays and poems found missing against the Argentine and Brazilian lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201e.py)"
        if books: b.append(BOOKS, books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
