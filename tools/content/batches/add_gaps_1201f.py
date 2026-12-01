"""12-01: the novels, plays and poems found missing when the first 25 of the Swiss, Australian, Egyptian, Turkish and
New Zealand lists on thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/
portraits_batch2_1201.txt) were set against the atlas (the reader: a book found missing is added at once; for now
novels, plays and poems only).

Switzerland: Jakob von Gunten, Homo Faber, Moravagine, The Physicists, Uli the Farmhand, Derborence.
Australia:   The Man Who Loved Children, The Transit of Venus, The Getting of Wisdom, Maurice Guest, A Fringe of Leaves.
Egypt:       Miramar, Fountain and Tomb.
Turkey:      The Forty Rules of Love, They Burn the Thistles, Cevdet Bey and His Sons, The White Castle,
             A Season in Hakkari (the list's "A Winter in Hakkari").
New Zealand: Bliss, Tangi.
Not added, because no real place in them could be confirmed here: Adolphe, Swiss Family Robinson, In Matto's Realm,
The Power of One, Her Privates We, The Great Fire, The Living and the Dead, That Smell, The Zafarani Files, The Map of
Love, Two Women in One, The Queue, Life's Good, Brother, Life Is a Caravanserai, 10 Minutes 38 Seconds in This Strange
World, Berji Kristin, The Bastard of Istanbul, Three Daughters of Eve, Mister Pip, The Vintner's Luck, The Book of
Fame, Living in the Maniototo. The People of Seldwyla is on the map through Clothes Make the Man, one of its tales;
the Cairo Trilogy is on it as a whole. The rest of the lists' gaps are not novels, plays or poems (memoirs,
biographies, essays, histories, ancient texts, a field guide).
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201f.json.

Usage: python3 -I add_gaps_1201f.py <app_dir> <coords.json> [country ...]"""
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

EXT = {}

def ch():
    books = [BK("jakob-von-gunten", "Jakob von Gunten", "雅各布·冯·贡腾", "Jakob von Gunten. Ein Tagebuch", "Robert Walser", "1909", "de", False, ["Benjamenta Institute", "Institut Benjamenta"]),
             BK("homo-faber", "Homo Faber", "能干的法贝尔", "Homo faber. Ein Bericht", "Max Frisch", "1957", "de", False, ["Walter Faber", "Sabeth"]),
             BK("moravagine", "Moravagine", "莫拉瓦金", "Moravagine", "Blaise Cendrars", "1926", "fr", False),
             BK("the-physicists", "The Physicists", "物理学家", "Die Physiker", "Friedrich Dürrenmatt", "1962", "de", False, ["Die Physiker", "Möbius", "Les Cerisiers"]),
             BK("uli-the-farmhand", "Uli the Farmhand", "长工乌利", "Wie Uli der Knecht glücklich wird", "Jeremias Gotthelf", "1841", "de", True, ["Uli der Knecht", "Joggeli"]),
             BK("derborence", "Derborence", "德博朗斯", "Derborence", "Charles Ferdinand Ramuz", "1934", "fr", True, ["When the Mountain Fell", "Antoine Pont", "Thérèse"], "夏尔-费迪南·拉缪", "Charles Ferdinand Ramuz")]
    places = [
        ORIG("ch-derborence", "Derborence, Valais", "德博朗斯，瓦莱州",
             "A hamlet at about 1,450 metres in a closed valley of the Valais below the Diablerets, lived in only in summer. In 1714 and again in 1749 great masses of rock broke from the Diablerets' south wall and fell into the valley, burying its pastures and damming the lake that lies there now, ringed by a forest that grew on the debris. Ramuz's Derborence (1934) is built on the first fall: the herdsman Antoine is given up for dead under the rocks, and seven weeks later he climbs out alive",
             "瓦莱州一条封闭山谷里的小村，海拔约 1450 米，只在夏天有人住，北面就是迪亚布勒雷峰。1714 年和 1749 年，迪亚布勒雷南壁两度崩塌，大片岩石砸进谷底，埋掉了牧场，也堵出了今天这片湖，湖边的林子就长在碎石上。拉缪的《德博朗斯》（1934）就以第一次山崩为本：牧人安托万被认为已经死在石堆下，七个星期后他却自己爬了出来",
             ["derborence"], W + "Derborence ; " + W + "Derborence_(novel)"),
    ]
    EXT["ch-sumiswald"] = ("Jeremias Gotthelf, pastor of Lützelflüh, also in the Emmental, wrote Uli the Farmhand (1841), the story of a poor farmhand who works his way up to a prosperous farm of his own.",
                           "同在埃门塔尔、任吕策尔弗吕牧师的耶雷米亚斯·戈特赫尔夫还写了《长工乌利》（1841），讲一个穷长工一步步熬出头、最后有了自己兴旺农庄的故事。")
    return books, places, [], {"ch-biel": ["jakob-von-gunten"], "ch-berzona": ["homo-faber"], "ch-la-chaux-de-fonds": ["moravagine"],
                               "ch-centre-durrenmatt": ["the-physicists"], "ch-sumiswald": ["uli-the-farmhand"]}

def au():
    books = [BK("man-who-loved-children", "The Man Who Loved Children", "爱孩子的男人", None, "Christina Stead", "1940", "en", False, ["Sam Pollit", "the Pollits"], "克里斯蒂娜·斯特德", "Christina Stead"),
             BK("transit-of-venus", "The Transit of Venus", "金星凌日", None, "Shirley Hazzard", "1980", "en", False, ["Caroline Bell", "Grace Bell", "Ted Tice"], "雪莉·哈泽德", "Shirley Hazzard"),
             BK("getting-of-wisdom", "The Getting of Wisdom", "智慧的获得", None, "Henry Handel Richardson", "1910", "en", True, ["Laura Tweedle Rambotham"]),
             BK("maurice-guest", "Maurice Guest", "莫里斯·格斯特", None, "Henry Handel Richardson", "1908", "en", True),
             BK("fringe-of-leaves", "A Fringe of Leaves", "树叶裙", None, "Patrick White", "1976", "en", False, ["Ellen Roxburgh", "Eliza Fraser"])]
    places = [
        ORIG("au-kgari", "K'gari (Fraser Island)", "卡加里岛（弗雷泽岛）",
             "World Heritage-listed sand island off the south-east coast of Queensland, about 250 km north of Brisbane, long called Fraser Island after Captain James Fraser, whose wife Eliza Fraser was shipwrecked here. The shipwreck and rescue in Patrick White's A Fringe of Leaves (1976), whose heroine Ellen Roxburgh is a young Cornish woman come out to Van Diemen's Land, reflect what happened to Eliza Fraser. The pin is the island's point",
             "昆士兰东南海岸外的沙岛，列入世界遗产，在布里斯班以北约 250 公里。它长期叫弗雷泽岛，得名于詹姆斯·弗雷泽船长，他的妻子伊丽莎·弗雷泽曾在这里遭遇船难。帕特里克·怀特《树叶裙》（1976）的女主人公埃伦·罗克斯伯勒是来到范迪门地的年轻康沃尔女子，书中的船难和获救，映照的正是伊丽莎·弗雷泽的遭遇。图钉标在岛的中心点",
             ["fringe-of-leaves"], W + "K%27gari ; " + W + "A_Fringe_of_Leaves"),
    ]
    EXT["au-sydney"] = ("Christina Stead, born in the Sydney suburb of Rockdale, first set The Man Who Loved Children (1940) here; the setting was moved to Washington, D.C. to suit American readers. Shirley Hazzard, also born in Sydney, wrote The Transit of Venus (1980) about two orphaned Australian sisters who emigrate to England in the 1950s.",
                        "生在悉尼郊区罗克代尔的克里斯蒂娜·斯特德，原本把《爱孩子的男人》（1940）写在这里，后来为了美国读者把背景改到了华盛顿。同样生在悉尼的雪莉·哈泽德，在《金星凌日》（1980）里写了一对父母双亡的澳大利亚姐妹，她们在 20 世纪 50 年代移居英国。")
    EXT["au-fitzroy"] = ("Henry Handel Richardson was born in Fitzroy. Her first novel, Maurice Guest (1908), is set in Leipzig, where she had gone to study music; The Getting of Wisdom (1910), set in 1890s Melbourne, draws on her years as a boarder at the Presbyterian Ladies' College.",
                         "亨利·汉德尔·理查森生在菲茨罗伊。她的第一部小说《莫里斯·格斯特》（1908）写在莱比锡，她曾去那里学音乐；《智慧的获得》（1910）写 19 世纪 90 年代的墨尔本，取材于她在长老会女子学院寄宿读书的那几年。")
    return books, places, [], {"au-sydney": ["man-who-loved-children", "transit-of-venus"], "au-fitzroy": ["maurice-guest", "getting-of-wisdom"]}

def eg():
    books = [BK("miramar", "Miramar", "米拉玛尔公寓", "ميرامار", "Naguib Mahfouz", "1967", "ar", False, ["Zohra", "Pension Miramar"]),
             BK("fountain-and-tomb", "Fountain and Tomb", "我们街区的故事", "حكايات حارتنا", "Naguib Mahfouz", "1975", "ar", False, ["Stories from Our Neighbourhood", "Hikayat Haratina"])]
    EXT["eg-alexandria"] = ("Naguib Mahfouz's Miramar (1967) is set in 1960s Alexandria, in a pension of that name kept by a Greek woman, its lodgers all drawn to the servant girl Zohra, who has left her village in Beheira.",
                            "纳吉布·马哈福兹的《米拉玛尔公寓》（1967）写的是 20 世纪 60 年代的亚历山大：一家由希腊女人经营的同名公寓里，房客们都围着女仆佐赫拉打转，她是从布海拉省的村子里出来的。")
    return books, [], [], {"eg-alexandria": ["miramar"], "eg-mahfouz-museum": ["fountain-and-tomb"]}

def tr():
    books = [BK("forty-rules-of-love", "The Forty Rules of Love", "爱的四十条法则", "Aşk", "Elif Shafak", "2009", "en", False, ["Aşk", "Sweet Blasphemy", "Shams of Tabriz", "Ella Rubinstein"]),
             BK("they-burn-the-thistles", "They Burn the Thistles", "焚烧蓟草", "İnce Memed II", "Yaşar Kemal", "1969", "tr", False, ["İnce Memed II", "Memed, My Hawk II"]),
             BK("cevdet-bey", "Cevdet Bey and His Sons", "杰夫代特先生和他的儿子们", "Cevdet Bey ve Oğulları", "Orhan Pamuk", "1982", "tr", False, ["Mr. Cevdet and His Sons", "Karanlık ve Işık"]),
             BK("white-castle", "The White Castle", "白色城堡", "Beyaz Kale", "Orhan Pamuk", "1985", "tr", False, ["Beyaz Kale", "Hoja"]),
             BK("season-in-hakkari", "A Season in Hakkari", "哈卡里的一季", "Hakkari'de Bir Mevsim", "Ferit Edgü", "1977", "tr", False, ["A Winter in Hakkari", "Hakkari'de Bir Mevsim", "O"], "费利特·埃德居", "Ferit Edgü")]
    places = [
        ORIG("tr-hakkari", "Hakkâri", "哈卡里",
             "Provincial town in the mountains of Turkey's far south-east. Ferit Edgü did his military service here as a teacher, and drew on those months for A Season in Hakkari (1977): a teacher sent away as a punishment to a village somewhere in the mountains, with no proper roads and no electricity. The pin is the town; the novel does not name the village",
             "土耳其东南角群山里的省会小城。费利特·埃德居服兵役时在这里当过教师，《哈卡里的一季》（1977）就取材于那段日子：一个受处分被调走的教师，来到山里某个既没有像样的路、也没有电的村子。图钉标在城里；小说没有说出村子的名字",
             ["season-in-hakkari"], W + "Hakk%C3%A2ri_(city) ; " + W + "A_Season_in_Hakkari ; https://tr.wikipedia.org/wiki/Ferit_Edg%C3%BC"),
    ]
    EXT["tr-topkapi"] = ("Pamuk's The White Castle (1985) is set in seventeenth-century Istanbul: a young Italian scholar, captured at sea, becomes the slave of Hoja, a man who looks just like him, and with astronomy and tales from Italy the two set out to entertain the young sultan and win his favour.",
                         "帕慕克的《白色城堡》（1985）写的是 17 世纪的伊斯坦布尔：一个在海上被俘的意大利青年学者，成了和他长得一模一样的霍加的奴隶，两人用天文学和意大利的故事取悦年轻的苏丹，想博得他的宠信。")
    EXT["tr-nisantasi"] = ("Pamuk's first novel, Cevdet Bey and His Sons (1982), follows three generations of a wealthy family living in Nişantaşı.",
                           "帕慕克的第一部小说《杰夫代特先生和他的儿子们》（1982）写的是住在尼尚塔石的一个富裕家族的三代人。")
    EXT["tr-mevlana"] = ("Elif Shafak's The Forty Rules of Love (2009) sets beside a present-day story the friendship of Rumi and the wandering dervish Shams of Tabriz, who turned the scholar into a mystic.",
                         "艾丽芙·沙法克的《爱的四十条法则》（2009）把一个当代故事和鲁米与云游苦行僧大不里士的沙姆斯的情谊并排来写：正是沙姆斯让这位学者成了神秘主义者。")
    return books, places, [], {"tr-mevlana": ["forty-rules-of-love"], "tr-gokcedam": ["they-burn-the-thistles"], "tr-nisantasi": ["cevdet-bey"], "tr-topkapi": ["white-castle"]}

def nz():
    books = [BK("bliss-mansfield", "Bliss", "幸福", None, "Katherine Mansfield", "1918", "en", True, ["Bliss and Other Stories", "Bertha Young"]),
             BK("tangi", "Tangi", "坦吉", None, "Witi Ihimaera", "1973", "en", False)]
    return books, [], [], {"nz-mansfield-house": ["bliss-mansfield"], "nz-waituhi": ["tangi"]}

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
    for code, fn in (("ch", ch), ("au", au), ("eg", eg), ("tr", tr), ("nz", nz)):
        if ONLY and code not in ONLY: continue
        b.init(APP, "", code, DATE)
        books, places, lines, attach = fn()
        BOOKS = b.data("books.js")
        ob, op, ol = ids(BOOKS), ids(b.data("places.js")), ids(b.data("lines.js"))
        nb, np_, nl = {x["id"] for x in books}, {x["id"] for x in places}, {x["id"] for x in lines}
        assert not nb & known and not np_ & op and not nl & ol, (code, nb & known, np_ & op, nl & ol)
        bids, pids = nb | known, np_ | op
        for l in lines: assert l["book_id"] in bids and all(p in pids for p in l["place_ids"]), l["id"]
        for p in places: assert all(i in bids for i in p["book_ids"]), p["id"]
        for pid, new in attach.items(): assert pid in op and all(i in bids for i in new), pid
        covered = {l["book_id"] for l in lines} | {i for p in places for i in p["book_ids"]} | {i for v in attach.values() for i in v}
        assert not nb - covered, (code, nb - covered)
        M = "12-01: novels, plays and poems found missing against the Swiss, Australian, Egyptian, Turkish and New Zealand lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201f.py)"
        if books: b.append(BOOKS, books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
