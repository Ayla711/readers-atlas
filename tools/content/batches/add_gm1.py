"""12-05: The Gambia (tools/selection/gm.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Gambian national list was found. Alex Haley's Roots (1976) qualifies on its own
evidence (first among books set in the Gambia on thegreatestbooks.org, 765th overall; over 160,000 Goodreads ratings);
Mungo Park's Travels in the Interior Districts of Africa (1799) is taken as a recognised classic (the 12-02 rule).
Places, with the reason for each:
- Jufureh: Kunta Kinte's village, "Juffure" in the book (in the book).
- Karantaba Tenda: the village near the site of Pisania, the trading post where Park's journey began and ended (travel
  book); the pin uses Wikipedia's coordinates for the village.
The map (data/gm/geo.js) is Natural Earth admin-1: five divisions and Banjul.
Usage: python3 -I tools/content/batches/add_gm1.py <app_dir> tools/content/batches/coords/add_gm1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "gm", DATE)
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
    BK("roots-haley", "Roots: The Saga of an American Family", "根：一个美国家族的历史", None, "Alex Haley", "亚历克斯·哈利", "1976", "en", False, ["Roots"]),
    BK("travels-interior-africa", "Travels in the Interior Districts of Africa", "非洲内陆行记", None, "Mungo Park", "芒戈·帕克", "1799", "en", True),
]
OLD = []

places = [
    b.ORIG("gm-jufureh", "Jufureh", "朱富雷", *C("gm-jufureh"),
        "Mandinka village on the north bank of the Gambia River, about 30 km from its mouth, opposite Kunta Kinteh Island, the old British fort once called James Island, from which enslaved people were shipped. Alex Haley traced his family back to Kunta Kinte of Juffure, as he spelled it, and Roots (1976), which he called \"faction\", begins with Kunta's boyhood here. It spent 22 weeks at the top of The New York Times best-seller list, won Haley a special Pulitzer Prize in 1977 and became a famous television series; historians have since disputed its genealogy, and Haley settled a plagiarism suit over some passages. It is ranked first among books set in the Gambia on thegreatestbooks.org (765th overall) and has more than 160,000 ratings on Goodreads. The photo shows Kunta Kinteh Island in the river near Jufureh. The pin is the village",
        "冈比亚河北岸的一个曼丁卡人村庄，距河口约 30 公里，对面就是昆塔金特岛——旧称詹姆斯岛，岛上有一座英国旧要塞，当年被奴役的人从这里被运走。亚历克斯·哈利把家族追溯到朱富雷（他拼作 Juffure）的昆塔·金特，《根》（1976）——他自称是“事实加虚构”——就从昆塔在这里的童年写起。这本书在《纽约时报》畅销书榜首待了 22 周，1977 年为哈利赢得普利策特别奖，又被拍成轰动一时的电视剧；此后历史学家对书中的家谱提出了质疑，哈利也因部分段落被控抄袭而和解。它在 thegreatestbooks.org 以冈比亚为背景的书里排第一（总榜第 765），在 Goodreads 上有十六万多人评分。照片是朱富雷附近河中的昆塔金特岛。图钉标在村里"),
    b.ORIG("gm-karantaba", "Karantaba Tenda (Pisania)", "卡兰塔巴滕达（皮萨尼亚）", *C("gm-karantaba"),
        "Village in Sami District, Central River Division, near the site of Pisania, the British trading post on the upper Gambia River. The Scottish surgeon Mungo Park, sent by the African Association, set off from here in December 1795 to look for the Niger; he was held prisoner by a Moorish chief for about four months, escaped, reached the Niger at Ségou in July 1796, and came back down to the Gambia in 1797. His Travels in the Interior Districts of Africa (1799) was a best-seller and shaped how Europe saw West Africa. The Gambia has no national list that can be used, so it is taken as a recognised classic. The photo shows the Gambia River at Bansang, a few miles downstream. The pin uses Wikipedia's coordinates for Karantaba Tenda",
        "中河区萨米县的一个村子，靠近冈比亚河上游英国商站皮萨尼亚的旧址。受非洲协会派遣的苏格兰外科医生芒戈·帕克 1795 年 12 月从这里出发去寻找尼日尔河；他被一位摩尔人酋长囚禁了约四个月，逃出后在 1796 年 7 月到达塞古的尼日尔河边，1797 年又回到冈比亚河。他的《非洲内陆行记》（1799）成了畅销书，深刻影响了欧洲人对西非的认识。冈比亚没有可用的本国名单，所以这本书作为公认的经典破例收入。照片是下游不远处邦桑一带的冈比亚河。图钉用的是维基百科给卡兰塔巴滕达的坐标"),
]

lines = [
    b.S("gm-roots-1", "roots-haley", "gm-jufureh", "The book as a whole", "全书",
        "Kunta Kinte grows up in the Mandinka village of Juffure, learning the ways of his people, until at about seventeen, while cutting wood for a drum, he is seized by slave catchers. He survives the crossing in the hold of a slave ship and is sold in colonial Virginia, where his master names him Toby. He refuses the name and runs away again and again, until slave catchers cut off part of his foot. He marries Bell, and tells their daughter Kizzy the words of his own language and the story of where he came from. Kizzy is sold away to North Carolina, and the story passes down through her son, Chicken George, to Tom Murray and his daughter Cynthia, and at last to her grandson, Alex Haley.",
        "昆塔·金特在曼丁卡人的村子朱富雷长大，学着本族人的规矩生活；大约十七岁那年，他出村砍木头做鼓，被捕奴人抓走。他熬过了运奴船底舱里的航程，在殖民地时期的弗吉尼亚被卖掉，主人给他起名叫托比。他不认这个名字，一次又一次地逃跑，直到捕奴人砍掉了他的半只脚。他娶了贝尔，把本族语言的词语和自己从哪里来的故事讲给女儿基齐听。基齐被卖到北卡罗来纳，故事由她的儿子“斗鸡乔治”传给汤姆·默里和他的女儿辛西娅，最后传到辛西娅的外孙——亚历克斯·哈利。",
        ["Juffure"], ["朱富雷"], W + "Roots:_The_Saga_of_an_American_Family"),
    b.S("gm-park-1", "travels-interior-africa", "gm-karantaba", "The book as a whole", "全书",
        "In 1795 the African Association sends Mungo Park, a young Scottish surgeon, to find the course of the Niger. He lands on the Gambia and stays at the trading post of Pisania, then sets off inland with a few servants. Robbed and harassed on the way, he is taken prisoner by a Moorish chief and held for about four months before he escapes alone, with almost nothing but his horse and compass. In July 1796 he reaches the Niger at Ségou and sees it flowing to the east, follows it for some eighty miles until he can go no further, and then, ill and penniless, makes his way back to the Gambia with a caravan, returning to Britain in 1797.",
        "1795 年，非洲协会派年轻的苏格兰外科医生芒戈·帕克去查明尼日尔河的流向。他在冈比亚河登岸，在皮萨尼亚商站住下，然后带着几个仆人向内陆出发。一路上他屡遭抢劫和刁难，又被一位摩尔人酋长俘虏，关了大约四个月，最后独自逃了出来，身边几乎只剩一匹马和一个指南针。1796 年 7 月，他在塞古到达尼日尔河，看见河水向东流去；他沿河走了大约八十英里，再也走不动了，便在贫病交加中随一支商队回到冈比亚河，1797 年返回英国。",
        ["Pisania"], ["皮萨尼亚"], W + "Mungo_Park_(explorer)"),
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

HEAD = "// The Gambia, hand-written content (tools/content/batches/add_gm1.py, 2026-12-05).\n"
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
