"""12-03: Nicaragua (tools/selection/ni.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and said on 12-03 that fewer is fine where few qualify). No national list of
Nicaraguan books was found, and no Nicaraguan book is on the three Spanish-language lists used for South America
(El Mundo 2001, Semana 2007, El País 2016). No book qualifies under the rules. As the reader decided on 12-02, recognised
classics are taken as exceptions: Sergio Ramírez's Margarita, está linda la mar (Alfaguara Prize 1998), Rubén Darío's
Azul... and Ernesto Cardenal's The Gospel in Solentiname. All given as scene notes. Places, with the reason for each:
- León: Margarita, está linda la mar.  - León Cathedral (pilgrimage): Darío's tomb.
- Solentiname Islands: where The Gospel in Solentiname was recorded; Cardenal's ashes are buried there.
The map (data/ni/geo.js) is Natural Earth admin-1 (15 departments and 2 autonomous regions), which matches Nicaragua's
outline in the China view.
Usage: python3 -I tools/content/batches/add_ni1.py <app_dir> tools/content/batches/coords/add_ni1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ni", DATE)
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
    BK("margarita-esta-linda-la-mar", "Margarita, How Beautiful the Sea", "玛格丽特，大海多美", "Margarita, está linda la mar", "Sergio Ramírez", "塞尔希奥·拉米雷斯", "1998", "es", False, ["Rigoberto López Pérez", "Capitán Prío", "Margarita Debayle"]),
    BK("azul-dario", "Azul...", "蓝", "Azul...", "Rubén Darío", "鲁文·达里奥", "1888", "es", True, ["Azul", "Blue"]),
    BK("the-gospel-in-solentiname", "The Gospel in Solentiname", "索伦蒂纳梅的福音", "El Evangelio en Solentiname", "Ernesto Cardenal", "埃内斯托·卡德纳尔", "1975", "es", False, ["Solentiname"]),
]
OLD = []

places = [
    b.ORIG("ni-leon", "León", "莱昂", *C("ni-leon"),
        "Colonial city in western Nicaragua, the country's second largest. Sergio Ramírez's Margarita, How Beautiful the Sea (1998), one of the two winners of the first Alfaguara Prize, is set here in two times: in 1907, when Rubén Darío comes home from Europe to a hero's welcome, and in 1956, when a group of friends who meet at a café plan to kill the dictator Anastasio Somoza García during a visit to the city. Ramírez won the Cervantes Prize in 2017. The photo shows a street in the old centre. The pin is the city",
        "尼加拉瓜西部的殖民古城，全国第二大城市。塞尔希奥·拉米雷斯的《玛格丽特，大海多美》（1998）是第一届阿尔法瓜拉小说奖的两部获奖作之一，故事在这里分两个年代展开：1907 年，鲁文·达里奥从欧洲回乡，受到英雄般的欢迎；1956 年，常在一家咖啡馆聚会的几个朋友密谋趁独裁者阿纳斯塔西奥·索摩查·加西亚来访时刺杀他。拉米雷斯 2017 年获塞万提斯奖。照片是老城区的一条街。图钉标在城里"),
    b.PIL("ni-leon-cathedral", "León Cathedral: Rubén Darío's tomb", "莱昂大教堂：鲁文·达里奥之墓", *C("ni-leon-cathedral"),
        "The cathedral of León, built between 1747 and 1814 and now a UNESCO World Heritage Site. Rubén Darío (1867–1916), the leading poet of Spanish-language modernismo, was born in Metapa but grew up in León, raised by his great-aunt and her husband, and died here in 1916; he was buried in the cathedral on 13 February, at the foot of the statue of Saint Paul, beneath the figure of a lion. His Azul... (1888), stories and poems published in Valparaíso in Chile, is usually taken as the book that began modernismo. The photo shows the cathedral in 1907, the year Darío came home",
        "莱昂的主教座堂，1747 到 1814 年建成，现为联合国教科文组织世界遗产。鲁文·达里奥（1867—1916）是西班牙语现代主义诗歌的领袖，生在梅塔帕，却是在莱昂由姨外婆夫妇养大的，1916 年也死在这里；2 月 13 日他被葬进这座教堂，在圣保罗像脚下，上面卧着一头狮子像。他在智利瓦尔帕莱索出版的小说诗歌集《蓝》（1888）通常被看作现代主义的开端。照片是 1907 年、达里奥回乡那一年的大教堂",
        ["azul-dario"]),
    b.ORIG("ni-solentiname", "Solentiname Islands", "索伦蒂纳梅群岛", *C("ni-solentiname"),
        "Archipelago in the south of Lake Nicaragua. The priest and poet Ernesto Cardenal lived here from 1965 to 1977 and founded a Christian community of peasants, which grew into a colony of primitivist painters. The Gospel in Solentiname (1975–1977) records the peasants' discussions of the gospels at Sunday mass, readings in which God takes the side of the poor. Somoza's National Guard burned the community in 1977; when Cardenal died in 2020, his ashes were buried here, as he had asked. The photo shows the altar of the church of Santa María de Solentiname. The pin is the islands",
        "尼加拉瓜湖南部的群岛。神父兼诗人埃内斯托·卡德纳尔 1965 到 1977 年住在这里，建了一个农民的基督教团体，后来又发展成一个原始派画家的村落。《索伦蒂纳梅的福音》（1975—1977）记录的就是农民们在主日弥撒上讨论福音书的对话，读出来的上帝站在穷人一边。1977 年索摩查的国民警卫队烧毁了这个团体；卡德纳尔 2020 年去世后，按他的心愿，骨灰葬在这里。照片是索伦蒂纳梅圣母堂的祭坛。图钉标在群岛"),
]

lines = [
    b.S("ni-ml-1", "margarita-esta-linda-la-mar", "ni-leon", "The novel as a whole", "全书",
        "In León in 1956, Captain Prío's café is where a group of old talkers meets, and from it they watch the dictator Somoza and his wife arrive in style. Around the same table the poet Rigoberto and his friends plot to shoot Somoza at a dinner in his honour; Rigoberto gets in and fires, and is himself shot down by the guards. Between these chapters the novel goes back to 1907, when Darío returns to the same city and is received with honours.",
        "1956 年的莱昂，普里奥船长的咖啡馆是一群老聊友聚会的地方，他们从这里看着独裁者索摩查和夫人排场十足地进城。也是围着这张桌子，诗人里戈韦托和朋友们密谋在为索摩查举行的晚宴上开枪；里戈韦托混了进去开了枪，自己也被卫兵打死。这些章节之间，小说一次次回到 1907 年：达里奥回到同一座城，受到盛大的迎接。",
        ["León"], ["莱昂"], "https://es.wikipedia.org/wiki/Margarita,_est%C3%A1_linda_la_mar"),
    b.S("ni-az-1", "azul-dario", "ni-leon-cathedral", "The book as a whole", "全书",
        "A slim book of short stories and poems that Darío, then a young journalist in Chile, published in Valparaíso in July 1888. Drawing on French literature, it brought new forms into Spanish, among them the sonnet in alexandrines, and is usually taken as the start of modernismo; for Darío, blue was the colour of dreams and of art.",
        "一本薄薄的小说诗歌集，是年轻的达里奥在智利当记者时，1888 年 7 月在瓦尔帕莱索出版的。它取法法国文学，把新的诗体带进了西班牙语，其中就有亚历山大体的十四行诗，通常被看作现代主义的开端；在达里奥看来，蓝色是梦的颜色，是艺术的颜色。",
        ["modernismo"], ["现代主义"], "https://es.wikipedia.org/wiki/Azul..."),
    b.S("ni-gs-1", "the-gospel-in-solentiname", "ni-solentiname", "The book as a whole", "全书",
        "Every Sunday in Solentiname, instead of a sermon, Cardenal held a dialogue on the gospel reading with the peasants and fishermen of the islands, at first keeping their comments in his memory and later taping them. In their words the story of Jesus became a story about their own poverty and about the Somoza dictatorship, and God a God who sides with the poor.",
        "在索伦蒂纳梅，每个星期天卡德纳尔都不讲道，而是和岛上的农民、渔民就当天的福音对话；起初他凭记忆记下大家的话，后来用录音机录下来。在他们口中，耶稣的故事变成了关于他们自己的贫穷、关于索摩查独裁的故事，上帝也成了站在穷人一边的上帝。",
        ["Solentiname"], ["索伦蒂纳梅"], "https://en.wikipedia.org/wiki/The_Gospel_in_Solentiname ; https://solentiname.substack.com/p/solentiname-lectionary (Cardenal's introduction)"),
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

HEAD = "// Nicaragua, hand-written content (tools/content/batches/add_ni1.py, 2026-12-03).\n"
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
