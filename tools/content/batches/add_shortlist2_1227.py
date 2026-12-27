"""12-27: five more books from the novel-settings gap list (docs/novel-settings-gaps-uk-us-fr-1226.md), each with one place.
The same rules as add_shortlist_1226.py: only a writer's most representative books; one best place a book; no pin on a whole city.
All five books are in copyright, so every line is a scene note in our own words, taken from the English Wikipedia article.

Run from the repo root:  python3 -I tools/content/batches/add_shortlist2_1227.py <work_dir>
<work_dir> holds dl/<place id>__<n>.jpg (960 px thumbnails from Wikimedia Commons).
"""
import subprocess, sys
sys.path.insert(0, "tools/content")
import batchlib as b

WORK = sys.argv[1]
DATE = "2026-12-27"
W = "https://en.wikipedia.org/wiki/"
C = "https://commons.wikimedia.org/wiki/File:"
MARK = "12-27: five more books from the novel-settings gap list, one place each (tools/content/batches/add_shortlist2_1227.py)"
credits = []

def photo(pid, n, commons_file, author, lic, lic_url, alt_en, alt_zh, name):
    out = f"images/places/{pid}.jpg"
    subprocess.run(["sips", "-Z", "800", "-s", "formatOptions", "82", f"{WORK}/dl/{pid}__{n}.jpg", "--out", out], check=True, capture_output=True)
    dims = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", out], check=True, capture_output=True, text=True).stdout.split()
    w, h = int(dims[dims.index("pixelWidth:") + 1]), int(dims[dims.index("pixelHeight:") + 1])
    assert w >= h, pid
    src = C + commons_file.replace(" ", "_").replace("&", "%26")
    credits.append(f"| {name} | {author} | [{lic}]({lic_url}) | [Commons]({src}) |")
    return {"file": out, "width": w, "height": h, "author": author, "license": lic, "license_url": lic_url, "source": src,
            "alt_en": alt_en, "alt_zh": alt_zh}

def book(id, title, title_zh, author, author_zh, year, wiki, aliases, **kw):
    return {"id": id, "title": title, "title_zh": title_zh, "author": author, "author_zh": author_zh, **kw, "year": year,
            "orig_lang": "en", "form": "Fiction", "public_domain": False, "source_url": W + wiki, "aliases": aliases}

# ---------------------------------------------------------------- United Kingdom
b.init(app_dir=".", tx_dir="cache/pg", country="uk", date=DATE)
FLW, DAL = "The_French_Lieutenant%27s_Woman", "The_Hundred_and_One_Dalmatians"
uk_books = [
    book("french-lieutenants-woman", "The French Lieutenant's Woman", "法国中尉的女人", "John Fowles", "约翰·福尔斯", "1969", FLW,
         ["Sarah Woodruff", "Charles Smithson"]),
    book("hundred-and-one-dalmatians", "The Hundred and One Dalmatians", "101 忠狗", "Dodie Smith", "多迪·史密斯", "1956", DAL,
         ["101 Dalmatians", "101 只斑点狗", "Pongo", "Cruella de Vil"]),
]
uk_places = [
    b.ORIG("uk-regents-park-outer-circle", "Outer Circle, Regent's Park, London", "伦敦 · 摄政公园外环路", 51.5322, -0.1567,
           "Regent's Park (Wikipedia; the park's own coordinates, as the novel gives the house no number)", W + "Regent%27s_Park",
           "The Outer Circle is the ring road, 4.45 km round, that runs about Regent's Park; the south, east and most of the west side of the park are lined with white stucco terraces designed by John Nash and Decimus Burton. In The Hundred and One Dalmatians the Dearlys live in a house on the Outer Circle with Pongo and Missis, and it is to this house that the dogs bring the puppies home. The novel gives the house no number, so the pin stands on the park itself",
           "外环路（Outer Circle）是环绕摄政公园的一条路，一圈 4.45 公里；公园的南面、东面和西面大部分，排着约翰·纳什和德西默斯·伯顿设计的白色灰泥联排住宅。《101 忠狗》里，迪尔利夫妇带着彭哥和太太住在外环路上的一幢房子里，后来两只狗也是把小狗们带回了这里。小说没有写门牌，所以标注落在公园本身",
           fact_source=W + "Regent%27s_Park ; " + W + DAL,
           photo=photo("uk-regents-park-outer-circle", 1, "Gloucester Gate.jpg", "Elisa.rolle", "CC BY-SA 4.0",
                       "https://creativecommons.org/licenses/by-sa/4.0", "Gloucester Gate, a white stucco terrace by John Nash at Regent's Park",
                       "摄政公园旁的格洛斯特门，约翰·纳什设计的白色灰泥联排住宅", "Outer Circle, Regent's Park, London")),
]
uk_lines = [
    b.S("uk-flw-s1", "french-lieutenants-woman", "lyme-cobb", "Lyme Regis, the beginning of the story", "莱姆里吉斯，故事开头",
        "Sarah Woodruff lives in Lyme Regis in disgrace: the town believes a French ship's officer abandoned her and went home to marry. She works as a servant for the pious Mrs. Poulteney, and spends some of her little free time on the Cobb, staring out to sea.",
        "莎拉·伍德拉夫背着坏名声住在莱姆里吉斯：镇上的人都说，一个法国船上的军官抛下她回国结了婚。她在虔诚的波尔坦尼太太家做事，仅有的一点空闲，常在 Cobb 堤岸上望着大海。",
        ["the Cobb"], ["Cobb 堤岸"], W + FLW),
    b.S("uk-101-s1", "hundred-and-one-dalmatians", "uk-regents-park-outer-circle", "The Dearlys' house", "迪尔利家",
        "Pongo and Missis live with the newly married Mr. and Mrs. Dearly in a house on the Outer Circle in Regent's Park, lent to Mr. Dearly for wiping out the government debt. When the dogs come back from Suffolk with the rescued puppies, they bark at this door until Mr. Dearly opens it, and the whole crowd streams in and rolls on the carpet to get the soot off.",
        "彭哥和太太跟新婚的迪尔利夫妇住在摄政公园外环路上的一幢房子里；房子是政府借给迪尔利先生的，因为他帮政府还清了债务。两只狗带着救出来的小狗从萨福克回来，就在这扇门前叫个不停，直到迪尔利先生开门；一大群小狗涌进屋，在地毯上打滚，把身上的煤灰蹭掉。",
        ["Outer Circle in Regent's Park"], ["摄政公园外环路"], W + DAL),
]
b.append(b.data("books.js"), uk_books, MARK)
b.append(b.data("places.js"), uk_places, MARK)
b.append(b.data("lines.js"), uk_lines, MARK)

# ---------------------------------------------------------------- France
b.init(app_dir=".", tx_dir="cache/pg", country="fr", date=DATE)
JAC = "The_Day_of_the_Jackal"
FRW = "https://fr.wikipedia.org/wiki/Place_du_18-Juin-1940"
fr_books = [
    book("fr-day-of-the-jackal", "The Day of the Jackal", "豺狼的日子", "Frederick Forsyth", "弗雷德里克·福赛斯", "1971", JAC,
         ["The Jackal", "Claude Lebel"], author_orig="Frederick Forsyth"),
]
fr_places = [
    b.ORIG("fr-place-18-juin-1940", "Place du 18-Juin-1940, Paris", "巴黎 · 1940 年 6 月 18 日广场", 48.8441, 2.3241,
           "Place du 18-Juin-1940 (French Wikipedia)", FRW,
           "The triangular square where the Rue de Rennes meets the Boulevard du Montparnasse. It was the Place de Rennes until 1951, when it was renamed for General de Gaulle's appeal of 18 June 1940; the old Gare Montparnasse stood on its south side until it was pulled down in the 1960s, and the Tour Montparnasse stands on the station's site. The Day of the Jackal ends here on 25 August 1963: the assassin takes aim at de Gaulle from a flat in a building that overlooks the square",
           "雷恩街与蒙帕纳斯大道相交处的三角形广场。它原名雷恩广场，1951 年为纪念戴高乐将军 1940 年 6 月 18 日的号召而改名；老蒙帕纳斯火车站原先紧挨广场南侧，六十年代拆除，原址上如今是蒙帕纳斯大厦。《豺狼的日子》在这里收场：1963 年 8 月 25 日，刺客从俯瞰广场的一幢公寓楼里瞄准了戴高乐",
           fact_source=FRW + " ; " + W + JAC,
           photo=photo("fr-place-18-juin-1940", 0, "Paris place du 18 juin2.jpg", "Ralf.treinen", "CC BY-SA 3.0",
                       "https://creativecommons.org/licenses/by-sa/3.0", "The Place du 18-Juin-1940 in Paris seen from the roof of the Montparnasse shopping centre",
                       "从蒙帕纳斯购物中心屋顶看巴黎 1940 年 6 月 18 日广场", "Place du 18-Juin-1940, Paris")),
]
fr_lines = [
    b.S("fr-jackal-s1", "fr-day-of-the-jackal", "fr-place-18-juin-1940", "25 August 1963, the ending", "1963 年 8 月 25 日，结尾",
        "On the anniversary of the liberation of Paris the Jackal, disguised as a one-legged French war veteran with his gun hidden in the sections of a crutch, passes the checkpoints and enters an apartment building overlooking the Place du 18 Juin 1940, in front of the old Gare Montparnasse, where de Gaulle is honouring veterans. His first shot misses when the President leans forward to kiss a veteran on the cheeks; the detective Lebel bursts in and shoots him dead.",
        "巴黎解放纪念日这天，豺狼扮成只有一条腿的法国老兵，把枪拆开藏在拐杖里，混过了一道道岗哨，走进老蒙帕纳斯火车站前、俯瞰 1940 年 6 月 18 日广场的一幢公寓楼。戴高乐正在广场上向老兵致敬。第一枪打偏了：总统恰好俯身去吻一位老兵的面颊。警探勒贝尔冲进房间，开枪打死了他。",
        ["Place du 18 Juin 1940"], ["1940 年 6 月 18 日广场"], W + JAC),
]
b.append(b.data("books.js"), fr_books, MARK)
b.append(b.data("places.js"), fr_places, MARK)
b.append(b.data("lines.js"), fr_lines, MARK)

# ---------------------------------------------------------------- United States
b.init(app_dir=".", tx_dir="cache/pg", country="us", date=DATE)
TWI, TTW = "Twilight_(Meyer_novel)", "The_Time_Traveler%27s_Wife"
us_books = [
    book("us-twilight", "Twilight", "暮光之城", "Stephenie Meyer", "斯蒂芬妮·梅尔", "2005", TWI,
         ["Bella Swan", "Edward Cullen"]),
    book("us-time-travelers-wife", "The Time Traveler's Wife", "时间旅行者的妻子", "Audrey Niffenegger", "奥黛丽·尼芬格", "2003", TTW,
         ["Henry DeTamble", "Clare Abshire"]),
]
us_places = [
    b.ORIG("us-forks", "Forks, Washington", "华盛顿州福克斯镇", 47.9503, -124.3856,
           "Forks, Washington (Wikipedia)", W + "Forks,_Washington",
           "A town of 3,335 people (2020 census) in Clallam County, on the Olympic Peninsula, long a timber town. Stephenie Meyer set Twilight here after searching Google for rainy places, and her first drafts were titled Forks. Bella Swan comes to live here with her father, the town's police chief. The books brought the town visitors: the yearly number rose from about 6,000 before Twilight to nearly 73,000 by 2010",
           "华盛顿州克拉勒姆县的小镇，在奥林匹克半岛上，2020 年人口 3335，过去长期靠伐木为生。斯蒂芬妮·梅尔在谷歌上找多雨的地方，把《暮光之城》安排在了这里，初稿的书名就叫 Forks。书中贝拉·斯旺搬来和当镇警长的父亲同住。这套书给小镇带来了游客：每年的人数从出书前的约 6000 涨到 2010 年的近 73000",
           fact_source=W + "Forks,_Washington ; " + W + TWI,
           photo=photo("us-forks", 0, "Forks WA NE.jpg", "Sea Cow", "CC BY-SA 4.0",
                       "https://creativecommons.org/licenses/by-sa/4.0", "Forks, Washington, seen from the air, with forested hills behind",
                       "从空中看华盛顿州福克斯镇，远处是覆盖着森林的山", "Forks, Washington")),
    b.ORIG("us-newberry-library", "Newberry Library, Chicago", "芝加哥 · 纽伯利图书馆", 41.9, -87.6306,
           "Newberry Library (Wikipedia)", W + "Newberry_Library",
           "An independent research library for the humanities on the Near North Side of Chicago, free and open to the public since 1887. In The Time Traveler's Wife Henry DeTamble is a librarian here, and it is here in 1991 that Clare, who has known him most of her life, meets a Henry who has never seen her before",
           "芝加哥近北区的一家独立人文研究图书馆，1887 年起免费向公众开放。《时间旅行者的妻子》里，亨利·德坦布尔是这里的图书馆员；1991 年，认识了他大半辈子的克莱尔就在这里遇见了还从没见过她的亨利",
           fact_source=W + "Newberry_Library ; " + W + TTW,
           photo=photo("us-newberry-library", 1, "Washington Square Park & Newberry Library.JPG", "TonyTheTiger", "CC BY-SA 3.0",
                       "https://creativecommons.org/licenses/by-sa/3.0", "The Newberry Library in Chicago seen across the fountain of Washington Square Park",
                       "隔着华盛顿广场公园的喷泉看芝加哥纽伯利图书馆", "Newberry Library, Chicago")),
]
us_lines = [
    b.S("us-twilight-s1", "us-twilight", "us-forks", "Bella's arrival", "贝拉初到小镇",
        "Seventeen-year-old Bella Swan moves from Phoenix, Arizona, to Forks, on the Olympic Peninsula, to live with her father, the town's police chief. On her first day at Forks High School she sits next to Edward Cullen in biology class, and he seems utterly repulsed by her.",
        "十七岁的贝拉·斯旺从亚利桑那州的凤凰城搬到奥林匹克半岛上的福克斯镇，和当镇警长的父亲同住。在福克斯高中的第一天，生物课上她坐在爱德华·卡伦旁边，而他好像对她厌恶到了极点。",
        ["Forks"], ["福克斯镇"], W + TWI),
    b.S("us-ttw-s1", "us-time-travelers-wife", "us-newberry-library", "The meeting in 1991, at the beginning of the novel", "1991 年的相遇，小说开头",
        "Henry DeTamble, a librarian at the Newberry Library, has a genetic disorder that makes him travel through time against his will. When Clare, aged twenty, meets him here in 1991, he is twenty-eight and has never seen her before, though she has known him most of her life: an older Henry has been visiting her since she was six.",
        "纽伯利图书馆的馆员亨利·德坦布尔有一种遗传病，会不由自主地在时间里穿行。1991 年，二十岁的克莱尔在这里遇见他；二十八岁的他从没见过她，她却认识了他大半辈子：从她六岁起，年纪更大的亨利就不断来看她。",
        ["Newberry Library"], ["纽伯利图书馆"], W + TTW),
]
b.append(b.data("books.js"), us_books, MARK)
b.append(b.data("places.js"), us_places, MARK)
b.append(b.data("lines.js"), us_lines, MARK)

with open("docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.write("\n".join(credits) + "\n")
print("books 5, places 4, lines 5, photos", len(credits))
