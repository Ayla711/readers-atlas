"""12-04: Panama (tools/selection/pa.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No Panamanian national list was found and no book set here has two lines of evidence, so
three books are taken as recognised classics (the 12-02 rule): John le Carré's The Tailor of Panama (1996), Jane
Bowles's Two Serious Ladies (1943; first among books set in Panama on thegreatestbooks.org, 1,257th overall) and
Cristina Henríquez's The Great Divide (2024).
Places, with the reason for each:
- Panama City: Pendel & Braithwaite on the Vía España (in the book).
- Colón: where Mrs Copperfield meets Pacifica (in the book); the Wikipedia point falls 0.4 km off the Natural Earth
  coastline, so its region is given as Colón.
- Culebra Cut: where Omar works as a digger (in the book).
The map (data/pa/geo.js) is Natural Earth admin-1: nine provinces and three indigenous comarcas, renamed Guna Yala,
Emberá-Wounaan and Ngäbe-Buglé (Natural Earth predates the 2014 province of Panamá Oeste).
Usage: python3 -I tools/content/batches/add_pa1.py <app_dir> tools/content/batches/coords/add_pa1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "pa", DATE)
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
    BK("tailor-of-panama", "The Tailor of Panama", "巴拿马裁缝", None, "John le Carré", "约翰·勒卡雷", "1996", "en", False, ["Pendel & Braithwaite"]),
    BK("two-serious-ladies", "Two Serious Ladies", "两个严肃的女人", None, "Jane Bowles", "简·鲍尔斯", "1943", "en", False, ["Three Serious Ladies"]),
    BK("great-divide-henriquez", "The Great Divide", "大分界", None, "Cristina Henríquez", "克里斯蒂娜·恩里克斯", "2024", "en", False, ["La gran división"]),
]
OLD = []

places = [
    b.ORIG("pa-panamacity", "Panama City", "巴拿马城", *C("pa-panamacity"),
        "Capital and largest city of Panama, at the Pacific entrance of the canal; it was founded in 1519 by the Spanish conquistador Pedro Arias Dávila. John le Carré visited Panama five times to research The Tailor of Panama (1996), a novel inspired by Graham Greene's Our Man in Havana. Its hero, Harry Pendel, runs the bespoke tailoring house of Pendel & Braithwaite on the Vía España, where the president of Panama and the American commanding general come for their fittings; it is an ex-convict's invention, and so, soon, is the intelligence he sells to a British spy. Panama has no national list, so the novel is taken as a recognised modern classic. The photo shows the Vía España near the Church of El Carmen. The pin is the city",
        "巴拿马的首都和最大城市，在运河的太平洋入口，1519 年由西班牙征服者佩德罗·阿里亚斯·达维拉建立。约翰·勒卡雷为写《巴拿马裁缝》（1996）五次来到巴拿马，这部小说的灵感来自格雷厄姆·格林的《我们在哈瓦那的人》。主人公哈里·彭德尔在西班牙大道上开着“彭德尔与布雷思韦特”高级定制裁缝店，巴拿马总统和美军司令都来这里量体裁衣；这家店其实是一个前囚犯编出来的，没过多久，他卖给英国间谍的情报也是编出来的。巴拿马没有本国名单，所以这部小说作为公认的现代经典破例收入。照片是卡门教堂附近的西班牙大道。图钉标在城里"),
    b.ORIG("pa-colon", "Colón", "科隆", *C("pa-colon"),
        "City and seaport on the Caribbean, near the Atlantic entrance to the Panama Canal; capital of Colón Province and traditionally Panama's second city, built on the Manzanillo Peninsula, once an island. Jane Bowles's only novel, Two Serious Ladies (1943), sends Mrs Frieda Copperfield here with her husband: she hates the heat, the mosquitoes and Colón itself, and the cheap hotel he chooses instead of the only decent one, but there she finds Pacifica, a young prostitute, and leaves her husband for her. Little noticed on publication, the book became a modernist cult classic; Tennessee Williams called her the most important writer of prose fiction in modern American letters, and thegreatestbooks.org ranks it first among books set in Panama (1,257th overall). Panama has no national list, so it is taken as a recognised classic. The photo shows old houses on Avenida Santa Isabel in Colón. The pin is the city",
        "加勒比海边的城市和海港，靠近巴拿马运河的大西洋入口；科隆省首府，历来是巴拿马第二大城市，建在曼萨尼约半岛上（从前是一座岛）。简·鲍尔斯唯一的长篇小说《两个严肃的女人》（1943）让弗里达·科珀菲尔德太太随丈夫来到这里：她讨厌炎热、蚊子和科隆这座城，也讨厌丈夫不住城里唯一像样的旅馆、偏挑了一家廉价旅店；可就在这里，她遇到了年轻的妓女帕西菲卡，为她离开了丈夫。这本书出版时没什么人注意，后来成了现代主义的经典奇书；田纳西·威廉斯称她是现代美国文学中最重要的散文小说作家，thegreatestbooks.org 把它排在以巴拿马为背景的书的第一位（总榜第 1257）。巴拿马没有本国名单，所以作为公认的经典破例收入。照片是科隆圣伊莎贝尔大道的老房子。图钉标在城里", region="PA-3"),
    b.ORIG("pa-culebra", "Culebra Cut", "库莱布拉水道", *C("pa-culebra"),
        "Artificial valley that carries the Panama Canal through the Continental Divide, 12.6 km from the Pedro Miguel lock to the Chagres arm of Gatún Lake, with its water 26 m above sea level; from 1915 to 2000 it was called the Gaillard Cut, after the US Army engineer Major David du Bose Gaillard. Cutting it was one of the great engineering feats of its time. Cristina Henríquez, an American writer whose father is from Panama, sets The Great Divide (2024) in 1907, when the work was at its height: Omar, the son of a Panamanian fisherman, takes a job as a digger in the Culebra Cut beside workers from Barbados, Jamaica, Haiti, Martinique and Puerto Rico. Panama has no national list, so the novel, a Read with Jenna book club pick with more than 30,000 Goodreads ratings, is taken as a recognised modern work. The photo shows Gold Hill and the Centennial Bridge from the cut. The pin is the cut",
        "把巴拿马运河送过大陆分水岭的一条人工河谷，从佩德罗·米格尔船闸到加通湖的查格雷斯河湾长 12.6 公里，水面高出海平面 26 米；1915 至 2000 年以美国陆军工程师戴维·杜博斯·盖拉德少校的名字叫盖拉德水道。开凿它是当时最伟大的工程壮举之一。父亲来自巴拿马的美国作家克里斯蒂娜·恩里克斯把《大分界》（2024）放在 1907 年，工程最紧张的时候：巴拿马渔夫的儿子奥马尔在库莱布拉水道找了份挖土的活，身边是来自巴巴多斯、牙买加、海地、马提尼克和波多黎各的工人。巴拿马没有本国名单，所以这部小说（“与詹娜共读”书单之选，Goodreads 上三万多人评分）作为公认的现代作品破例收入。照片是从水道里看金山和百年大桥。图钉标在水道上"),
]

lines = [
    b.S("pa-tailor-1", "tailor-of-panama", "pa-panamacity", "The novel as a whole", "全书",
        "Harry Pendel, a British expatriate in Panama City, runs the tailoring house of Pendel & Braithwaite, where everyone who matters in the country comes to be fitted, from the president to the general in charge of the US Southern Command. His wife and children do not know that almost everything about him is invented: there never was a Mr Braithwaite, and Harry learned to cut cloth in an English prison. When Andy Osnard, a young MI6 officer sent to Panama to protect British interests in the canal, walks into the shop, he threatens to expose him unless he becomes a spy; deep in debt, Harry begins to tailor his intelligence to order, and his fabrications grow until, at the end, the US military launches another invasion of Panama, and Harry watches the destruction from the window of his house.",
        "哈里·彭德尔是住在巴拿马城的英国侨民，开着“彭德尔与布雷思韦特”裁缝店，国内有头有脸的人都来这里做衣服，从总统到美军南方司令部的将军。他的妻子儿女不知道，他身上几乎一切都是编的：从来就没有什么布雷思韦特先生，哈里的裁缝手艺是在英国监狱里学的。年轻的军情六处特工安迪·奥斯纳德被派到巴拿马，保护英国在运河上的利益；他走进这家店，威胁要揭穿哈里，除非他当间谍。债台高筑的哈里开始按订单“裁剪”情报，他编的东西越来越多，到最后，美军又一次入侵巴拿马，哈里从自家窗口看着眼前的毁灭。",
        ["Panama City"], ["巴拿马城"], W + "The_Tailor_of_Panama ; https://content.time.com/time/subscriber/article/0,33009,985394,00.html ; https://kirkusreviews.com/book-reviews/john-le-carre/the-tailor-of-panama"),
    b.S("pa-tsl-1", "two-serious-ladies", "pa-colon", "Part two", "第二部",
        "Mrs Copperfield goes with her husband on a trip to Panama, though she does not want to. On the boat a fellow passenger tells her that Colón is full of nothing but half-breeds and monkeys, and once there she dislikes the heat, the mosquitoes and the town itself, and above all her husband's refusal to stay at the only decent hotel. While he goes sightseeing she drifts through the bars, and at the run-down hotel he has chosen, run by Mrs Quill, she meets Pacifica, a young prostitute; in her company and in that seedy world of bars and brothels she finds what she has been looking for, and she abandons her husband to stay with Pacifica.",
        "科珀菲尔德太太随丈夫去巴拿马旅行，虽然她并不想去。船上一位旅客告诉她，科隆满街都是混血儿和猴子；到了那里，她讨厌炎热、蚊子和这座小城，最讨厌的是丈夫不肯住城里唯一像样的旅馆。丈夫四处观光，她却在酒吧间流连；在丈夫挑的、奎尔太太开的那家破旧旅店里，她遇到了年轻的妓女帕西菲卡。在她身边、在那个酒吧和妓院的乌烟瘴气的世界里，她找到了一直在寻找的东西，于是抛下丈夫，留下来和帕西菲卡在一起。",
        ["Colón"], ["科隆"], "https://www.themodernnovel.org/?p=16283 ; https://www.loa.org/?p=3533 ; https://fiftybooksproject.blogspot.com/2024/06/two-serious-ladies-by-jane-bowles.html ; https://www.bokus.com/forfattare/jane-bowles"),
    b.S("pa-gd-1", "great-divide-henriquez", "pa-culebra", "The novel as a whole", "全书",
        "In 1907, with work on the canal well under way, sixteen-year-old Ada Bunting arrives in Panama from Barbados as a stowaway, among thousands of West Indians looking for work, to earn money for her sister Millicent's surgery. Francisco Aquino, a fisherman born and bred in Panama City who resents the foreign powers carving up his country, cannot forgive his son Omar for taking a job as a digger in the Culebra Cut, a notoriously hard place to work. Around them move John Oswald, a scientist set on wiping out malaria, and the people of a town who fight against being moved to make way for the canal.",
        "1907 年，运河工程正如火如荼，十六岁的艾达·邦廷作为偷渡客从巴巴多斯来到巴拿马，和成千上万找活干的西印度群岛人一起，想挣钱给妹妹米莉森特做手术。弗朗西斯科·阿基诺是土生土长的巴拿马城渔夫，痛恨外国势力瓜分自己的国家，不能原谅儿子奥马尔去库莱布拉水道当挖土工——那是出了名难干的工地。他们身边还有一心要消灭疟疾的科学家约翰·奥斯瓦尔德，以及为不让家乡给运河让路而抗争的一个小镇上的人。",
        ["Culebra Cut"], ["库莱布拉水道"], "https://books.apple.com/ar/book/the-great-divide/id6450923658 ; https://www.bookreporter.com/reviews/the-great-divide ; https://kirkusreviews.com/book-reviews/cristina-henriquez/the-great-divide-henriquez/print ; https://www.pressreader.com/usa/the-day/20240324/282080576833062"),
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

HEAD = "// Panama, hand-written content (tools/content/batches/add_pa1.py, 2026-12-04).\n"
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
