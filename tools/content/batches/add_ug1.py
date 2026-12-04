"""12-04: Uganda (tools/selection/ug.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Ugandan national list was found and no book set here has two lines of evidence, so
the three books are taken as recognised classics (the 12-02 rule): Okot p'Bitek's Song of Lawino (thegreatestbooks.org
1,195), Jennifer Nansubuga Makumbi's Kintu (Kwani? Manuscript Project 2013) and Giles Foden's The Last King of
Scotland (Whitbread First Novel Award 1998).
Places, with the reason for each:
- Gulu: p'Bitek's birthplace and the chief town of the Acholi country of Song of Lawino (pilgrimage).
- Bwaise, Kampala: where Kintu opens, with Kamu Kintu's murder in 2004.
- Kampala: Amin's capital in The Last King of Scotland.
The map (data/ug/geo.js) is Natural Earth admin-1: its 112 districts, merged into Uganda's four regions (Central,
Eastern, Northern, Western) by Natural Earth's region field, with Kampala kept apart.
Usage: python3 -I tools/content/batches/add_ug1.py <app_dir> tools/content/batches/coords/add_ug1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ug", DATE)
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
    BK("song-of-lawino", "Song of Lawino", "拉维诺之歌", "Wer pa Lawino", "Okot p'Bitek", "奥考特·庇代克", "1966", "ach", False, ["Wer pa Lawino", "Song of Lawino & Song of Ocol", "Lawino", "Ocol", "Clementine"]),
    BK("kintu-makumbi", "Kintu", "金图", None, "Jennifer Nansubuga Makumbi", "詹妮弗·南苏布加·马昆比", "2014", "en", False, ["The Kintu Saga", "Kintu Kidda", "Kamu Kintu", "Buganda"]),
    BK("last-king-of-scotland", "The Last King of Scotland", "末代独裁", None, "Giles Foden", "吉尔斯·福登", "1998", "en", False, ["Nicholas Garrigan", "Idi Amin", "Amin"]),
]
OLD = []

places = [
    b.PIL("ug-gulu", "Gulu", "古卢", *C("ug-gulu"),
        "Largest town of the Acholi country in the grasslands of northern Uganda. Okot p'Bitek was born here in 1931 and went to Gulu High School; he wrote first in Acholi, a dialect of Southern Luo. His long poem Song of Lawino, in which an Acholi wife pleads with her Westernised husband, came out in his own English translation in 1966 and in the original Acholi in 1969; it has become one of the most widely read literary works from Africa. It is 1,195th on thegreatestbooks.org's list; Uganda has no national list, so it is taken as a recognised classic. The photo shows Gulu. The pin is the town",
        "乌干达北部草原上阿乔利地区最大的城镇。奥考特·庇代克 1931 年生在这里，在古卢中学上学；他最先用阿乔利语——南卢奥语的一种方言——写作。他的长诗《拉维诺之歌》借一个阿乔利妻子之口，恳求她那一心学西方的丈夫，1966 年先以他自译的英文本出版，1969 年出了阿乔利语原文；它已成为非洲流传最广的文学作品之一。这首长诗在 thegreatestbooks.org 排第 1195；乌干达没有本国名单，所以作为公认的经典破例收入。照片是古卢。图钉标在城里",
        ["song-of-lawino"]),
    b.ORIG("ug-bwaise", "Bwaise, Kampala", "坎帕拉布瓦伊塞", *C("ug-bwaise"),
        "Crowded, flood-prone neighbourhood about 5 km north of central Kampala, on the highway to Gulu. Jennifer Nansubuga Makumbi's Kintu (2014), which began as her doctoral novel and won the Kwani? Manuscript Project in 2013, opens here: at dawn on Monday 5 January 2004, Kamu Kintu is murdered by a mob in Bwaise, and the novel goes back to 1750 to find the curse behind his death. Uganda has no national list, so it is taken as a recognised classic of new Ugandan writing. The photo shows the Lubigi wetland, which begins in the swamps around Bwaise. The pin is the neighbourhood",
        "坎帕拉市中心以北约 5 公里、通往古卢的公路边的一片拥挤、常闹水灾的街区。詹妮弗·南苏布加·马昆比的《金图》（2014）原是她的博士论文小说，2013 年赢得 Kwani? 书稿计划奖；小说就从这里开场：2004 年 1 月 5 日星期一黎明，卡姆·金图在布瓦伊塞被一群暴民打死，小说随即回到 1750 年，去寻找他死亡背后的诅咒。乌干达没有本国名单，所以作为乌干达新文学的经典破例收入。照片是发源于布瓦伊塞一带沼泽的卢比吉湿地。图钉标在街区"),
    b.ORIG("ug-kampala", "Kampala", "坎帕拉", *C("ug-kampala"),
        "Capital and largest city of Uganda, spread over hills near the north shore of Lake Victoria. Giles Foden's The Last King of Scotland (1998), written as the memoir of a fictional Scottish doctor who becomes Idi Amin's personal physician, follows Amin's rule from the coup of January 1971 to his fall in 1979; it won the Whitbread First Novel Award and was filmed in 2006. Uganda has no national list, so it is taken as a recognised classic. The photo shows Kampala. The pin is the city",
        "乌干达首都和最大城市，散布在维多利亚湖北岸附近的山丘上。吉尔斯·福登的《末代独裁》（1998）以一个虚构的苏格兰医生的回忆录写成，这位医生成了伊迪·阿明的私人医生；小说从 1971 年 1 月的政变一直写到 1979 年阿明倒台，获得惠特布雷德最佳处女作奖，2006 年拍成电影。乌干达没有本国名单，所以作为公认的经典破例收入。照片是坎帕拉。图钉标在城里"),
]

lines = [
    b.S("ug-lawino-1", "song-of-lawino", "ug-gulu", "The poem as a whole", "全诗",
        "Lawino, an Acholi woman, speaks the whole poem to her husband Ocol, the son of their clan's chief. Ocol has gone to school and taken a second wife, Clementine, who is educated and acts European; Lawino accepts the second marriage, as custom does, but sees that Ocol now despises her. He scorns the Acholi dances and prefers the ballroom dances the colonisers brought, mocks the old customs and wishes he were white. In chapter after chapter Lawino answers him, defending Acholi food, dress, dance, medicine and ways of counting time, and pleads with him to stay true to his own people and not to uproot the pumpkin in the old homestead.",
        "整首诗都是阿乔利女人拉维诺对丈夫奥科尔说的话；奥科尔是部族酋长的儿子。他上过学，又娶了第二个妻子克莱门汀，一个受过教育、处处学欧洲人的女人；拉维诺按习俗接受了这门第二桩婚事，却看出奥科尔如今瞧不起她。他嘲笑阿乔利的舞蹈，喜欢殖民者带来的交际舞，讥讽老规矩，恨不得自己是白人。拉维诺一章接一章地回答他，为阿乔利的饮食、衣着、舞蹈、医药和计时的方法辩护，恳求他忠于自己的族人，不要把老宅院里的南瓜连根拔掉。",
        ["Acholi"], ["阿乔利"], W + "Song_of_Lawino ; " + W + "Okot_p%27Bitek"),
    b.S("ug-kintu-1", "kintu-makumbi", "ug-bwaise", "Prologue and the novel as a whole", "序章与全书",
        "At dawn on Monday 5 January 2004, Kamu Kintu is hunted down and killed by a mob in Bwaise. The novel then goes back to 1750, when Kintu Kidda, governor of Buddu province in the kingdom of Buganda, sets out for the capital to pledge allegiance to the new kabaka; on the way a rash act in a moment of anger brings down a curse on his family. Through colonial rule, independence, the loss of land and culture and the wars that follow, the curse passes down the generations of his descendants, along with the story of Kintu and his twin wives Nnakato and Babirye. In the present, his heirs gather to try to break it and to reconcile tradition with the modern Uganda they live in.",
        "2004 年 1 月 5 日星期一黎明，卡姆·金图在布瓦伊塞被一群暴民追打致死。小说随即回到 1750 年：布干达王国布杜省的总督金图·基达动身前往都城，向新登基的卡巴卡宣誓效忠；途中，他一时冲动的鲁莽之举给家族招来了诅咒。经过殖民统治、独立、土地与文化的失落和接踵而来的战乱，这个诅咒和金图与他那对双胞胎妻子纳卡托、巴比尔耶的故事一起，在子孙之间一代代传下去。到了今天，他的后人聚到一起，想破除诅咒，让传统与他们生活其中的现代乌干达和解。",
        ["Bwaise"], ["布瓦伊塞"], W + "Kintu_(novel) ; " + W + "Bwaise"),
    b.S("ug-lastking-1", "last-king-of-scotland", "ug-kampala", "The novel as a whole", "全书",
        "Nicholas Garrigan, a young Scottish doctor, comes to work in Uganda out of idealism and a taste for adventure, and arrives on the day of Idi Amin's coup in 1971. By chance he becomes Amin's personal physician and confidant. Charmed by the president's charisma, he stays on as Amin turns into a brutal dictator, acting again and again against his better judgment until he can no longer easily escape, in body or in conscience. He is drawn into the break with Britain, the murder of Amin's wife Kay, the hijacking that ends in the Entebbe raid and the killing of Dora Bloch, and the war with Tanzania, while his friends and colleagues pay with their lives. His memoir mixes disgust, fatalism and self-serving denial.",
        "年轻的苏格兰医生尼古拉斯·加里根出于理想和冒险的念头来乌干达工作，到达那天正赶上 1971 年伊迪·阿明发动政变。机缘巧合，他成了阿明的私人医生和亲信。他被总统的个人魅力迷住，在阿明变成残暴独裁者之后仍留了下来，一次次违背自己的判断，直到在身体上和良心上都再也难以脱身。他被卷进与英国断交、阿明的妻子凯被杀、以恩德培突袭告终的劫机事件和多拉·布洛赫遇害，以及同坦桑尼亚的战争，而他的朋友和同事却为此丢了性命。他的回忆录里交织着厌恶、听天由命和为自己开脱的否认。",
        ["Amin"], ["阿明"], W + "The_Last_King_of_Scotland ; " + W + "Giles_Foden"),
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

HEAD = "// Uganda, hand-written content (tools/content/batches/add_ug1.py, 2026-12-04).\n"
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
