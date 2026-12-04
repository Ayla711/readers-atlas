"""12-04: Cameroon (tools/selection/cm.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Cameroonian national list was found and no book set here has two lines of evidence, so
the three books are taken as recognised classics (the 12-02 rule): Imbolo Mbue's Behold the Dreamers (PEN/Faulkner
Award 2017; Goodreads 88,000), Ferdinand Oyono's Houseboy (1956) and Mongo Beti's The Poor Christ of Bomba (1956;
thegreatestbooks.org 4,140, first of its Cameroon books).
Places, with the reason for each:
- Limbe: the Jongas' home town, which they leave for New York and return to at the end of Behold the Dreamers.
- Ebolowa: Oyono was born near the town and is buried near it (pilgrimage).
- Mbalmayo: Mongo Beti was born near the town and went to its mission school (pilgrimage).
The map (data/cm/geo.js) is Natural Earth admin-1: Cameroon's ten regions.
Usage: python3 -I tools/content/batches/add_cm1.py <app_dir> tools/content/batches/coords/add_cm1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "cm", DATE)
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
    BK("behold-the-dreamers", "Behold the Dreamers", "看哪，这些追梦人", None, "Imbolo Mbue", "因博洛·姆布埃", "2016", "en", False, ["Jende Jonga", "Neni"]),
    BK("houseboy-oyono", "Houseboy", "童仆的一生", "Une vie de boy", "Ferdinand Oyono", "费迪南·奥约诺", "1956", "fr", False, ["Une vie de boy", "Toundi"]),
    BK("poor-christ-of-bomba", "The Poor Christ of Bomba", "邦巴的可怜基督", "Le Pauvre Christ de Bomba", "Mongo Beti", "蒙戈·贝蒂", "1956", "fr", False, ["Le Pauvre Christ de Bomba", "Father Drumont", "Denis"]),
]
OLD = []

places = [
    b.ORIG("cm-limbe", "Limbe", "林贝", *C("cm-limbe"),
        "Seaside town on the Atlantic at the foot of Mount Cameroon, called Victoria until 1982, with an oil refinery on its shore. It is the home town of Imbolo Mbue and of Jende and Neni Jonga, the Cameroonian couple of her first novel, Behold the Dreamers (2016), who come to New York from Limbe and in the end go back to it. The novel won the PEN/Faulkner Award in 2017 and was chosen for Oprah's Book Club; it has about 88,000 Goodreads ratings, and it is third among thegreatestbooks.org's books set in Cameroon. Cameroon has no national list, so it is taken as a recognised modern classic. The photo shows the shore at Limbe. The pin is the town",
        "大西洋边的海滨小城，坐落在喀麦隆火山脚下，1982 年以前叫维多利亚，海岸边有一座炼油厂。这里是因博洛·姆布埃的家乡，也是她的第一部长篇《看哪，这些追梦人》（2016）里那对喀麦隆夫妇延德和内妮·琼加的家乡：他们从林贝来到纽约，最后又回到这里。这部小说获得 2017 年笔会/福克纳小说奖，入选奥普拉读书俱乐部；Goodreads 上约有 8.8 万人评分，在 thegreatestbooks.org 以喀麦隆为背景的书里排第三。喀麦隆没有本国名单，所以作为公认的现代经典破例收入。照片是林贝的海岸。图钉标在城里"),
    b.PIL("cm-ebolowa", "Ebolowa, Ferdinand Oyono's home country", "奥约诺的故乡埃博洛瓦", *C("cm-ebolowa"),
        "Chief town of Cameroon's South Region. Ferdinand Oyono was born near Ebolowa in 1929 and was buried at Ngoazip, near the town, in 2010. After school in Yaoundé he studied in Paris, where in 1956 he published his two novels of colonial Cameroon, Houseboy (Une vie de boy) and The Old Man and the Medal; he then spent half a century as a diplomat and minister, representing Cameroon at the United Nations and serving as foreign minister and minister of culture. Houseboy, translated into English by John Reed in 1966, has about 2,500 Goodreads ratings; Cameroon has no national list, so it is taken as a recognised classic. The photo shows a field in Ebolowa. The pin is the town",
        "喀麦隆南部区的首府。费迪南·奥约诺 1929 年生于埃博洛瓦附近，2010 年安葬在城外不远的恩戈阿齐普。他在雅温得读完中学后去巴黎求学，1956 年在那里出版了两部写殖民地喀麦隆的小说《童仆的一生》和《老黑人和奖章》；此后半个世纪他当外交官和部长，曾代表喀麦隆出席联合国，做过外交部长和文化部长。《童仆的一生》1966 年由约翰·里德译成英文，Goodreads 上约有 2500 人评分；喀麦隆没有本国名单，所以作为公认的经典破例收入。照片是埃博洛瓦的一片空地。图钉标在城里",
        ["houseboy-oyono"]),
    b.PIL("cm-mbalmayo", "Mbalmayo, Mongo Beti's home country", "蒙戈·贝蒂的故乡姆巴尔马约", *C("cm-mbalmayo"),
        "Town on the Nyong river south of Yaoundé. Mongo Beti was born in 1932 at Akométan, a village about ten kilometres from Mbalmayo, and was expelled from the missionary school in Mbalmayo for speaking his mind. The Poor Christ of Bomba (1956), his satire of a Catholic mission in the 1930s, was his breakthrough and a scandal: under pressure from the Church, the colonial administration banned it in Cameroon. He lived in France for thirty-two years, returned home in 1991, opened a bookshop in Yaoundé and farmed in his village, and died in Douala in 2001. The novel is first among thegreatestbooks.org's books set in Cameroon (4,140th overall); Cameroon has no national list, so it is taken as a recognised classic. The photo shows a landscape at Mbalmayo in 1972. The pin is the town",
        "雅温得以南尼永河边的小城。蒙戈·贝蒂 1932 年生于离姆巴尔马约约十公里的村子阿科梅坦，曾因直言不讳被姆巴尔马约的教会学校开除。讽刺 20 世纪 30 年代一处天主教传教站的《邦巴的可怜基督》（1956）让他一举成名，也掀起轩然大波：在教会施压下，殖民当局在喀麦隆查禁了这本书。他在法国住了三十二年，1991 年回国，在雅温得开了一家书店，在村里务农，2001 年在杜阿拉去世。这部小说在 thegreatestbooks.org 以喀麦隆为背景的书里排第一（总榜第 4140）；喀麦隆没有本国名单，所以作为公认的经典破例收入。照片是 1972 年姆巴尔马约的风景。图钉标在城里",
        ["poor-christ-of-bomba"]),
]

lines = [
    b.S("cm-dreamers-1", "behold-the-dreamers", "cm-limbe", "The novel as a whole", "全书",
        "In the autumn of 2007 Jende Jonga, an immigrant from Limbe living in Harlem, is hired as chauffeur to Clark Edwards, a senior executive at Lehman Brothers. The job pays for his wife Neni's college classes and lets them send money home, while Jende waits on an asylum claim built on a false story. When Lehman collapses in 2008, both families, the Jongas and the Edwardses, come apart under the strain. Beaten down, Jende decides to give up and go home, telling Neni that in Limbe their savings will make them rich; Neni, who has dreamed of America for years and wants her children to grow up there, fights to stay, and loses. In late August the Jongas say goodbye to New York and fly back to Limbe.",
        "2007 年秋天，住在哈莱姆的林贝移民延德·琼加被雷曼兄弟的高管克拉克·爱德华兹雇为司机。这份工作让他付得起妻子内妮的大学学费，还能往家里寄钱；与此同时，他在等一份靠编造的经历提出的庇护申请。2008 年雷曼倒闭，琼加和爱德华兹两家人都在压力下分崩离析。心力交瘁的延德决定放弃，回家去，他告诉内妮，回到林贝，他们的积蓄就能让他们变成富人；内妮多年来一直梦想着美国，想让孩子在那里长大，她拼命要留下，却没能拗过他。八月底，琼加一家告别纽约，飞回林贝。",
        ["Limbe"], ["林贝"], W + "Behold_the_Dreamers ; https://www.gradesaver.com/behold-the-dreamers/study-guide/summary ; https://www.litcharts.com/lit/behold-the-dreamers/chapter-57 ; https://litcharts.com/lit/behold-the-dreamers/chapter-62"),
    b.S("cm-houseboy-1", "houseboy-oyono", "cm-ebolowa", "The novel as a whole", "全书",
        "A Frenchman on holiday in Spanish Guinea comes upon Toundi, an injured young man, who soon dies; the novel is the diary he leaves, in an exercise book. Toundi had run away from a father who beat him to the Catholic mission, where Father Gilbert taught him to read and write and baptised him Joseph. When the priest is killed in a motorcycle accident, Toundi becomes houseboy to the Commandant, the colonial administrator of the district. The Commandant's wife arrives from France, kind at first, then hostile; when Toundi learns of her affair with Moreau, the brutal head of the prison, his knowledge becomes dangerous. Accused of helping a woman steal workers' wages, he is beaten and tortured into confessing to a crime he did not commit, and by now he has lost his faith in God. With his ribs broken, he escapes from the hospital and flees to Spanish Guinea.",
        "一个在西属几内亚度假的法国人遇见了受伤的青年通迪，不久通迪就死了；小说就是他留下的日记，写在一本练习簿上。通迪当初为了躲避打他的父亲，逃到天主教传教站，吉尔贝神父教他读书写字，给他施洗，取名约瑟夫。神父死于一场摩托车事故后，通迪成了县里殖民长官“司令”的童仆。司令的妻子从法国来了，起初和气，后来越来越敌视他；通迪知道了她和监狱长、凶残的莫罗的私情，这份知情便成了祸端。他被指控帮一个女人偷了工人的工钱，被毒打、用刑，被迫承认了自己没有犯的罪，这时他已不再信上帝。肋骨断了的他从医院逃出来，逃往西属几内亚。",
        ["Toundi"], ["通迪"], W + "Houseboy_(novel) ; " + W + "Ferdinand_Oyono"),
    b.S("cm-bomba-1", "poor-christ-of-bomba", "cm-mbalmayo", "The novel as a whole", "全书",
        "The novel is the journal of Denis, a young boy who serves Father Drumont, the head of the Catholic mission at Bomba in southern Cameroon, in the 1930s. He goes with the priest on a long tour of the Tala country, where Drumont tries to convert the people and to make them give up polygamy for Christian marriage. Denis writes down everything with wide-eyed admiration, and his naive account exposes, without his knowing it, the greed and folly of the colonial and missionary world around him. Little by little the priest comes to doubt his whole enterprise, suspecting that the people had worshipped God in their own way long before he came; and his confidence suffers its worst blow when he learns what has been going on in the sixa, the mission's own house for young women preparing for marriage.",
        "小说是男孩德尼的日记。20 世纪 30 年代，他在喀麦隆南部邦巴天主教传教站的负责人德吕蒙神父身边做事。他跟着神父在塔拉地区长途巡视，神父想让那里的人皈依，要他们放弃多妻，接受基督教的婚姻。德尼满怀崇敬地记下一切，他天真的叙述却在不知不觉中揭露了周围殖民者和传教士世界的贪婪与愚蠢。神父渐渐对自己的整个事业产生怀疑，觉得这里的人早在他到来之前就已经以自己的方式敬奉上帝了；而当他得知传教站里收留待嫁女子的“西克萨”出了什么事时，他的信心遭到了最沉重的打击。",
        ["Bomba"], ["邦巴"], W + "The_Poor_Christ_of_Bomba ; " + W + "Mongo_Beti ; https://www.ebsco.com/research-starters/literature-and-writing/poor-christ-bomba-mongo-beti"),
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

HEAD = "// Cameroon, hand-written content (tools/content/batches/add_cm1.py, 2026-12-04).\n"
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
