"""12-01: the novels, plays and poems found missing when the first 25 of the Norwegian, Swedish and Danish lists on
thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch2_1201.txt) were set
against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).

Norway:  The Master Builder, The Birds, Septology.
Sweden:  Barabbas, The Dwarf, Ronia the Robber's Daughter, Karlson on the Roof, The Brothers Lionheart, The Emperor of
         Portugallia, The Löwensköld Ring, The Road to Klockrike, The Serious Game.
Denmark: Seven Gothic Tales, Anecdotes of Destiny, The Emperor's New Clothes, The Wild Swans.
Not added, because no real place in them, or none tied to the writer, could be confirmed here: Giants in the Earth
(Dakota; Rølvaag's birthplace not confirmed in the sources read), The Days of His Grace, The Long Ships, Kallocain,
A Burnt Child, The Long Journey, The Employees, The Good Hope, The Dangerous Age; and the non-fiction (Farthest North,
The South Pole, On Overgrown Paths, The Bookseller of Kabul, An American Dilemma, The Concept of Anxiety, How the
Other Half Lives, The Battle with the Slum). Andersen's Fairy Tales and Stories is on the map tale by tale.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201d.json.

Usage: python3 -I add_gaps_1201d.py <app_dir> <coords.json> [country ...]"""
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

def no():
    books = [BK("master-builder", "The Master Builder", "建筑大师", "Bygmester Solness", "Henrik Ibsen", "1892", "no", True, ["Bygmester Solness", "Halvard Solness", "Hilde Wangel"]),
             BK("the-birds-vesaas", "The Birds", "鸟", "Fuglane", "Tarjei Vesaas", "1957", "no", False, ["Fuglane", "Mattis"]),
             BK("septology", "Septology", "七部曲", "Septologien", "Jon Fosse", "2019–2021", "no", False, ["Septologien", "The Other Name", "Asle", "Bjørgvin"], "约恩·福瑟", "Jon Fosse")]
    places = [
        PIL("no-strandebarm", "Strandebarm, Hardanger", "哈当厄尔 · 斯特兰德巴姆",
            "The village on the Hardangerfjord where Jon Fosse grew up, in a family of Quakers and Pietists that he says shaped his faith. Septology, the long novel in one unbroken sentence that preceded his Nobel Prize, follows the last seven days of Asle, an old widowed painter in a coastal village, and of the other Asle he keeps meeting in the city of Bjørgvin",
            "哈当厄尔峡湾边的村子，约恩·福瑟在这里长大。他家是贵格会和虔敬派信徒，他说这塑造了他的信仰。《七部曲》是他获诺贝尔奖之前的长篇，全书只有一个不断的长句，写海边村庄里年老丧偶的画家阿斯勒的最后七天，和他在比约格文城里一再遇到的另一个阿斯勒",
            ["septology"], W + "Jon_Fosse ; " + W + "Septology ; " + W + "Strandebarm_Church"),
    ]
    return books, places, [], {"no-ibsen-museum": ["master-builder"], "no-vinje": ["the-birds-vesaas"]}

def se():
    books = [BK("barabbas", "Barabbas", "大盗巴拉巴", "Barabbas", "Pär Lagerkvist", "1950", "sv", False, [], "帕尔·拉格奎斯特", "Pär Lagerkvist"),
             BK("the-dwarf", "The Dwarf", "侏儒", "Dvärgen", "Pär Lagerkvist", "1944", "sv", False, ["Dvärgen", "Piccoline"], "帕尔·拉格奎斯特", "Pär Lagerkvist"),
             BK("ronia", "Ronia, the Robber's Daughter", "强盗的女儿罗妮娅", "Ronja rövardotter", "Astrid Lindgren", "1981", "sv", False, ["Ronja rövardotter", "Ronja", "Birk"]),
             BK("karlson-on-the-roof", "Karlson on the Roof", "小飞人卡尔松", "Karlsson på taket", "Astrid Lindgren", "1955", "sv", False, ["Karlsson-on-the-Roof", "Smidge"]),
             BK("brothers-lionheart", "The Brothers Lionheart", "狮心兄弟", "Bröderna Lejonhjärta", "Astrid Lindgren", "1973", "sv", False, ["Bröderna Lejonhjärta", "Nangijala"]),
             BK("emperor-of-portugallia", "The Emperor of Portugallia", "葡萄牙皇帝", "Kejsarn av Portugallien", "Selma Lagerlöf", "1914", "sv", True, ["Kejsarn av Portugallien", "Jan of Ruffluck"]),
             BK("lowenskold-ring", "The Löwensköld Ring", "勒文舍尔德家的戒指", "Löwensköldska ringen", "Selma Lagerlöf", "1925", "sv", True, ["Löwensköldska ringen", "The General's Ring"]),
             BK("road-to-klockrike", "The Road to Klockrike", "去克洛克里克之路", "Vägen till Klockrike", "Harry Martinson", "1948", "sv", False, ["Vägen till Klockrike", "Bolle"]),
             BK("serious-game", "The Serious Game", "严肃的游戏", "Den allvarsamma leken", "Hjalmar Söderberg", "1912", "sv", True, ["Den allvarsamma leken", "Arvid Stjärnblom", "Lydia Stille"])]
    places = [
        PIL("se-vaxjo", "Växjö Cathedral, Småland", "斯莫兰 · 韦克舍主教座堂",
            "The cathedral town of Småland, where Pär Lagerkvist was born in 1891 and given a traditional religious upbringing; questions of faith and doubt run through his work. The Dwarf (1944) is the chronicle kept by a malicious dwarf at a Renaissance court; Barabbas (1950) follows the man freed in place of Jesus, who cannot stop wondering about the one who died for him",
            "斯莫兰的主教座城。帕尔·拉格奎斯特 1891 年生在这里，从小受传统的宗教教育；信仰与怀疑的问题贯穿了他的作品。《侏儒》（1944）是文艺复兴时期一座宫廷里一个恶毒侏儒写的编年记；《大盗巴拉巴》（1950）写那个代替耶稣被释放的人，他怎么也放不下那个替他死去的人",
            ["the-dwarf", "barabbas"], W + "Pär_Lagerkvist ; " + W + "Växjö"),
    ]
    EXT["se-klara"] = ("Söderberg's The Serious Game (1912) is set in the same Stockholm of parks and newspaper offices, where Arvid and Lydia, who fell in love when young, keep returning to each other for years.",
                       "瑟德尔贝里的《严肃的游戏》（1912）也是这座斯德哥尔摩：公园和报馆之间，年轻时相爱的阿尔维德和莉迪亚多年里一次次回到彼此身边。")
    return books, places, [], {"se-vimmerby": ["ronia", "karlson-on-the-roof", "brothers-lionheart"], "se-marbacka": ["emperor-of-portugallia", "lowenskold-ring"],
                               "se-jamshog": ["road-to-klockrike"], "se-klara": ["serious-game"]}

def dk():
    books = [BK("seven-gothic-tales", "Seven Gothic Tales", "七个哥特故事", None, "Karen Blixen", "1934", "en", False, ["Syv fantastiske Fortællinger", "Isak Dinesen"]),
             BK("anecdotes-of-destiny", "Anecdotes of Destiny", "命运轶事", None, "Karen Blixen", "1958", "en", False, ["Babette's Feast", "Skæbne-Anekdoter", "Isak Dinesen"]),
             BK("emperors-new-clothes", "The Emperor's New Clothes", "皇帝的新装", "Kejserens nye Klæder", "Hans Christian Andersen", "1837", "da", True, ["Kejserens nye Klæder"]),
             BK("wild-swans-andersen", "The Wild Swans", "野天鹅", "De vilde Svaner", "Hans Christian Andersen", "1838", "da", True, ["De vilde Svaner", "Elisa"])]
    return books, [], [], {"dk-rungstedlund": ["seven-gothic-tales", "anecdotes-of-destiny"], "dk-andersen-hus": ["emperors-new-clothes", "wild-swans-andersen"]}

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
    for code, fn in (("no", no), ("se", se), ("dk", dk)):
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
        M = "12-01: novels, plays and poems found missing against the Norwegian, Swedish and Danish lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201d.py)"
        if books: b.append(b.data("books.js"), books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
