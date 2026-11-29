"""11-29: United States, rule-v2 re-check (tools/selection/us.md), batch 12: books already in the app that had no place, now
given a real one (the user's answer of 11-29: look for a place for each), and As I Lay Dying marked public domain.
- Caddie Woodlawn (Carol Ryrie Brink, 1935): Caddie Woodlawn Historical Park, Dunn County, Wisconsin, where the Woodhouse family
  house now stands; the novel is set around nearby Dunnville; scene note (the book is in copyright until 2031);
- Educated (Tara Westover, 2018): Clifton, Idaho, at town level; the family home beneath Buck's Peak is private and is not
  pinned; scene note;
- The Absolutely True Diary of a Part-Time Indian (Sherman Alexie, 2007): Wellpinit, on the Spokane Indian Reservation;
  scene note;
- As I Lay Dying (1930) entered the US public domain on 1 January 2026: public_domain set to true, with the Standard Ebooks
  edition as source_url. Its existing entry stays a scene note, as English Wikisource holds only a 1987 printing.
Coordinates: coords/add_us_v2_1129_12.json.
Usage: python3 -I tools/content/batches/add_us_v2_1129_12.py <app_dir> tools/content/batches/coords/add_us_v2_1129_12.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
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

AILD_URL = "https://standardebooks.org/ebooks/william-faulkner/as-i-lay-dying"

places = [
    b.ORIG("us-caddie-woodlawn-park", "Caddie Woodlawn Historical Park, Dunn County, Wisconsin", "威斯康星邓恩县 · 凯蒂·伍德朗历史公园", *C("us-caddie-woodlawn-park"),
        "A small park on Highway 25 south of Menomonie, on land that was once the 160-acre farm of John Woodhouse, who brought his family here from Boston in 1857. His daughter Caddie Woodhouse (1853–1940) was the grandmother of Carol Ryrie Brink and the model for Caddie Woodlawn (1935), which is set around nearby Dunnville. The Woodhouse house was moved a few hundred yards onto the park when the Dunn County Historical Society dedicated it in 1970. The photo shows the Dunnville Barrens State Natural Area, a few miles to the east",
        "梅诺莫尼以南 25 号公路旁的一座小公园，这片地原是约翰·伍德豪斯的一百六十英亩农场，他 1857 年带着全家从波士顿搬来这里。他的女儿凯蒂·伍德豪斯（1853–1940）是卡罗尔·瑞丽·布林克的外祖母，也是《凯蒂的荒野》（1935）主人公的原型，小说就发生在附近的丹维尔一带。1970 年邓恩县历史学会建成这座公园时，把伍德豪斯家的老房子挪了几百码搬进园里。照片拍的是往东几英里的丹维尔荒原州立自然保护区"),
    b.ORIG("us-clifton-idaho", "Clifton, Franklin County, Idaho", "爱达荷富兰克林县 · 克利夫顿", *C("us-clifton-idaho"),
        "A farming town of some four hundred people at the northern end of Cache Valley, at the foot of the Bannock Range, settled by Latter-day Saints in 1869. Tara Westover grew up off the grid beneath Buck's Peak near Clifton, about twelve miles from Preston: the mountain and the family's scrapyard are the setting of much of her memoir Educated (2018). The family home is private; the photo shows a lake below the hills near the town",
        "卡什谷北端、班诺克山脚下的一个农业小镇，人口四百上下，1869 年由后期圣徒教会的信徒建立。塔拉·韦斯特弗在克利夫顿附近的巴克峰下长大，一家人与外界隔绝，离最近的小城普雷斯顿约十二英里；这座山和她家的废料场，是她的回忆录《你当像鸟飞往你的山》（2018）大半篇幅的发生地。她家的房子是私宅；照片拍的是小镇附近山下的一片湖"),
    b.ORIG("us-wellpinit", "Wellpinit, Spokane Indian Reservation, Washington", "华盛顿州斯波坎印第安保留地 · 韦尔皮尼特", *C("us-wellpinit"),
        "A small community in Stevens County on the Spokane Indian Reservation, home of the reservation's school district. Sherman Alexie grew up here, and it is the setting of his young-adult novel The Absolutely True Diary of a Part-Time Indian (2007), whose hero, like Alexie, leaves the Wellpinit school for the high school in the town of Reardan, off the reservation. The photo shows hills on the reservation",
        "史蒂文斯县斯波坎印第安保留地上的一个小社区，保留地的学区就设在这里。谢尔曼·阿莱克西在这里长大，这里也是他的青少年小说《一个印第安少年的超真实日记》（2007）的故事发生地：主人公和阿莱克西本人一样，离开了韦尔皮尼特的学校，转到保留地外的里尔丹镇去上高中。照片拍的是保留地上的山丘"),
]

lines = [
    b.S("caddie-s1", "caddie-woodlawn", "us-caddie-woodlawn-park", "Throughout", "全书",
        "Set in the 1860s around Dunnville, Wisconsin, the novel follows eleven-year-old Caroline “Caddie” Woodlawn, a sickly girl from Boston who is allowed to run wild with her brothers Tom and Warren to get her health back, through a year on the family farm: exploring the woods and rivers, a midnight ride through the forest to warn her friend “Indian John” that the settlers are planning an attack, a prairie fire, a fall through the ice of a lake, and the visit of a prim cousin from Boston that makes her think about growing up. Carol Ryrie Brink based it on the childhood of her grandmother, Caddie Woodhouse, whose family had come from Boston to a farm in Dunn County in 1857; their house now stands in Caddie Woodlawn Historical Park. The book won the Newbery Medal in 1936; its portrayal of Native Americans has been criticised in recent years.",
        "故事发生在 19 世纪 60 年代威斯康星的丹维尔一带。十一岁的卡罗琳·“凯蒂”·伍德朗从波士顿来，体弱多病，家里便让她跟着哥哥汤姆和弟弟沃伦在野外撒欢，好把身体养好。小说写她在农场上的一年：在林子里、河边探险；半夜骑马穿过森林，去提醒她的朋友“印第安人约翰”，移民们正打算袭击他们；一场草原大火；滑冰时掉进湖里的冰窟窿；还有一位从波士顿来的斯文表姐，让她开始想长大以后的事。卡罗尔·瑞丽·布林克根据外祖母凯蒂·伍德豪斯的童年写成这本书：伍德豪斯一家 1857 年从波士顿搬到邓恩县的一座农场，他们的房子如今就在凯蒂·伍德朗历史公园里。这本书获得了 1936 年的纽伯瑞奖；近年来，书中对美洲原住民的描写受到批评。",
        ["Dunnville", "Caddie Woodlawn Historical Park"], ["丹维尔", "凯蒂·伍德朗历史公园"],
        "https://en.wikipedia.org/wiki/Caddie_Woodlawn; https://www.dunnhistory.org/sitecw.html; https://www.travelwisconsin.com/things-to-do/culture-arts/museums-history/caddie-woodlawn-park"),
    b.S("educated-s1", "educated", "us-clifton-idaho", "Throughout, above all Part One", "全书，尤其是第一部",
        "Tara Westover grew up in a survivalist Latter-day Saint family beneath Buck's Peak, near Clifton in southeastern Idaho. Her father, who distrusted doctors, public schools and the government, ran a metal scrapyard where the children worked; her mother was a midwife and herbalist. Tara never went to school. Hurt in the scrapyard and beaten by an older brother, she studied for the ACT with another brother's encouragement, entered Brigham Young University at seventeen, and went on to Cambridge, where she took a PhD in history, and to Harvard. The memoir keeps coming back to the mountain, and ends with her accepting that she must stay away from it. Her parents dispute much of her account.",
        "塔拉·韦斯特弗生长在爱达荷东南部克利夫顿附近巴克峰下的一个生存主义后期圣徒家庭。父亲不信医生、公立学校和政府，开着一个金属废料场，孩子们都在里面干活；母亲是助产士，也做草药。塔拉从没上过学。她在废料场受过伤，被一个哥哥殴打，后来在另一个哥哥的鼓励下备考 ACT，十七岁进了杨百翰大学，又去了剑桥，在那里拿到历史学博士，也去过哈佛。这本回忆录一次次回到那座山，最后以她接受自己必须远离它收尾。她的父母对书中的很多叙述有异议。",
        ["Buck's Peak", "Clifton"], ["巴克峰", "克利夫顿"],
        "https://en.wikipedia.org/wiki/Educated_(memoir); https://www.deseret.com/indepth/2023/1/29/23575258/what-does-educated-tara-westover-family-think-about-reconciliation-book; https://opb.org/article/2022/04/11/rebroadcast-tara-westover; https://www.sltrib.com/news/2018/03/19/idaho-womans-best-seller-tells-how-she-rose-above-spotty-home-schooling-and-a-mormon-survivalist-upbringing-to-earn-degrees-at-byu-and-cambridge"),
    b.S("truediary-s1", "absolutely-true-diary", "us-wellpinit", "Throughout", "全书",
        "Fourteen-year-old Arnold Spirit Jr., called Junior, a budding cartoonist born with hydrocephalus, lives with his family on the Spokane Indian Reservation near Wellpinit. On the first day of school he finds his mother's name written in his textbook; after he throws it and hits his geometry teacher, Mr. P, the teacher urges him to leave the reservation school. Junior transfers to Reardan, a richer school with no other Indian students, makes its varsity basketball team, and is torn between his new life and his loyalty to the reservation and to his best friend Rowdy, Wellpinit's star player. Told as a diary with Ellen Forney's cartoons, the novel is semi-autobiographical: Alexie too grew up in Wellpinit and went to high school in Reardan. It won the 2007 National Book Award for Young People's Literature and has been among the books most often challenged in American schools.",
        "十四岁的阿诺德·斯皮里特，小名朱尼尔，天生脑积水，爱画漫画，和家人住在韦尔皮尼特附近的斯波坎印第安保留地上。开学第一天，他在课本上看到了母亲的名字；他把书一扔，砸中了几何老师 P 先生，老师反倒劝他离开保留地的学校。朱尼尔转学到里尔丹，一所富裕得多、没有别的印第安学生的学校，进了校篮球队，夹在新生活和对保留地、对好朋友罗迪（韦尔皮尼特的明星球员）的忠诚之间。小说写成日记，配有埃伦·福尼的漫画，带有半自传色彩：阿莱克西本人也在韦尔皮尼特长大，也去里尔丹上了高中。这本书获得了 2007 年美国国家图书奖青少年文学奖，也是美国学校里最常遭到质疑和禁读的书之一。",
        ["Wellpinit", "Reardan"], ["韦尔皮尼特", "里尔丹"],
        "https://en.wikipedia.org/wiki/The_Absolutely_True_Diary_of_a_Part-Time_Indian; https://en.wikipedia.org/wiki/Wellpinit,_Washington; https://en.wikipedia.org/wiki/Reardan,_Washington"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert {l["book_id"] for l in lines} <= all_books and "as-i-lay-dying" in all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert not {l["id"] for l in lines} & all_lines
for l in lines:
    for h in l["highlight_en"]: assert h in l["text_en"], (l["id"], h)
    for h in l.get("highlight_zh", []): assert h in l["text_zh"], (l["id"], h)

def aild_public_domain():
    p = b.data("books.js"); s = open(p, encoding="utf-8").read()
    pat = r'(\{ id: "as-i-lay-dying",[^\n]*?)public_domain: false, source_url: null'
    assert len(re.findall(pat, s)) == 1
    s = re.sub(pat, lambda m: m.group(1) + "public_domain: true, source_url: " + json.dumps(AILD_URL), s)
    open(p + ".new", "w", encoding="utf-8").write(s); os.replace(p + ".new", p)

if __name__ == "__main__":
    note = "11-29 US rule-v2 re-check, batch 12: books with no place given a real one (add_us_v2_1129_12.py)"
    aild_public_domain()
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(places), "places,", len(lines), "lines; As I Lay Dying marked public domain")
