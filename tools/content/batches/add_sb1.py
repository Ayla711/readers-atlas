"""12-04: Solomon Islands (tools/selection/sb.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No usable Solomon Islands national list was found, so the books are taken as
recognised classics (the 12-02 rule): James Jones's The Thin Red Line (1962; first among books set in the Solomon Islands
on thegreatestbooks.org, 2,613th overall; over 14,000 Goodreads ratings) and John Saunana's The Alternative (1980, the
first novel by a Solomon Islander); Jack London's South Sea Tales (already in the Fiji data) gets a new line for "Mauki".
Places, with the reason for each:
- Mount Austen: the battle behind the novel's "Dancing Elephant" and "Sea Slug" (real-life model; pin at Wikipedia's
  coordinates for the battle).
- Malaita: Mauki's home island, where the story begins and ends (in the book). Lord Howe (Ontong Java), where the
  middle of the story happens, is too small for Natural Earth's map.
- Honiara: King George VI School, the model for the novel's secondary school (real-life model).
The map (data/sb/geo.js) is Natural Earth admin-1: nine provinces and Honiara. Natural Earth gives Western province the
code SB-CH, as Choiseul; the map tells them apart by name and uses SB-WE for Western.
Usage: python3 -I tools/content/batches/add_sb1.py <app_dir> tools/content/batches/coords/add_sb1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sb", DATE)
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
    BK("thin-red-line", "The Thin Red Line", "细细的红线", None, "James Jones", "詹姆斯·琼斯", "1962", "en", False),
    BK("the-alternative-saunana", "The Alternative", "另一条路", None, "John Saunana", "约翰·绍纳纳", "1980", "en", False),
]
OLD = ["south-sea-tales"]

places = [
    b.PROTO("sb-mount-austen", "Mount Austen", "奥斯汀山", *C("sb-mount-austen"),
        "Jungle-covered height just inland from Honiara on Guadalcanal. From December 1942 to January 1943 American troops fought the Japanese here and on the neighbouring ridges called the Galloping Horse and the Sea Horse; James Jones took part as a soldier of the 25th Infantry Division. His novel The Thin Red Line (1962) follows C-for-Charlie Company through the campaign, and its \"Dancing Elephant\" and \"Sea Slug\" are the Galloping Horse and the Sea Horse under invented names. The novel is ranked first among books set in the Solomon Islands on thegreatestbooks.org (2,613th overall) and has more than 14,000 ratings on Goodreads; the Solomon Islands have no national list that can be used, so it is taken as a recognised classic. It was filmed in 1964 and again by Terrence Malick in 1998. The photo shows the Japanese peace memorial, dedicated in 1984 on Hill 35 at the foot of Mount Austen, looking over Honiara. The pin uses Wikipedia's coordinates for the battle",
        "瓜达尔卡纳尔岛上霍尼亚拉背后一片丛林覆盖的高地。1942 年 12 月到 1943 年 1 月，美军在这里以及旁边被称作“奔马”和“海马”的山梁上与日军作战；詹姆斯·琼斯作为第 25 步兵师的士兵参加了这场战斗。他的小说《细细的红线》（1962）跟着 C 连（“查理连”）走完这场战役，书里的“跳舞的大象”和“海参”就是换了名字的“奔马”和“海马”。thegreatestbooks.org 把它排在以所罗门群岛为背景的书第一位（总榜第 2613），Goodreads 上有一万四千多人评分；所罗门群岛没有可用的本国名单，所以作为公认的经典破例收入。小说 1964 年拍过电影，1998 年泰伦斯·马力克又拍了一次。照片是 1984 年建在奥斯汀山脚 35 号高地上的日本和平纪念园，俯瞰霍尼亚拉。图钉用的是维基百科给这场战役的坐标", region="SB-GU"),
    b.ORIG("sb-malaita", "Malaita", "马莱塔岛", *C("sb-malaita"),
        "The most populous island of the Solomon Islands, long a source of labour for the plantations of the Pacific. In Jack London's story \"Mauki\", from South Sea Tales (1911), Mauki is the son of the chief of Port Adams on Malaita, stolen as a boy by the bushmen of the interior and later signed on to work for a plantation company; after years of escaping and being caught he is sent to the trader Bunster on Lord Howe (Ontong Java), an atoll far to the north too small for this map, and in the end comes home to Malaita and makes himself a chief. The collection is taken as a recognised classic; its Fiji story \"The Whale Tooth\" is on the map of Fiji. The photo shows the coast of Malaita. The pin is the island",
        "所罗门群岛人口最多的岛，长期给太平洋各地的种植园输送劳工。杰克·伦敦《南海故事》（1911）里的短篇《毛基》中，毛基是马莱塔岛亚当斯港酋长的儿子，小时候被内陆山里的人掳走，后来又被签去给一家种植园公司干活；他一次次逃跑、一次次被抓回来，最后被送到远在北边的豪勋爵环礁（翁通爪哇）去给商人邦斯特干活——那座环礁太小，这张地图上画不出来——到头来，他回到马莱塔，自己当上了酋长。这部集子作为公认的经典破例收入；写斐济的那篇《鲸齿》在斐济的地图上。照片是马莱塔的海岸。图钉标在岛上"),
    b.PROTO("sb-honiara", "Honiara", "霍尼亚拉", *C("sb-honiara"),
        "Capital of the Solomon Islands, on the north coast of Guadalcanal. John Saunana, born in 1945 at Arosi on Makira, went to King George VI School here before studying at the University of Papua New Guinea; his novel The Alternative (1980), the first novel published by a Solomon Islander, follows a gifted boy through a mission primary school and the country's only secondary school, a thinly disguised version of King George VI. Saunana later became a politician. The Solomon Islands have no national list that can be used, so the novel is taken as a recognised classic. The photo shows Honiara and the Guadalcanal coast from the air. The pin is the city",
        "所罗门群岛的首都，在瓜达尔卡纳尔岛北岸。约翰·绍纳纳 1945 年生在马基拉岛的阿罗西，在这里上了乔治六世国王学校，后来到巴布亚新几内亚大学读书；他的小说《另一条路》（1980）是所罗门群岛人出版的第一部小说，跟着一个聪明的男孩从教会小学一路读到全国唯一的中学——这所中学就是稍加改装的乔治六世国王学校。绍纳纳后来从了政。所罗门群岛没有可用的本国名单，所以这部小说作为公认的经典破例收入。照片是从空中看到的霍尼亚拉和瓜达尔卡纳尔海岸。图钉标在城里", region="SB-CT"),
]

lines = [
    b.S("sb-thin-red-line-1", "thin-red-line", "sb-mount-austen", "The novel as a whole", "全书",
        "C-for-Charlie Company, draftees and hardened regulars together, lands on Guadalcanal behind the Marines and is sent against the hills held by the Japanese. There is no single hero: the story moves among Captain James Stein, the company's commander; its savage first sergeant, Welsh; the clerk, Corporal Fife; Private Bell, who receives a letter from his wife asking for a divorce; Doll, Witt and many more. Ordered to take the hill called the Dancing Elephant, Stein refuses to throw his men into a frontal attack and is removed from command by the battalion commander, Lieutenant Colonel Tall, and his replacement is removed in turn. Through the fighting each man learns that he faces the war alone.",
        "C 连里既有应征入伍的新兵，也有老练的职业兵；他们跟在海军陆战队后面登上瓜达尔卡纳尔，被派去进攻日军占据的山头。书里没有唯一的主角：故事在连长詹姆斯·斯坦上尉、凶悍的一级军士长韦尔什、文书菲夫下士、收到妻子来信要求离婚的二等兵贝尔，以及多尔、维特等许多人之间来回切换。奉命拿下名叫“跳舞的大象”的山头时，斯坦拒绝让手下正面强攻，被营长塔尔中校撤了职，接替他的人后来也被撤换。仗打下来，每个人都明白了：战争只能一个人独自承受。",
        ["Guadalcanal"], ["瓜达尔卡纳尔"], W + "The_Thin_Red_Line_(novel) ; https://www.ebsco.com/research-starters/literature-and-writing/thin-red-line-james-jones ; https://kirkusreviews.com/book-reviews/james-jones/thin-red-line/print ; https://historynet.com/thin-red-line-fact-and-fiction/ ; https://en.wikipedia.org/wiki/The_Thin_Red_Line_(1964_film)"),
    b.S("sb-mauki-1", "south-sea-tales", "sb-malaita", "\"Mauki\"", "《毛基》",
        "Mauki, a chief's son from Port Adams on Malaita, is stolen at seven by the bushmen and becomes the slave of the bush chief Fanfoa; when Fanfoa runs out of tobacco, Mauki is signed on with a recruiting schooner and put to work clearing jungle on a plantation in New Georgia. Homesick, he runs away again and again, by canoe and through the bush, and is always caught, until the company sends him to Lord Howe, the remote atoll where the brutal trader Bunster torments the islanders. When Bunster falls ill, Mauki takes his revenge with a mitten of ray-fish skin, sails the trader's cutter, loaded with rifles and tobacco, back to Malaita, shoots old Fanfoa and makes himself chief over the bush villages, where he grows fat and has four wives.",
        "毛基是马莱塔岛亚当斯港酋长的儿子，七岁时被山里人掳走，成了山地酋长凡福阿的奴隶；凡福阿的烟草用光了，就把毛基签给一条招工的帆船，送到新乔治亚的种植园去开荒。他想家，一次又一次地坐独木舟、钻丛林逃跑，每次都被抓回来，最后公司把他送到偏远的豪勋爵环礁，那里有个残暴的商人邦斯特，整天折磨岛民。邦斯特病倒后，毛基戴上鳐鱼皮手套报了仇，驾着装满步枪和烟草的商人小帆船回到马莱塔，开枪打死老凡福阿，自己当上了山里各村的酋长，从此发了福，娶了四个老婆。",
        ["Malaita"], ["马莱塔"], "https://www.gutenberg.org/ebooks/1208"),
    b.S("sb-alternative-1", "the-alternative-saunana", "sb-honiara", "The novel as a whole", "全书",
        "Maduru, a clever and arrogant boy, wins a place at a mission school on a neighbouring island, where he refuses to play the Virgin Mary in the Christmas pageant and quarrels with the headmaster's kind wife. He goes on to the only secondary school in the Solomon Islands, a British-style boarding school where the other boys plot to get him punished. In 1968, stirred by news of student revolts abroad, the pupils demand that a teacher be removed; the headmaster refuses and Maduru leads the revolt. As independence approaches, he is torn between the white world he has been taught to admire and his own people.",
        "马杜鲁聪明又傲慢，考进了邻岛的一所教会学校；在那里，他拒绝在圣诞剧里演圣母马利亚，还跟待他不错的校长夫人闹翻了。后来他升入所罗门群岛唯一的中学——一所英国式的寄宿学校，同宿舍的男孩们设计让他受罚。1968 年，受到海外学潮的鼓动，学生们要求撤换一位老师；校长不答应，马杜鲁就带头闹了起来。独立的日子越来越近，他在学校教他仰慕的白人世界和自己的族人之间左右为难。",
        ["Solomon Islands"], ["所罗门群岛"], W + "John_Saunana ; https://www.themodernnovel.org/?p=5987 ; https://ayearofreadingtheworld.com/2012/07/03/solomon-islands-between-two-worlds ; https://solomonencyclopaedia.net/biogs/E000675b.htm"),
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

HEAD = "// Solomon Islands, hand-written content (tools/content/batches/add_sb1.py, 2026-12-04).\n"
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
