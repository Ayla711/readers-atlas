"""12-01: the novels, plays and poems found missing when the first 25 of the Romanian, Estonian, Uruguayan and Latvian
lists on thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch4_1201.txt)
were set against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).

Romania:  Forest of the Hanged (the Ghimeș-Palanca Pass), At Medeleni (Medeleni), Rakes of the Old Court (Curtea Veche,
          Bucharest); Solenoid, Blinding and Darkening (Bucharest).
Estonia:  Professor Martens' Departure (Pärnu); The Cavemen Chronicle and The Saviour of Lasnamäe (Tallinn).
Uruguay:  The Ship of Fools, set in Deià, Mallorca (on Spain's map).
Not added, because no real place in them could be confirmed here: The Uprising, The Disheveled Maidens, A Bach Concert,
The Hidden Way, Ancuța's Inn, Under the Sign of the Crab, The Golden Bough, The Jderi Brothers, Bear's Eye, Pagini
bizare; Walker on Water, Border State; Past Caring, Time Without Keys, The Naked Woman, Pink Slime; Each Day Catches
Fire, Flesh-Coloured Dominoes, Soviet Milk. Barefoot (Stancu's autobiographical novel; he was born in Salcia, Teleorman)
waits for a photo of Salcia: Commons has none. Rhinoceros: Ionesco wrote in French and counts as French, and its town is
unnamed. Not novels, plays or poems: On the Heights of Despair, The Temptation to Exist, Sebastian's Journal, the Memory
of Fire trilogy, Mirrors, Soccer in Sun and Shadow.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201k.json.

Usage: python3 -I add_gaps_1201k.py <app_dir> <coords.json> [country ...]"""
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
SRC = {}

def ro():
    books = [BK("padurea-spanzuratilor", "Forest of the Hanged", "绞刑森林", "Pădurea spânzuraților", "Liviu Rebreanu", "1922", "ro", True, ["Pădurea spânzuraților", "Apostol Bologa"]),
             BK("solenoid-cartarescu", "Solenoid", "螺线管", "Solenoid", "Mircea Cărtărescu", "2015", "ro", False),
             BK("orbitor", "Blinding", "炫目", "Orbitor", "Mircea Cărtărescu", "1996", "ro", False, ["Orbitor", "Aripa stângă", "Corpul", "Aripa dreaptă"]),
             BK("intunecare", "Darkening", "昏暗", "Întunecare", "Cezar Petrescu", "1927", "ro", False, ["Întunecare"], "切扎尔·彼得雷斯库", "Cezar Petrescu"),
             BK("la-medeleni", "At Medeleni", "在梅德莱尼", "La Medeleni", "Ionel Teodoreanu", "1925", "ro", True, ["La Medeleni", "Olguța"], "约内尔·特奥多雷亚努", "Ionel Teodoreanu"),
             BK("craii-de-curtea-veche", "Rakes of the Old Court", "老宫廷的浪子", "Craii de Curtea-Veche", "Mateiu Caragiale", "1929", "ro", True, ["Craii de Curtea-Veche", "Gallants of the Old Court"], "马特伊·卡拉迦列", "Mateiu Caragiale")]
    places = [
        ORIG("ro-ghimes", "Ghimeș-Palanca Pass", "格希梅什-帕兰卡山口",
             "Pass in the Eastern Carpathians between Transylvania and Moldavia, on the front of the First World War. In May 1917 Emil Rebreanu, a Romanian officer in the Austro-Hungarian army, tried to cross the lines near Ghimeș to the Romanian side and was hanged for desertion; a monument to him was unveiled in 2012 near the place where the hanging is thought to have happened. His brother Liviu dedicated Forest of the Hanged (1922) to his memory: its hero, Lieutenant Apostol Bologa, sent to the Romanian front in the Eastern Carpathians, comes to think of nothing but desertion. The pin is the pass",
             "东喀尔巴阡山里的山口，在特兰西瓦尼亚和摩尔多瓦之间，一战时前线经过这里。1917 年 5 月，奥匈军队里的罗马尼亚族军官埃米尔·雷布雷亚努想在格希梅什附近越过战线投奔罗马尼亚一方，以逃兵罪被绞死；2012 年，人们在据信是行刑地点的附近为他立了纪念碑。他的哥哥利维乌把《绞刑森林》（1922）献给他：书中主人公阿波斯托尔·博洛加中尉被派到东喀尔巴阡山的罗马尼亚前线，满脑子只剩下开小差这一个念头。图钉标在山口",
             ["padurea-spanzuratilor"], W + "Ghime%C8%99-Palanca_Pass ; " + W + "Forest_of_the_Hanged_(novel) ; " + W + "Emil_Rebreanu"),
        ORIG("ro-medeleni", "Medeleni, Iași County", "梅德莱尼，雅西县",
             "Small village in the commune of Golăiești, in Iași County, in the historical region of Moldavia. Ionel Teodoreanu set his trilogy At Medeleni here (The Fickle Border, 1925; Roads, 1926; Between the Winds, 1927), an idealised childhood and adolescence in a patriarchal country house; the critic Garabet Ibrăileanu thought its heroine Olguța the most striking of its characters. The pin is the village",
             "雅西县戈勒耶什蒂乡的一个小村子，在历史上的摩尔多瓦地区。约内尔·特奥多雷亚努的三部曲《在梅德莱尼》（《易变的边界》1925、《道路》1926、《风间》1927）就发生在这里，写一个宗法式乡间宅院里被理想化了的童年和少年；评论家加拉贝特·伊布勒伊莱亚努认为女主人公奥尔古察是书中最出彩的人物。图钉标在村里",
             ["la-medeleni"], W + "La_Medeleni ; https://ro.wikipedia.org/wiki/Medeleni,_Ia%C8%99i"),
        ORIG("ro-curtea-veche", "Curtea Veche (the Old Princely Court), Bucharest", "老王宫，布加勒斯特",
             "The first princely court of Bucharest, in the old centre: a residence from the time of Vlad III Dracula (1459), rebuilt by later princes and given up after the fire of 1718; the ruins and the church of the Annunciation (1559) remain, and the site is now a museum. The court and its neighbourhood inspired Mateiu Caragiale's Rakes of the Old Court (1929), which took him more than twenty years: a decaying, Levantine Bucharest whose gallants move between refined salons and the city's brothels, until the First World War changes everything. The pin is the court",
             "布加勒斯特老城里的第一座王宫：一座始于弗拉德三世（德古拉）时代（1459）的宅邸，后来的大公们一再重建，1718 年大火后废弃；如今留下遗址和天使报喜教堂（1559），辟为博物馆。马特伊·卡拉迦列的《老宫廷的浪子》（1929）就是受这座宫廷和它周围街区的启发写成的，他前后写了二十多年：一个日渐颓败、带着黎凡特气息的布加勒斯特，几个浪荡子在精致的沙龙和城里的妓院之间往来，直到一战改变了一切。图钉标在王宫",
             ["craii-de-curtea-veche"], W + "Curtea_Veche ; " + W + "Craii_de_Curtea-Veche ; https://ro.wikipedia.org/wiki/Curtea_Veche"),
    ]
    EXT["ro-bucharest"] = ("Cărtărescu's trilogy Blinding (Orbitor, 1996–2007) moves between a house in Floreasca and the flat on Ștefan cel Mare; the narrator of his Solenoid (2015), a Bucharest schoolteacher, lives in a boat-shaped house on Maica Domnului street. Cezar Petrescu's war novel Darkening (Întunecare, 1927–28) builds a myth of the city out of the restless society life of Bucharest.",
                           "克尔特雷斯库的三部曲《炫目》（1996—2007）在弗洛雷亚斯卡的一座房子和斯特凡大公大街的公寓之间来回；他的《螺线管》（2015）的叙述者是布加勒斯特的一个小学老师，住在圣母街一座船形的房子里。切扎尔·彼得雷斯库的战争小说《昏暗》（1927—1928）从布加勒斯特躁动的社交生活里造出了这座城市的神话。")
    SRC["ro-bucharest"] = W + "Solenoid_(novel) ; https://ro.wikipedia.org/wiki/Orbitor_(roman) ; https://ro.wikipedia.org/wiki/%C3%8Entunecare_(roman)"
    return books, places, [], {"ro-bucharest": ["orbitor", "solenoid-cartarescu", "intunecare"]}

def ee():
    books = [BK("professor-martensi-arasoit", "Professor Martens' Departure", "马滕斯教授的离去", "Professor Martensi ärasõit", "Jaan Kross", "1984", "et", False, ["Professor Martensi ärasõit"]),
             BK("kooparahvas", "The Cavemen Chronicle", "洞穴人纪事", "Kooparahvas läheb ajalukku", "Mihkel Mutt", "2012", "et", False, ["Kooparahvas läheb ajalukku"], "米赫克尔·穆特", "Mihkel Mutt"),
             BK("lasnamae-lunastaja", "The Saviour of Lasnamäe", "拉斯纳梅的救赎者", "Lasnamäe lunastaja", "Mari Saat", "2008", "et", False, ["Lasnamäe lunastaja"], "马里·萨特", "Mari Saat")]
    places = [
        ORIG("ee-parnu", "Pärnu", "派尔努",
             "Town on Pärnu Bay in south-west Estonia, where the jurist Friedrich Fromhold Martens, an authority on international law, was born in 1845. Jaan Kross's Professor Martens' Departure (1984) follows him on a train journey from his home town towards St Petersburg; all its action takes place in Estonia, between Pärnu and Valga, where the novel's Martens dies at the station, as the real one did. The pin is the town",
             "爱沙尼亚西南部派尔努湾边的城市，国际法学家弗里德里希·弗罗姆霍尔德·马滕斯 1845 年生在这里。扬·克罗斯的《马滕斯教授的离去》（1984）跟着他坐火车从家乡出发去圣彼得堡；整部小说都发生在爱沙尼亚境内，在派尔努和瓦尔加之间，小说里的马滕斯和真实的他一样，死在瓦尔加的车站。图钉标在城里",
             ["professor-martensi-arasoit"], W + "Professor_Martens%27_Departure ; " + W + "P%C3%A4rnu"),
    ]
    EXT["ee-tallinn"] = ("The Cave, the underground bar in Tallinn where the writers, musicians and scholars of Mihkel Mutt's The Cavemen Chronicle (2012) drink and argue over several decades, is based on a real one, the KuKu Club; Mari Saat's novel The Saviour of Lasnamäe (2008) is named after Lasnamäe, the city's Soviet-built housing district.",
                         "米赫克尔·穆特的《洞穴人纪事》（2012）里，一群作家、音乐家和学者几十年间在塔林一家叫“洞穴”的地下酒吧喝酒争论，原型是真实的库库俱乐部；马里·萨特的小说《拉斯纳梅的救赎者》（2008）以塔林苏联时代建起的住宅区拉斯纳梅为名。")
    SRC["ee-tallinn"] = W + "The_Cavemen_Chronicle ; " + W + "Mari_Saat ; " + W + "Lasnam%C3%A4e"
    return books, places, [], {"ee-tallinn": ["kooparahvas", "lasnamae-lunastaja"]}

def es():
    books = [BK("la-nave-de-los-locos", "The Ship of Fools", "愚人船", "La nave de los locos", "Cristina Peri Rossi", "1984", "es", False, ["La nave de los locos"], "克里斯蒂娜·佩里·罗西", "Cristina Peri Rossi")]
    places = [
        ORIG("es-deia", "Deià, Mallorca", "德亚，马略卡岛",
             "Village in the Serra de Tramuntana on the north coast of Mallorca, known for the writers and musicians who settled there; Robert Graves lived here until his death. It is the unnamed setting of The Ship of Fools (1984), generally held to be the most important work of the Uruguayan writer Cristina Peri Rossi, who has lived in Barcelona since she left Uruguay in 1972 under the dictatorship. The pin is the village",
             "马略卡岛北岸特拉蒙塔纳山里的村子，以在这里落脚的作家和音乐家闻名，罗伯特·格雷夫斯在这里一直住到去世。乌拉圭作家克里斯蒂娜·佩里·罗西的《愚人船》（1984）一般被认为是她最重要的作品，书中没有点名的那个地方就是这里；她 1972 年在军政府统治下离开乌拉圭，此后一直住在巴塞罗那。图钉标在村里",
             ["la-nave-de-los-locos"], W + "Dei%C3%A0 ; " + W + "Cristina_Peri_Rossi"),
    ]
    return books, places, [], {}

def extend(path, pid, en, zh):
    """add sentences to an existing place's note (en and zh), before its closing "The pin is ..." when it has one;
    their sources go on the end of fact_source"""
    out, hit = [], False
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.lstrip().startswith('{ id: "%s",' % pid):
            hit = True
            m = re.search(r'note_en: "((?:[^"\\]|\\.)*)"', line); assert m, pid
            t = m.group(1); k = t.rfind(". The pin is ")
            new = (t[:k + 1] + " " + en + " " + t[k + 2:]) if k >= 0 else (t + (" " if t.endswith(".") else ". ") + (en if t.endswith(".") else en.rstrip(".")))
            line = line[:m.start(1)] + new + line[m.end(1):]
            m = re.search(r'note: "((?:[^"\\]|\\.)*)"', line); assert m, pid
            t = m.group(1); k = t.rfind("。图钉")
            new = (t[:k + 1] + zh + t[k + 1:]) if k >= 0 else (t + ("" if t.endswith("。") else "。") + (zh if t.endswith("。") else zh.rstrip("。")))
            line = line[:m.start(1)] + new + line[m.end(1):]
            m = re.search(r'fact_source: "((?:[^"\\]|\\.)*)"', line)
            if m and pid in SRC and SRC[pid] not in m.group(1): line = line[:m.end(1)] + " ; " + SRC[pid] + line[m.end(1):]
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
    for code, fn in (("ro", ro), ("ee", ee), ("es", es)):
        if ONLY and code not in ONLY: continue
        b.init(APP, "", code, DATE)
        books, places, lines, attach = fn()
        BOOKS = b.data("books.js")
        ob, op, ol = ids(BOOKS), ids(b.data("places.js")), ids(b.data("lines.js"))
        nb, np_, nl = {x["id"] for x in books}, {x["id"] for x in places}, {x["id"] for x in lines}
        assert not nb & known and not np_ & op and not nl & ol, (code, nb & known, np_ & op, nl & ol)
        bids, pids = nb | known, np_ | op
        for p in places: assert all(i in bids for i in p["book_ids"]), p["id"]
        for pid, new in attach.items(): assert pid in op and all(i in bids for i in new), pid
        covered = {i for p in places for i in p["book_ids"]} | {i for v in attach.values() for i in v}
        assert not nb - covered, (code, nb - covered)
        M = "12-01: novels, plays and poems found missing against the Romanian, Estonian, Uruguayan and Latvian lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201k.py)"
        if books: b.append(BOOKS, books, M)
        if places: b.append(b.data("places.js"), places, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", sum(len(v) for v in attach.values()), "attached")
