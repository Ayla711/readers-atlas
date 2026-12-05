"""12-04: Fiji (tools/selection/fj.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Fijian national list was found. William Finnegan's Barbarian Days (2015, already in
the United States data) qualifies on its own evidence (Pulitzer Prize for Biography 2016; first among books set in Fiji
on thegreatestbooks.org, 1,967th overall; over 40,000 Goodreads ratings) and gets a new line here. Satendra Nandan's
The Wounded Sea (1991) and Jack London's South Sea Tales (1911) are taken as recognised classics (the 12-02 rule).
Places, with the reason for each:
- Tavarua: the island where Finnegan and Bryan Di Salvatore found their wave in 1978 (memoir).
- Nadi: Nandan's home town; the novel's village near an airport is not named, so the pin is the town.
- Rewa River: "The Whale Tooth" starts at Rewa Village and goes up the Rewa (in the book); pin at the river's
  Wikipedia coordinates, near its mouth.
The map (data/fj/geo.js) is Natural Earth admin-1: four divisions and Rotuma. Fiji's Lau islands lie east of 180 deg;
the country's "shift_lon_lt" setting in tools/countries.json moves them to 180-186 deg so the country stays in one piece.
Usage: python3 -I tools/content/batches/add_fj1.py <app_dir> tools/content/batches/coords/add_fj1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "fj", DATE)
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
    BK("south-sea-tales", "South Sea Tales", "南海故事", None, "Jack London", "杰克·伦敦", "1911", "en", True),
    BK("wounded-sea-nandan", "The Wounded Sea", "受伤的海", None, "Satendra Nandan", "萨滕德拉·南丹", "1991", "en", False),
]
OLD = ["barbarian-days"]

places = [
    b.ORIG("fj-tavarua", "Tavarua", "塔瓦鲁阿岛", *C("fj-tavarua"),
        "A small heart-shaped island in the Mamanuca group off the west coast of Viti Levu, now a surf resort, beside some of the most famous waves in the world. In 1978 William Finnegan and his friend Bryan Di Salvatore, wandering the South Pacific in search of waves, got a ride out with local fishermen and found a perfect wave breaking off its reef, which they surfed with hardly anyone else for weeks. Finnegan tells the story in his memoir Barbarian Days (2015), which won the Pulitzer Prize for Biography in 2016, is ranked first among books set in Fiji on thegreatestbooks.org (1,967th overall) and has more than 40,000 ratings on Goodreads; at the end of the book he comes back to Tavarua as a paying guest of the surf camp. The photo shows the island from the air. The pin is the island",
        "维提岛西岸外马马努卡群岛中一座心形的小岛，如今是冲浪度假地，旁边就是世界上最有名的几处浪点。1978 年，威廉·芬尼根和朋友布赖恩·迪萨尔瓦托雷在南太平洋四处找浪，搭当地渔民的船来到这里，发现礁盘外有一道完美的浪，几个星期里几乎只有他们两个人在冲。芬尼根把这段经历写进回忆录《野蛮人的日子》（2015），这本书获 2016 年普利策传记奖，在 thegreatestbooks.org 以斐济为背景的书里排第一（总榜第 1967），在 Goodreads 上有四万多人评分；书的结尾，他作为付费客人回到了塔瓦鲁阿岛上的冲浪营。照片是从空中看到的小岛。图钉标在岛上", region="FJ-W"),
    b.ORIG("fj-nadi", "Nadi", "楠迪", *C("fj-nadi"),
        "Town on the west coast of Viti Levu, home of Fiji's main international airport, in the sugar-cane country where many descendants of the Indian indentured labourers live. Satendra Nandan was born here in 1940; in Hindi, he has written, \"Nadi\" means a river. He became Minister of Health in the multiracial government of Timoci Bavadra, which was overthrown in the military coup of 14 May 1987, and afterwards left for Australia. His novel The Wounded Sea (1991), a lightly fictionalised account of his own life, grows up in an Indian village near an airport and ends with the coup. Fiji has no national list that can be used, so it is taken as a recognised classic. The photo shows the Nadi River from the Queens Road bridge. The village in the novel is not named; the pin is the town",
        "维提岛西岸的一座城镇，斐济的主要国际机场就在这里；这一带是甘蔗产区，住着许多印度契约劳工的后代。萨滕德拉·南丹 1940 年生在这里；他写过，“Nadi”在印地语里就是“河”的意思。他后来在蒂莫西·巴瓦德拉的多种族政府里当卫生部长，这个政府在 1987 年 5 月 14 日的军事政变中被推翻，他随后去了澳大利亚。他的小说《受伤的海》（1991）基本是自己经历的写照：故事在机场附近的一个印度人村子里长大成形，结束于那场政变。斐济没有可用的本国名单，所以作为公认的经典破例收入。照片是从女王路桥上望见的楠迪河。小说里的村子没有名字，图钉标在城里"),
    b.ORIG("fj-rewa", "Rewa River", "雷瓦河", *C("fj-rewa"),
        "Fiji's longest and widest river, flowing south-east across Viti Levu from the Nadrau Plateau in the interior, past the town of Nausori, to the sea at Laucala Bay near Suva. In Jack London's story \"The Whale Tooth\", from South Sea Tales (1911), the missionary John Starhurst sets out from the mission house at Rewa Village and is paddled up the Rewa towards the mountains at its headwaters, meaning to carry the gospel across the whole island. The story is based on the killing of the Wesleyan missionary Thomas Baker in 1867, which in fact took place in the Navosa highlands of western Viti Levu. Fiji has no national list that can be used, so the collection is taken as a recognised classic. The photo shows the Rewa from the New Rewa Bridge in the morning. The pin is the river at its Wikipedia coordinates, near its mouth",
        "斐济最长也最宽的河，从维提岛内陆的纳德劳高原向东南流，经过瑙索里镇，在苏瓦附近的劳卡拉湾入海。杰克·伦敦《南海故事》（1911）里的短篇《鲸齿》中，传教士约翰·斯塔赫斯特从雷瓦村的传教站出发，坐独木舟沿雷瓦河往上游的群山去，打算把福音传遍整座岛。故事取材于 1867 年卫斯理宗传教士托马斯·贝克被杀一事，不过真实的事发地是在维提岛西部的纳沃萨高地。斐济没有可用的本国名单，所以这部集子作为公认的经典破例收入。照片是清晨从新雷瓦桥上看到的雷瓦河。图钉标在维基百科给出的河流坐标，靠近河口", region="FJ-C"),
]

lines = [
    b.S("fj-barbarian-1", "barbarian-days", "fj-tavarua", "The South Pacific, 1978", "南太平洋，1978",
        "After months of wandering the South Pacific with his friend Bryan, living out of knapsacks and looking for surf, Finnegan hitches a ride with local fishermen to Tavarua, a tiny heart-shaped island off Viti Levu. Off its reef they find a long, perfect wave that grows better the bigger it gets, and for weeks they camp on the island and surf it almost entirely alone, sharing the water with sea snakes. In the end even perfection loses its hold on them, and they set off for Australia.",
        "芬尼根和朋友布赖恩在南太平洋晃荡了好几个月，背着背包、四处找浪，后来搭当地渔民的船来到维提岛外一座心形的小岛——塔瓦鲁阿。他们在礁盘外发现了一道又长又完美的浪，浪越大越好；几个星期里，他们在岛上露营，几乎独占这道浪，和海蛇共用一片海水。可到最后，连完美也留不住他们，两人动身去了澳大利亚。",
        ["Tavarua"], ["塔瓦鲁阿"], "https://www.npr.org/2015/07/21/424725070/each-wave-tells-a-story-in-barbarian-days ; https://dallasnews.com/arts-entertainment/books/2015/07/18/memoir-review-barbarian-days-a-surfing-life-by-william-finnegan ; https://www.mrporter.com/en-us/journal/the-read/steinbeck-of-the-swells/441 ; https://amp.scmp.com/lifestyle/books/article/1849498/book-review-barbarian-days-surfing-life-meaning-life-breaks"),
    b.S("fj-wounded-sea-1", "wounded-sea-nandan", "fj-nadi", "The novel as a whole", "全书",
        "The narrator grows up in an Indian village near an airport in western Fiji, among the descendants of indentured labourers. His grandfather Baba came to Fiji under indenture; his father, a hard, strong man who was the first Indian to work at the airport, drinks himself to death. Around them is a village full of characters: a teacher who fools the school inspector, a woman suspected of pushing a boy down a well, a schoolmate who rises to become a powerful and corrupt official. The narrator wins a scholarship to study in Delhi and loses the girl he loves to his best friend. In the last part he is a member of parliament and Minister of Health in Fiji's first multiracial government when armed soldiers enter the chamber in the coup of 1987; after the coup he and his family leave for Australia.",
        "叙述者在斐济西部一个靠近机场的印度人村子里长大，周围都是契约劳工的后代。他的祖父“巴巴”当年是以契约劳工的身份来到斐济的；他的父亲是个强硬结实的人，是第一个在机场上班的印度人，最后喝酒喝死了。村子里满是各色人物：一个糊弄学校督学的老师，一个被怀疑把男孩推下井的女人，一个后来爬上高位、腐败专权的同学。叙述者拿到奖学金去德里读书，心爱的姑娘却嫁给了他最好的朋友。最后一部里，他成了国会议员、斐济第一个多种族政府的卫生部长，1987 年政变时，持枪的士兵闯进了议会；政变之后，他和家人去了澳大利亚。",
        ["Fiji"], ["斐济"], "https://themodernnovel.org/?p=3987 ; https://www.themodernnovel.org/?p=3986 ; https://freotopia.org/readingroom/litserv/SPAN/32/Mishra.html ; https://ddd.uab.cat/pub/indialogs/indialogs_a2026v13n1/indialogs_a2026v13n1p211iENG.pdf"),
    b.S("fj-whale-tooth-1", "south-sea-tales", "fj-rewa", "\"The Whale Tooth\"", "《鲸齿》",
        "In the early days of the missions in Fiji, John Starhurst announces at Rewa Village that he will carry the gospel across all Viti Levu, beginning with the mountain people at the headwaters of the Rewa River. The King of Rewa warns him he will be eaten; only the chief Ra Vatu encourages him and lends him a canoe. With the timid native teacher Narau he travels two days up the river, while another of Ra Vatu's canoes follows out of sight, carrying Ra Vatu's cousin Erirola and a whale tooth, the gift that cannot be refused. In the mountains the Buli of Gatoka accepts the tooth, and Starhurst, praying aloud for Fiji, is clubbed to death; Narau, hiding among the women, is left to go back and report.",
        "传教初期的斐济，约翰·斯塔赫斯特在雷瓦村宣布，他要把福音传遍整座维提岛，第一站就是雷瓦河源头的山民。雷瓦王警告他会被吃掉；只有酋长拉瓦图暗中鼓励他，还借给他一条独木舟。他带着胆小的本地传道员纳劳沿河上行了两天，而拉瓦图的另一条独木舟悄悄跟在后面，船上是拉瓦图的表弟埃里罗拉和一颗鲸齿——收下它，就不能拒绝随之而来的请求。到了山里，加托卡的酋长收下了鲸齿；斯塔赫斯特高声为斐济祈祷，被一棒打死，躲在女人们中间的纳劳只能回去报信。",
        ["Rewa"], ["雷瓦"], W + "Thomas_Baker_(missionary) ; https://www.gutenberg.org/ebooks/1208 ; https://americanliterature.com/author/jack-london/short-story/the-whale-tooth"),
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

HEAD = "// Fiji, hand-written content (tools/content/batches/add_fj1.py, 2026-12-04).\n"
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
