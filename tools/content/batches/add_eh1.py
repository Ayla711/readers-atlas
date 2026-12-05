"""12-05: Western Sahara (tools/selection/eh.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Sanmao's Stories of the Sahara and J. M. G. Le Clézio's Desert are taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- El Aaiún: the town where Sanmao and José lived in 1974-75 (in the book).
- Smara: Ma al-Aynayn's holy city, where Nour's tribe gathers (in the book).
The map (data/eh/geo.js) is Natural Earth admin-1: one region for the whole territory, south of 27 deg 40 min N (the line China's standard map draws between Morocco and Western Sahara): Natural Earth's Western Sahara unit plus the parts of its Moroccan units (MA-14, MA-15, MA-16) that lie south of that line.
Usage: python3 -I tools/content/batches/add_eh1.py <app_dir> tools/content/batches/coords/add_eh1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "eh", DATE)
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
    BK("stories-of-the-sahara", "Stories of the Sahara", "撒哈拉的故事", "撒哈拉的故事", "Sanmao", "三毛", "1976", "zh", False, ["Sahara Stories", "撒哈拉的故事", "San Mao", "Echo Chen"]),
    BK("desert-le-clezio", "Desert", "沙漠", "Désert", "J. M. G. Le Clézio", "勒克莱齐奥", "1980", "fr", False, ["Désert", "Le Clezio"]),
]
OLD = []

places = [
    b.ORIG("eh-laayoune", "El Aaiún (Laayoune)", "阿尤恩（阿雍）", *C("eh-laayoune"),
        "Largest town of Western Sahara, a few kilometres inland from the Atlantic, built up by Spain as the capital of its colony of Spanish Sahara. In 1974 the Taiwanese writer Sanmao (Chen Ping, 1943-1991) came here from Madrid to join José María Quero, who had taken a job at the phosphate mines; they married in the town that year and lived in a small house on its edge until late 1975, when Spain withdrew and they left for the Canary Islands. Her sketches of that life, collected as Stories of the Sahara (1976), made her famous across the Chinese-speaking world; she called the town A-yong. Western Sahara has no national list that can be used, so it is taken as a recognised classic. The photo shows the town's central square at night from the air. The pin is the town",
        "西撒哈拉最大的城镇，离大西洋海岸几公里，西班牙把它建成西属撒哈拉殖民地的首府。1974 年，台湾作家三毛（陈平，1943-1991）从马德里来到这里，与在磷矿找了工作的荷西·马利安·葛罗会合；两人当年在镇上结婚，住在镇子边缘的一间小房子里，直到 1975 年底西班牙撤离，才搬去加那利群岛。她把这段生活写成一篇篇散文，结集为《撒哈拉的故事》（1976），从此风靡华文世界；书里把这座小镇叫作“阿雍”。西撒哈拉没有可用的本地名单，所以作为公认的经典破例收入。照片是夜里从空中看到的镇中心广场。图钉标在镇上"),
    b.ORIG("eh-smara", "Smara", "斯马拉", *C("eh-smara"),
        "Desert town in the Saguia el-Hamra, the northern part of Western Sahara, founded in 1898 as an oasis for travellers; in 1902 the religious leader Ma al-Aynayn made it his capital and holy city, from which he led resistance to French expansion. French troops sacked it in 1913. J. M. G. Le Clézio, who received the Nobel Prize in Literature in 2008, set one of the two stories of his novel Desert (1980) among the nomads who gathered here around the sheikh; the book won the first Grand Prix Paul Morand of the Académie française and is often called his breakthrough. Western Sahara has no national list that can be used, so it is taken as a recognised classic. The photo shows the main road through the town. The pin is the town",
        "西撒哈拉北部萨基亚阿姆拉地区的沙漠城镇，1898 年作为旅人的绿洲建起；1902 年宗教领袖马·艾宁把它定为都城和圣城，从这里领导抵抗法国扩张。1913 年法军几乎把它夷为平地。2008 年诺贝尔文学奖得主勒克莱齐奥在小说《沙漠》（1980）里，把两条故事线中的一条放在聚集到这位谢赫身边的游牧部落中间；这本书获得法兰西学术院首届保罗·莫朗大奖，常被视为他的成名作。西撒哈拉没有可用的本地名单，所以作为公认的经典破例收入。照片是穿过镇子的大路。图钉标在镇上"),
]

lines = [
    b.S("eh-sahara-1", "stories-of-the-sahara", "eh-laayoune", "“Building a Home” and other stories", "《白手成家》等篇",
        "Sanmao arrives at the edge of the desert town with her suitcase and finds the home José has rented: a small concrete house with an arched door, facing a rubbish dump and the dunes, among tents, tin shacks, camels and goats. With little water, power or money, the two furnish it from scratch, with a desk made of coffin boards, and José gives her a camel skull as a wedding present. The other stories turn to the Sahrawi neighbours who borrow everything, her makeshift clinic, a child bride's wedding, and, as Spain prepares to leave, the growing tension in the town.",
        "三毛提着箱子来到沙漠小镇的边缘，看到荷西租下的家：一间有拱门的空心砖小房子，正对着一片垃圾场和沙丘，四周是帐篷、铁皮小屋、骆驼和羊群。水、电、钱都很少，两人白手起家，用棺材板做了书桌；荷西送她的结婚礼物是一具骆驼头骨。其他篇章写什么都要借的撒哈拉威邻居、她临时开的“诊所”、一个童婚新娘的婚礼，以及西班牙准备撤离时镇上越来越紧张的局势。",
        ["desert town"], ["沙漠小镇"], "https://neocha.com/magazine/?p=87686 ; https://www.thenewslens.com/article/158501 ; https://www.eslite.com/product/10012020052683104398006 ; https://www.chinawriter.com.cn/n1/2021/0930/c403994-32243931.html ; https://book.douban.com/subject/1770157/"),
    b.S("eh-desert-1", "desert-le-clezio", "eh-smara", "The story of Nour", "努尔的故事",
        "In 1909 the boy Nour walks with his family and the blue men of the desert, driven from their lands by French soldiers, to Smara in the valley of the Saguia el-Hamra, where the tribes gather around the old sheikh Ma al-Aynayn, known as Water of the Eyes. Their camps spread around the holy town; at night they tell of past glories. Then the long march north to Tiznit begins, through hunger and betrayal, and the French columns crush the rebels. The novel sets this story beside that of Lalla, a descendant of the blue men in a shantytown on the Moroccan coast decades later, who goes to Marseille and later returns home.",
        "1909 年，少年努尔跟着家人和沙漠里的“蓝人”，被法国士兵赶出自己的土地，来到萨基亚阿姆拉河谷的斯马拉；各部落聚集在老谢赫马·艾宁身边，人称“眼睛之水”。他们的营地在圣城周围越铺越开，夜里人们讲述往日的荣光。随后向北去蒂兹尼特的漫长跋涉开始了，一路饥饿、背叛，法国纵队最终击溃了起义者。小说把这个故事和几十年后拉拉的故事并置：她是蓝人的后代，住在摩洛哥海边的棚户区，后来去了马赛，又回到故乡。",
        ["Smara"], ["斯马拉"], W + "D%C3%A9sert_(novel) ; https://www.ebsco.com/research-starters/literature-and-writing/desert-j-m-g-le-clezio ; https://godine.com/?p=1488 ; https://mg.co.za/?p=165343 ; https://www.britannica.com/print/article/333320 ; " + W + "Smara"),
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

HEAD = "// Western Sahara, hand-written content (tools/content/batches/add_eh1.py, 2026-12-05).\n"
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
