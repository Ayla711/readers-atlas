"""12-01: the novels, plays and poems found missing when the first 25 of the Irish, Greek and Austrian lists on
thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch1_1201.txt) were set
against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).

Ireland: Waiting for Godot, Molloy, Malone Dies, The Unnamable, Finnegans Wake, The Third Policeman, Uncle Silas,
         Carmilla, The Death of the Heart, The Lonely Passion of Judith Hearne (on the UK map, in Belfast).
Greece:  The Persians, Electra, Ajax (on the Turkish map, at Troy), Philoctetes, Works and Days.
Austria: The Death of Virgil (on the Italian map, at Brindisi), Woodcutters, Concrete.
Left out: Borstal Boy (a memoir), Selected Stories (no author given), Aesop's Fables (no place of its own), The
Sleepwalkers (Broch's trilogy has no real place that could be confirmed); and the philosophy, history and science.
When a book is added to a place the map already had, a sentence saying why is added to that place's note.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201b.json.

Usage: python3 -I add_gaps_1201b.py <app_dir> <coords.json> [country ...]"""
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
EXT = {}   # place id -> (sentence en, sentence zh) added to the end of its note

def ie():
    books = [BK("waiting-for-godot", "Waiting for Godot", "等待戈多", "En attendant Godot", "Samuel Beckett", "1953", "fr", False, ["En attendant Godot", "Vladimir", "Estragon", "Pozzo", "Lucky"]),
             BK("molloy", "Molloy", "莫洛伊", "Molloy", "Samuel Beckett", "1951", "fr", False, ["Jacques Moran"]),
             BK("malone-dies", "Malone Dies", "马龙之死", "Malone meurt", "Samuel Beckett", "1951", "fr", False, ["Malone meurt"]),
             BK("the-unnamable", "The Unnamable", "无法称呼的人", "L'Innommable", "Samuel Beckett", "1953", "fr", False, ["L'Innommable"]),
             BK("finnegans-wake", "Finnegans Wake", "芬尼根的守灵夜", None, "James Joyce", "1939", "en", True, ["HCE", "Anna Livia Plurabelle", "riverrun", "Earwicker"]),
             BK("third-policeman", "The Third Policeman", "第三个警察", None, "Flann O'Brien", "1967", "en", False, ["de Selby", "Sergeant Pluck", "Policeman MacCruiskeen"]),
             BK("uncle-silas", "Uncle Silas", "赛拉斯叔叔", None, "Sheridan Le Fanu", "1864", "en", True, ["Maud Ruthyn", "Bartram-Haugh"], "谢里登·勒法努", "Sheridan Le Fanu"),
             BK("carmilla", "Carmilla", "卡米拉", None, "Sheridan Le Fanu", "1872", "en", True, ["In a Glass Darkly", "Laura", "Styria"], "谢里登·勒法努", "Sheridan Le Fanu"),
             BK("death-of-the-heart", "The Death of the Heart", "心之死", None, "Elizabeth Bowen", "1938", "en", False, ["Portia Quayne", "Eddie"], "伊丽莎白·鲍恩", "Elizabeth Bowen")]
    places = [
        PIL("ie-mount-jerome", "Mount Jerome Cemetery, Harold's Cross", "都柏林哈罗德十字 · 芒特杰罗姆公墓",
            "Dublin's great Victorian cemetery. Sheridan Le Fanu, the master of the Irish Gothic, was buried here in 1873 with his wife's family. Uncle Silas (1864), which he set in Derbyshire, sends a young heiress to live with her sinister uncle; Carmilla (1872), from the collection In a Glass Darkly, is the vampire tale that came a quarter of a century before Dracula",
            "都柏林维多利亚时代的大公墓。爱尔兰哥特小说大师谢里登·勒法努 1873 年葬在这里，同他妻子的家人一起。《赛拉斯叔叔》（1864）的故事放在英格兰德比郡，一位年轻的女继承人被送去和阴森的叔叔同住；《卡米拉》（1872）收在《镜中幽暗》里，比《德古拉》早了四分之一个世纪的吸血鬼故事",
            ["uncle-silas", "carmilla"], W + "Sheridan_Le_Fanu ; " + W + "Mount_Jerome_Cemetery_and_Crematorium"),
        PIL("ie-farahy", "St Colman's Church, Farahy, County Cork", "科克郡法拉希 · 圣科尔曼教堂",
            "The small church at the gates of Bowen's Court, the family house where Elizabeth Bowen spent her childhood summers; she is buried in its churchyard. The Death of the Heart (1938), which she wrote in her house on Regent's Park, follows Portia, a sixteen-year-old orphan sent to live with her half-brother in London, through her first love",
            "鲍恩府大门边的小教堂。鲍恩府是伊丽莎白·鲍恩的家族宅邸，她童年的夏天都在这里度过，死后葬在这座教堂的墓园里。《心之死》（1938）是她在伦敦摄政公园边的家里写的，写十六岁的孤女波西娅被送到伦敦与同父异母的哥哥同住，和她的初恋",
            ["death-of-the-heart"], W + "Elizabeth_Bowen ; " + W + "The_Death_of_the_Heart"),
    ]
    EXT["ie-trinity"] = ("Samuel Beckett studied modern languages here from 1923 to 1927 and came back as a lecturer in 1930; the plays and novels he later wrote in French, Waiting for Godot and the trilogy of Molloy, Malone Dies and The Unnamable, are listed here.",
                         "塞缪尔·贝克特 1923 到 1927 年在这里读现代语言，1930 年回来当讲师；他后来用法语写的剧作和小说，《等待戈多》和《莫洛伊》《马龙之死》《无法称呼的人》三部曲，都挂在这里。")
    EXT["ie-howth-head"] = ("Finnegans Wake starts in the middle of a sentence and brings the river round 'back to Howth Castle and Environs', the initials of its dreaming hero.",
                            "《芬尼根的守灵夜》从半句话开始，让河水绕一圈“回到霍斯堡及其周边”，这几个词的首字母正是书中做梦的主人公的名字缩写。")
    EXT["ie-newman-house"] = ("His The Third Policeman, written in 1939–40 but published only after his death, is set in a rural parish where the police are more concerned with bicycles than with crime.",
                              "他的《第三个警察》写于 1939 至 1940 年，死后才出版，故事发生在一个乡村教区，那里的警察关心自行车远胜过关心罪案。")
    return books, places, [], {"ie-trinity": ["waiting-for-godot", "molloy", "malone-dies", "the-unnamable"], "ie-howth-head": ["finnegans-wake"], "ie-newman-house": ["third-policeman"]}

def uk():
    books = [BK("judith-hearne", "The Lonely Passion of Judith Hearne", "朱迪斯·赫恩的寂寞激情", None, "Brian Moore", "1955", "en", False, ["Judith Hearne"], "布赖恩·穆尔", "Brian Moore")]
    EXT["belfast"] = ("Brian Moore, born here, set The Lonely Passion of Judith Hearne in its lodging houses and churches: a lonely middle-aged woman's last hope of marriage.",
                      "生在这里的布赖恩·穆尔把《朱迪斯·赫恩的寂寞激情》放在这座城的出租公寓和教堂里：一个孤独的中年女人最后的婚姻指望。")
    return books, [], [], {"belfast": ["judith-hearne"]}

def gr():
    books = [BK("the-persians", "The Persians", "波斯人", "Πέρσαι", "Aeschylus", "472 BC", "grc", True, ["Persae", "Atossa", "Xerxes"]),
             BK("electra-sophocles", "Electra", "厄勒克特拉", "Ἠλέκτρα", "Sophocles", "c. 410 BC", "grc", True, ["Elektra", "Orestes", "Clytemnestra"]),
             BK("philoctetes", "Philoctetes", "菲罗克忒忒斯", "Φιλοκτήτης", "Sophocles", "409 BC", "grc", True, ["Neoptolemus"]),
             BK("works-and-days", "Works and Days", "工作与时日", "Ἔργα καὶ Ἡμέραι", "Hesiod", "c. 700 BC", "grc", True, ["Erga kai Hemerai", "Perses"], "赫西俄德", "Ἡσίοδος")]
    places = [
        ORIG("gr-salamis", "Salamis and its strait", "萨拉米斯岛与海峡",
             "The island off the Attic coast and the narrow water between it and the mainland, where the Greek fleet broke the navy of Xerxes in 480 BC. Aeschylus' The Persians, staged in Athens in 472 BC and the oldest play that survives, is set at the Persian court in Susa, where the news of this defeat arrives",
             "阿提卡海岸外的岛屿，和它与大陆之间狭窄的海峡：公元前 480 年，希腊舰队在这里击溃了薛西斯的海军。埃斯库罗斯的《波斯人》公元前 472 年在雅典上演，是现存最古老的剧本，故事放在波斯都城苏萨的宫廷，这场惨败的消息传到了那里",
             ["the-persians"], W + "The_Persians ; " + W + "Salamis_Island"),
        ORIG("gr-lemnos", "Lemnos", "利姆诺斯岛",
             "The island in the northern Aegean where, in the legend, the Greeks sailing to Troy left Philoctetes behind with his festering wound. In Sophocles' Philoctetes, Odysseus and the young Neoptolemus come back to the island years later to bring him and his bow to Troy, without which the war cannot be won",
             "爱琴海北部的岛屿。传说希腊人驶往特洛伊时，把伤口溃烂的菲罗克忒忒斯丢在了这里。索福克勒斯的《菲罗克忒忒斯》里，奥德修斯和年轻的涅俄普托勒摩斯多年后回到岛上，要把他和他的弓带去特洛伊：没有这张弓，战争赢不了",
             ["philoctetes"], W + "Philoctetes_(Sophocles_play) ; " + W + "Lemnos"),
        PIL("gr-ascra", "Ascra, Mount Helicon", "赫利孔山 · 阿斯克拉",
            "The village on the slopes of Mount Helicon in Boeotia, above the Valley of the Muses, best known as the home of Hesiod. In Works and Days, a poem of about 700 BC, he tells his brother Perses to stop quarrelling over their inheritance and work the land, and sets out the farmer's year",
            "玻俄提亚赫利孔山坡上的村子，在缪斯谷之上，最出名的是作为赫西俄德的家乡。约公元前 700 年的长诗《工作与时日》里，他劝弟弟佩耳塞斯别再为遗产争吵，好好种地，还讲了农夫一年的时令",
            ["works-and-days"], W + "Ascra ; " + W + "Works_and_Days"),
    ]
    EXT["gr-mycenae"] = ("Sophocles' Electra is played before the palace here: Electra mourns her murdered father until her brother Orestes comes home in secret to avenge him.",
                         "索福克勒斯的《厄勒克特拉》就在这里的王宫前上演：厄勒克特拉哀悼被杀的父亲，直到弟弟俄瑞斯忒斯秘密归来为父报仇。")
    return books, places, [], {"gr-mycenae": ["electra-sophocles"]}

def tr():
    EXT["tr-troy"] = ("Sophocles' Ajax is set in the Greek camp before the city, after Achilles' armour has been given to Odysseus instead of to Ajax.",
                      "索福克勒斯的《埃阿斯》发生在城外的希腊营地：阿喀琉斯的铠甲判给了奥德修斯，而没有给埃阿斯。")
    books = [BK("ajax-sophocles", "Ajax", "埃阿斯", "Αἴας", "Sophocles", "c. 440 BC", "grc", True, ["Aias", "Tecmessa"])]
    return books, [], [], {"tr-troy": ["ajax-sophocles"]}

def it():
    books = [BK("death-of-virgil", "The Death of Virgil", "维吉尔之死", "Der Tod des Vergil", "Hermann Broch", "1945", "de", False, ["Der Tod des Vergil"], "赫尔曼·布洛赫", "Hermann Broch")]
    places = [
        ORIG("it-brindisi", "Brindisi", "布林迪西",
             "Brundisium, the Roman port on the heel of Italy, where Virgil died in 19 BC on his way home from Greece in the company of Augustus. Hermann Broch's The Death of Virgil imagines the poet's last hours here: he wants to burn the unfinished Aeneid, and the emperor will not let him",
             "布林迪西即古罗马的布伦迪西乌姆港，在意大利的“靴跟”上。公元前 19 年，维吉尔随奥古斯都从希腊回来，死在这里。赫尔曼·布洛赫的《维吉尔之死》想象诗人在这里的最后几个小时：他要烧掉没写完的《埃涅阿斯纪》，皇帝不许",
             ["death-of-virgil"], W + "The_Death_of_Virgil ; " + W + "Brindisi"),
    ]
    return books, places, [], {}

def at():
    books = [BK("at-holzfaellen", "Woodcutters", "伐木", "Holzfällen", "Thomas Bernhard", "1984", "de", False, ["Holzfällen", "Auersberger", "Jeannie Billroth"]),
             BK("at-beton", "Concrete", "水泥", "Beton", "Thomas Bernhard", "1982", "de", False, ["Beton", "Rudolf"])]
    return books, [], [], {"at-ohlsdorf": ["at-holzfaellen", "at-beton"]}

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
    for code, fn in (("ie", ie), ("uk", uk), ("gr", gr), ("tr", tr), ("it", it), ("at", at)):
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
        M = "12-01: novels, plays and poems found missing against the Irish, Greek and Austrian lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201b.py)"
        if books: b.append(b.data("books.js"), books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
