"""12-03: DR Congo (tools/selection/cd.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Congolese national
list was found, so the table uses thegreatestbooks.org (D) and Goodreads (E). Three books qualify: Heart of Darkness
(21st overall; already in the UK pack, here with three excerpts from English Wikisource), The Poisonwood Bible (D 865)
and A Bend in the River (D 336). No exception is taken.
Places, with the reason for each:
- Matadi (real-life model): Conrad landed here in 1890; the Company's station of Heart of Darkness.
- Kinshasa: the Central Station of Heart of Darkness; Léopoldville at independence in The Poisonwood Bible.
- Kisangani (real-life model): Stanley Falls, the Inner Station; the town of A Bend in the River as critics read it.
- Kikwit: Kilanga, the invented village near the Kwilu River in The Poisonwood Bible, pinned at a city on the Kwilu.
The map (data/cd/geo.js) is Natural Earth admin-1, which still shows the 11 provinces of before 2015 (the DR Congo has
had 26 since); the outline matches the China view.
Usage: python3 -I tools/content/batches/add_cd1.py <app_dir> tools/content/batches/coords/add_cd1.json
(reads the excerpts from tools/content/batches/coords/add_cd1_hod.json)"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "cd", DATE)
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
    BK("the-poisonwood-bible", "The Poisonwood Bible", "毒木圣经", None, "Barbara Kingsolver", "芭芭拉·金索沃", "1998", "en", False, ["Nathan Price", "Orleanna", "Rachel", "Leah", "Adah", "Ruth May", "Kilanga"]),
    BK("a-bend-in-the-river", "A Bend in the River", "河湾", None, "V. S. Naipaul", "V. S. 奈保尔", "1979", "en", False, ["Salim", "Big Man", "Indar", "Yvette"]),
]
OLD = ["heart-of-darkness"]
EX = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), "add_cd1_hod.json"), encoding="utf-8"))
WS = "English Wikisource, Youth: a Narrative, and Two Other Stories/Heart of Darkness/"
def XL(id, place, loc, loc_zh, text, hl, zh, hl_zh, checked):
    for h in hl:
        assert h in text, (id, h)
    for h in hl_zh:
        assert h in zh, (id, h)
    return dict(id=id, book_id="heart-of-darkness", place_ids=[place], location=loc, location_zh=loc_zh, text_en=text,
                highlight_en=hl, translation="original", text_zh=zh, highlight_zh=hl_zh, status="draft",
                checked=WS + checked + ", " + DATE)

places = [
    b.PROTO("cd-matadi", "Matadi", "马塔迪", *C("cd-matadi"),
        "River port on the lower Congo, below the rapids that close the river to ships further upstream; from Matadi a railway, built in the 1890s, runs to Kinshasa. In June 1890 Joseph Conrad landed here and set off on foot on the trek of some 250 miles to Kinshasa that he recorded in his Congo Diary. In Heart of Darkness (1899), 21st on thegreatestbooks.org's list of the greatest books of all time, Matadi becomes the Company's station where Marlow comes ashore below the rapids, among rusting machinery and dying labourers. The photo shows Matadi from the hills of Kintuadi. The pin is the town",
        "刚果河下游的河港，上游的险滩让船只到此为止；19 世纪 90 年代修起的铁路从马塔迪通往金沙萨。1890 年 6 月，约瑟夫·康拉德在这里上岸，徒步走了大约 250 英里到金沙萨，一路写在他的《刚果日记》里。在 thegreatestbooks.org“史上最伟大的书”里排第 21 的《黑暗的心》（1899）中，马塔迪成了“公司的站点”：马洛在险滩下面上岸，周围是生锈的机器和奄奄一息的劳工。照片是从金图阿迪的山上望见的马塔迪。图钉标在城里"),
    b.ORIG("cd-kinshasa", "Kinshasa", "金沙萨", *C("cd-kinshasa"),
        "Capital of the DR Congo, on the south bank of the Congo River at the Pool Malebo, founded by Henry Morton Stanley in 1881 as Léopoldville. In 1890 Conrad reached the station here at the end of his overland trek, and it became the Central Station of Heart of Darkness, where Marlow waits for months for his sunken steamer to be repaired. In Barbara Kingsolver's The Poisonwood Bible (1998), a Pulitzer Prize finalist and an Oprah's Book Club pick, Nathan Price and his daughter Leah come down to Léopoldville to see the turmoil of independence. The photo shows the Congo River from Kinshasa. The pin is the city",
        "刚果民主共和国首都，在刚果河南岸的马莱博湖边，1881 年由亨利·莫顿·斯坦利建立，当时叫利奥波德维尔。1890 年康拉德徒步走到这里的站点，它后来成了《黑暗的心》里的“中央站”：马洛在这里等了几个月，等他沉了的汽船修好。芭芭拉·金索沃的《毒木圣经》（1998）进了普利策奖决选、也被选进奥普拉读书俱乐部；书里内森·普赖斯带着女儿莉娅来到利奥波德维尔，亲眼看独立时的动荡。照片是从金沙萨望见的刚果河。图钉标在城里"),
    b.PROTO("cd-kisangani", "Kisangani", "基桑加尼", *C("cd-kisangani"),
        "City on the Congo River just below the Boyoma (Stanley) Falls, where the river stops being navigable from Kinshasa; it grew from the Stanley Falls station and was long called Stanleyville. In 1890 Conrad's steamer, the Roi des Belges, took about a month to cover the thousand miles from Kinshasa to Stanley Falls, and the company agent Georges-Antoine Klein, taken aboard there, died on the way back; the station became Kurtz's Inner Station in Heart of Darkness, and critics have proposed Klein as a model for Kurtz. V. S. Naipaul's A Bend in the River (1979), 336th on thegreatestbooks.org's list, never names its decaying town where the navigable river ends, but critics read it as Kisangani. The photo shows the Tshopo dam at Kisangani. The pin is the city",
        "刚果河上紧挨博约马（斯坦利）瀑布下游的城市，从金沙萨上行的航道到这里为止；它由斯坦利瀑布站发展而来，很长时间叫斯坦利维尔。1890 年，康拉德所在的汽船“比利时国王号”用了大约一个月，从金沙萨开了一千英里到斯坦利瀑布；在那里上船的公司代理人乔治-安托万·克莱因在回程中死在船上。这个站点成了《黑暗的心》里库尔茨的“内地站”，评论家认为克莱因是库尔茨的原型之一。V. S. 奈保尔的《河湾》（1979）在 thegreatestbooks.org 排第 336，书里那个衰败的小城在可通航的河段尽头，从没点名，评论家认为写的就是基桑加尼。照片是基桑加尼的乔波水坝。图钉标在城里"),
    b.ORIG("cd-kikwit", "Kikwit, on the Kwilu River", "奎卢河畔的基奎特", *C("cd-kikwit"),
        "City on the Kwilu River, in the former province of Bandundu. Barbara Kingsolver's The Poisonwood Bible (1998), 865th on thegreatestbooks.org's list and with more than 800,000 Goodreads ratings, takes the Price family in 1959 to Kilanga, an invented village near the Kwilu River. Kilanga is not on the map, so the pin is Kikwit, a city on the Kwilu. The photo shows Kikwit in the 1950s. The pin is the city",
        "奎卢河畔的城市，在原来的班顿杜省。芭芭拉·金索沃的《毒木圣经》（1998）在 thegreatestbooks.org 排第 865，Goodreads 评分超过 80 万；书里普赖斯一家在 1959 年来到奎卢河附近一个虚构的村子基兰加。地图上没有基兰加，所以图钉标在奎卢河畔的城市基奎特。照片是 20 世纪 50 年代的基奎特。图钉标在城里"),
]

lines = [
    XL("cd-hod-1", "cd-matadi", "Part 1", "第一部分", EX["matadi"], ["There’s your Company’s station"],
       "我们终于驶进了一段河道。一面石崖出现了，岸边是一堆堆翻起的土，山坡上有房子，有的盖着铁皮屋顶，散落在一片乱挖的坑地中间，有的就挂在陡坡上。上游险滩不停的轰响笼罩着这片有人居住的荒芜景象。[……]“那就是你们公司的站点。”那个瑞典人指着石坡上三座兵营似的木房子说。",
       ["那就是你们公司的站点"], "Section 1 (one paragraph: its first three sentences and, after a gap, the Swede's words; the omission marked […])"),
    XL("cd-hod-2", "cd-kinshasa", "Part 1", "第一部分", EX["kinshasa"], ["the Central Station"],
       "第十五天，我又望见了那条大河，一瘸一拐地走进了中央站。它在一片死水湾上，四周是灌木和森林，一边围着一圈好看的、发臭的烂泥，另外三边围着一道歪歪扭扭的芦苇篱笆。",
       ["中央站"], "Section 1"),
    XL("cd-hod-3", "cd-kisangani", "Part 2", "第二部分", EX["kisangani"], ["The station!"],
       "“那是什么？”我问。他惊奇地拍起手来。“站点到了！”他叫道。我马上靠了过去，仍旧开着半速。\n从望远镜里，我看见一面山坡，稀稀落落长着几棵树，一点矮灌木也没有。坡顶上一座长长的、正在朽坏的房子半埋在高高的草里；尖顶上的大窟窿老远看去黑洞洞的；后面衬着丛林和树林。",
       ["站点到了！"], "Section 2 (from the middle of a paragraph; the second paragraph without its opening quotation mark)"),
    b.S("cd-pb-1", "the-poisonwood-bible", "cd-kikwit", "The novel as a whole", "全书",
        "In 1959 the Reverend Nathan Price, a Southern Baptist from Georgia and a veteran of the Second World War, takes his wife Orleanna and their four daughters, vain Rachel, the twins Leah and Adah, and little Ruth May, to Kilanga, a village near the Kwilu River in the Belgian Congo, to win converts. The five women take turns telling the story; Nathan's stubborn mission runs up against the village and against a country on the edge of independence, and Ruth May dies from the bite of a green mamba.",
        "1959 年，佐治亚州的南方浸信会牧师、二战老兵内森·普赖斯，带着妻子奥利安娜和四个女儿——爱虚荣的蕾切尔、双胞胎莉娅和阿达、小女儿露丝·梅——来到比属刚果奎卢河附近的村子基兰加传教。故事由这五个女人轮流讲述；内森固执的传教撞上了村子，也撞上了一个即将独立的国家；露丝·梅被一条绿曼巴蛇咬死。",
        ["Kilanga"], ["基兰加"], "https://en.wikipedia.org/wiki/The_Poisonwood_Bible"),
    b.S("cd-pb-2", "the-poisonwood-bible", "cd-kinshasa", "Independence, 1960", "独立，1960",
        "As the Belgian Congo comes to independence in 1960, Nathan and Leah travel down to Léopoldville, the capital, to witness the turmoil; from then on the Prices' lives are bound up with the troubles of the new country through the 1960s.",
        "1960 年比属刚果走向独立时，内森和莉娅来到首都利奥波德维尔，亲眼看着那场动荡；从此，普赖斯一家的命运和这个新国家整个 60 年代的动乱缠在了一起。",
        ["Léopoldville"], ["利奥波德维尔"], "https://en.wikipedia.org/wiki/The_Poisonwood_Bible"),
    b.S("cd-br-1", "a-bend-in-the-river", "cd-kisangani", "The novel as a whole", "全书",
        "Salim, an Indian Muslim from the east coast of Africa, takes over a shop in a decaying town at a bend in the river, deep in a newly independent country that is never named. He watches the town decline under a president known only as the Big Man, who never appears; corruption spreads, a rebellion rises, and his business is taken from him. After an affair with Yvette, the wife of a European adviser, Salim is jailed, freed and told to leave, and the steamer that carries him away is attacked as he escapes.",
        "萨利姆是来自非洲东海岸的印度裔穆斯林，在一个从不点名的新独立国家的腹地，接下了河湾边一座衰败小城里的一间铺子。他看着小城在一个只叫“大人物”、从不露面的总统治下一天天衰落；腐败蔓延，叛乱四起，他的生意也被夺走。和一个欧洲顾问的妻子伊薇特有过一段私情之后，萨利姆被关进监狱，又被放出来、勒令离开，载他离开的汽船在出逃途中遭到袭击。",
        ["a bend in the river"], ["河湾"], "https://en.wikipedia.org/wiki/A_Bend_in_the_River ; https://thegreatestbooks.org/books/249"),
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

HEAD = "// DR Congo, hand-written content and excerpts (tools/content/batches/add_cd1.py, 2026-12-03).\n"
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
