"""12-04: United Arab Emirates (tools/selection/ae.md; on 12-04 the reader asked to cover the rest of the world, two or
three books a country where few qualify). No Emirati national list was found and no book qualifies. Wilfred Thesiger's
Arabian Sands (1959; already in the Oman pack, second among books set in the UAE on thegreatestbooks.org) gets a second
line, at Liwa, as a recognised classic (the 12-02 rule); Deepak Unnikrishnan's Temporary People (2017) and Maha
Gargash's The Sand Fish (2009) are taken under the 12-04 rule.
Places, with the reason for each:
- Liwa Oasis: where Thesiger's first crossing of the Empty Quarter ends (travel book).
- Abu Dhabi: where most of the stories of Temporary People are set (in the book).
- Dubai Creek: the heart of the 1950s town where The Sand Fish is set; the novel names no precise spot (in the book).
The map (data/ae/geo.js) is Natural Earth admin-1: the seven emirates; Natural Earth's two small "Neutral Zone" units are
folded into Sharjah and Ras Al Khaimah, the neighbours they share most border with.
Usage: python3 -I tools/content/batches/add_ae1.py <app_dir> tools/content/batches/coords/add_ae1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ae", DATE)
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
    BK("temporary-people", "Temporary People", "临时的人", None, "Deepak Unnikrishnan", "迪帕克·乌尼克里希南", "2017", "en", False, ["Pravasis"]),
    BK("sand-fish-gargash", "The Sand Fish", "沙鱼", None, "Maha Gargash", "玛哈·加尔加什", "2009", "en", False, ["The Sand Fish: A Novel from Dubai", "Noora"]),
]
OLD = ["arabian-sands"]

places = [
    b.ORIG("ae-liwa", "Liwa Oasis", "利瓦绿洲", *C("ae-liwa"),
        "Crescent of oases in the south of the emirate of Abu Dhabi, its villages and date-palm groves strung among high dunes on the edge of the Empty Quarter. In mid-December 1946, at the end of his first crossing of the Empty Quarter from Mughshin in Oman, Wilfred Thesiger and his companions reached the well of Khaba near Liwa; on his second crossing he came through Liwa again on his way to the town of Abu Dhabi in March 1948, and later he went hawking in the oasis with Sheikh Zayed. Arabian Sands (1959) ranks second among books set in the United Arab Emirates on thegreatestbooks.org, as it does for Oman. The UAE has no national list, so the travel book is taken as a recognised classic. The photo shows date palms among the dunes of Liwa. The pin is the oasis",
        "阿布扎比酋长国南部一串新月形的绿洲，村落和椰枣林散布在空白之地边缘的高大沙丘之间。1946 年 12 月中旬，威尔弗雷德·塞西杰从阿曼的穆格欣出发第一次穿越空白之地，最后和同伴们到达利瓦附近的哈巴井；第二次穿越时，他在 1948 年 3 月前往阿布扎比镇的路上再次经过利瓦，后来还和谢赫扎耶德在绿洲里放鹰打猎。thegreatestbooks.org 把《阿拉伯沙地》（1959）排在以阿联酋为背景的书的第二位，在阿曼也是第二。阿联酋没有本国名单，所以这部游记作为公认的经典破例收入。照片是利瓦沙丘间的椰枣林。图钉标在绿洲"),
    b.ORIG("ae-abu-dhabi", "Abu Dhabi", "阿布扎比", *C("ae-abu-dhabi"),
        "Capital of the United Arab Emirates, on an island off the Gulf coast; Thesiger found a small town of about two thousand people here in 1948, and it has since grown with oil into a city of towers, in a country where more than 80 percent of residents are foreign nationals. Deepak Unnikrishnan, a writer from Abu Dhabi who was born in Kerala, set most of the stories of Temporary People (2017) in the city; the book won the inaugural Restless Books Prize for New Immigrant Writing, the Hindu Prize and the Moore Prize. The UAE has no national list, so it is taken under the 12-04 rule to cover the rest of the world. The photo shows the skyline of Abu Dhabi from the sea. The pin is the city",
        "阿联酋的首都，位于海湾岸边的一座岛上；1948 年塞西杰来时，这里只是一个两千来人的小镇，后来靠石油长成了高楼林立的城市——在这个国家，八成以上的居民是外国人。生于喀拉拉、来自阿布扎比的作家迪帕克·乌尼克里希南，把《临时的人》（2017）里的大多数故事放在这座城市；这本书获首届“无休书屋新移民写作奖”、印度《印度教徒报》文学奖和英国摩尔奖。阿联酋没有本国名单，这本书按 12-04 的规则（剩下的国家尽量补上）收入。照片是从海上望见的阿布扎比天际线。图钉标在城里"),
    b.ORIG("ae-dubai-creek", "Dubai Creek", "迪拜河", *C("ae-dubai-creek"),
        "Inlet of the sea that divides old Dubai into Deira and Bur Dubai, crossed by the wooden abra ferries; in the 1950s, before oil was found, the town lived by trade and above all by pearling. Maha Gargash, born in Dubai into a prominent business family, made documentaries for Dubai Television before writing her first novel, The Sand Fish (2009), set in the 1950s: a girl from the mountains is married to a rich pearl merchant and begins a new life by the sea in Dubai. The novel names no precise spot, so the pin marks the creek, the heart of the old town. The UAE has no national list, so the novel is taken under the 12-04 rule to cover the rest of the world. The photo shows an abra crossing the creek. The pin is the creek",
        "把老迪拜分成德伊勒和巴尔迪拜两半的一道海湾，木制的阿布拉渡船在上面往来；20 世纪 50 年代还没有发现石油，小城靠贸易、尤其靠采珠为生。玛哈·加尔加什出生在迪拜一个有名的商人家庭，先在迪拜电视台拍纪录片，后来写了第一部小说《沙鱼》（2009），故事放在 50 年代：一个山里姑娘嫁给富有的珍珠商人，在迪拜的海边开始新生活。小说没有写出确切地点，所以图钉标在老城的中心迪拜河。阿联酋没有本国名单，这部小说按 12-04 的规则（剩下的国家尽量补上）收入。照片是渡河的阿布拉。图钉标在河上", region="AE-DU"),
]

lines = [
    b.S("ae-arabian-sands-1", "arabian-sands", "ae-liwa", "Chapter 7, \"The First Crossing of the Empty Quarter\", and Chapter 12, \"From Sulaiyil to Abu Dhabi\"", "第七章“第一次穿越空白之地”与第十二章“从苏莱伊勒到阿布扎比”",
        "Short of food and water, Thesiger and his four companions cross the great dunes of the Uruq al Shaiba and in mid-December 1946 reach the well at Khaba, near the Liwa Oasis, where they are taken to a camp of Bait Imani herdsmen and keep secret that Thesiger is not an Arab. A year later, on his second crossing, after he and his party have been held at Sulaiyil, they come north again through Liwa to Abu Dhabi, then a small town of about two thousand people, and stay there for twenty days before riding on to Buraimi, where they spend a month with Sheikh Zayed.",
        "缺粮少水的塞西杰和四个同伴越过乌鲁格沙伊巴的大沙丘，1946 年 12 月中旬到达利瓦绿洲附近的哈巴井；他们被带到拜特伊马尼部落牧人的营地，一路瞒着塞西杰不是阿拉伯人的事。一年后第二次穿越，他和同伴在苏莱伊勒被扣押过一阵，随后又一路向北经过利瓦，来到当时只有两千来人的小镇阿布扎比，住了二十天，再骑骆驼去布赖米，在谢赫扎耶德那里待了一个月。",
        ["Liwa"], ["利瓦"], W + "Arabian_Sands ; https://thesiger.prm.ox.ac.uk/index.php/thesigers-journeys/11-thesigers-journeys-in-arabia-first-empty-quarter-crossing-1946-7.html ; https://thesiger.prm.ox.ac.uk/index.php/thesigers-journeys/16-thesigers-journeys-in-arabia-united-arab-emirates-and-oman-spring-1948.html ; https://blogs.fu-berlin.de/expertsandknowledges/files/2011/10/chap7.pdf"),
    b.S("ae-temporary-people-1", "temporary-people", "ae-abu-dhabi", "The book as a whole", "全书",
        "Temporary People gathers twenty-eight loosely linked stories, poems and lists, in three \"books\", about the guest workers who built the cities of the Gulf, most of them set in Abu Dhabi among Malayali workers from Kerala. Each book returns to a chapter called \"Pravasis\", Malayalam for migrants: the first lists the words that are used for them, expat, guest worker, non-citizen, homesick, and ends \"Temporary. People.\"; the second runs to two and a half pages of the jobs they do. In one story workers are made to order for the Abu Dhabi government because they will not wilt in the sun, and Malayalam, Arabic and English slang run together through the whole book.",
        "《临时的人》由二十八篇松散相连的故事、诗和清单组成，分成三“卷”，写的是建起海湾城市的外籍劳工，大多发生在阿布扎比、在来自喀拉拉的马拉雅拉姆人中间。每一卷都会回到一个叫“Pravasis”的章节——马拉雅拉姆语里的“移民”：第一次，它列出人们用来称呼他们的词——外派、客籍工人、非公民、想家——最后落在“临时的。人。”；第二次，是两页半他们干的活计的清单。有一篇故事里，劳工是按阿布扎比政府的订单造出来的，因为他们不会在烈日下蔫掉；整本书里，马拉雅拉姆语、阿拉伯语和英语俚语混在一起。",
        ["Abu Dhabi"], ["阿布扎比"], "https://csmonitor.com/Books/Book-Reviews/2017/0314/Temporary-People-depicts-the-lives-of-guest-workers-in-the-UAE ; https://kirkusreviews.com/book-reviews/deepak-unnikrishnan/temporary-people/ ; https://www.dawn.com/news/1349865 ; https://restlessbooks.org/bookstore/temporary-people ; https://bookmarks.reviews/reviews/temporary-people"),
    b.S("ae-sand-fish-1", "sand-fish-gargash", "ae-dubai-creek", "The novel as a whole", "全书",
        "Seventeen-year-old Noora, one of the last of the Al-Salmi, a mountain tribe that has almost died out, has run free in the sun-battered mountains at the tip of the Arabian Peninsula. When her mother dies her father sinks into a daze, and her brother, determined to see her married, promises her as third wife to Jassem, a rich and much older pearl merchant in Dubai, who wants from her the child he has never had. In his house by the sea, in the 1950s, when pearls are still Dubai's wealth and oil has not yet been found, she does not take easily to her role, and she is drawn to Hamad, Jassem's assistant, for whom she sews a garment for diving.",
        "十七岁的努拉是萨勒米部落最后的几个人之一——这个山地部落几乎已经消亡——她一直在阿拉伯半岛尖端烈日炙烤的群山里自由奔跑。母亲死后，父亲陷入恍惚，哥哥一心要把她嫁出去，把她许给迪拜一个富有而年长得多的珍珠商人贾西姆做第三个妻子——他要她生下他从来没有过的孩子。20 世纪 50 年代，珍珠还是迪拜的财富，石油还没有发现；在他海边的宅子里，她很难安于自己的角色，并被贾西姆的助手哈马德吸引，替他缝了一件潜水穿的衣服。",
        ["Dubai"], ["迪拜"], "https://www.themodernnovel.org/asia/arab/united-arab-emirates/gargash/sand/ ; https://buecher.de/artikel/buch/the-sand-fish/26604713 ; https://www.kirkusreviews.com/book-reviews/maha-gargash/the-sand-fish/ ; https://everand.com/book/163575591/The-Sand-Fish-A-Novel-from-Dubai ; https://www.librarything.es/work/8465029"),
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

HEAD = "// United Arab Emirates, hand-written content (tools/content/batches/add_ae1.py, 2026-12-04).\n"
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
