"""12-01: the novels, plays and poems found missing when the first 25 of the Icelandic, Croatian, Algerian, Moroccan, Lithuanian and
Belarusian lists on thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch4_1201.txt) were set
against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).

Iceland:  The Fish Can Sing and Silence of the Grave (Reykjavík), Laxdæla saga (Búðardalur and Laxárdalur), the Prose
          Edda (Reykholt), Ships of the Sky (Skriðuklaustur, in Gunnarsson's valley).
Croatia:  Croatian Tales of Long Ago (Ogulin, where Brlić-Mažuranić was born); Leica Format, Trieste (Sonnenschein),
          Belladonna and EEG (Rijeka, Drndić's city). Jergović's Kin and The Walnut Mansion are kept at Sarajevo, his
          city, and Ugrešić's The Ministry of Pain and Fox at Amsterdam, where she lived from 1996.
Algeria:  The Meursault Investigation, kept with The Stranger, which it retells, at Belcourt.
Not added, because no real place in them could be confirmed here: Iceland's Bell, Heaven and Hell, Strange Shores, World
Light, The Silence of the Sea, The Darkness, Angels of the Universe, The Blue Fox, Salka Valka, Miss Iceland, Magma,
Quake, A Fist or a Heart, Woman at 1000 Degrees, Cold Moons, Moonstone; The Return of Philip Latinowicz, As If I Am Not
There, April Fool's Day; Morituri, The Century of Locusts, Children of the New World, Wind from the South, The Ace,
Les 1001 années de la nostalgie; The Sand Child, The Game of Forgetting, Winter Wind, The Woman and the Rose, The
Theocrat, The Days of Ashes, The Other Americans; The Yeshiva; Childe Harold of Dysna, Alindarka's Children. The Swallows
of Kabul is set in Afghanistan, which has no map yet. Nuptials is Camus's (counted French) and essays. The Sagas of Icelanders is an anthology (its sagas are on the map one by one). Not novels, plays
or poems: Thank You for Not Reading, How We Survived Communism and Even Laughed, The Wretched of the Earth, The Travels of
Ibn Battutah, Shadows on the Tundra, Those Whom I Would Like to Meet Again, Secondhand Time, Zinky Boys, Out of the Fire.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201l.json.

Usage: python3 -I add_gaps_1201l.py <app_dir> <coords.json> [country ...]"""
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
def PIL(pid, name, zh, en, zhn, ids, src): return b.PIL(pid, name, zh, *C(pid), en, zhn, ids, fact_source=src)

def is_():
    books = [BK("brekkukotsannall", "The Fish Can Sing", "鱼儿会唱歌", "Brekkukotsannáll", "Halldór Laxness", "1957", "is", False, ["Brekkukotsannáll", "Álfgrímur"]),
             BK("grafarthogn", "Silence of the Grave", "墓地的寂静", "Grafarþögn", "Arnaldur Indriðason", "2001", "is", False, ["Grafarþögn", "Erlendur"]),
             BK("laxdaela-saga", "Laxdæla saga", "拉克斯谷人萨迦", "Laxdæla saga", "Anonymous", "13th century", "is", True, ["The Saga of the People of Laxárdalur", "Guðrún Ósvífursdóttir"]),
             BK("prose-edda", "The Prose Edda", "散文埃达", "Snorra Edda", "Snorri Sturluson", "c. 1220", "is", True, ["Snorra Edda", "Younger Edda", "Gylfaginning"]),
             BK("skibe-paa-himlen", "Ships of the Sky", "天空之舟", "Skibe paa Himlen", "Gunnar Gunnarsson", "1925", "da", False, ["Skibe paa Himlen", "The Church on the Mountain"])]
    places = [
        ORIG("is-reykjavik", "Reykjavík", "雷克雅未克",
             "Iceland's capital, on the southern shore of Faxaflói bay. Halldór Laxness's The Fish Can Sing (1957) is set at the start of the twentieth century at Brekkukot, a cottage in the growing town, among the misfits gathered round the orphan Álfgrímur's adoptive grandparents; in Arnaldur Indriðason's Silence of the Grave (2001) human bones turn up on a building site in Grafarholt, on the city's edge, and lead Detective Erlendur back to secrets seventy years old. The pin is the city",
             "冰岛首都，在法赫萨湾南岸。哈尔多尔·拉克斯内斯的《鱼儿会唱歌》（1957）发生在二十世纪初这座正在长大的小城里，在一座叫布雷克科特的小屋，孤儿阿尔夫格里姆的养祖父母身边聚着一群怪人；阿纳尔德·因德里达松的《墓地的寂静》（2001）里，城边格拉法霍尔特的一处工地挖出了人骨，把探长埃伦迪尔引向七十年前的秘密。图钉标在城里",
             ["brekkukotsannall", "grafarthogn"], W + "The_Fish_Can_Sing ; " + W + "Silence_of_the_Grave ; " + W + "Reykjav%C3%ADk"),
        ORIG("is-budardalur", "Búðardalur and Laxárdalur", "布达达吕尔与拉克斯谷",
             "Village on Hvammsfjörður in the west of Iceland, at the mouth of the valley of Laxárdalur. Laxdæla saga, written in the thirteenth century, mentions the settlement and is largely set in the valley around it: it tells of the people of Laxárdalur between the ninth and eleventh centuries, from Unnr the Deep-Minded, who sailed by way of Scotland, Orkney and the Faroes to claim land around Breiðafjörður, onwards. The pin is the village",
             "冰岛西部赫瓦姆斯峡湾边的村子，在拉克斯谷谷口。十三世纪写成的《拉克斯谷人萨迦》提到过这个地方，故事大半就发生在它周围的山谷里：讲九到十一世纪拉克斯谷人的事，从“深思的”乌恩说起——她途经苏格兰、奥克尼和法罗群岛航行而来，在布雷扎峡湾一带占地定居。图钉标在村里",
             ["laxdaela-saga"], W + "Laxd%C3%A6la_saga ; " + W + "B%C3%BA%C3%B0ardalur"),
    ]
    EXT["is-reykholt"] = ("The Prose Edda (c. 1220), a handbook of poetry and myth written in prose with quotations from eddic poems, is generally held to have been written or at least compiled by Snorri.",
                          "《散文埃达》（约 1220）是一部以散文写成、引了许多埃达诗的诗学与神话手册，一般认为是斯诺里写成或至少是他编定的。")
    SRC["is-reykholt"] = W + "Prose_Edda"
    EXT["is-skriduklaustur"] = ("Gunnarsson was born in Fljótsdalur, the valley of Skriðuklaustur, and grew up in poverty at Valþjófsstaður here and at Ljótsstaðir in Vopnafjörður; Ships of the Sky (1925) is a volume of The Church on the Mountain (1923–28), his autobiographical novel.",
                                "贡纳松生在斯克里杜克劳斯图尔所在的弗廖茨谷，在谷里的瓦尔肖夫斯塔济尔和沃普纳峡湾的廖茨塔济尔度过了贫寒的童年；《天空之舟》（1925）是他的自传体小说《山上的教堂》（1923—1928）中的一卷。")
    SRC["is-skriduklaustur"] = W + "Gunnar_Gunnarsson"
    return books, places, [], {"is-reykholt": ["prose-edda"], "is-skriduklaustur": ["skibe-paa-himlen"]}

def hr():
    books = [BK("price-iz-davnine", "Croatian Tales of Long Ago", "克罗地亚古代故事", "Priče iz davnine", "Ivana Brlić-Mažuranić", "1916", "hr", True, ["Priče iz davnine"], "伊万娜·布尔利奇-马茹拉尼奇", "Ivana Brlić-Mažuranić"),
             BK("leica-format", "Leica Format", "徕卡格式", "Leica format", "Daša Drndić", "2003", "hr", False, [], "达沙·德恩迪奇", "Daša Drndić"),
             BK("sonnenschein", "Trieste", "的里雅斯特", "Sonnenschein", "Daša Drndić", "2007", "hr", False, ["Sonnenschein"], "达沙·德恩迪奇", "Daša Drndić"),
             BK("belladonna-drndic", "Belladonna", "颠茄", "Belladonna", "Daša Drndić", "2012", "hr", False, [], "达沙·德恩迪奇", "Daša Drndić"),
             BK("eeg-drndic", "EEG", "脑电图", "EEG", "Daša Drndić", "2016", "hr", False, [], "达沙·德恩迪奇", "Daša Drndić")]
    places = [
        PIL("hr-ogulin", "Ogulin (Ivana Brlić-Mažuranić's birthplace)", "奥古林（伊万娜·布尔利奇-马茹拉尼奇出生地）",
            "Town in central Croatia, in Karlovac County, with the Frankopan castle (1493–1500) above the gorge of the Dobra and the mountain of Klek nearby. Ivana Brlić-Mažuranić, praised as the best Croatian writer for children, was born here in 1874; her Croatian Tales of Long Ago (1916) is among her most popular books today, and the museum in the castle has a memorial room to her. The pin is the town",
            "克罗地亚中部卡尔洛瓦茨县的小城，多布拉河峡谷上有弗兰科潘家族的城堡（1493—1500），附近是克莱克山。被誉为克罗地亚最好的儿童文学作家的伊万娜·布尔利奇-马茹拉尼奇 1874 年生在这里；她的《克罗地亚古代故事》（1916）至今仍是她最受欢迎的书之一，城堡里的博物馆有她的纪念室。图钉标在城里",
            ["price-iz-davnine"], W + "Ivana_Brli%C4%87-Ma%C5%BEurani%C4%87 ; " + W + "Ogulin"),
        PIL("hr-rijeka", "Rijeka (Daša Drndić)", "里耶卡（达沙·德恩迪奇）",
            "Port city on the Kvarner Gulf. Daša Drndić, born in Zagreb, moved here from Belgrade in the early 1990s, took her doctorate at the University of Rijeka and later taught there, and died here in 2018. Here are kept her novels Leica Format (2003); Sonnenschein (2007), translated into English as Trieste and best known by that name; Belladonna (2012); and her last book, EEG (2016), whose English translation won the Best Translated Book Award in 2020. The pin is the city",
            "克瓦内尔湾边的港口城市。生于萨格勒布的达沙·德恩迪奇九十年代初从贝尔格莱德搬到这里，在里耶卡大学拿到博士学位，后来在那里任教，2018 年在这里去世。地图把她的几部小说放在这里：《徕卡格式》（2003）、《阳光》（2007，英译本题为《的里雅斯特》，也以这个名字最为人知）、《颠茄》（2012），以及她的最后一本书《脑电图》（2016），其英译本获得 2020 年最佳翻译图书奖。图钉标在城里",
            ["leica-format", "sonnenschein", "belladonna-drndic", "eeg-drndic"], W + "Da%C5%A1a_Drndi%C4%87"),
    ]
    return books, places, [], {}

def ba():
    books = [BK("rod-jergovic", "Kin", "亲族", "Rod", "Miljenko Jergović", "2013", "hr", False, ["Rod"], "米连科·耶尔戈维奇", "Miljenko Jergović"),
             BK("dvori-od-oraha", "The Walnut Mansion", "胡桃宅", "Dvori od oraha", "Miljenko Jergović", "2003", "hr", False, ["Dvori od oraha"], "米连科·耶尔戈维奇", "Miljenko Jergović")]
    EXT["ba-sarajevo"] = ("Miljenko Jergović was born here in 1966 to Croatian parents, spent half his life here, and lived through the first year of the siege before he moved to Zagreb in 1993; here are kept his novels The Walnut Mansion (2003) and Kin (2013), whose English translation won a prize for prose translation in 2023.",
                          "米连科·耶尔戈维奇 1966 年生在这里一个克罗地亚族家庭，一半人生在这里度过，经历了围城的第一年，1993 年才搬去萨格勒布；地图把他的小说《胡桃宅》（2003）和《亲族》（2013）放在这里，《亲族》的英译本 2023 年获得了一个散文翻译奖。")
    SRC["ba-sarajevo"] = W + "Miljenko_Jergovi%C4%87"
    return books, [], [], {"ba-sarajevo": ["dvori-od-oraha", "rod-jergovic"]}

def dz():
    books = [BK("meursault-contre-enquete", "The Meursault Investigation", "默尔索案调查", "Meursault, contre-enquête", "Kamel Daoud", "2013", "fr", False, ["Meursault, contre-enquête", "Musa", "Harun"], "卡迈勒·达乌德", "Kamel Daoud")]
    EXT["dz-belcourt"] = ("Kamel Daoud's first novel, The Meursault Investigation (2013), retells The Stranger from the side of the murdered man's brother, Harun, and gives Camus's nameless Arab a name, Musa.",
                          "卡迈勒·达乌德的第一部小说《默尔索案调查》（2013）从被杀者的弟弟哈伦的角度重讲《局外人》的故事，给加缪笔下那个无名的阿拉伯人起了名字：穆萨。")
    SRC["dz-belcourt"] = W + "The_Meursault_Investigation"
    return books, [], [], {"dz-belcourt": ["meursault-contre-enquete"]}

def nl():
    books = [BK("ministarstvo-boli", "The Ministry of Pain", "痛苦部", "Ministarstvo boli", "Dubravka Ugrešić", "2004", "hr", False, ["Ministarstvo boli"]),
             BK("lisica-ugresic", "Fox", "狐狸", "Lisica", "Dubravka Ugrešić", "2017", "hr", False, ["Lisica"])]
    EXT["nl-amsterdam"] = ("Dubravka Ugrešić, who left Croatia in 1993, lived in Amsterdam from 1996; her later novels The Ministry of Pain (2004) and Fox (2017) were written here.",
                           "1993 年离开克罗地亚的杜布拉夫卡·乌格雷西奇从 1996 年起住在阿姆斯特丹；她后期的小说《痛苦部》（2004）和《狐狸》（2017）都写于这里。")
    SRC["nl-amsterdam"] = W + "Dubravka_Ugre%C5%A1i%C4%87"
    return books, [], [], {"nl-amsterdam": ["ministarstvo-boli", "lisica-ugresic"]}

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
    for code, fn in (("is", is_), ("hr", hr), ("ba", ba), ("nl", nl), ("dz", dz)):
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
        M = "12-01: novels, plays and poems found missing against the Icelandic, Croatian, Algerian, Moroccan, Lithuanian and Belarusian lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201l.py)"
        if books: b.append(BOOKS, books, M)
        if places: b.append(b.data("places.js"), places, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", sum(len(v) for v in attach.values()), "attached")
