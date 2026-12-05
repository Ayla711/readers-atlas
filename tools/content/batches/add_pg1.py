"""12-04: Papua New Guinea (tools/selection/pg.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No usable Papua New Guinean national list was found, so all three books are taken
as recognised classics (the 12-02 rule): Lloyd Jones's Mister Pip (2006; Booker shortlist 2007, first among novels set
in PNG on thegreatestbooks.org), Lily King's Euphoria (2014; Kirkus Prize, over 100,000 Goodreads ratings) and Vincent
Eri's The Crocodile (1970; often cited as the first novel by a Papua New Guinean, once compulsory school reading).
Places, with the reason for each:
- Bougainville Island: the setting of Mister Pip (the village is not named, so the pin is the island).
- Sepik River: Euphoria's river, after Mead, Fortune and Bateson in 1933 (tribes have invented names; pin at the
  river's Wikipedia coordinates, near its mouth, assigned to East Sepik).
- Moveave: Eri's home village; the title refers partly to a crocodile there. No photo of Moveave is on Wikimedia
  Commons; the photo is of the road near Kerema. Pin from the Wikidata coordinates of Moveave Primary School.
The map (data/pg/geo.js) is Natural Earth admin-1: twenty provinces and districts, with Bougainville as one unit.
Usage: python3 -I tools/content/batches/add_pg1.py <app_dir> tools/content/batches/coords/add_pg1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "pg", DATE)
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
    BK("mister-pip", "Mister Pip", "皮普先生", None, "Lloyd Jones", "劳埃德·琼斯", "2006", "en", False, ["Mr Pip"]),
    BK("euphoria-king", "Euphoria", "欣快", None, "Lily King", "莉莉·金", "2014", "en", False),
    BK("crocodile-eri", "The Crocodile", "鳄鱼", None, "Vincent Eri", "文森特·埃里", "1970", "en", False),
]
OLD = []

places = [
    b.ORIG("pg-bougainville", "Bougainville Island", "布干维尔岛", *C("pg-bougainville"),
        "The largest island of the Autonomous Region of Bougainville, at the eastern end of Papua New Guinea, geographically part of the Solomon Islands chain. From 1988 to 1998 it was torn by a civil war that began over the huge Panguna copper mine, and for years the island was cut off by a blockade. Lloyd Jones, a New Zealander, set Mister Pip (2006) in a coastal village here in the early 1990s: with the teachers gone, the island's last white man reopens the school and reads Great Expectations aloud. The novel was shortlisted for the Booker Prize in 2007, won the Commonwealth Writers' Prize for its region and the Kiriyama Prize, and thegreatestbooks.org ranks it first among novels set in Papua New Guinea (4,849th overall). Papua New Guinea has no national list that can be used, so it is taken as a recognised classic. The 2012 film Mr. Pip was partly shot on Bougainville. The photo shows the active Bagana volcano in the centre of the island, seen from Piva village. The village in the novel is not named, so the pin is the island",
        "巴布亚新几内亚东端布干维尔自治区最大的岛，地理上属于所罗门群岛链。1988 至 1998 年，围绕巨大的潘古纳铜矿爆发的内战撕裂了这座岛，岛子被封锁了好几年。新西兰作家劳埃德·琼斯把《皮普先生》（2006）放在 90 年代初岛上的一个海边村子：老师们都走了，岛上最后一个白人重新开了学校，给孩子们朗读《远大前程》。小说 2007 年进入布克奖短名单，获英联邦作家奖的地区奖和桐山奖，thegreatestbooks.org 把它排在以巴布亚新几内亚为背景的小说第一位（总榜第 4849）。巴布亚新几内亚没有可用的本国名单，所以作为公认的经典破例收入。2012 年的电影《皮普先生》有一部分在布干维尔拍摄。照片是从皮瓦村望见的岛中央的活火山巴加纳。小说里的村子没有名字，所以图钉标在岛上"),
    b.ORIG("pg-sepik", "Sepik River", "塞皮克河", *C("pg-sepik"),
        "The longest river on the island of New Guinea, winding north and east through swamps and grasslands to the Bismarck Sea. In the early 1930s the anthropologists Margaret Mead and Reo Fortune did fieldwork among peoples of the Sepik region, where they met Gregory Bateson. Lily King drew on that meeting for Euphoria (2014), in which three young anthropologists, Nell, her husband Fen and the Englishman Bankson, meet on a river in New Guinea in the 1930s. The novel won the Kirkus Prize for Fiction, was a finalist for the National Book Critics Circle Award and has more than 100,000 ratings on Goodreads; Papua New Guinea has no national list that can be used, so it is taken as a recognised classic. The tribes in the novel have invented names; the pin is the river at its Wikipedia coordinates, near its mouth. The photo shows the Sepik from a boat",
        "新几内亚岛上最长的河，穿过沼泽和草地向北、向东蜿蜒，注入俾斯麦海。20 世纪 30 年代初，人类学家玛格丽特·米德和里奥·福琼在塞皮克地区的几个族群中做田野调查，在那里遇见了格雷戈里·贝特森。莉莉·金以这次相遇为灵感写成《欣快》（2014）：30 年代，三个年轻的人类学家——内尔、她的丈夫芬和英国人班克森——在新几内亚的一条河上相遇。小说获柯克斯小说奖，入围美国国家书评人协会奖决选，在 Goodreads 上有十万多人评分；巴布亚新几内亚没有可用的本国名单，所以作为公认的经典破例收入。小说里的部族名字都是虚构的，图钉标在维基百科给出的河流坐标，靠近河口。照片是从船上看到的塞皮克河", region="PG-ESW"),
    b.ORIG("pg-moveave", "Moveave", "莫韦阿韦", *C("pg-moveave"),
        "Village on the coast of the Gulf of Papua in Gulf Province, among the Toaripi people. Vincent Eri was born here in 1936, became one of the first graduates of the University of Papua New Guinea in 1970, and later served as the fifth Governor-General of Papua New Guinea (1990–91); he is buried in his home village. His novel The Crocodile (1970) is often cited as the first novel by a Papua New Guinean, and it was compulsory reading in the country's secondary schools in the 1970s and 1980s. Its title refers partly to a crocodile at Moveave. Papua New Guinea has no national list that can be used, so the novel is taken as a recognised classic. No photo of Moveave itself is on Wikimedia Commons; the photo shows the road near Kerema, the provincial capital, about 60 km to the west. The pin uses the Wikidata coordinates of Moveave Primary School",
        "海湾省巴布亚湾沿岸的一个村子，在托阿里皮人居住的地方。文森特·埃里 1936 年生在这里，1970 年成为巴布亚新几内亚大学最早的一批毕业生之一，后来担任巴布亚新几内亚第五任总督（1990–1991）；他葬在故乡的村子里。他的小说《鳄鱼》（1970）常被认为是巴布亚新几内亚人写的第一部小说，70、80 年代是全国中学的必读书。书名有一层意思就是指莫韦阿韦的一条鳄鱼。巴布亚新几内亚没有可用的本国名单，所以这部小说作为公认的经典破例收入。维基共享资源上没有莫韦阿韦本地的照片，照片是往西约 60 公里的省会克雷马附近的公路。图钉用的是维基数据上莫韦阿韦小学的坐标"),
]

lines = [
    b.S("pg-pip-1", "mister-pip", "pg-bougainville", "The novel as a whole", "全书",
        "In the early 1990s a blockade cuts Bougainville off from the world, and the teachers and other outsiders leave Matilda's coastal village. Mr Watts, called Pop Eye, the only white man left and the husband of the island woman Grace, reopens the school and reads the children Great Expectations, a chapter at a time. Matilda comes to feel that Pip is her friend; her devout mother Dolores distrusts Watts and hides the book. When soldiers find the name Pip written in the sand, they take him for a rebel and burn the village, and on their return Watts is killed and Dolores dies sparing her daughter. Matilda escapes the island, reaches her father in Australia, and grows up to study Dickens.",
        "90 年代初，一场封锁把布干维尔与外界隔开，老师和其他外来的人都离开了玛蒂尔达的海边村子。岛上只剩下一个白人——外号“大眼睛”的沃茨先生，他娶了岛上的女人格蕾丝。他重新开了学校，一天一章地给孩子们读《远大前程》。玛蒂尔达渐渐觉得皮普就是她的朋友；她虔诚的母亲多洛蕾丝信不过沃茨，把书藏了起来。士兵们发现沙滩上写着“皮普”这个名字，把他当成叛军，烧了村子；他们再来时杀了沃茨，多洛蕾丝为保护女儿送了命。玛蒂尔达逃离了小岛，在澳大利亚找到父亲，长大后成了研究狄更斯的学者。",
        ["Bougainville"], ["布干维尔"], W + "Mister_Pip"),
    b.S("pg-euphoria-1", "euphoria-king", "pg-sepik", "The novel as a whole", "全书",
        "In 1933 the American anthropologist Nell Stone and her Australian husband Fen are leaving the Mumbanyo, a people Nell has found hard to bear, when they meet Andrew Bankson, an English anthropologist who has spent lonely years with the Kiona further along the Sepik and has lately tried to kill himself. He finds them a new field among the Tam, a lakeside people upriver from his own, and over the following weeks the three of them work, argue and dream up their \"Grid\" of human cultures in a kind of euphoria, while a love triangle forms between them. Fen goes off with a young man from the village, who is later killed, and the three leave for Sydney; Nell refuses Bankson's plea to stay, and he later learns that she died on the boat to New York.",
        "1933 年，美国人类学家内尔·斯通和她的澳大利亚丈夫芬正要离开让内尔难以忍受的蒙巴尼奥人，遇见了英国人类学家安德鲁·班克森——他在塞皮克河的更远处孤零零地研究基奥纳人好几年，前不久刚自杀未遂。他为他们在自己上游一个湖边的塔姆人中找到了新的田野点；接下来的几周里，三个人一起工作、争论，构想出给人类各种文化归类的“格子”，沉浸在一种“欣快”之中，彼此之间也形成了三角恋。芬跟村里一个年轻男子出走，那个年轻人后来被杀，三人离开去了悉尼；内尔拒绝了班克森留下来的请求，班克森后来得知，她死在了去纽约的船上。",
        ["Sepik"], ["塞皮克"], W + "Euphoria_(King_novel) ; https://www.npr.org/2014/06/05/314615182/suspense-along-the-sepik-with-the-young-scientists-of-euphoria ; https://books.apple.com/ca/book/euphoria/id779030944 ; https://www.goodreads.com/book/show/18467802"),
    b.S("pg-crocodile-1", "crocodile-eri", "pg-moveave", "The novel as a whole", "全书",
        "Hoiri Sevese grows up among the Toaripi people of the Gulf coast of Papua in the years before the Second World War, goes to a mission school and is married in church. The day after his son is born, a patrol officer picks him to carry loads on an inland patrol; while he is away he learns that his wife Mitoro has been taken by a crocodile, a death the village blames on sorcerers. Refused leave, he deserts to go home and avenge her. When war comes he is sent as a carrier for the Australian army, and at the end he returns to his village with eleven pounds and a little tobacco, caught between his people's ways and those of the white men who rule them.",
        "霍伊里·塞韦塞在第二次世界大战前的巴布亚湾沿岸、托阿里皮人当中长大，上过教会学校，在教堂里结了婚。儿子出生的第二天，一名巡逻官挑中他，跟着去内陆巡逻当挑夫；在外头他得知妻子米托罗被鳄鱼叼走了，村里人认为这是巫师作祟。请假不准，他就开小差回家，要为妻子报仇。战争来了，他被派去给澳大利亚军队当挑夫；到最后，他带着十一英镑和几根烟草回到村子，夹在本族人的规矩和统治他们的白人的规矩之间，无所适从。",
        ["Toaripi", "crocodile"], ["托阿里皮", "鳄鱼"], W + "Vincent_Eri ; https://books.google.com/books/about/The_Crocodile.html?id=i597PwAACAAJ ; https://australianhumanitiesreview.org/2015/05/01/from-pacific-way-to-pacific-solution-sovereignty-and-dependence-in-oceanic-literature/ ; https://tasmanianbibliophileatlarge.wordpress.com/2020/09/22/the-crocodile-by-vincent-eri/ ; https://www.goodreads.com/book/show/2397104.The_Crocodile"),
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

HEAD = "// Papua New Guinea, hand-written content (tools/content/batches/add_pg1.py, 2026-12-04).\n"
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
