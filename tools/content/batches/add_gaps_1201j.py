"""12-01: four books the batch-4 literary portraits need that were not yet on the map (the reader approved batch 4 on
12-01: tools/selection/verify/src_1201/portraits_batch4_1201.txt).

Romania:  Nostalgia (Mircea Cărtărescu), set in Bucharest: new place ro-bucharest.
Croatia:  The Museum of Unconditional Surrender (Dubravka Ugrešić), attached to Zagreb.
Algeria:  Nedjma (Kateb Yacine), attached to Constantine.
Morocco:  The Simple Past (Driss Chraïbi), attached to old Fez (the novel moves to Fez in its second part).
Estonia's card uses Truth and Justice, which the atlas already has (Vargamäe).
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201j.json.

Usage: python3 -I add_gaps_1201j.py <app_dir> <coords.json> [country ...]"""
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

def ro():
    books = [BK("nostalgia-cartarescu", "Nostalgia", "怀旧", "Nostalgia", "Mircea Cărtărescu", "1993", "ro", False, ["Visul", "The Dream", "Mendebilul", "REM"], "米尔恰·克尔特雷斯库", "Mircea Cărtărescu")]
    places = [
        ORIG("ro-bucharest", "Bucharest", "布加勒斯特",
             "The capital of Romania, on the Dâmbovița. Mircea Cărtărescu was born here in 1956. His Nostalgia, first published in 1989 as The Dream (Visul) in a form the censors had mangled and in full in 1993, is a set of stories that all take place in the city: a roulette player, a boy who holds the children of the apartment blocks on Șoseaua Ștefan cel Mare spellbound (the neighbourhood comes back again and again in Cărtărescu's fiction), a pair of twins, an architect who becomes obsessed with the sound of his car horn. The pin is the city",
             "罗马尼亚首都，在登博维察河畔。米尔恰·克尔特雷斯库 1956 年生在这里。他的《怀旧》1989 年先以《梦》为题出版，那时已被审查删改得面目全非，1993 年才出了完整版；书里的几篇故事都发生在这座城市：一个玩轮盘赌的人，一个让斯特凡大公大街公寓楼里的孩子们着了迷的男孩（这片街区在克尔特雷斯库的小说里一再出现），一对双胞胎，还有一个迷上自己汽车喇叭声的建筑师。图钉标在城里",
             ["nostalgia-cartarescu"], W + "Nostalgia_(novel) ; " + W + "Mircea_C%C4%83rt%C4%83rescu ; https://www.diacronia.ro/indexing/details/A21843/pdf ; " + W + "Bucharest"),
    ]
    return books, places, [], {}

def hr():
    books = [BK("muzej-bezuvjetne-predaje", "The Museum of Unconditional Surrender", "无条件投降博物馆", "Muzej bezuvjetne predaje", "Dubravka Ugrešić", "1997", "hr", False, ["Muzej bezuvjetne predaje"], "杜布拉夫卡·乌格雷西奇", "Dubravka Ugrešić")]
    EXT["hr-zagreb"] = ("Dubravka Ugrešić studied at the University of Zagreb and worked at its Institute for Theory of Literature until she left Croatia in 1993; The Museum of Unconditional Surrender (1997), written in exile, is told by a woman living among the sights of post-Wall Berlin with images of war-torn Yugoslavia in her head, and one of its parts follows a circle of women friends in Zagreb.",
                        "杜布拉夫卡·乌格雷西奇毕业于萨格勒布大学，此后在该校文学理论研究所工作，直到 1993 年离开克罗地亚；流亡中写成的《无条件投降博物馆》（1997）由一个女人讲述，她身处柏林墙倒塌后的柏林，脑子里满是战火中南斯拉夫的画面；书中有一部分写萨格勒布的一群女友。")
    return books, [], [], {"hr-zagreb": ["muzej-bezuvjetne-predaje"]}

def dz():
    books = [BK("nedjma", "Nedjma", "奈吉玛", "Nedjma", "Kateb Yacine", "1956", "fr", False, [], "卡泰布·亚辛", "Kateb Yacine")]
    EXT["dz-constantine"] = ("Kateb Yacine was officially born here in 1929; most of his novel Nedjma (1956), in which four young men, Mustapha, Lakhdar, Rachid and Mourad, are all in love with Nedjma, who is already married, takes place around Constantine and Bône (Annaba), in the years after the demonstrations of 8 May 1945.",
                             "卡泰布·亚辛的官方出生地就是这里（1929）；他的小说《奈吉玛》（1956）写穆斯塔法、拉赫达尔、拉希德、穆拉德四个年轻人都爱着已经嫁人的奈吉玛，故事大多发生在君士坦丁和波尼（安纳巴）一带，时间在 1945 年 5 月 8 日的示威之后。")
    return books, [], [], {"dz-constantine": ["nedjma"]}

def ma():
    books = [BK("le-passe-simple", "The Simple Past", "简单的过去", "Le Passé simple", "Driss Chraïbi", "1954", "fr", False, ["Le Passé simple", "Driss Ferdi"], "德里斯·什赖比", "Driss Chraïbi")]
    EXT["ma-fez"] = ("In Driss Chraïbi's The Simple Past (1954), whose young narrator Driss rebels against his tyrannical father, the 'Seigneur', and which caused an uproar in Morocco, the story opens in Casablanca during Ramadan and moves to Fez in its second part.",
                     "德里斯·什赖比的《简单的过去》（1954）里，年轻的叙述者德里斯反抗专横的父亲“老爷”，这部小说当年在摩洛哥掀起轩然大波；故事从斋月里的卡萨布兰卡开始，第二部分移到了非斯。")
    return books, [], [], {"ma-fez": ["le-passe-simple"]}

SRC = {"hr-zagreb": W + "Dubravka_Ugre%C5%A1i%C4%87 ; https://www.publishersweekly.com/9780811214216",
       "dz-constantine": W + "Nedjma ; " + W + "Kateb_Yacine",
       "ma-fez": W + "The_Simple_Past ; https://fr.wikipedia.org/wiki/Le_Pass%C3%A9_simple_(roman)"}

def extend(path, pid, en, zh):
    """add a sentence to the end of an existing place's note (en and zh); its sources go on the end of fact_source"""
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
    for code, fn in (("ro", ro), ("hr", hr), ("dz", dz), ("ma", ma)):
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
        M = "12-01: books the batch-4 literary portraits need (tools/content/batches/add_gaps_1201j.py)"
        if books: b.append(BOOKS, books, M)
        if places: b.append(b.data("places.js"), places, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", sum(len(v) for v in attach.values()), "attached")
