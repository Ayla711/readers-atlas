"""12-05: Samoa (tools/selection/ws.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Samoan national list was found, so both books are taken as recognised classics
(the 12-02 rule): Albert Wendt's Leaves of the Banyan Tree (1979; Wattie Book of the Year 1980) and Erich Scheurmann's
The Papalagi (1920). Margaret Mead's Coming of Age in Samoa, first on thegreatestbooks.org, is anthropology and is left
out. Places, with the reason for each:
- Apia: Wendt's birthplace (pilgrimage); the novel's village, Sapepe, is invented.
- Tiavea: the chief Tuiavii's home in the book (in the book); pin from the Wikidata coordinates of Tiavea Bay.
- Mount Vaea: Robert Louis Stevenson's grave (pilgrimage, linked to his books already in the United Kingdom data).
The map (data/ws/geo.js) is Natural Earth admin-1: eleven districts.
Usage: python3 -I tools/content/batches/add_ws1.py <app_dir> tools/content/batches/coords/add_ws1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ws", DATE)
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
    BK("leaves-of-the-banyan-tree", "Leaves of the Banyan Tree", "榕树叶", None, "Albert Wendt", "阿尔伯特·温特", "1979", "en", False),
    BK("der-papalagi", "The Papalagi", "巴巴拉基", "Der Papalagi", "Erich Scheurmann", "埃里希·朔伊尔曼", "1920", "de", False),
]
OLD = []

places = [
    b.PIL("ws-apia", "Apia: Albert Wendt's birthplace", "阿皮亚：阿尔伯特·温特的故乡", *C("ws-apia"),
        "Capital of Samoa, on the north coast of Upolu. Albert Wendt, the leading novelist of the Pacific, was born here in 1939, schooled in New Zealand, and later taught at the University of the South Pacific and the University of Auckland. His epic Leaves of the Banyan Tree (1979), which won New Zealand's Wattie Book of the Year in 1980 and is considered a classic of Pacific literature, follows three generations of the Tauilopepe family in Sapepe, an invented village, so the atlas places the book in his home town. Samoa has no national list that can be used, so it is taken as a recognised classic. The photo shows a street in Apia. The pin is the town",
        "萨摩亚首都，在乌波卢岛北岸。太平洋地区首屈一指的小说家阿尔伯特·温特 1939 年生在这里，在新西兰上学，后来在南太平洋大学和奥克兰大学任教。他的史诗式长篇《榕树叶》（1979）获 1980 年新西兰瓦蒂年度图书奖，被视为太平洋文学的经典；小说写陶伊洛佩佩家族三代人在虚构的村子萨佩佩的故事，所以地图把这本书放在他的故乡。萨摩亚没有可用的本国名单，所以作为公认的经典破例收入。照片是阿皮亚的一条街。图钉标在城里",
        ["leaves-of-the-banyan-tree"]),
    b.ORIG("ws-tiavea", "Tiavea", "蒂亚韦亚", *C("ws-tiavea"),
        "Bay and village on the north-east coast of Upolu. The Papalagi (1920), by the German painter and writer Erich Scheurmann, who lived in Samoa for about a year until the First World War ended his stay, claims to be the speeches of Tuiavii, chief of Tiavea, warning his people against the ways of the Europeans, the papalagi. The speeches were Scheurmann's own invention, though many readers took them as genuine; the book became a cult favourite of the 1968 generation and the green alternative movement and has sold more than 1.7 million copies in German. Samoa has no national list that can be used, so it is taken as a recognised classic. The photo, taken from the International Space Station, shows the eastern half of Upolu. The pin uses the Wikidata coordinates of Tiavea Bay",
        "乌波卢岛东北岸的一处海湾和村子。德国画家、作家埃里希·朔伊尔曼曾在萨摩亚住了大约一年，直到第一次世界大战爆发才离开；他的《巴巴拉基》（1920）自称是蒂亚韦亚酋长图伊阿维伊的演说，告诫族人提防欧洲人——“巴巴拉基”——的那一套。这些演说其实是朔伊尔曼自己编的，不过许多读者信以为真；这本书成了“六八一代”和绿色另类运动的心头好，仅德语版就卖出一百七十多万册。萨摩亚没有可用的本国名单，所以作为公认的经典破例收入。照片是从国际空间站拍的乌波卢岛东半部。图钉用的是维基数据给蒂亚韦亚湾的坐标"),
    b.PIL("ws-vaea", "Mount Vaea: Robert Louis Stevenson's grave", "瓦埃亚山：史蒂文森墓", *C("ws-vaea"),
        "Steep, forested hill above his estate of Vailima, behind Apia, where Robert Louis Stevenson is buried. The author of Treasure Island, Kidnapped and Strange Case of Dr Jekyll and Mr Hyde settled in Samoa in 1890 for his health, built the house at Vailima, now a museum, and died there in December 1894; Samoans carried his coffin up the mountain to the summit. The photo shows the grave on the summit. The pin is the mountain",
        "阿皮亚背后、他的维利马庄园上方一座陡峭的林木山丘，罗伯特·路易斯·史蒂文森就葬在山顶。这位《金银岛》《绑架》和《化身博士》的作者为了养病，1890 年在萨摩亚定居，盖起了维利马的房子（如今是博物馆），1894 年 12 月在那里去世；萨摩亚人把他的灵柩抬上了山顶。照片是山顶上的墓。图钉标在山上",
        ["treasure-island", "kidnapped", "jekyll-and-hyde"]),
]

lines = [
    b.S("ws-banyan-1", "leaves-of-the-banyan-tree", "ws-apia", "The novel as a whole", "全书",
        "In the village of Sapepe, from the years of colonial rule to independence, Tauilopepe Mauga, the ambitious head of his aiga, his extended family, sets out to become the most powerful man in the village. Against the old ways defended by his father's friend Toasa, he puts his faith in \"God, money and success\", clears the bush to build a plantation he calls Leaves of the Banyan Tree, and turns away from the Mau, the movement for independence. The saga follows his son Pepe and runs on into a third generation, when the spoilt Lalolagi is sent to school in New Zealand to get the education his father and grandfather never had, while the rival Malo family returns to Sapepe: a portrait of greed, corruption and revenge in a society changed by colonialism.",
        "从殖民统治到独立的岁月里，萨佩佩村的陶伊洛佩佩·毛加——他所在大家族（“阿伊加”）的族长——一心要成为村里最有权势的人。父亲的老友托阿萨守护着旧传统，陶伊洛佩佩却信奉“上帝、金钱和成功”：他砍伐丛林，开出一片种植园，取名“榕树叶”，并且背弃了争取独立的“毛”运动。故事接着写他的儿子佩佩，一直延续到第三代：被宠坏的拉洛拉吉被送到新西兰读书，去接受他父亲和祖父都没受过的教育；与此同时，对头马洛家族回到了萨佩佩。这部家族史诗描绘了被殖民主义改变的社会里的贪婪、腐败和复仇。",
        ["Sapepe"], ["萨佩佩"], W + "Albert_Wendt ; https://www.themodernnovel.org/?p=5861 ; https://talking-about-books.com/2017/09/03/leaves-of-the-banyan-tree-albert-wendt/ ; https://www.kirkusreviews.com/book-reviews/albert-wendt/leaves-of-the-banyan-tree/print ; https://core.ac.uk/download/5109171.pdf ; https://www.goodreads.com/book/show/5494487"),
    b.S("ws-papalagi-1", "der-papalagi", "ws-tiavea", "The book as a whole", "全书",
        "Tuiavii, a chief from Tiavea who is said to have travelled through Europe, reports to his people in eleven speeches on the strange ways of the papalagi, the white men. Money, round metal and heavy paper, is their true god; a profession means doing the same thing over and over, and choosing another is called missing one's calling; their cleverness comes from reading newspapers; and their constant thinking is a serious illness, for which they venerate the \"great minds\" among them. The speeches end in a warning to the Samoans not to follow them. The book presents itself as a secret communication published against Tuiavii's will.",
        "据说游历过欧洲的蒂亚韦亚酋长图伊阿维伊，在十一篇演说里向族人讲述白人——“巴巴拉基”——的种种怪事：金钱，也就是圆圆的金属片和沉甸甸的纸片，才是他们真正的神；所谓职业，就是一遍又一遍地做同一件事，换一件做就叫“误了本行”；他们的聪明来自读报纸；他们没完没了地思考，这是一种重病，他们还把其中的“大思想家”奉若神明。演说最后告诫萨摩亚人不要学他们。这本书自称是违背图伊阿维伊本意而公开的一份秘密文字。",
        ["Tiavea"], ["蒂亚韦亚"], W + "The_Papalagi ; https://de.wikipedia.org/wiki/Der_Papalagi"),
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

HEAD = "// Samoa, hand-written content (tools/content/batches/add_ws1.py, 2026-12-05).\n"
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
