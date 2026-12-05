"""12-04: Eritrea (tools/selection/er.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Eritrean national list was found and no book qualifies; the books on thegreatestbooks.org
set in Eritrea are mostly non-fiction or set elsewhere. Two Italian novels set in Eritrea are taken under the 12-04 rule:
Erminia Dell'Oro's Asmara addio (1988) and Carlo Lucarelli's L'ottava vibrazione (2008).
Places, with the reason for each:
- Asmara: where the family of Asmara addio lives (in the book).
- Massawa: where L'ottava vibrazione is set, January 1896 (in the book).
The map (data/er/geo.js) is Natural Earth admin-1: six regions. Natural Earth's iso_3166_2 codes for four Eritrean
regions are shifted against their shapes; the countries.json entry maps each shape to its true region (checked against
gn_name and the position of Asmara and Massawa).
Usage: python3 -I tools/content/batches/add_er1.py <app_dir> tools/content/batches/coords/add_er1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "er", DATE)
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
    BK("asmara-addio", "Asmara addio", "再见，阿斯马拉", None, "Erminia Dell'Oro", "埃尔米尼娅·戴洛罗", "1988", "it", False, ["Asmara, addio", "Goodbye Asmara"]),
    BK("ottava-vibrazione", "L'ottava vibrazione", "第八次震动", None, "Carlo Lucarelli", "卡洛·卢卡雷利", "2008", "it", False, ["The Eighth Vibration", "La huitième vibration", "Ualla"]),
]
OLD = []

places = [
    b.ORIG("er-asmara", "Asmara", "阿斯马拉", *C("er-asmara"),
        "Capital of Eritrea, on the highland plateau more than 2,000 m above sea level; much of it was built under Italian rule, and its many modernist buildings of the 1930s were inscribed as a UNESCO World Heritage Site in 2017, as \"Asmara: A Modernist African City\". Erminia Dell'Oro was born here in 1938, the granddaughter of one of the first Italian settlers, and lived here until she was twenty. Her first novel, Asmara addio (1988), draws on her own family's story in the city and won the first-book prize of the Donna Città di Roma award in 1989. Eritrea has no national list, so the novel is taken under the 12-04 rule to cover the rest of the world. The photo shows Harnet Avenue, the city's main street. The pin is the city",
        "厄立特里亚的首都，位于海拔两千多米的高原上；城市大半建于意大利统治时期，大批 20 世纪 30 年代的现代主义建筑在 2017 年以“阿斯马拉：非洲的现代主义城市”之名列入联合国教科文组织世界遗产。埃尔米尼娅·戴洛罗 1938 年生在这里，是最早一批意大利移民的孙女，在这里一直住到二十岁。她的第一部小说《再见，阿斯马拉》（1988）取材于自己家族在这座城市的故事，1989 年获罗马城女性奖的处女作奖。厄立特里亚没有本国名单，这部小说按 12-04 的规则（剩下的国家尽量补上）收入。照片是城中的主街哈尔内特大道。图钉标在城里"),
    b.ORIG("er-massawa", "Massawa", "马萨瓦", *C("er-massawa"),
        "Port town on the Red Sea coast of Eritrea, its old town built on islands joined to the mainland by causeways; Italy took it in 1885 and made it the first capital of its colony of Eritrea. Carlo Lucarelli, one of Italy's best-known crime writers, set his historical novel L'ottava vibrazione (2008) here in January 1896, as Italian troops land on their way to the defeat at Adwa; he thanks the historians Angelo Del Boca and Nicola Labanca for reading it before publication. Eritrea has no national list, so the novel is taken under the 12-04 rule to cover the rest of the world. The photo shows the historic centre on Massawa Island. The pin is the town",
        "厄立特里亚红海岸边的港口城镇，老城建在几座小岛上，由堤道与陆地相连；意大利 1885 年占领这里，把它定为厄立特里亚殖民地最早的首府。意大利最知名的犯罪小说家之一卡洛·卢卡雷利，把历史小说《第八次震动》（2008）放在 1896 年 1 月的马萨瓦：意大利军队在这里登陆，奔向阿杜瓦的惨败；他在书里感谢历史学家安杰洛·德尔博卡和尼古拉·拉班卡在出版前替他审读。厄立特里亚没有本国名单，这部小说按 12-04 的规则（剩下的国家尽量补上）收入。照片是马萨瓦岛上的老城。图钉标在城里"),
]

lines = [
    b.S("er-asmara-addio-1", "asmara-addio", "er-asmara", "The novel as a whole", "全书",
        "The novel follows a family of Italian settlers in Asmara across nearly a century, drawn from the author's own: from the first colonists who came at the end of the nineteenth century, through the Italian invasion of Ethiopia in 1936, when, in one chapter, aircraft drop poison gas on Ethiopian fighters near Lake Ashenge, to Eritrea's forced annexation by Haile Selassie's Ethiopia and the long war for independence. Its Asmara is a colonial city divided by race: for the settlers there are Sunday horse races at the Campo Polo and card games and dances at the Italian club, while Eritreans may not walk on the main street of the Italian quarter and are kept apart in Abbashawel. Beside the settlers stand Eritrean women such as Sahira, a Bilen maid in the Conti household, killed by an Italian man after she ends their affair.",
        "小说以作者自己的家族为原型，写一个意大利移民家庭在阿斯马拉将近一百年的经历：从 19 世纪末最早来到这里的殖民者，到 1936 年意大利入侵埃塞俄比亚——其中一章写飞机在阿申盖湖附近向埃塞俄比亚战士投下毒气——再到海尔·塞拉西的埃塞俄比亚强行吞并厄立特里亚，以及漫长的独立战争。书里的阿斯马拉是一座按种族隔开的殖民城市：移民们星期天在马球场看赛马，在意大利俱乐部打牌跳舞，而厄立特里亚人不许走上意大利城区的主街，被隔离在城边的阿巴沙韦尔。移民们身边站着厄立特里亚女人，比如孔蒂家的比伦族女佣萨希拉——她和一个意大利男人断了关系，被他杀死。",
        ["Asmara"], ["阿斯马拉"], "https://core.ac.uk/download/478420751.pdf ; " + W + "Erminia_Dell%27Oro ; https://iperstoria.it/article/download/639/665/1920 ; https://erudit.org/en/revue/ela/2012/v/n33/1018682ar.pdf"),
    b.S("er-ottava-1", "ottava-vibrazione", "er-massawa", "The novel as a whole", "全书",
        "In January 1896 an Italian expeditionary force lands at Massawa, sixty days before the army is destroyed by the forces of Menelik II at Adwa, one of the worst defeats of European colonialism. In the heat of the town, sensual and cosmopolitan, everyone's fate becomes entangled: the novel passes from voice to voice, each character telling their own story, in a mixture of Italian dialects and African languages. Among them is a young woman called Ualla, a Tigrinya word for a street urchin. In Massawa everything seems to stand still until the great defeat, and the novel shows without censorship the violence of the colony and the idleness of its officials.",
        "1896 年 1 月，意大利远征军在马萨瓦登陆——六十天后，这支军队将在阿杜瓦被孟尼利克二世的军队击溃，那是欧洲殖民史上最惨重的失败之一。在这座感官的、四方杂处的炎热小城里，所有人的命运缠在一起：小说从一个声音换到另一个声音，每个人物讲自己的故事，意大利各地方言和非洲语言混在一起。其中有一个叫乌阿拉的年轻女人——“乌阿拉”在提格利尼亚语里指街头的野丫头。马萨瓦的一切仿佛静止不动，直到那场大败；小说毫不讳饰地写出殖民地的暴力和官员的懒散。",
        ["Massawa"], ["马萨瓦"], "https://www.sololibri.net/L-ottava-vibrazione-di-Carlo.html ; https://www.goodreads.com/book/show/21794380 ; https://www.einaudi.it/content/uploads/estratti/978880622036PCA.pdf ; https://www.critiqueslibres.com/livre/41523-la-huitieme-vibration-lucarelli-carlo"),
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

HEAD = "// Eritrea, hand-written content (tools/content/batches/add_er1.py, 2026-12-04).\n"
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
