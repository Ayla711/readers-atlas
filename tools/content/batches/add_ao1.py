"""12-04: Angola (tools/selection/ao.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Angolan national list was found and no book set here has two lines of evidence, so
the books are taken as recognised classics (the 12-02 rule): José Eduardo Agualusa's A General Theory of Oblivion
(International Dublin Literary Award 2017; thegreatestbooks.org 5,313), Pepetela's Mayombe (Angola's National
Literature Prize 1980) and, already in the Portugal pack, António Lobo Antunes's The Land at the End of the World
(thegreatestbooks.org 1,942), which gains its Angolan place.
Places, with the reason for each:
- Luanda: where Ludo walls herself in on the eve of independence in A General Theory of Oblivion.
- Buco-Zau, Cabinda: a town in the Mayombe forest, where Pepetela's Mayombe is set.
- Malanje: one of the places of the war that the narrator of The Land at the End of the World remembers.
The map (data/ao/geo.js) is Natural Earth admin-1: Angola's 18 provinces.
Usage: python3 -I tools/content/batches/add_ao1.py <app_dir> tools/content/batches/coords/add_ao1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ao", DATE)
ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def BK(id, title, zh, orig, author, author_zh, year, lang, pd, aliases=()):
    a = ALL.get(author) or (author, author_zh, None)
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2]: d["author_orig"] = a[2]
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=None)
    if aliases: d["aliases"] = list(aliases)
    return d



books = [
    BK("general-theory-of-oblivion", "A General Theory of Oblivion", "遗忘通论", "Teoria Geral do Esquecimento", "José Eduardo Agualusa", "若泽·爱德华多·阿瓜卢萨", "2012", "pt", False, ["Teoria Geral do Esquecimento", "Ludo", "Ludovica"]),
    BK("mayombe-pepetela", "Mayombe", "马永贝", "Mayombe", "Pepetela", "佩佩特拉", "1980", "pt", False, ["Sem Medo", "Comandante Sem Medo", "Ondina", "MPLA"]),
]
OLD = ["pt-cus-de-judas"]

places = [
    b.ORIG("ao-luanda", "Luanda", "罗安达", *C("ao-luanda"),
        "Capital and chief port of Angola, on the Atlantic coast. José Eduardo Agualusa's A General Theory of Oblivion (2012) is set here on the eve of independence in 1975 and through the decades after, as a Portuguese woman walls herself into her flat and stays there for nearly thirty years. In Daniel Hahn's English translation it was shortlisted for the Man Booker International Prize in 2016 and won the International Dublin Literary Award in 2017. It is 5,313th on thegreatestbooks.org's list with about 10,000 Goodreads ratings; Angola has no national list, so it is taken as a recognised classic. The photo shows Luanda's bay. The pin is the city",
        "安哥拉首都和最大的港口，在大西洋岸边。若泽·爱德华多·阿瓜卢萨的《遗忘通论》（2012）以 1975 年独立前夕和此后几十年的罗安达为背景：一个葡萄牙女人把自己砌死在公寓里，一住就是将近三十年。丹尼尔·哈恩的英译本入围 2016 年布克国际奖短名单，并获得 2017 年都柏林国际文学奖。这本书在 thegreatestbooks.org 排第 5313，Goodreads 上约有 1 万人评分；安哥拉没有本国名单，所以作为公认的经典破例收入。照片是罗安达湾。图钉标在城里"),
    b.ORIG("ao-buco-zau", "Buco-Zau, in the Mayombe forest", "马永贝森林中的布科扎乌", *C("ao-buco-zau"),
        "Municipality of the Cabinda exclave, almost all of it covered by the Mayombe (Maiombe) rainforest. Pepetela wrote Mayombe in 1970 and 1971 while he was himself a guerrilla of the MPLA fighting the Portuguese in Cabinda. Published only in 1980, it won Angola's National Literature Prize that year, and in 2016 it was put on the required reading list of the University of São Paulo's entrance examination (FUVEST). Pepetela received the Camões Prize in 1997. Angola has no national list, so it is taken as a prize-winning classic. The photo shows the Mayombe forest. The pin is Buco-Zau",
        "卡宾达飞地的一个市，境内几乎全被马永贝雨林覆盖。佩佩特拉 1970 到 1971 年写下《马永贝》时，自己就是在卡宾达同葡萄牙人作战的安人运游击队员。这部小说直到 1980 年才出版，当年获得安哥拉国家文学奖；2016 年被列入圣保罗大学入学考试（FUVEST）的必读书目。佩佩特拉 1997 年获得卡蒙斯奖。安哥拉没有本国名单，所以作为获奖的经典破例收入。照片是马永贝森林。图钉标在布科扎乌"),
    b.ORIG("ao-malanje", "Malanje", "马兰热", *C("ao-malanje"),
        "Provincial capital on the plateau of northern Angola. António Lobo Antunes went to the colonial war in Angola as an army doctor in 1971 and came back in 1973; his novel The Land at the End of the World (Os Cus de Judas, 1979) is set in Lisbon in 1979 but returns again and again to the war in eastern and northern Angola in 1971 and 1972, and its narrator remembers Malanje. It is 1,942nd on thegreatestbooks.org's list. The photo shows Malanje. The pin is the city",
        "安哥拉北部高原上的省会。安东尼奥·洛博·安图内斯 1971 年作为军医去安哥拉参加殖民战争，1973 年回国；他的小说《世界尽头的土地》（1979）以 1979 年的里斯本为背景，却一再回到 1971、1972 年安哥拉东部和北部的战争中，叙述者也回忆起马兰热。这本书在 thegreatestbooks.org 排第 1942。照片是马兰热。图钉标在城里"),
]

lines = [
    b.S("ao-oblivion-1", "general-theory-of-oblivion", "ao-luanda", "The novel as a whole", "全书",
        "In Luanda on the eve of independence, with the war against the Portuguese giving way to fighting between the liberation movements, Ludo, a Portuguese woman who lives in a penthouse flat, takes fright and bricks herself in. For nearly thirty years she lives there alone, growing vegetables on the terrace, luring pigeons in through a window to eat, and burning her furniture, while the city outside goes through independence, civil war and peace. In the end a young street boy finds his way into her flat, and through him she learns how completely the country has changed.",
        "独立前夕的罗安达，反葡萄牙的战争正变成几个解放运动之间的厮杀。住在顶层公寓里的葡萄牙女人卢多吓坏了，用砖把自己封在屋里。将近三十年里，她独自住在那里：在露台上种菜，从窗口把鸽子诱进来吃，烧家具，而外面的城市经历了独立、内战与和平。最后，一个流浪街头的男孩钻进了她的公寓，她从他口中才知道，这个国家已经天翻地覆。",
        ["Luanda"], ["罗安达"], W + "A_General_Theory_of_Oblivion ; https://www.theguardian.com/books/2017/jun/21/jose-eduardo-agualusa-wins-international-dublin-literary-award-a-general-theory-of-oblivion"),
    b.S("ao-mayombe-1", "mayombe-pepetela", "ao-buco-zau", "The novel as a whole", "全书",
        "In the Mayombe forest of Cabinda a band of MPLA guerrillas, known by their code names, Commander Sem Medo (Fearless), the political commissar João, the operations chief, Teoria, Lutamos, Milagre and Mundo Novo, lives in a base hidden under the canopy, eating the forest's nuts when supplies fail. They capture a party of Cabinda workers cutting timber for the colonists, one of them, a Portuguese, gets away, and later they ambush a Portuguese patrol. Back at base, hunger, poor training and old ethnic rivalries keep setting the fighters against one another, and a banknote stolen from one of the workers becomes a case the leaders must judge. Between the forest and the town of Dolisie across the Congo border, where the commissar's fiancée Ondina lives, the commander and the commissar are drawn into a crisis when Ondina is caught with another man.",
        "在卡宾达的马永贝森林里，一队安人运游击队员以代号相称——指挥官“无畏”、政委若昂、作战部长、“理论”、“我们战斗”、“奇迹”、“新世界”——住在藏于树冠下的基地，补给断了就吃林子里的坚果。他们抓住了一伙替殖民者砍伐木材的卡宾达工人，其中一个葡萄牙人逃走了，后来他们又伏击了一支葡萄牙巡逻队。回到基地，饥饿、训练不足和由来已久的部族猜忌一再让战士们彼此对立，一张从工人身上偷走的钞票也成了领导们必须裁决的案子。在森林和刚果边境另一侧的多利西小城之间——政委的未婚妻翁迪娜住在那里——翁迪娜被撞见和另一个男人在一起，指挥官和政委也被卷进了这场风波。",
        ["Mayombe"], ["马永贝"], "https://pt.wikipedia.org/wiki/Mayombe_(romance) ; " + W + "Pepetela"),
    b.S("ao-judas-1", "pt-cus-de-judas", "ao-malanje", "The novel as a whole", "全书",
        "In a Lisbon bar one night in 1979, a former army doctor talks until dawn to a woman he has just met. What he tells her is his war: the two years he spent as a conscript doctor in Angola in the early 1970s, in the east and the north of the country. Again and again his memory goes back to the places of that war, Malanje among them, which he says is now no more than ruins.",
        "1979 年的一个夜晚，在里斯本的一家酒吧里，一个退伍军医对一个刚认识的女人一直讲到天亮。他讲的是他的战争：20 世纪 70 年代初他作为应征军医在安哥拉东部和北部度过的两年，他的记忆一次次回到那场战争经过的地方，马兰热也在其中——他说那里如今只剩一片废墟。",
        ["Malanje"], ["马兰热"], "https://pt.wikipedia.org/wiki/Os_Cus_de_Judas ; https://www.cambridge.org/core/books/colonial-wars-in-contemporary-portuguese-fiction/antonio-lobo-antunes-os-cus-de-judas/6219BB24CC3E74B6EDF02F5F74BF3313 ; https://revista.uniabeu.edu.br/index.php/RE/article/download/436/pdf_231 ; https://abralic.org.br/anais/arquivos/2013_1434411918.pdf"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
new_b, new_p = {x["id"] for x in books}, {x["id"] for x in places}
assert not new_b & all_books, new_b & all_books
assert all(o in all_books for o in OLD)
assert new_p == set(CO), new_p ^ set(CO)
for l in lines: assert l["book_id"] in new_b | set(OLD) and l["place_ids"][0] in new_p, l["id"]
assert {l["book_id"] for l in lines} == new_b | set(OLD)

HEAD = "// Angola, hand-written content (tools/content/batches/add_ao1.py, 2026-12-04).\n"
def write(name, key, entries, extra=""):
    os.makedirs(os.path.dirname(b.data(name)), exist_ok=True)
    with open(b.data(name) + ".new", "w", encoding="utf-8") as fh:
        fh.write(HEAD + extra + "window.RA_DATA = window.RA_DATA || {};\nwindow.RA_DATA." + key + " = [\n"
                 + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n")
    os.replace(b.data(name) + ".new", b.data(name))
if __name__ == "__main__":
    for f in ("books.js", "places.js", "lines.js"):
        assert not os.path.exists(b.data(f)), ("already there", f)
    write("books.js", "books", books)
    write("places.js", "places", places, "// Each place's admin-1 region is worked out from its coordinates by app.js.\n")
    write("lines.js", "lines", lines)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
