"""12-05: Sierra Leone (tools/selection/sl.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No usable Sierra Leonean national list was found. Graham Greene's The Heart of the
Matter (1948, already in the United Kingdom data without a line) qualifies on its own evidence (first among books set in
Sierra Leone on thegreatestbooks.org, 1,067th overall; over 30,000 Goodreads ratings) and gets its first line here.
Ishmael Beah's memoir A Long Way Gone (2007) and Aminatta Forna's The Memory of Love (2010; Commonwealth Writers'
Prize for Best Book 2011) are taken as recognised classics (the 12-02 rule). Places, with the reason for each:
- Freetown: The Memory of Love is set there; The Heart of the Matter never names its colony, but Greene confirmed in
  Ways of Escape (1980) that it was Freetown.
- Mattru Jong: the town Beah was in when the rebels attacked (memoir). No photo of the town is on Wikimedia Commons;
  the photo is of Sherbro Island in the same district.
The map (data/sl/geo.js) is Natural Earth admin-1: the Western Area and three provinces (the 2017 North West province
is not yet in Natural Earth).
Usage: python3 -I tools/content/batches/add_sl1.py <app_dir> tools/content/batches/coords/add_sl1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sl", DATE)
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
    BK("a-long-way-gone", "A Long Way Gone", "长路漫漫", None, "Ishmael Beah", "伊斯梅尔·比亚", "2007", "en", False, ["A Long Way Gone: Memoirs of a Boy Soldier"]),
    BK("the-memory-of-love", "The Memory of Love", "爱的记忆", None, "Aminatta Forna", "阿米娜塔·福尔纳", "2010", "en", False),
]
OLD = ["heart-of-the-matter"]

places = [
    b.ORIG("sl-freetown", "Freetown", "弗里敦", *C("sl-freetown"),
        "Capital of Sierra Leone, on a great natural harbour at the mouth of the Sierra Leone River, below the hills of the peninsula. During the Second World War Graham Greene worked here for British intelligence, and The Heart of the Matter (1948), whose colony is never named, is set in a port he later confirmed, in his memoir Ways of Escape (1980), was Freetown; the novel is ranked first among books set in Sierra Leone on thegreatestbooks.org (1,067th overall) and has more than 30,000 ratings on Goodreads. Aminatta Forna's The Memory of Love (2010), which won the Commonwealth Writers' Prize for Best Book in 2011, is set in Freetown after the civil war; Sierra Leone has no national list that can be used, so it is taken as a recognised classic. The photo shows Freetown and its harbour from the air. The pin is the city",
        "塞拉利昂首都，坐落在塞拉利昂河口一处巨大的天然良港边，背靠半岛上的群山。二战期间，格雷厄姆·格林在这里为英国情报部门工作；《问题的核心》（1948）里的殖民地始终没有点名，格林后来在回忆录《逃避之路》（1980）里证实，那座港口就是弗里敦。这部小说在 thegreatestbooks.org 以塞拉利昂为背景的书里排第一（总榜第 1067），在 Goodreads 上有三万多人评分。阿米娜塔·福尔纳的《爱的记忆》（2010）写内战之后的弗里敦，获 2011 年英联邦作家奖最佳图书；塞拉利昂没有可用的本国名单，所以这部小说作为公认的经典破例收入。照片是从空中看到的弗里敦和港湾。图钉标在城里"),
    b.ORIG("sl-mattru-jong", "Mattru Jong", "马特鲁琼", *C("sl-mattru-jong"),
        "Town on the Jong River in Bonthe District, in the south of Sierra Leone. Ishmael Beah, from the nearby mining village of Mogbwemo, was at Mattru Jong at the age of twelve when rebels of the Revolutionary United Front attacked it in the civil war; his memoir A Long Way Gone (2007), which tells how he fled, wandered and was made a boy soldier, has nearly 200,000 ratings on Goodreads. In 2009 a newspaper questioned some of its dates, which Beah and his publisher disputed. Sierra Leone has no national list that can be used, so it is taken as a recognised classic. No photo of Mattru Jong is on Wikimedia Commons; the photo shows mangrove creeks on Sherbro Island in the same district. The pin is the town",
        "塞拉利昂南部邦特区琼河边的一座小镇。伊斯梅尔·比亚家在附近的矿业村莫布韦莫，内战中革命联合阵线的叛军袭击马特鲁琼时，十二岁的他正在镇上；他的回忆录《长路漫漫》（2007）写自己如何逃难、流浪，又如何被迫成为娃娃兵，在 Goodreads 上有近二十万人评分。2009 年有报纸质疑书中的一些时间，比亚和出版社都提出了反驳。塞拉利昂没有可用的本国名单，所以作为公认的经典破例收入。维基共享资源上没有马特鲁琼的照片，照片是同一个区舍布罗岛上的红树林水道。图钉标在镇上"),
]

lines = [
    b.S("sl-heart-1", "heart-of-the-matter", "sl-freetown", "The novel as a whole", "全书",
        "In a West African colony during the Second World War, Major Henry Scobie, the honest deputy commissioner of police, feels responsible for the unhappiness of his lonely, devout wife Louise, whom he no longer loves. Passed over for promotion, he borrows money from Yusef, a Syrian trader in the black market, to send her away to South Africa. While she is gone he falls into an affair with Helen Rolt, a young widow among the survivors of a shipwreck, and Yusef uses a letter Scobie wrote to Helen to force him to help smuggle diamonds. His servant Ali, whom he has begun to suspect, is murdered, and Scobie blames himself. A Catholic who has taken communion in a state of mortal sin, he can see no way out, and kills himself with sleeping pills.",
        "二战期间，西非某殖民地。为人正直的警察副总监亨利·斯考比少校觉得，妻子路易丝的孤独与不快乐是他造成的——这个虔诚的女人，他已经不爱了。他升职无望，向在黑市做生意的叙利亚商人尤素夫借钱，把妻子送去南非。她不在的时候，他和一个从海难中生还的年轻寡妇海伦·罗尔特有了私情；尤素夫拿着斯考比写给海伦的一封信，逼他帮着走私钻石。他开始起疑心的仆人阿里被人杀害，斯考比觉得是自己害了他。身为天主教徒，他带着大罪领了圣餐，再也看不到出路，最后服安眠药自尽。",
        ["West African colony"], ["西非某殖民地"], W + "The_Heart_of_the_Matter"),
    b.S("sl-memory-love-1", "the-memory-of-love", "sl-freetown", "The novel as a whole", "全书",
        "In Freetown in 2001, after a decade of civil war, three men's lives cross at the city's hospital. Elias Cole, a retired professor of history, tells his story to Adrian Lockheart, a British psychologist who has come to help people traumatised by the war; Kai Mansaray is a gifted young orthopaedic surgeon at the hospital. Elias's memories go back to the late 1960s, and what he chooses to tell, and to leave out, slowly reveals how the three are bound together, as old acquaintances return and secrets come to light.",
        "2001 年的弗里敦，十年内战刚刚过去，三个男人的生活在城里的医院交汇。退休历史教授伊莱亚斯·科尔向英国心理医生阿德里安·洛克哈特讲述自己的过去——阿德里安是来帮助饱受战争创伤的人的；凯·曼萨雷是医院里年轻有为的骨科医生。伊莱亚斯的记忆回到 20 世纪 60 年代末，他选择讲出什么、隐瞒什么，随着故人重现、秘密浮出水面，慢慢揭开了三个人之间的牵连。",
        ["Freetown"], ["弗里敦"], W + "The_Memory_of_Love"),
    b.S("sl-long-way-gone-1", "a-long-way-gone", "sl-mattru-jong", "The memoir as a whole", "全书",
        "Ishmael Beah is twelve when rebels attack Mattru Jong while he is away from his home village of Mogbwemo; his village is taken too, and he is cut off from his family. For months he wanders through the war-torn country with groups of other boys. At about thirteen he is taken in by the government army, given guns and drugs such as \"brown brown\", and turned into a killer. In January 1996 UNICEF moves him to a shelter in Freetown, where he slowly recovers, and he is chosen to speak about child soldiers at the United Nations in New York. When rebels and mutinous soldiers seize Freetown in 1997, he escapes to Guinea and makes his way at last to the United States.",
        "伊斯梅尔·比亚十二岁那年，叛军袭击了马特鲁琼，当时他不在家乡莫布韦莫；他的村子也被攻占了，他和家人失散。好几个月里，他和一群群男孩一起在战乱中流浪。大约十三岁时，他被政府军收编，拿到了枪和“棕棕”之类的毒品，变成了杀人的机器。1996 年 1 月，联合国儿童基金会把他转到弗里敦的一处收容所，他慢慢恢复过来，还被选去纽约联合国讲述娃娃兵的遭遇。1997 年叛军和哗变士兵占领弗里敦，他逃到几内亚，最后辗转到了美国。",
        ["Mattru Jong"], ["马特鲁琼"], W + "A_Long_Way_Gone"),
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

HEAD = "// Sierra Leone, hand-written content (tools/content/batches/add_sl1.py, 2026-12-05).\n"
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
