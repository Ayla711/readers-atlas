"""12-05: three well-known writers the reader found missing (12-05: "部分名作家仍然缺，要补"), added as recognised
classics outside the national lists, like the 12-01 gap batches (no change to tools/selection):

- Sylvia Plath, The Bell Jar (1963), on the US map at the Barbizon, the hotel for women in New York that the novel
  calls the Amazon (prototype); her grave at Heptonstall, West Yorkshire, on the UK map (pilgrimage, with Ted
  Hughes's Birthday Letters, already on the map).
- Ursula K. Le Guin, The Lathe of Heaven (1971), set in Portland, Oregon, her home from 1959 (original); Always
  Coming Home (1985), whose Valley of the Na is modelled on the Napa Valley of her childhood summers (prototype).
- Angela Carter, Wise Children (1991), at 49 Bard Road, Brixton (original, pinned on Brixton: the street is
  invented); The Bloody Chamber (1979), whose Marquis's castle on a tidal island off the coast of Brittany is
  commonly read as Mont-Saint-Michel (prototype, on the French map); her home from 1976, 107 The Chase, Clapham,
  English Heritage blue plaque 2019 (pilgrimage, both books).

All notes and scene notes are in our own words (every book is in copyright; no quotation). Facts: the pages in
fact_source. Coordinates: Wikipedia (Barbizon 63, Portland, Napa Valley AVA, Mont-Saint-Michel, Brixton) and
Wikimedia Commons photo locations (Plath's grave; 107 The Chase). Photos: Wikimedia Commons, credits in
docs/photo-credits.md.

Usage: python3 -I tools/content/batches/add_authors_1205.py <app_dir>"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP = sys.argv[1]
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
C = "https://commons.wikimedia.org/wiki/File:"
BY_SA = {"2.0": "https://creativecommons.org/licenses/by-sa/2.0", "3.0": "https://creativecommons.org/licenses/by-sa/3.0",
         "4.0": "https://creativecommons.org/licenses/by-sa/4.0"}

def PH(pid, w, h, author, ver, file, alt_en, alt_zh):
    return {"file": f"images/places/{pid}.jpg", "width": w, "height": h, "author": author, "license": "CC BY-SA " + ver,
            "license_url": BY_SA[ver], "source": C + file.replace(" ", "_"), "alt_en": alt_en, "alt_zh": alt_zh}

def BK(id, title, zh, author, author_zh, year, aliases):
    return dict(id=id, title=title, title_zh=zh, author=author, author_zh=author_zh, year=year, orig_lang="en",
                public_domain=False, source_url=None, aliases=aliases)

MARK = "12-05: Plath, Le Guin and Carter (tools/content/batches/add_authors_1205.py)"

# ---------------------------------------------------------------- United States
US_BOOKS = [
    BK("bell-jar", "The Bell Jar", "钟形罩", "Sylvia Plath", "西尔维娅·普拉斯", "1963", ["Victoria Lucas", "Esther Greenwood"]),
    BK("lathe-of-heaven", "The Lathe of Heaven", "天钧", "Ursula K. Le Guin", "厄休拉·勒古恩", "1971", ["George Orr", "Le Guin"]),
    BK("always-coming-home", "Always Coming Home", "总是回家", "Ursula K. Le Guin", "厄休拉·勒古恩", "1985", ["Kesh", "Le Guin"]),
]
US_PLACES = [
    b.PROTO("us-barbizon", "The Barbizon (Barbizon 63), New York", "纽约 · 巴比松酒店（今 Barbizon 63）", 40.76444444, -73.96611111,
            "Barbizon 63 (Wikipedia coordinates)", W + "Barbizon_63",
            "The 'Amazon', the hotel for women where Esther Greenwood stays in The Bell Jar, is this building at East 63rd Street and "
            "Lexington Avenue, a women-only residential hotel from 1927 to 1981. In June 1953 Sylvia Plath lived here for a month as "
            "one of twenty college women chosen as guest editors at Mademoiselle, the magazine that became the novel's Ladies' Day; "
            "the novel follows that month closely. It is now flats. The pin is the building",
            "《钟形罩》里埃丝特·格林伍德住的女子酒店“亚马逊”，原型就是东 63 街和列克星敦大道路口的这栋楼，1927 到 1981 年只住女性。"
            "1953 年 6 月，西尔维娅·普拉斯作为《小姐》（Mademoiselle）杂志选出的二十位大学生客座编辑之一，在这里住了一个月；"
            "这本杂志就是小说里的《淑女时光》，小说几乎照着那一个月来写。如今这里是公寓楼。图钉标在楼上",
            fact_source=W + "Barbizon_63 ; " + W + "The_Bell_Jar ; " + W + "Sylvia_Plath",
            photo=PH("us-barbizon", 800, 599, "Dmadeo", "3.0", "Barbizon-hotel.jpg",
                     "The brick tower of the former Barbizon Hotel for Women, seen from below", "仰望昔日巴比松女子酒店的砖砌塔楼")),
    b.ORIG("us-portland-lathe", "Portland, Oregon", "俄勒冈州波特兰", 45.52, -122.68194444,
           "Portland, Oregon (Wikipedia coordinates)", W + "Portland,_Oregon",
           "The Lathe of Heaven is set here in 2002, as Le Guin imagined it in 1971: a city of three million under endless rain, short "
           "of food, in a world of war and climate change. Le Guin lived in Portland from 1959 until her death in 2018. The photo "
           "shows downtown Portland with Mount Hood behind it. The pin is the city",
           "《天钧》的故事就发生在这里，是勒古恩 1971 年想象的 2002 年的波特兰：三百万人挤在一座雨下个不停的城里，粮食短缺，世界陷在战争和气候变化里。"
           "勒古恩 1959 年搬来波特兰，在这里一直住到 2018 年去世。照片是波特兰市中心和背后的胡德山。图钉标在城市",
           fact_source=W + "The_Lathe_of_Heaven ; " + W + "Ursula_K._Le_Guin",
           photo=PH("us-portland-lathe", 800, 321, "Truflip99", "4.0", "Portland and Mt. Hood 2018 2.jpg",
                    "Downtown Portland with Mount Hood on the horizon", "波特兰市中心，远处是胡德山")),
    b.PROTO("us-napa-valley", "Napa Valley, California", "加州纳帕谷", 38.4012015, -122.33017772,
            "Napa Valley AVA (Wikipedia coordinates)", W + "Napa_Valley_AVA",
            "In Always Coming Home the Kesh live in the Valley of the Na, in a Northern California of the far future after the seas "
            "have risen. The valley is modelled on the Napa Valley, where Le Guin's family spent the summers when she was a child, "
            "away from their house in Berkeley. The photo shows vineyards in the valley. The pin is the middle of the valley",
            "《总是回家》里的克什人生活在“纳河谷”，那是海平面大涨之后、遥远未来的北加州。这条河谷照纳帕谷写成：勒古恩小时候，"
            "一家人平时住在伯克利，夏天就去纳帕谷的家。照片是谷里的葡萄园。图钉标在河谷中段",
            fact_source=W + "Always_Coming_Home ; " + W + "Ursula_K._Le_Guin",
            photo=PH("us-napa-valley", 800, 275, "Brocken Inaglory", "3.0", "Vineyards in Napa Valley 7.jpg",
                     "Vineyards in the Napa Valley in autumn colours, with hills behind", "秋色里的纳帕谷葡萄园，背后是山")),
]
US_LINES = [
    b.S("bell-jar-s1", "bell-jar", "us-barbizon", "Chapters 1-9, New York", "第 1-9 章，纽约",
        "In the summer of 1953, Esther Greenwood, a nineteen-year-old student from the suburbs of Boston, comes to New York for a "
        "month as a guest editor at Ladies' Day and lodges with the other prize-winning girls at the Amazon, a hotel for women. "
        "The parties, the clothes and the city leave her feeling nothing but numb and adrift. When the month ends she goes home, "
        "and there she slides into the depression at the heart of the novel.",
        "1953 年夏天，波士顿郊区来的十九岁大学生埃丝特·格林伍德，到纽约给《淑女时光》杂志当一个月的客座编辑，"
        "和其他获选的女孩一起住在女子酒店“亚马逊”。派对、衣裳和这座城市都只让她觉得麻木、漂浮。一个月结束后她回到家，"
        "陷进了小说核心的那场抑郁。",
        ["a hotel for women"], ["女子酒店“亚马逊”"], W + "The_Bell_Jar ; " + W + "Barbizon_63"),
    b.S("lathe-s1", "lathe-of-heaven", "us-portland-lathe", "The novel", "全书",
        "In a rain-soaked, overcrowded Portland in 2002, the draftsman George Orr finds that some of his dreams change the world, and "
        "the past with it, while only he remembers how it was. Sent to the psychiatrist William Haber, he becomes the instrument of "
        "Haber's plans to improve things by dream: an end to overcrowding, to cancer, to war. Each wish is granted in a way that "
        "makes the world worse.",
        "2002 年，雨水不断、人满为患的波特兰，绘图员乔治·奥尔发现自己有些梦会改变世界，连过去也一起改掉，而只有他记得原来的样子。"
        "他被送到精神科医生威廉·哈伯那里，成了哈伯用梦改良世界的工具：消除人口过剩、癌症、战争。每个愿望都实现了，却都让世界变得更糟。",
        ["Portland"], ["波特兰"], W + "The_Lathe_of_Heaven"),
    b.S("ach-s1", "always-coming-home", "us-napa-valley", "The book", "全书",
        "Part novel and part invented ethnography, the book gathers stories, poems, songs, recipes, maps and a long life story of "
        "the woman Stone Telling, all from the Kesh, a peaceful people of the Valley of the Na in a distant Northern California "
        "long after our civilisation has fallen. Pandora, a scholar of something like our time, puts it together.",
        "这本书一半是小说，一半是虚构的民族志：收集了克什人的故事、诗、歌、食谱、地图，还有一位名叫“石语”的女人的一生自述。"
        "克什人是遥远未来北加州纳河谷里一个和平的民族，生活在我们的文明崩塌很久之后。整理这一切的，是一位像来自我们这个时代的学者潘多拉。",
        ["Valley of the Na"], ["纳河谷"], W + "Always_Coming_Home"),
]

# ---------------------------------------------------------------- United Kingdom
UK_BOOKS = [
    BK("wise-children", "Wise Children", "明智的孩子", "Angela Carter", "安吉拉·卡特", "1991", ["Dora Chance", "Nora Chance", "Bard Road"]),
    BK("bloody-chamber", "The Bloody Chamber", "染血之室", "Angela Carter", "安吉拉·卡特", "1979", ["The Bloody Chamber and Other Stories"]),
]
UK_PLACES = [
    b.ORIG("brixton-wise-children", "Brixton, London", "伦敦 · 布里克斯顿", 51.4575, -0.1175,
           "Brixton (Wikipedia coordinates)", W + "Brixton",
           "Wise Children opens on 23 April, Shakespeare's birthday, at 49 Bard Road, Brixton, where the twins Dora and Nora Chance, "
           "old chorus girls born south of the river, on the unfashionable side of London, are turning seventy-five. The street is invented; the south "
           "London of music halls and theatrical digs is not. Angela Carter lived a mile or two away in Clapham. The photo shows "
           "St Matthew's Garden and Lambeth Town Hall in Brixton. The pin is Brixton",
           "《明智的孩子》开头是 4 月 23 日，莎士比亚的生日，布里克斯顿巴德路 49 号：一对老歌舞团女孩、双胞胎朵拉和诺拉·钱斯在这天满七十五岁，"
           "她们生在泰晤士河南岸、伦敦不体面的那一边。这条街是虚构的，但满是杂耍剧场和艺人寄宿屋的南伦敦是真的。安吉拉·卡特就住在一两英里外的克拉珀姆。"
           "照片是布里克斯顿的圣马修花园和兰贝斯市政厅。图钉标在布里克斯顿",
           fact_source=W + "Wise_Children ; https://www.npr.org/2008/01/21/18031352/excerpt-wise-children ; https://www.lrb.co.uk/v13/n11/patrick-parrinder/its-only-a-paper-moon",
           photo=PH("brixton-wise-children", 800, 600, "Chris Wood", "4.0", "Brixton - St Matthews Garden and Town Hall (geograph 7133390).jpg",
                    "St Matthew's Garden in Brixton, with the clock tower of Lambeth Town Hall", "布里克斯顿圣马修花园和兰贝斯市政厅的钟楼")),
    b.PIL("carter-107-the-chase", "107 The Chase, Clapham (Angela Carter's home)", "伦敦克拉珀姆 · 蔡斯街 107 号（安吉拉·卡特故居）",
          51.466284, -0.147825,
          "107 The Chase (Wikimedia Commons photo location)", C + "Angela_Carter_-_107_The_Chase_Clapham_London_SW4_0NR_London_Borough_of_Lambeth.jpg",
          "Angela Carter (1940-1992) moved into this terraced house near Clapham Common in 1976 and lived here for the rest of her "
          "life. She published The Bloody Chamber, Nights at the Circus and Wise Children while living here, tutored the young Kazuo Ishiguro at the "
          "kitchen table and had J. G. Ballard, Ian McEwan and Salman Rushdie to visit. English Heritage put up a blue plaque in "
          "2019. It is a private house. The pin is the house",
          "安吉拉·卡特（1940-1992）1976 年搬进克拉珀姆公园旁这栋联排房子，在这里住到去世。《染血之室》《马戏团之夜》《明智的孩子》都是她住在这里时出版的；"
          "她在厨房桌边辅导过年轻的石黑一雄，巴拉德、麦克尤恩、拉什迪都是这里的客人。英格兰遗产委员会 2019 年为她挂上蓝牌。房子是私宅。图钉标在房子",
          ["bloody-chamber", "wise-children"],
          fact_source="https://www.english-heritage.org.uk/visit/blue-plaques/angela-carter/ ; https://www.english-heritage.org.uk/about-us/search-news/pr-angela-carter-blue-plaque",
          photo=PH("carter-107-the-chase", 800, 600, "Spudgun67", "4.0", "Angela Carter - 107 The Chase Clapham London SW4 0NR London Borough of Lambeth.jpg",
                   "107 The Chase, a brick terraced house with Angela Carter's blue plaque", "蔡斯街 107 号，挂着安吉拉·卡特蓝牌的砖砌联排房子")),
    b.PIL("plath-grave-heptonstall", "Sylvia Plath's grave, Heptonstall", "黑普顿斯托尔 · 西尔维娅·普拉斯墓", 53.74773837, -2.02316325,
          "Sylvia Plath's grave in Heptonstall (Wikimedia Commons photo location)", C + "Sylvia_Plath%27s_grave_in_Heptonstall_-_geograph.org.uk_-_5708769.jpg",
          "Sylvia Plath (1932-1963) died in London in February 1963, a month after The Bell Jar came out under a pseudonym. She is "
          "buried here, in the extension to the churchyard of the hilltop village of Heptonstall in West Yorkshire, close to Ted "
          "Hughes's home country around Mytholmroyd; he chose the words on her headstone. Readers leave pens on the grave. The pin "
          "is the graveyard",
          "西尔维娅·普拉斯（1932-1963）1963 年 2 月在伦敦去世，离《钟形罩》以化名出版只有一个月。她葬在西约克郡山顶小村黑普顿斯托尔教堂墓地的扩建区，"
          "离特德·休斯的家乡迈瑟姆罗伊德不远；墓碑上的话是休斯选的。读者常在墓前插上一支支笔。图钉标在墓地",
          ["bell-jar", "birthday-letters"],
          fact_source=W + "Heptonstall ; " + W + "Sylvia_Plath",
          photo=PH("plath-grave-heptonstall", 800, 619, "Neil Theasby", "2.0", "Sylvia Plath's grave in Heptonstall - geograph.org.uk - 5708769.jpg",
                   "Sylvia Plath's grave at Heptonstall, with pens left by readers", "黑普顿斯托尔的普拉斯墓，墓前插满读者留下的笔")),
]
UK_LINES = [
    b.S("wise-children-s1", "wise-children", "brixton-wise-children", "Chapter 1", "第 1 章",
        "Dora Chance, seventy-five today, tells the story from the house at 49 Bard Road, Brixton, left to the twins by Grandma "
        "Chance. They are the unacknowledged daughters of the great Shakespearean actor Melchior Hazard, who lives across the river "
        "and turns a hundred on the same day; by the evening an invitation to his party has them crossing London to settle the "
        "family's tangled accounts.",
        "今天满七十五岁的朵拉·钱斯在布里克斯顿巴德路 49 号讲这个故事，这栋房子是钱斯奶奶留给双胞胎的。她们是莎剧大演员梅尔基奥·哈泽德不肯认的女儿，"
        "他住在河对岸，也在同一天满一百岁；到了晚上，一张生日宴的请柬让姐妹俩穿过伦敦，去清算这一家子乱成一团的旧账。",
        ["Brixton"], ["布里克斯顿"], W + "Wise_Children ; https://www.npr.org/2008/01/21/18031352/excerpt-wise-children"),
]

# ---------------------------------------------------------------- France
FR_PLACES = [
    b.PROTO("fr-mont-saint-michel", "Mont-Saint-Michel", "圣米歇尔山", 48.636, -1.511,
            "Mont-Saint-Michel (Wikipedia coordinates)", W + "Mont-Saint-Michel",
            "In the title story of Angela Carter's The Bloody Chamber, a retelling of Bluebeard, a young pianist from Paris is taken by "
            "her rich older husband, the Marquis, to his castle on the coast of Brittany, on an island cut off from the land by the "
            "tide twice a day. Readers have long seen in it Mont-Saint-Michel, the tidal island just over the border in Normandy. The "
            "photo shows the mount from the sands at low tide. The pin is the island",
            "安吉拉·卡特《染血之室》的标题故事改写蓝胡子：巴黎的年轻钢琴学生被年长富有的丈夫侯爵带回他在布列塔尼海边的城堡，"
            "城堡所在的小岛每天两次被潮水和陆地隔开。读者一直把它看作圣米歇尔山，这座潮汐岛就在布列塔尼边界外的诺曼底。照片是退潮时从沙滩上看的圣米歇尔山。图钉标在岛上",
            fact_source=W + "The_Bloody_Chamber ; https://cdn.shopify.com/s/files/1/0757/4689/files/The_Bloody_Chamber_SAMPLE.pdf ; " + W + "Mont-Saint-Michel",
            photo=PH("fr-mont-saint-michel", 800, 533, "Lynx1211", "4.0", "Mont St Michel in the afternoon.jpg",
                     "Mont-Saint-Michel seen from the sands at low tide", "退潮时从沙滩上看圣米歇尔山")),
]
FR_LINES = [
    b.S("bloody-chamber-s1", "bloody-chamber", "fr-mont-saint-michel", "“The Bloody Chamber”", "《染血之室》篇",
        "The narrator, seventeen, a piano student in Paris, marries a rich Marquis twice her age and rides the night train with him "
        "to his castle on the Breton coast, where the sea cuts the causeway off with every tide. When he leaves on business he gives "
        "her the keys to every room but forbids one. She opens it, finds his three dead wives, and her mother, who has ridden hard "
        "across the causeway against the tide, arrives just in time.",
        "十七岁的叙述者是巴黎的钢琴学生，嫁给年长她一倍的富有侯爵，随他坐夜车去布列塔尼海边的城堡，每次涨潮，海水都会淹没通往城堡的堤道。"
        "侯爵外出办事，把所有房间的钥匙交给她，只禁止她打开其中一间。她还是开了门，发现了他的三个亡妻；而她的母亲赶在潮水前骑马冲过堤道，及时赶到。",
        ["castle on the Breton coast"], ["布列塔尼海边的城堡"],
        W + "The_Bloody_Chamber ; https://cdn.shopify.com/s/files/1/0757/4689/files/The_Bloody_Chamber_SAMPLE.pdf"),
]


def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books, all_places, all_lines = set(), set(), set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
for f in glob.glob(os.path.join(APP, "data", "*", "places.js")): all_places |= ids_in(f)
for f in glob.glob(os.path.join(APP, "data", "*", "lines.js")): all_lines |= ids_in(f)
books = US_BOOKS + UK_BOOKS; places = US_PLACES + UK_PLACES + FR_PLACES; lines = US_LINES + UK_LINES + FR_LINES
assert not {x["id"] for x in books} & all_books
assert not {x["id"] for x in places} & all_places
assert not {x["id"] for x in lines} & all_lines
assert "birthday-letters" in all_books
book_ids = {x["id"] for x in books}
for l in lines: assert l["book_id"] in book_ids
for p in places:
    assert os.path.exists(os.path.join(APP, p["photo"]["file"])), p["photo"]["file"]
for bid in book_ids:  # every new book has a line or a pilgrimage place
    assert any(l["book_id"] == bid for l in lines) or any(bid in p.get("book_ids", []) for p in places), bid

for cc, bk, pl, li in (("us", US_BOOKS, US_PLACES, US_LINES), ("uk", UK_BOOKS, UK_PLACES, UK_LINES), ("fr", [], FR_PLACES, FR_LINES)):
    b.init(APP, "", cc, DATE)
    for p in pl: p["country"] = cc
    if bk: b.append(b.data("books.js"), bk, MARK)
    b.append(b.data("places.js"), pl, MARK)
    b.append(b.data("lines.js"), li, MARK)

NAMES = {"us-barbizon": "The Barbizon (Barbizon 63), New York", "us-portland-lathe": "Portland, Oregon (The Lathe of Heaven)",
         "us-napa-valley": "Napa Valley, California", "brixton-wise-children": "Brixton, London (Wise Children)",
         "carter-107-the-chase": "107 The Chase, Clapham (Angela Carter)", "plath-grave-heptonstall": "Sylvia Plath's grave, Heptonstall",
         "fr-mont-saint-michel": "Mont-Saint-Michel"}
c = os.path.join(APP, "docs/photo-credits.md"); t = open(c, encoding="utf-8").read().rstrip("\n").split("\n")
for p in places:
    ph = p["photo"]
    t.append(f"| {NAMES[p['id']]} | {ph['author']} | [{ph['license']}]({ph['license_url']}) | [Commons]({ph['source']}) |")
open(c, "w", encoding="utf-8").write("\n".join(t) + "\n")
print(len(books), "books,", len(places), "places,", len(lines), "lines")
