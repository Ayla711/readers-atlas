"""12-01: the novels, plays and poems found missing when the first 25 of the Finnish, South African and Nigerian lists
on thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch3_1201.txt) were
set against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).

Finland:      The Moomins and the Great Flood, Comet in Moominland, Moominland Midwinter, Tales from Moominvalley (the
              list's The Invisible Child is its title story), Moominpappa at Sea, Moominvalley in November (all at the
              Moomin Museum in Tampere).
South Africa: July's People, The Conservationist (Johannesburg), Boyhood (Worcester), The Blood Knot (Gqeberha).
Nigeria:      Second-Class Citizen (Lagos), The Bride Price (Ibusa), Anthills of the Savannah (Achebe's Ogidi).
Not added, because no real place in them could be confirmed here: The Manila Rope, Purge, The True Deceiver, Not
Before Sundown, Neuromaani, They Know Not What They Do, Heartwork, The Love Story of the Century, The Quantum Thief, My
Cat Yugoslavia; Elizabeth Costello, Summertime, Dusklands, The Wrath of the Ancestors, Amal'eZulu, Ancestral Voices,
Inkinsela yaseMgungundlovu; Labyrinths, Forest of a Thousand Daemons, Children of Blood and Bone, Who Fears Death,
Sozaboy, My Life in the Bush of Ghosts, Freshwater. Not novels, plays or poems: The Soul of the White Ant, The True
Confessions of an Albino Terrorist, The Man Died, The History of the Yorubas, Male Daughters, Female Husbands.
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201h.json.

Usage: python3 -I add_gaps_1201h.py <app_dir> <coords.json> [country ...]"""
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

def fi():
    books = [BK("moomins-great-flood", "The Moomins and the Great Flood", "姆明和大洪水", "Småtrollen och den stora översvämningen", "Tove Jansson", "1945", "sv", False),
             BK("comet-in-moominland", "Comet in Moominland", "姆明谷的彗星", "Kometjakten", "Tove Jansson", "1946", "sv", False, ["Snufkin"]),
             BK("moominland-midwinter", "Moominland Midwinter", "姆明谷的冬天", "Trollvinter", "Tove Jansson", "1957", "sv", False),
             BK("tales-from-moominvalley", "Tales from Moominvalley", "姆明谷的故事", "Det osynliga barnet och andra berättelser", "Tove Jansson", "1962", "sv", False, ["The Invisible Child"]),
             BK("moominpappa-at-sea", "Moominpappa at Sea", "姆明爸爸航海记", "Pappan och havet", "Tove Jansson", "1965", "sv", False),
             BK("moominvalley-in-november", "Moominvalley in November", "姆明谷的十一月", "Sent i november", "Tove Jansson", "1970", "sv", False)]
    EXT["fi-moomin"] = ("The Moomin books it celebrates run from The Moomins and the Great Flood (1945), published in the last months of the war, and Comet in Moominland (1946), where Snufkin first appears, to Moominland Midwinter (1957), in which Moomintroll lies awake while the rest of the family sleep through the winter, Tales from Moominvalley (1962), Moominpappa at Sea (1965), which takes the family to a lonely island with a lighthouse, and Moominvalley in November (1970), set in the valley while they are away.",
                        "这里纪念的姆明系列，从战争最后几个月出版的《姆明和大洪水》（1945）、史纳夫金首次登场的《姆明谷的彗星》（1946），到家里人都在冬眠、只有姆明醒着的《姆明谷的冬天》（1957），再到《姆明谷的故事》（1962）、带全家去一座有灯塔的孤岛的《姆明爸爸航海记》（1965），以及他们不在家时山谷里发生的《姆明谷的十一月》（1970）。")
    return books, [], [], {"fi-moomin": [b["id"] for b in books]}

def za():
    books = [BK("julys-people", "July's People", "七月的人民", None, "Nadine Gordimer", "1981", "en", False, ["Maureen Smales", "July"]),
             BK("the-conservationist", "The Conservationist", "自然资源保护论者", None, "Nadine Gordimer", "1974", "en", False, ["Mehring"]),
             BK("boyhood-coetzee", "Boyhood", "男孩", None, "J. M. Coetzee", "1997", "en", False, ["Boyhood: Scenes from Provincial Life"]),
             BK("the-blood-knot", "The Blood Knot", "血结", None, "Athol Fugard", "1961", "en", False, ["Blood Knot", "Morris", "Zachariah"], "阿索尔·富加德", "Athol Fugard")]
    places = [
        ORIG("za-worcester", "Worcester, Western Cape", "伍斯特，西开普省",
             "Town in the Breede Valley of the Western Cape, under its mountains, where J. M. Coetzee lived as a boy. Boyhood (1997), the first volume of his fictionalised memoir, is about his troubled years here, and looks back to happier times in a large house in Rosebank, Cape Town. The pin is the town",
             "西开普省布里德河谷里的小城，四面是山。J. M. 库切少年时住在这里。《男孩》（1997）是他小说化自传的第一部，写的就是在这里的那些不愉快的岁月，书里还不时回想起在开普敦罗斯班克一座大房子里的快乐日子。图钉标在城里",
             ["boyhood-coetzee"], W + "Boyhood:_Scenes_from_Provincial_Life ; " + W + "Worcester,_South_Africa"),
        ORIG("za-gqeberha", "Gqeberha (Port Elizabeth)", "格克贝哈（伊丽莎白港）",
             "City in the Eastern Cape, long called Port Elizabeth. Athol Fugard's play The Blood Knot, first performed in Johannesburg in 1961 with Fugard and Zakes Mokae as the brothers Morris and Zachariah, is set in a small shack in the 'coloured' part of Port Elizabeth, where the two live together. The pin is the city",
             "东开普省的城市，长期叫伊丽莎白港。阿索尔·富加德的剧本《血结》1961 年在约翰内斯堡首演，富加德和扎克斯·莫卡埃分别扮演兄弟莫里斯和撒迦利亚；戏就发生在伊丽莎白港“有色人”区的一间小棚屋里，兄弟俩住在一起。图钉标在城里",
             ["the-blood-knot"], W + "Blood_Knot ; " + W + "Gqeberha"),
    ]
    EXT["za-johannesburg"] = ("Gordimer's The Conservationist (1974), joint winner of the Booker Prize, follows Mehring, a rich white businessman who on a whim buys a farm outside the city; her July's People (1981), set in a near future, has the liberal Smales family flee Johannesburg for the village of their black servant, July.",
                              "戈迪默与人共享布克奖的《自然资源保护论者》（1974）写富有的白人商人梅林一时兴起在城外买下一座农场；她的《七月的人民》（1981）设想不远的将来，开明的斯梅尔斯一家逃出约翰内斯堡，躲进他们的黑人仆人七月的村子。")
    return books, places, [], {"za-johannesburg": ["the-conservationist", "julys-people"]}

def ng():
    books = [BK("second-class-citizen", "Second-Class Citizen", "二等公民", None, "Buchi Emecheta", "1974", "en", False, ["Adah"]),
             BK("the-bride-price", "The Bride Price", "新娘彩礼", None, "Buchi Emecheta", "1976", "en", False, ["Aku-nna", "Chike"]),
             BK("anthills-of-the-savannah", "Anthills of the Savannah", "荒原蚁丘", None, "Chinua Achebe", "1987", "en", False, ["Kangan"])]
    EXT["ng-lagos"] = ("Buchi Emecheta was born in Lagos; her second novel, Second-Class Citizen (1974), drew on her own life, the years after she followed her husband to London in 1962.",
                       "布奇·埃梅切塔生在拉各斯；她的第二部小说《二等公民》（1974）取材于自己的经历，写她 1962 年随丈夫去伦敦以后的那些年。")
    EXT["ng-ibusa"] = ("Her The Bride Price (1976) begins in Lagos, where the Igbo girl Aku-nna loses her father; her mother takes the children back to Ibuza, where Aku-nna falls in love with her teacher Chike, the descendant of slaves.",
                       "她的《新娘彩礼》（1976）从拉各斯开始：伊博族女孩阿昆娜失去了父亲，母亲把孩子们带回伊布萨，在这里阿昆娜爱上了奴隶后裔出身的老师奇凯。")
    EXT["ng-ogidi"] = ("His fifth novel, Anthills of the Savannah (1987), a finalist for the Booker Prize, turns to the political intrigue of an imaginary West African country, Kangan.",
                       "他的第五部长篇《荒原蚁丘》（1987）入围布克奖决选，写的是一个虚构的西非国家坎甘的政治阴谋。")
    return books, [], [], {"ng-lagos": ["second-class-citizen"], "ng-ibusa": ["the-bride-price"], "ng-ogidi": ["anthills-of-the-savannah"]}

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
    for code, fn in (("fi", fi), ("za", za), ("ng", ng)):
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
        M = "12-01: novels, plays and poems found missing against the Finnish, South African and Nigerian lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201h.py)"
        if books: b.append(BOOKS, books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
