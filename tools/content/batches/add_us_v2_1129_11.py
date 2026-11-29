"""11-29: United States, rule-v2 re-check (tools/selection/us.md), batch 11: books left over from the regional batches that do
have a real place.
- Bury My Heart at Wounded Knee (Dee Brown): the Wounded Knee Massacre site, South Dakota, the subject of the last chapter;
  scene note;
- Pilgrim at Tinker Creek (Annie Dillard): Tinker Creek at Hollins, Roanoke County, Virginia; coordinates are those of Hollins
  University, as the Virginia creek has no coordinate of its own; scene note;
- Collected Stories of William Faulkner (1950): at the existing Oxford place (the model for Jefferson), the opening of "A Rose
  for Emily" verbatim from its first printing, The Forum, April 1930, on English Wikisource ("The Forum (New York)/Volume
  83/Number 4/A Rose for Emily"); that printing is in the US public domain, while the 1950 collection is not. The passage stops
  before the third paragraph, which carries a racist edict.
Coordinates: coords/add_us_v2_1129_11.json.
Usage: python3 -I tools/content/batches/add_us_v2_1129_11.py <app_dir> tools/content/batches/coords/add_us_v2_1129_11.json <wikisource_dir>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
import wikisource as ws

APP, CO, WS = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
DATE = "2026-11-29"
b.init(APP, "", "us", DATE)
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]

def append(path, entries, marker):
    s = open(path, encoding="utf-8").read()
    i = s.rstrip().rfind("];")
    head = s[:i].rstrip()
    sep = "\n" if head.endswith("[") else ",\n"
    s = head.rstrip(",") + sep + "  // —— " + marker + " ——\n" + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n"
    open(path + ".new", "w", encoding="utf-8").write(s); os.replace(path + ".new", path)

def BK(id, title, zh, author, author_zh, year, aliases):
    return dict(id=id, title=title, title_zh=zh, title_orig=title, author=author, author_zh=author_zh, year=year, orig_lang="en",
                public_domain=False, source_url=None, author_orig=author, aliases=aliases)

def part(title, start, end):
    """from `start` to the end of `end`, inside one line of the page"""
    t = ws.text(WS, title)
    i = t.find(start); assert i >= 0, (title, start)
    assert t.find(start, i + 1) < 0, (title, start, "not unique")
    j = t.find(end, i); assert j >= 0, (title, start, end)
    s = t[i:j + len(end)]
    assert "\n" not in s and "  " not in s and "\xa0" not in s and "[" not in s and "&#" not in s, (title, start)
    return s

RE = "The Forum (New York)/Volume 83/Number 4/A Rose for Emily"

books = [
    BK("bury-my-heart", "Bury My Heart at Wounded Knee", "魂归伤膝谷", "Dee Brown", "迪伊·布朗", "1970",
       ["Bury My Heart at Wounded Knee", "Bury My Heart at Wounded Knee: An Indian History of the American West", "Wounded Knee", "Dee Brown"]),
    BK("pilgrim-tinker-creek", "Pilgrim at Tinker Creek", "溪畔天问", "Annie Dillard", "安妮·迪拉德", "1974",
       ["Pilgrim at Tinker Creek", "Tinker Creek", "Annie Dillard", "Dillard"]),
    BK("faulkner-collected-stories", "Collected Stories of William Faulkner", "福克纳短篇小说集", "William Faulkner", "威廉·福克纳", "1950",
       ["Collected Stories of William Faulkner", "A Rose for Emily", "Emily Grierson", "Barn Burning", "That Evening Sun", "Dry September", "Faulkner"]),
]

places = [
    b.ORIG("us-wounded-knee", "Wounded Knee Massacre site, South Dakota", "南达科他 · 伤膝谷大屠杀遗址", *C("us-wounded-knee"),
        "The place by Wounded Knee Creek on the Pine Ridge Reservation where, on 29 December 1890, after a failed attempt to disarm them, the US 7th Cavalry killed between 250 and 300 Lakota of Spotted Elk's band, many of them women and children: the last major attack by the US Army on Native Americans. The mass grave lies in the cemetery at the site. In 1973 the American Indian Movement occupied Wounded Knee for 71 days. Dee Brown's Bury My Heart at Wounded Knee (1970), named after a line of Stephen Vincent Benét's, ends here",
        "松岭保留地上伤膝溪边的这片地方：1890 年 12 月 29 日，美军第七骑兵团在收缴武器未果后，杀害了斑点麋鹿部族的两三百名拉科塔人，其中很多是妇女和孩子，这是美军对美洲原住民的最后一次大规模袭击。集体墓就在遗址的墓地里。1973 年，美洲印第安人运动在伤膝占领了七十一天。迪伊·布朗的《魂归伤膝谷》（1970）书名取自斯蒂芬·文森特·贝内的一句诗，全书就在这里收尾"),
    b.ORIG("us-tinker-creek", "Tinker Creek at Hollins, Roanoke County, Virginia", "弗吉尼亚罗阿诺克县 · 霍林斯的廷克溪", *C("us-tinker-creek"),
        "A stream of some twelve miles in the Roanoke Valley, flowing through the suburbs of Roanoke; the greenway along it begins on the campus of Hollins University, then Hollins College, where Annie Dillard took her degrees. Dillard lived in a house on a slope above the creek and walked its banks for two years, keeping the journals from which she wrote Pilgrim at Tinker Creek (1974), largely at night in a carrel of the Hollins library. She died in September 2026. The photo shows the Hollins front quadrangle",
        "罗阿诺克河谷里一条约十二英里长的溪流，流经罗阿诺克的郊区；沿溪的绿道就从霍林斯大学（当年的霍林斯学院）校园开始，安妮·迪拉德在这里拿到了两个学位。迪拉德住在溪边山坡上的一座房子里，沿着溪岸走了两年，记下的日记后来写成了《溪畔天问》（1974），书大多是夜里在霍林斯图书馆的一个小隔间里写的。她于 2026 年 9 月去世。照片拍的是霍林斯校园的前院"),
]

lines = [
    dict(id="roseemily-q1", book_id="faulkner-collected-stories", place_ids=["oxford-mississippi"], location="“A Rose for Emily”, section I (The Forum, April 1930)", location_zh="《献给艾米丽的玫瑰》第一节（《论坛》1930 年 4 月）",
         text_en="\n".join([
             part(RE, "When Miss Emily Grierson died,", "in at least ten years."),
             part(RE, "It was a big, squarish frame house", "who fell at the battle of Jefferson.")]),
         highlight_en=["Miss Emily", "Jefferson"],
         text_zh="艾米丽·格里尔森小姐去世的时候，我们全镇的人都去参加她的葬礼：男人们是出于一种敬重的情分，去送一座倒下的纪念碑；女人们则多半是出于好奇，想看看她屋子里面是什么样，因为至少十年来，除了一个老男仆——兼做园丁和厨子——谁也没进去过。\n那是一座方方正正的大木屋，原先漆成白色，装饰着七十年代那种轻巧而又沉重的风格的圆顶、尖塔和涡卷花纹的阳台，坐落在当年我们这里最高贵的街上。可是汽车间和轧棉机房侵占了这一带，连那些显赫的姓氏都被抹去了；只剩下艾米丽小姐的房子，在运棉花的大车和加油泵中间，倔强而又矫情地衰败着——丑中之丑。如今艾米丽小姐也去和那些显赫姓氏的代表们作伴了，他们躺在雪松掩映的墓地里，周围是一排排无名的坟墓，葬着在杰斐逊战役中倒下的北军和南军士兵。",
         highlight_zh=["艾米丽小姐", "杰斐逊"], translation="original", status="draft", checked=f"English Wikisource, {RE}, {DATE}"),
    b.S("burymyheart-s1", "bury-my-heart", "us-wounded-knee", "Throughout, ending with the chapter “Wounded Knee”", "全书，以《伤膝》一章收尾",
        "Dee Brown's history of the American West between 1860 and 1890, the last three decades of the Indian Wars, was the first such history to be told from the Native American point of view. After an opening chapter on relations between Native peoples and Europeans from 1492 to 1860, stressing how peaceably the Indians first received the newcomers, each chapter takes one event of the westward expansion and the people it fell on: the Navajo, the Santee Dakota, the Hunkpapa and Oglala Lakota, the Cheyenne, the Apache, and more briefly the Arapaho, Modoc, Kiowa, Comanche, Nez Perce, Ponca and Ute. The book ends at Wounded Knee Creek in South Dakota, with the massacre of the Lakota on 29 December 1890. Published in 1970, as the American Indian Movement was rising, it has never gone out of print and has been translated into seventeen languages.",
        "迪伊·布朗写 1860 至 1890 年美国西部的历史，也就是“印第安战争”的最后三十年，这是第一部从美洲原住民的立场讲述这段历史的书。开头一章回顾 1492 年到 1860 年间原住民与欧洲人的关系，强调印第安人起初是怎样平和地接纳这些新来的人；此后每一章讲西进扩张中的一个事件和遭殃的那个民族：纳瓦霍人、桑蒂达科他人、亨克帕帕和奥格拉拉拉科塔人、夏延人、阿帕奇人，也简略写到阿拉帕霍人、莫多克人、基奥瓦人、科曼奇人、内兹佩尔塞人、庞卡人和尤特人。全书在南达科他的伤膝溪收尾，写的是 1890 年 12 月 29 日对拉科塔人的那场屠杀。这本书 1970 年出版，正值美洲印第安人运动兴起，从未绝版，已译成十七种语言。",
        ["Wounded Knee"], ["伤膝"],
        "https://en.wikipedia.org/wiki/Bury_My_Heart_at_Wounded_Knee; https://www.encyclopedia.com/arts/applied-and-social-sciences-magazines/bury-my-heart-wounded-knee-indian-history-american-west; https://www.litcharts.com/lit/bury-my-heart-at-wounded-knee/chapter-19-wounded-knee; https://en.wikipedia.org/wiki/Wounded_Knee_Massacre"),
    b.S("tinkercreek-s1", "pilgrim-tinker-creek", "us-tinker-creek", "Throughout", "全书",
        "Tinker Creek runs through a valley of Virginia's Blue Ridge, outside Roanoke. Over one year, from winter to winter, in chapters that follow the seasons, Annie Dillard records her daily explorations along the creek near her home outside Roanoke and the life she finds in and around it, and reflects on nature's beauty, its waste and its cruelty, and on what they say about God. Drawn from her journals, written in the first person yet not strictly autobiographical, the book is often compared to Thoreau's Walden, the subject of her master's thesis at Hollins College; she wrote it mostly at night in the Hollins library. It won the Pulitzer Prize for General Nonfiction in 1975.",
        "廷克溪流过罗阿诺克城外、弗吉尼亚蓝岭的一道山谷。迪拉德用顺着季节排列的章节，记下从冬天到冬天的一整年：她每天沿着罗阿诺克城外家附近的这条溪探访，记下溪里溪边的种种生命，思索自然的美、它的浪费和残酷，以及这些对上帝意味着什么。书取材于她的日记，用第一人称写成，却不完全是自传；人们常拿它和梭罗的《瓦尔登湖》相比，那正是她在霍林斯学院的硕士论文题目。书大多是她夜里在霍林斯图书馆写成的，获得了 1975 年普利策非虚构类奖。",
        ["Tinker Creek"], ["廷克溪"],
        "https://en.wikipedia.org/wiki/Pilgrim_at_Tinker_Creek; https://cardinalnews.org/2024/10/11/50-years-after-pilgrim-at-tinker-creek-a-question-of-how-the-roanoke-valley-could-mark-its-connection-to-a-literary-masterpiece/; https://www.inquirer.com/obituaries/obit-annie-dillard-pilgrim-tinker-creek-20260916.html"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places and "oxford-mississippi" in all_places
assert not {l["id"] for l in lines} & all_lines
for l in lines:
    for h in l["highlight_en"]: assert h in l["text_en"], (l["id"], h)
    for h in l.get("highlight_zh", []): assert h in l["text_zh"], (l["id"], h)
if __name__ == "__main__":
    note = "11-29 US rule-v2 re-check, batch 11: leftover books with a real place (add_us_v2_1129_11.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
