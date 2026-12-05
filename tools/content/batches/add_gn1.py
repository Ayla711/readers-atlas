"""12-05: Guinea (tools/selection/gn.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Guinean national list was found, so both books are taken as recognised classics
(the 12-02 rule): Camara Laye's The African Child (L'Enfant noir, 1953; first among books set in Guinea on
thegreatestbooks.org, 798th overall) and Tierno Monénembo's The King of Kahel (2008; Prix Renaudot). Places:
- Kouroussa: Laye's home town, where the book is set (in the book).
- Timbo: the capital of the Fouta Djallon that Olivier de Sanderval travelled to (in the book).
The map (data/gn/geo.js) is Natural Earth admin-1: the prefectures merged into Guinea's eight regions.
Usage: python3 -I tools/content/batches/add_gn1.py <app_dir> tools/content/batches/coords/add_gn1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "gn", DATE)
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
    BK("the-african-child", "The African Child", "黑孩子", "L'Enfant noir", "Camara Laye", "卡马拉·莱伊", "1953", "fr", False, ["The Dark Child"]),
    BK("the-king-of-kahel", "The King of Kahel", "卡赫尔之王", "Le Roi de Kahel", "Tierno Monénembo", "蒂埃尔诺·莫内南博", "2008", "fr", False),
]
OLD = []

places = [
    b.ORIG("gn-kouroussa", "Kouroussa", "库鲁萨", *C("gn-kouroussa"),
        "Town in Upper Guinea on the upper Niger, among the Malinke. Camara Laye was born here in 1928, the eldest son of a respected goldsmith, and wrote The African Child (L'Enfant noir, 1953) as a student in Paris, homesick for this childhood. It won the Prix Charles Veillon and is widely read in schools; it is ranked first among books set in Guinea on thegreatestbooks.org (798th overall). Guinea has no national list that can be used, so it is taken as a recognised classic. The photo, an old postcard by François-Edmond Fortier, shows the Niger at Kouroussa. The pin is the town",
        "上几内亚尼日尔河上游的一座小镇，住着马林克人。卡马拉·莱伊 1928 年生在这里，是一位受人敬重的金匠的长子；他在巴黎求学时思乡情切，写下了这段童年，即《黑孩子》（1953）。这本书获夏尔·韦永奖，被广泛用作学校读物，在 thegreatestbooks.org 以几内亚为背景的书里排第一（总榜第 798）。几内亚没有可用的本国名单，所以作为公认的经典破例收入。照片是弗朗索瓦-埃德蒙·福尔捷拍的一张老明信片，上面是库鲁萨的尼日尔河。图钉标在镇上"),
    b.ORIG("gn-timbo", "Timbo", "廷博", *C("gn-timbo"),
        "Small town in the Fouta Djallon highlands, once the capital of the Fula imamate of Fouta Djallon. The French adventurer Aimé Olivier, vicomte de Sanderval (1840-1919), travelled to Timbo in 1880 and 1888, and for years tried to win a kingdom of his own in the Fouta Djallon, even striking his own coins; his concessions were taken away, but they helped bring the region under a French protectorate. Tierno Monénembo, born in Guinea in 1947, told his story in The King of Kahel (Le Roi de Kahel, 2008), which won the Prix Renaudot. Guinea has no national list that can be used, so the novel is taken as a recognised classic. The photo shows the hills of the Fouta Djallon. The pin is the town",
        "富塔贾隆高原上的一座小镇，曾是富拉人富塔贾隆伊玛目国的都城。法国冒险家桑德瓦尔子爵艾梅·奥利维耶（1840–1919）在 1880 年和 1888 年两次来到廷博，多年里一心想在富塔贾隆为自己打下一个王国，甚至铸了自己的钱币；他的特许权后来被收回，却为法国在这一地区建立保护国铺了路。1947 年生于几内亚的蒂埃尔诺·莫内南博把他的故事写成《卡赫尔之王》（2008），获勒诺多奖。几内亚没有可用的本国名单，所以这部小说作为公认的经典破例收入。照片是富塔贾隆的群山。图钉标在镇上"),
]

lines = [
    b.S("gn-african-child-1", "the-african-child", "gn-kouroussa", "The book as a whole", "全书",
        "As a small boy in Kouroussa, Laye plays with a snake and is scolded by his mother, who tells him that one shining black snake must never be killed: it is the guiding spirit of his father's race, and it visits his father in dreams to tell him what is to come. He watches his father, a blacksmith and goldsmith, work gold with incantations, and sees the douga, the song and dance that begins when the gold work is finished. He walks south to stay with his grandmother at Tindican and helps with the rice harvest; he goes through the night of Kondén Diara and the circumcision that make him a man. At fifteen he leaves for the technical college in Conakry and lives with his uncle Mamadou, and he falls in love with Marie. When he is offered the chance to study in France, his mother resists, but at last he boards the plane for Paris with a map of the Métro in his pocket.",
        "小时候在库鲁萨，莱伊玩蛇，被母亲骂了一顿；母亲告诉他，有一条油亮的黑蛇绝不能杀：它是父亲一族的守护神，会在梦里告诉父亲将要发生的事。他看着当铁匠兼金匠的父亲一边念咒一边打金，打完金子，人们便唱起、跳起“杜加”。他往南走去廷迪坎外婆家小住，帮着收稻子；他经历了“孔登·迪亚拉”之夜和割礼，从此成了男人。十五岁时，他去科纳克里上技术学校，住在叔叔马马杜家里，还爱上了玛丽。学校给了他去法国深造的机会，母亲百般阻拦，他最终还是带着一张巴黎地铁图，登上了飞往巴黎的飞机。",
        ["Kouroussa"], ["库鲁萨"], W + "The_Dark_Child ; https://www.gradesaver.com/the-dark-child-the-african-child/study-guide/summary ; https://ebsco.com/research-starters/history/dark-child-camara-laye ; https://encyclopedia.com/arts/culture-magazines/dark-child"),
    b.S("gn-kahel-1", "the-king-of-kahel", "gn-timbo", "The novel as a whole", "全书",
        "In 1880 Aimé Olivier, an engineer's son from Lyon whom the king of Portugal has made a viscount, sets off with a dream: to conquer the Fouta Djallon, the highland country of the Fula, and found a kingdom and a new nation there. He recruits a band of Senegalese riflemen, travels up from the coast, learns the customs and courtesies of his hosts in order to win them over, and makes his way to the almamy's capital at Timbo, dreaming of building a railway that will bring the modern world to Africa. A jovial adventure that recalls Heart of Darkness, it follows his dealings with the Fula chiefs and his long struggle to hold on to his concessions, which the French state in the end takes away.",
        "1880 年，里昂工程师之子、被葡萄牙国王封为子爵的艾梅·奥利维耶怀着一个梦想出发了：征服富拉人的高原之地富塔贾隆，在那里建立一个王国、一个新的民族。他招募了一队塞内加尔步兵，从海岸向内陆进发，学习主人家的习俗和礼数来赢得他们的好感，一路来到伊玛目的都城廷博，梦想着修一条铁路，把现代世界带进非洲。这是一部让人想起《黑暗的心》、却轻快诙谐的冒险小说，写他与富拉酋长们的周旋，以及他为保住特许权而进行的长久挣扎——这些特许权最终被法国政府收回。",
        ["Timbo"], ["廷博"], W + "The_King_of_Kahel ; https://www.publishersweekly.com/9780982555071 ; https://www.critiqueslibres.com/i.php/vcrit/18878?alt=print ; https://journals.openedition.org/amnis/2231 ; " + W + "Aimé_Olivier_de_Sanderval"),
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

HEAD = "// Guinea, hand-written content (tools/content/batches/add_gn1.py, 2026-12-05).\n"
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
