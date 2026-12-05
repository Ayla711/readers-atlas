"""12-05: Republic of the Congo (tools/selection/cg.md; on 12-04 the reader asked to cover the rest of the world, two or
three books a country where few qualify). No usable Congolese national list was found, and thegreatestbooks.org lists
no novel set in the country, so both books are taken as recognised classics (the 12-02 rule): Alain Mabanckou's Black
Moses (Petit Piment, 2015; International Booker longlist 2017) and André Gide's travel diary Travels in the Congo
(Voyage au Congo, 1927). Places, with the reason for each:
- Pointe-Noire: where Moses runs to from the orphanage at Loango on the city's outskirts (in the book).
- Brazzaville: where Gide's journey through the colony began (travel book).
The map (data/cg/geo.js) is Natural Earth admin-1: ten departments, Brazzaville and Pointe-Noire.
Usage: python3 -I tools/content/batches/add_cg1.py <app_dir> tools/content/batches/coords/add_cg1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "cg", DATE)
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
    BK("black-moses", "Black Moses", "黑色摩西", "Petit Piment", "Alain Mabanckou", "阿兰·马班库", "2015", "fr", False),
    BK("travels-in-the-congo", "Travels in the Congo", "刚果之行", "Voyage au Congo", "André Gide", "安德烈·纪德", "1927", "fr", False),
]
OLD = []

places = [
    b.ORIG("cg-pointe-noire", "Pointe-Noire", "黑角", *C("cg-pointe-noire"),
        "The Republic of the Congo's second city and chief port, on the Atlantic coast. Alain Mabanckou grew up here and has set a whole cycle of novels in the city; Black Moses (Petit Piment, 2015) follows an orphan from the orphanage at Loango, on the outskirts, into the streets, gangs and brothels of Pointe-Noire in the 1970s and after. The English translation was longlisted for the International Booker Prize in 2017. The Republic of the Congo has no national list that can be used, so it is taken as a recognised classic. The photo shows a street in central Pointe-Noire with its blue-and-white minibuses. The pin is the city",
        "刚果共和国第二大城市和主要港口，在大西洋岸边。阿兰·马班库在这里长大，写了一整个以这座城市为背景的小说系列；《黑色摩西》（2015）跟着一个孤儿，从城郊卢安果的孤儿院走进 20 世纪 70 年代以后黑角的街头、帮派和妓院。英译本入围 2017 年国际布克奖长名单。刚果共和国没有可用的本国名单，所以作为公认的经典破例收入。照片是黑角市中心的一条街，路上跑着城里蓝白相间的小巴。图钉标在城里"),
    b.ORIG("cg-brazzaville", "Brazzaville", "布拉柴维尔", *C("cg-brazzaville"),
        "Capital of the Republic of the Congo, on the north bank of the Congo River facing Kinshasa, and in the 1920s the capital of French Equatorial Africa. André Gide arrived here on 14 August on his long journey of 1925-26 through the colony, with his young companion Marc Allégret, before heading north up the rivers to Ubangi-Shari, Chad and Cameroon. His diary, Travels in the Congo (Voyage au Congo, 1927), attacked the concession companies that forced Africans to gather rubber, comparing their forced labour to slavery, and fed the growing French criticism of colonialism. The Republic of the Congo has no national list that can be used, so it is taken as a recognised classic. The photo shows a district of Brazzaville from the air. The pin is the city",
        "刚果共和国首都，位于刚果河北岸，与金沙萨隔河相望，20 世纪 20 年代是法属赤道非洲的首府。1925 至 1926 年，安德烈·纪德带着年轻的伴侣马克·阿莱格雷穿越这片殖民地，8 月 14 日到达这里，随后沿河北上，去往乌班吉-沙里、乍得和喀麦隆。他的日记《刚果之行》（1927）抨击强迫非洲人采集橡胶的特许公司，把这种强迫劳动比作奴隶制，推动了法国国内对殖民主义的批评。刚果共和国没有可用的本国名单，所以这本书作为公认的经典破例收入。照片是从空中看到的布拉柴维尔城区。图钉标在城里"),
]

lines = [
    b.S("cg-black-moses-1", "black-moses", "cg-pointe-noire", "The novel as a whole", "全书",
        "In the 1970s, in the People's Republic of Congo, Moses, named by the orphanage priest Papa Moupelo with a long Lingala name meaning \"Thanks be to God, the black Moses is born on the earth of our ancestors\", grows up in the orphanage at Loango. When the socialist revolution comes, the kindly priest is sent away and the corrupt director Dieudonné Ngoulmoumako fills the place with his relatives. Moses takes revenge on the bullying twins Songi-Songi and Tala-Tala by lacing their food with hot pepper, earning the nickname Little Pepper, and then escapes with them to Pointe-Noire, where they live as a gang of petty thieves. At sixteen he is taken in by Maman Fiat 500, a Zairean madam, and her ten girls, the only family he will ever have, until the mayor, seeking re-election, has the Zairean prostitutes driven out and their house flattened, and Moses begins to lose his mind.",
        "20 世纪 70 年代，刚果人民共和国。孤儿院的神父穆佩洛爸爸给摩西起了个很长的林加拉语名字，意思是“感谢上帝，黑色的摩西诞生在我们祖先的土地上”；他在卢安果的孤儿院里长大。社会主义革命来了，善良的神父被打发走，腐败的院长迪厄多内·恩古尔穆马科把亲戚都塞进了孤儿院。摩西往欺负他的双胞胎松吉-松吉和塔拉-塔拉的饭里撒辣椒报了仇，得了个外号“小辣椒”，后来又和他们一起逃到黑角，结成一伙小偷过日子。十六岁时，扎伊尔老鸨“菲亚特 500 妈妈”和她手下的十个姑娘收留了他，成了他此生唯一的家；直到谋求连任的市长下令赶走扎伊尔妓女、推平了她们的房子，摩西从此开始神志失常。",
        ["Pointe-Noire"], ["黑角"], "https://thebookerprizes.com/the-booker-library/books/black-moses ; https://www.publishersweekly.com/9781620972939 ; https://www.full-stop.net/?p=34296 ; https://onartandaesthetics.com/2017/06/17/black-moses-by-alain-mabanckou-comedy-and-tragedy-from-the-african-samuel-beckett/ ; https://bookbrowse.com/bb_briefs/detail/index.cfm/ezine_preview_number/12444/black-moses ; https://www.goodreads.com/book/show/33950387"),
    b.S("cg-gide-1", "travels-in-the-congo", "cg-brazzaville", "The diary as a whole", "全书",
        "In 1925, aged fifty-five and already famous, Gide sets out with his companion Marc Allégret on a journey of nearly a year through French Equatorial Africa. From Brazzaville they travel by river and on foot through the Middle Congo and Ubangi-Shari, briefly into Chad, and out through Cameroon. What begins as a writer's diary of forests, rivers and villages turns into an indictment: Gide records the abuses of the great concession companies, which forced villagers to gather rubber, and he compares this forced labour to slavery.",
        "1925 年，已经成名、五十五岁的纪德带着伴侣马克·阿莱格雷踏上一段近一年的旅程，穿越法属赤道非洲。他们从布拉柴维尔出发，乘船、步行，穿过中刚果和乌班吉-沙里，短暂进入乍得，再经喀麦隆离开。这本日记起初记的是森林、河流和村庄，后来却变成了一份控诉：纪德记下了大特许公司的种种恶行——它们逼村民为其采集橡胶——并把这种强迫劳动比作奴隶制。",
        ["Brazzaville"], ["布拉柴维尔"], W + "Voyage_au_Congo"),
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

HEAD = "// Republic of the Congo, hand-written content (tools/content/batches/add_cg1.py, 2026-12-05).\n"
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
