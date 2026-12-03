"""12-03: Ghana (tools/selection/gh.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and said on 12-03 that a country with few qualifying books may have fewer). No
national poll or critics' list of the best Ghanaian books was found. One book qualifies by the rubric itself: Homegoing
(John Leonard Prize and PEN/Hemingway Award, Goodreads). Under the reader's rule of 12-02 for countries with no
national list, two recognised classics are taken as exceptions: The Beautyful Ones Are Not Yet Born and Changes: A Love
Story. All given as scene notes. Places, with the reason for each:
- Cape Coast Castle: Effia above, Esi in the dungeons.  - Sekondi-Takoradi: the railway clerk's city.  - Accra: Changes.
The map (data/gh/geo.js) is Natural Earth admin-1, which still has Ghana's ten regions from before the 2019 split and
matches the outline in the China view.
Usage: python3 -I tools/content/batches/add_gh1.py <app_dir> tools/content/batches/coords/add_gh1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "gh", DATE)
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
    BK("homegoing", "Homegoing", "回家", None, "Yaa Gyasi", "雅·吉亚西", "2016", "en", False, ["Effia", "Esi"]),
    BK("the-beautyful-ones-are-not-yet-born", "The Beautyful Ones Are Not Yet Born", "美好的人还没有出生", None, "Ayi Kwei Armah", "阿伊·克韦·阿尔马", "1968", "en", False, ["the man", "Koomson"]),
    BK("changes-a-love-story", "Changes: A Love Story", "变化：一个爱情故事", None, "Ama Ata Aidoo", "阿玛·阿塔·艾杜", "1991", "en", False, ["Esi Sekyi", "Ali Kondey"]),
]
OLD = []

places = [
    b.ORIG("gh-cape-coast-castle", "Cape Coast Castle", "海岸角城堡", *C("gh-cape-coast-castle"),
        "One of the forts that Europeans built along the Gold Coast, and a notorious hub of the Atlantic slave trade. Yaa Gyasi's Homegoing (2016), winner of the National Book Critics Circle's John Leonard Prize, begins here in the eighteenth century: Effia, married to the castle's English governor James Collins, lives in its upper rooms, while her half-sister Esi, whom she has never met, is held in the dungeons below. The photo shows the castle's ramparts and cannon above the sea. The pin is the castle",
        "欧洲人沿黄金海岸修建的堡垒之一，也是大西洋奴隶贸易中臭名昭著的中转站。雅·吉亚西获美国国家书评人协会约翰·伦纳德奖的《回家》（2016）从十八世纪的这里开始：嫁给城堡英国总督詹姆斯·柯林斯的埃菲娅住在楼上的房间里，而她从未见过的同父异母妹妹埃西就关在下面的地牢里。照片是城堡临海的城墙和大炮。图钉标在城堡"),
    b.ORIG("gh-sekondi-takoradi", "Sekondi-Takoradi", "塞孔第-塔科拉迪", *C("gh-sekondi-takoradi"),
        "Twin port city in Ghana's Western Region, where Ayi Kwei Armah was born in 1939. His first novel, The Beautyful Ones Are Not Yet Born (1968), is set here among the railway offices and wharves, between Passion Week 1965 and the day after the coup that overthrew Kwame Nkrumah in February 1966. The photo shows a street of old houses in the city. The pin is the city",
        "加纳西部区的双子港城，阿伊·克韦·阿尔马 1939 年生在这里。他的第一部小说《美好的人还没有出生》（1968）就发生在这里的铁路办公楼和码头之间，从 1965 年的受难周，到 1966 年 2 月推翻恩克鲁玛的政变的第二天。照片是城里一条老房子的街。图钉标在城里"),
    b.ORIG("gh-accra", "Accra", "阿克拉", *C("gh-accra"),
        "Capital of Ghana, on the Gulf of Guinea. Ama Ata Aidoo's Changes: A Love Story (1991), which won the Commonwealth Writers' Prize for the best book from Africa in 1992, is set among the middle class of modern Accra. Aidoo died here in 2023. The photo looks out over the city. The pin is the city",
        "加纳首都，在几内亚湾边。阿玛·阿塔·艾杜的《变化：一个爱情故事》（1991）获 1992 年英联邦作家奖非洲最佳图书，写的是现代阿克拉的中产阶层。艾杜 2023 年在这里去世。照片是城市的远眺。图钉标在城里"),
]

lines = [
    b.S("gh-hg-1", "homegoing", "gh-cape-coast-castle", "Effia and Esi", "埃菲娅与埃西",
        "Two half-sisters are born in eighteenth-century Ghana, Effia among the Fante and Esi among the Asante, each unaware of the other. Effia is married off to the Englishman who governs Cape Coast Castle; Esi is captured, held in the castle's dungeons and shipped to America. Each later chapter follows one of their descendants, seven generations on two continents, down to the present.",
        "十八世纪的加纳，同父异母的两姐妹出生了：埃菲娅生在芳蒂人中间，埃西生在阿散蒂人中间，彼此都不知道对方。埃菲娅被嫁给管理海岸角城堡的英国人；埃西被俘，关进城堡的地牢，再被运往美洲。此后每一章写她们的一个后人，七代人，两个大陆，一直写到今天。",
        ["Cape Coast Castle"], ["海岸角城堡"], W + "Homegoing_(2016_novel) ; https://www.wbur.org/artery/2016/06/07/yaa-gyasi-homegoing"),
    b.S("gh-bo-1", "the-beautyful-ones-are-not-yet-born", "gh-sekondi-takoradi", "The novel as a whole", "全书",
        "'The man', a railway clerk who is never named, refuses a bribe at work and is despised for it, even by his wife Oyo, who envies the life of his old classmate Koomson, now a minister in Nkrumah's government. When the coup comes, Koomson turns up at the man's door in fear of his life, and the man helps him escape through the latrine and away by boat. The title is taken from a slogan painted on the back of a bus.",
        "从不点名的“那个人”是铁路局的小职员，他在单位拒收贿赂，因此遭人鄙视，连妻子奥约也看不起他；她羡慕的是他的老同学孔森——如今是恩克鲁玛政府的部长。政变来临时，孔森怕得要命，跑到“那个人”家门口，“那个人”帮他从茅坑里钻出去，坐船逃走。书名来自一辆巴士车尾上漆的标语。",
        ["Koomson"], ["孔森"], W + "The_Beautyful_Ones_Are_Not_Yet_Born ; https://www.ebsco.com/research-starters/literature-and-writing/beautyful-ones-are-not-yet-born-ayi-kwei-armah"),
    b.S("gh-ch-1", "changes-a-love-story", "gh-accra", "The novel as a whole", "全书",
        "Esi Sekyi, a statistician with a postgraduate degree, leaves her husband Oko, a headmaster, after he forces himself on her, a thing for which her language has no word. She falls in love with the charming businessman Ali Kondey, who already has a wife, Fusena, and agrees to become his second wife.",
        "有研究生学位的统计师埃西·塞基在当中学校长的丈夫奥科强迫了她之后离开了他——而她的语言里没有一个词能说出这件事。她爱上了风度翩翩的商人阿里·孔代，他已经有妻子富塞娜；她答应做他的第二个妻子。",
        ["Esi Sekyi"], ["埃西·塞基"], W + "Changes:_A_Love_Story ; https://kirkusreviews.com/book-reviews/ama-ata-aidoo/changes/"),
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

HEAD = "// Ghana, hand-written content (tools/content/batches/add_gh1.py, 2026-12-02).\n"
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
