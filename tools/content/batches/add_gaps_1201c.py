"""12-01: the novels, plays and poems found missing when the first 25 of the Czech, Portuguese and Canadian lists on
thegreatestbooks.org (read 12-01 in the live site, tools/selection/verify/src_1201/portraits_batch1_1201.txt) were set
against the atlas (the reader: a book found missing is added at once; for now novels, plays and poems only).

Czechia:  Amerika, The Memorandum, Lovci mamutů (The Mammoth Hunters).
Portugal: Blindness, The History of the Siege of Lisbon, The Stone Raft, All the Names, Cain (Saramago); The Land at
          the End of the World, The Return of the Caravels, Fado Alexandrino, Tratado das Paixões da Alma (Lobo
          Antunes); Signs of Fire (Jorge de Sena); The Keeper of Sheep (Pessoa as Alberto Caeiro); Sophia de Mello
          Breyner Andresen's poems.
Canada:   Runaway and Hateship, Friendship, Courtship, Loveship, Marriage (Munro); By Grand Central Station I Sat Down
          and Wept (Elizabeth Smart; on the US map, at the station it is named after).
Not added, because no real place in them could be confirmed: Life with a Star (Weil), City, Sister, Silver (Topol),
Immortality (Kundera), Surfacing (an unnamed lake in northern Quebec), Life of Pi (India and the Pacific),
Neuromancer, Beast in View, The Beauty of the Husband; and the collections and non-fiction (Selected Stories of
Alice Munro, The Essential Kafka, Before the Law, The Diaries, Living in Truth, The Raging Reporter, Journey to
Portugal, Poetry, The Feeling of What Happens, Understanding Media, the book titled Franz Kafka).
All notes are in our own words; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1201c.json.

Usage: python3 -I add_gaps_1201c.py <app_dir> <coords.json> [country ...]"""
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

CSW, PTW = "https://cs.wikipedia.org/wiki/", "https://pt.wikipedia.org/wiki/"
EXT = {}

def cz():
    books = [BK("cz-amerika", "Amerika", "美国（失踪者）", "Der Verschollene", "Franz Kafka", "1927", "de", True, ["The Man Who Disappeared", "Der Verschollene", "Karl Rossmann", "失踪者"]),
             BK("cz-vyrozumeni", "The Memorandum", "备忘录", "Vyrozumění", "Václav Havel", "1965", "cs", False, ["Vyrozumeni", "Ptydepe"]),
             BK("cz-lovci-mamutu", "The Mammoth Hunters", "猛犸猎人", "Lovci mamutů", "Eduard Štorch", "1918", "cs", False, ["Lovci mamutu", "Lovci mamutů"], "爱德华·施托尔赫", "Eduard Štorch")]
    places = [
        ORIG("cz-dolni-vestonice", "Dolní Věstonice, below the Pálava hills", "帕拉瓦山下 · 下韦斯托尼采",
             "A wine village in south Moravia where a settlement of Stone Age mammoth hunters, with huts built of rocks and mammoth bones, was dug up below the hills. Eduard Štorch's The Mammoth Hunters (1918), the Czech classic novel of the Old Stone Age, follows a band of hunters from their camp on the Dyje, by present-day Dolní Věstonice, all the way to Libeň in what is now Prague; the real finds of the excavations appear in it",
             "南摩拉维亚的一个葡萄酒村。山下挖出过旧石器时代猛犸猎人的聚落，窝棚是用石块和猛犸骨头搭的。爱德华·施托尔赫的《猛犸猎人》（1918）是捷克旧石器时代小说的经典，写一群猎人从迪耶河边、今天下韦斯托尼采一带的营地出发，一直走到今天布拉格的利本；书里写到的东西，都是考古真实的发现",
             ["cz-lovci-mamutu"], W + "Dolní_Věstonice ; " + CSW + "Lovci_mamutů"),
    ]
    EXT["cz-na-zabradli"] = ("The Memorandum, in which an office is made to adopt an artificial language called Ptydepe, opened here on 26 July 1965, directed by Jan Grossman.",
                             "《备忘录》写一个机关被迫推行一种叫“皮迪佩”的人造语言，1965 年 7 月 26 日在这里首演，导演是扬·格罗斯曼。")
    return books, places, [], {"cz-kafka-hrob": ["cz-amerika"], "cz-na-zabradli": ["cz-vyrozumeni"]}

def pt():
    S_, L_ = "José Saramago", "António Lobo Antunes"
    books = [BK("pt-ensaio-cegueira", "Blindness", "失明症漫记", "Ensaio sobre a Cegueira", S_, "1995", "pt", False, ["Ensaio sobre a Cegueira", "the doctor's wife"]),
             BK("pt-cerco-de-lisboa", "The History of the Siege of Lisbon", "里斯本围城史", "História do Cerco de Lisboa", S_, "1989", "pt", False, ["Raimundo Silva"]),
             BK("pt-jangada-de-pedra", "The Stone Raft", "石筏", "A Jangada de Pedra", S_, "1986", "pt", False, ["A Jangada de Pedra"]),
             BK("pt-todos-os-nomes", "All the Names", "所有的名字", "Todos os Nomes", S_, "1997", "pt", False, ["Senhor José"]),
             BK("pt-caim", "Cain", "该隐", "Caim", S_, "2009", "pt", False, ["Caim"]),
             BK("pt-cus-de-judas", "The Land at the End of the World", "世界尽头的土地", "Os Cus de Judas", L_, "1979", "pt", False, ["Os Cus de Judas", "South of Nowhere"]),
             BK("pt-regresso-caravelas", "The Return of the Caravels", "卡拉维尔船的归来", "As Naus", L_, "1988", "pt", False, ["As Naus"]),
             BK("pt-fado-alexandrino", "Fado Alexandrino", "亚历山大体法多", "Fado Alexandrino", L_, "1983", "pt", False, []),
             BK("pt-tratado-paixoes", "Treatise on the Passions of the Soul", "灵魂的激情", "Tratado das Paixões da Alma", L_, "1990", "pt", False, ["Tratado das Paixoes da Alma"]),
             BK("pt-sinais-de-fogo", "Signs of Fire", "火的信号", "Sinais de Fogo", "Jorge de Sena", "1979", "pt", False, ["Sinais de Fogo"], "若热·德·塞纳", "Jorge de Sena"),
             BK("pt-guardador-rebanhos", "The Keeper of Sheep", "牧羊人", "O Guardador de Rebanhos", "Fernando Pessoa", "1925", "pt", True, ["O Guardador de Rebanhos", "Alberto Caeiro", "卡埃罗"]),
             BK("pt-sophia-poems", "Poems of Sophia de Mello Breyner", "索菲亚诗选", None, "Sophia de Mello Breyner Andresen", "1944–2001", "pt", False, ["Sophia de Mello Breyner Andresen"])]
    places = [
        PIL("pt-miguel-bombarda", "Hospital Miguel Bombarda, Lisbon", "里斯本米格尔·邦巴尔达医院",
            "Portugal's oldest psychiatric hospital, opened in 1848 in the old convent of Rilhafoles and closed in 2011; part of it is now a museum. António Lobo Antunes practised psychiatry here until 1985, when he left medicine for writing. His novels, beginning with The Land at the End of the World (1979), drawn from his years as an army doctor in the colonial war in Angola, tell the last decades of Portugal's empire and dictatorship in many voices",
            "葡萄牙最古老的精神病院，1848 年设在旧的里利亚福莱斯修道院里，2011 年关闭，一部分如今是博物馆。安东尼奥·洛博·安图内斯在这里当精神科医生，1985 年弃医从文。他的小说从《世界尽头的土地》（1979）开始，取材于他在安哥拉殖民战争中当军医的岁月，用许多声音讲葡萄牙帝国和独裁的最后几十年",
            ["pt-cus-de-judas", "pt-regresso-caravelas", "pt-fado-alexandrino", "pt-tratado-paixoes", "pt-manual-dos-inquisidores"], W + "António_Lobo_Antunes ; " + PTW + "Convento_de_Rilhafoles"),
        ORIG("pt-figueira-da-foz", "Figueira da Foz", "菲盖拉达福什",
             "The seaside town at the mouth of the Mondego. Jorge de Sena's autobiographical novel Signs of Fire, left unfinished and published in 1979, a year after his death, takes place in Lisbon and here in the 1930s, while the Spanish Civil War breaks out across the border",
             "蒙德古河口的海滨小城。若热·德·塞纳的自传体小说《火的信号》没有写完，1979 年，他去世一年后出版；故事发生在三十年代的里斯本和这里，那时边境另一边的西班牙内战正在爆发",
             ["pt-sinais-de-fogo"], PTW + "Sinais_de_Fogo ; " + W + "Figueira_da_Foz"),
    ]
    return books, places, [], {"pt-casa-bicos": ["pt-ensaio-cegueira", "pt-cerco-de-lisboa", "pt-jangada-de-pedra", "pt-todos-os-nomes", "pt-caim"],
                               "pt-casa-pessoa": ["pt-guardador-rebanhos"], "pt-graca": ["pt-sophia-poems"]}

def ca():
    books = [BK("ca-runaway", "Runaway", "逃离", None, "Alice Munro", "2004", "en", False, ["Carla", "Juliet"]),
             BK("ca-hateship", "Hateship, Friendship, Courtship, Loveship, Marriage", "恨、友谊、追求、爱情、婚姻", None, "Alice Munro", "2001", "en", False, ["Hateship"])]
    return books, [], [], {"ca-wingham": ["ca-runaway", "ca-hateship"]}

def us():
    books = [BK("by-grand-central-station", "By Grand Central Station I Sat Down and Wept", "我坐在大中央车站哭泣", None, "Elizabeth Smart", "1945", "en", False, ["George Barker"], "伊丽莎白·斯马特", "Elizabeth Smart")]
    EXT["us-grand-central"] = ("Elizabeth Smart's By Grand Central Station I Sat Down and Wept (1945), a novel in prose poetry drawn from her love affair with the poet George Barker, takes its title from the station.",
                               "伊丽莎白·斯马特的《我坐在大中央车站哭泣》（1945）是一部散文诗体小说，取材于她和诗人乔治·巴克的恋情，书名就取自这座车站。")
    return books, [], [], {"us-grand-central": ["by-grand-central-station"]}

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
    for code, fn in (("cz", cz), ("pt", pt), ("ca", ca), ("us", us)):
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
        M = "12-01: novels, plays and poems found missing against the Czech, Portuguese and Canadian lists on thegreatestbooks.org (tools/content/batches/add_gaps_1201c.py)"
        if books: b.append(b.data("books.js"), books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        for pid in attach:
            if pid in EXT: extend(b.data("places.js"), pid, *EXT[pid])
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
