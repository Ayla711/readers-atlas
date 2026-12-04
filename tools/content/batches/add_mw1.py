"""12-04: Malawi (tools/selection/mw.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Malawian national list was found and no book set here has two lines of evidence, so
three books are taken as recognised classics (the 12-02 rule): William Kamkwamba and Bryan Mealer's memoir The Boy Who
Harnessed the Wind (2009; about 34,000 Goodreads ratings), Legson Kayira's I Will Try (1965; sixteen weeks on the New
York Times bestseller list) and Jack Mapanje's poems Of Chameleons and Gods (1981).
Places, with the reason for each:
- Kasungu: the district town nearest Masitala, the village where the windmill was built (no recorded coordinates).
- Livingstonia: the mission school Kayira walked out of in 1958.
- Zomba: where Mapanje taught, was arrested and was imprisoned (pilgrimage).
The map (data/mw/geo.js) is Natural Earth admin-1: Malawi's 28 districts, merged into its three regions by Natural
Earth's region field (Chitipa, which has none, in the Northern Region and Machinga in the Southern).
Usage: python3 -I tools/content/batches/add_mw1.py <app_dir> tools/content/batches/coords/add_mw1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mw", DATE)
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
    dict(id="boy-who-harnessed-the-wind", title="The Boy Who Harnessed the Wind", title_zh="驭风男孩", author="William Kamkwamba and Bryan Mealer", author_zh="威廉·坎宽巴、布赖恩·米勒", year="2009", orig_lang="en", public_domain=False, source_url=None, aliases=["William Kamkwamba", "Masitala", "Wimbe"], orig_note="回忆录，与记者布赖恩·米勒合写"),
    BK("i-will-try-kayira", "I Will Try", "我会努力", None, "Legson Kayira", "莱格森·卡伊拉", "1965", "en", False, ["Legson Kayira"]),
    BK("of-chameleons-and-gods", "Of Chameleons and Gods", "变色龙与众神", None, "Jack Mapanje", "杰克·马潘杰", "1981", "en", False, ["Mapanje"]),
]
OLD = []

places = [
    b.ORIG("mw-kasungu", "Kasungu, near William Kamkwamba's village", "卡松古，坎宽巴的村子附近", *C("mw-kasungu"),
        "Market town of the central Malawian plateau and seat of Kasungu District, where William Kamkwamba grew up on his family's farm at Masitala, a village near Wimbe, about 23 kilometres east of the town. There, during the famine of 2001 and 2002, the boy who could no longer pay his school fees built a windmill from scrap, the story he told with the journalist Bryan Mealer in The Boy Who Harnessed the Wind (2009), a New York Times bestseller, which Chiwetel Ejiofor made into a film in 2019. With about 34,000 Goodreads ratings it is the most read book set in Malawi; Malawi has no national list, so it is taken as a recognised modern classic. The photo shows an acacia on Kasungu mountain. The pin is the town of Kasungu, the nearest place with recorded coordinates",
        "马拉维中部高原上的集镇，卡松古县的首府。威廉·坎宽巴在县里维姆贝附近的马西塔拉村长大，那里离城约 23 公里，他家在那里种地。2001 至 2002 年饥荒期间，这个交不起学费的男孩在那里用废料造出了一台风车；他和记者布赖恩·米勒合写了《驭风男孩》（2009）讲述这段经历，这本书登上《纽约时报》畅销书榜，2019 年被切瓦特·埃加福特拍成电影。它在 Goodreads 上约有 3.4 万人评分，是以马拉维为背景的书里读者最多的；马拉维没有本国名单，所以作为公认的现代经典破例收入。照片是卡松古山上的一棵金合欢。图钉标在卡松古城里，这是离村子最近、有可靠坐标的地方"),
    b.ORIG("mw-livingstonia", "Livingstonia", "利文斯敦尼亚", *C("mw-livingstonia"),
        "Mission station and school on a plateau high above the northern shore of Lake Malawi. Legson Kayira, born in the Karonga District of what was then Nyasaland, was a pupil at the Livingstonia mission school when, in October 1958, he set out on foot to find an education in America; I Will Try (1965), his account of the walk, spent sixteen weeks on the New York Times bestseller list. He went on to write four novels, was exiled under Banda in 1967 and died in London in 2012. Malawi has no national list, so the book is taken as a recognised classic. The photo shows the mission's Stone House, built in 1903. The pin is Livingstonia",
        "马拉维湖北岸高处一片高原上的传教站和学校。莱格森·卡伊拉生于当时尼亚萨兰的卡龙加县，1958 年 10 月，他还是利文斯敦尼亚教会学校的学生，就徒步出发，要去美国求学；记述这段长路的《我会努力》（1965）在《纽约时报》畅销书榜上停留了十六周。他后来又写了四部长篇小说，1967 年在班达治下流亡，2012 年在伦敦去世。马拉维没有本国名单，所以作为公认的经典破例收入。照片是传教站建于 1903 年的“石屋”。图钉标在利文斯敦尼亚"),
    b.PIL("mw-zomba", "Zomba, where Jack Mapanje taught and was imprisoned", "马潘杰执教和被囚的松巴", *C("mw-zomba"),
        "Malawi's old capital, at the foot of the Zomba Plateau, and seat of Chancellor College, the main campus of the University of Malawi, where the poet Jack Mapanje headed the English department. His first collection, Of Chameleons and Gods (1981), which indirectly criticised the rule of President Hastings Banda, was withdrawn from circulation in 1985. On 25 September 1987 he was arrested at the Gymkhana Club in Zomba and held at Mikuyu prison near the town, without charge or trial, until May 1991; while he was inside, he was given the Rotterdam Poetry International Award. He later lived in Britain, wrote The Chattering Wagtails of Mikuyu Prison and a memoir of his detention, and died in 2026. Malawi has no national list, so the book is taken as a recognised classic. The photo shows Chancellor College below the plateau in 1989. The pin is the town",
        "马拉维的旧都，坐落在松巴高原脚下；马拉维大学的主校区校长学院就在这里，诗人杰克·马潘杰曾任学院英文系主任。他的第一部诗集《变色龙与众神》（1981）以隐晦的方式批评了黑斯廷斯·班达总统的统治，1985 年被收回停售。1987 年 9 月 25 日，他在松巴的体育俱乐部被捕，被关进城外的米库尤监狱，未经起诉、未经审判，一直关到 1991 年 5 月；他在狱中获得鹿特丹国际诗歌奖。他后来定居英国，写了《米库尤监狱里喋喋不休的鹡鸰》和一部关于这段羁押的回忆录，2026 年去世。马拉维没有本国名单，所以作为公认的经典破例收入。照片是 1989 年高原脚下的校长学院。图钉标在城里",
        ["of-chameleons-and-gods"]),
]

lines = [
    b.S("mw-wind-1", "boy-who-harnessed-the-wind", "mw-kasungu", "The memoir as a whole", "全书",
        "In 2001 the rains fail across Malawi and the maize crop collapses. In Masitala, a village of a few mud-brick houses near Wimbe, William Kamkwamba's family, farmers like everyone around them, are soon living on one meal a day; at Christmas he and his cousin boil a discarded goatskin to eat. The family survives, but his parents can no longer pay his school fees, and at fourteen he has to leave secondary school. He keeps studying on his own in the small library at Wimbe Primary School, stocked with donated American books, and in a textbook called Using Energy he finds pictures of windmills. Ridiculed by his neighbours and worn out from work in the fields, he builds one from a broken bicycle, a tractor fan blade, an old shock absorber and a tower of blue gum poles, and makes enough electricity to light his family's house.",
        "2001 年，马拉维全境雨季失收，玉米绝收。维姆贝附近的马西塔拉村只有几栋泥砖房，威廉·坎宽巴一家和周围所有人一样以种地为生，很快就只能一天吃一顿饭；圣诞节时，他和表姐把一张别人扔掉的山羊皮煮了吃。一家人熬了过来，但父母再也交不起他的学费，十四岁的他只好离开中学。他在维姆贝小学一间放着捐赠美国图书的小图书馆里自学，在一本叫《使用能源》的课本里看到了风车的图片。邻居们嘲笑他，田里的活儿也让他筋疲力尽，他还是用一辆破自行车、一片拖拉机风扇叶、一个旧减震器和一座蓝桉木杆搭的塔造出了一台风车，发出的电足够点亮自家的房子。",
        ["Wimbe"], ["维姆贝"], "https://www.britannica.com/biography/William-Kamkwamba ; https://www.supersummary.com/the-boy-who-harnessed-the-wind-young-readers-edition/summary/ ; https://news.uga.edu/?p=21605 ; https://www.goodreads.com/book/show/22504703 ; https://blackwells.co.uk/bookshop/product/The-Boy-Who-Harnessed-the-Wind-by-William-Kamkwamba-author-Bryan-Mealer-co-author/9780007316182"),
    b.S("mw-iwilltry-1", "i-will-try-kayira", "mw-livingstonia", "The book as a whole", "全书",
        "In October 1958 Legson Kayira, a young man from the north of Nyasaland, leaves the Livingstonia mission school and sets out to walk to America in search of an education, carrying a Bible and The Pilgrim's Progress and wearing his school shirt, which bears the school motto, \"I will try.\" Over two years he walks some 2,500 miles north through Tanganyika and Uganda, until in September 1960 he reaches Khartoum. There, with the help of the American vice-consul and money raised in the United States, he secures the place he has found in a directory of American colleges, at Skagit Valley College in Mount Vernon, Washington.",
        "1958 年 10 月，来自尼亚萨兰北部的年轻人莱格森·卡伊拉离开利文斯敦尼亚教会学校，徒步出发，要走到美国去求学。他带着一本《圣经》和一本《天路历程》，穿着印有校训“我会努力”的校服衬衫。两年里他向北走了约 2500 英里，穿过坦噶尼喀和乌干达，1960 年 9 月终于到达喀土穆。在那里，靠着美国副领事的帮助和在美国募集的钱，他得到了自己从一本美国大学名录里找到的那所学校——华盛顿州弗农山的斯卡吉特谷学院——的入学名额。",
        ["Livingstonia"], ["利文斯敦尼亚"], W + "Legson_Kayira"),
    b.S("mw-chameleons-1", "of-chameleons-and-gods", "mw-zomba", "The collection as a whole", "全书",
        "Mapanje's first book of poems, published in 1981, when he was teaching at Chancellor College in Zomba. Writing under the long one-party rule of Hastings Banda, who had made himself president for life, his poems criticised the regime indirectly, without naming it. Their images reached far beyond the university: expressions from them, such as \"the leopards of Dedza\" and \"Chingwe's Hole\", passed into everyday Malawian speech. In 1985 the government withdrew the book from circulation without giving a reason, and two years later its author was arrested and held without charge.",
        "这是马潘杰的第一部诗集，1981 年出版，当时他在松巴的校长学院教书。在自封终身总统的黑斯廷斯·班达长期的一党统治下写作，这些诗只能拐弯抹角地批评政权，不点它的名。诗中的意象远远传出了大学：其中的一些说法，比如“代扎的豹子”“钦圭的洞”，进入了马拉维人的日常用语。1985 年政府不加解释地把这本书收回停售，两年后作者被捕，未经起诉便遭关押。",
        ["Zomba"], ["松巴"], W + "Jack_Mapanje ; https://pen.org/advocacy-case/jack-mapanje/ ; https://webenact.rhizome.org/thefileroom/http:/www.thefileroom.org/html/192.html ; https://blogs.ncl.ac.uk/speccoll/?p=1909"),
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

HEAD = "// Malawi, hand-written content (tools/content/batches/add_mw1.py, 2026-12-04).\n"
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
