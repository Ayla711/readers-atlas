"""12-02: Mexico, the 10 books that qualify under rule v2 (tools/selection/mx.md; the reader chose on 12-01 to open the
countries not yet covered, the great literatures first, 5 to 10 books each). Mexico opens with this batch. All the books
are in copyright except Los de abajo (1915), so the lines are scene notes in our own words. Places, with the reason for
each:
- Comala (Colima): Pedro Páramo's Comala is fictional but refers to this real town near Rulfo's homeland.
- San Gabriel (Jalisco): Rulfo's birthplace (Apulco, by other accounts San Gabriel); The Burning Plain is kept here.
- Mexico City: Octavio Paz, born near the city, wrote Sunstone here; The Labyrinth of Solitude is kept here too.
- Puebla: in The Death of Artemio Cruz the dying tycoon remembers taking the landowners' land in Puebla.
- Piedras Negras (Coahuila): Tita's family ranch in Like Water for Chocolate.
- Lagos de Moreno (Jalisco): Azuela's birthplace and home town; The Underdogs grew out of his time as a doctor with the
  revolutionary forces.
- Villahermosa (Tabasco): Gorostiza's birthplace (Death without End); The Power and the Glory is set in Tabasco.
- Cuernavaca (Morelos): Quauhnahuac in Under the Volcano (the book is already in the atlas, at Lowry's English places).
The map of Mexico (data/mx/geo.js) is built from Natural Earth admin-1: 31 states and Mexico City; the small island unit
without an ISO code is folded into Colima.
Usage: python3 -I tools/content/batches/add_mx1.py <app_dir> tools/content/batches/coords/add_mx1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mx", DATE)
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
    BK("pedro-paramo", "Pedro Páramo", "佩德罗·巴拉莫", "Pedro Páramo", "Juan Rulfo", "胡安·鲁尔福", "1955", "es", False, ["Comala", "Juan Preciado"]),
    BK("el-llano-en-llamas", "The Burning Plain", "燃烧的原野", "El llano en llamas", "Juan Rulfo", "胡安·鲁尔福", "1953", "es", False, ["El llano en llamas", "The Plain in Flames"]),
    BK("piedra-de-sol", "Sunstone", "太阳石", "Piedra de sol", "Octavio Paz", "奥克塔维奥·帕斯", "1957", "es", False, ["Piedra de sol"]),
    BK("labyrinth-of-solitude", "The Labyrinth of Solitude", "孤独的迷宫", "El laberinto de la soledad", "Octavio Paz", "奥克塔维奥·帕斯", "1950", "es", False, ["El laberinto de la soledad"]),
    BK("death-of-artemio-cruz", "The Death of Artemio Cruz", "阿尔特米奥·克罗斯之死", "La muerte de Artemio Cruz", "Carlos Fuentes", "卡洛斯·富恩特斯", "1962", "es", False, ["La muerte de Artemio Cruz"]),
    BK("like-water-for-chocolate", "Like Water for Chocolate", "恰似水之于巧克力", "Como agua para chocolate", "Laura Esquivel", "劳拉·埃斯基韦尔", "1989", "es", False, ["Como agua para chocolate", "Tita"]),
    BK("los-de-abajo", "The Underdogs", "在底层的人们", "Los de abajo", "Mariano Azuela", "马里亚诺·阿苏埃拉", "1915", "es", True, ["Los de abajo", "Demetrio Macías"]),
    BK("muerte-sin-fin", "Death without End", "无尽的死亡", "Muerte sin fin", "José Gorostiza", "何塞·戈罗斯蒂萨", "1939", "es", False, ["Muerte sin fin"]),
    BK("the-power-and-the-glory", "The Power and the Glory", "权力与荣耀", None, "Graham Greene", "格雷厄姆·格林", "1940", "en", False, ["The Labyrinthine Ways", "the whisky priest"]),
]
OLD = ["under-the-volcano"]   # already in the atlas (data/uk)

places = [
    b.ORIG("mx-comala", "Comala, Colima", "科利马州科马拉", *C("mx-comala"),
        "Town in the state of Colima, near the state capital, with the Colima volcano in view; it is nicknamed the White Village of America for its white façades. Juan Rulfo's Pedro Páramo (1955) is set in a fictional Comala that shares this town's name. The pin is the town",
        "科利马州的一个小镇，离州首府不远，望得见科利马火山；镇上的房子都是白墙，人称“美洲白村”。胡安·鲁尔福的《佩德罗·巴拉莫》（1955）发生在一个虚构的科马拉，与这个小镇同名。图钉标在镇上"),
    b.PIL("mx-san-gabriel", "San Gabriel, Jalisco (Juan Rulfo)", "哈利斯科州圣加夫列尔（胡安·鲁尔福）", *C("mx-san-gabriel"),
        "Town and municipality in Jalisco, 141 km from Guadalajara. Juan Rulfo was born in 1917 in Apulco, a birth San Gabriel also claims. Here is kept his first book, The Burning Plain (1953), a collection of harshly realistic short stories. The pin is the town",
        "哈利斯科州的一个镇子和市镇，离瓜达拉哈拉 141 公里。胡安·鲁尔福 1917 年生在阿普尔科，也有说法认为他生在圣加夫列尔。地图把他的第一本书、冷峻写实的短篇集《燃烧的原野》（1953）放在这里。图钉标在镇上",
        ["el-llano-en-llamas"]),
    b.PIL("mx-mexico-city", "Mexico City (Octavio Paz)", "墨西哥城（奥克塔维奥·帕斯）", *C("mx-mexico-city"),
        "Mexico's capital. Octavio Paz was born near the city in 1914 and spent much of his childhood with his grandfather, Ireneo Paz. Back in Mexico City in 1954, he wrote his great poem Sunstone (1957), which the presentation speech of his Nobel Prize in 1990 called magnificent. The Labyrinth of Solitude, his book-length essay on the Mexican character, he wrote in Paris. The pin is the city",
        "墨西哥首都。奥克塔维奥·帕斯 1914 年生在城郊，童年大多跟着祖父伊雷内奥·帕斯度过。1954 年回到墨西哥城后，他写出了长诗《太阳石》（1957），1990 年诺贝尔奖的颁奖词称它“恢弘”。论墨西哥人性格的长篇随笔《孤独的迷宫》，他是在巴黎写的。图钉标在城里",
        ["piedra-de-sol", "labyrinth-of-solitude"]),
    b.ORIG("mx-puebla", "Puebla", "普埃布拉", *C("mx-puebla"),
        "Capital of the state of Puebla, south-east of Mexico City. In Carlos Fuentes's The Death of Artemio Cruz (1962), the dying tycoon, on his deathbed in his great mansion, goes back over his corrupt life: the Revolution, which he ran away to Veracruz to join, his marriage to Catalina, and how he took over the land of the landowners in Puebla. The pin is the city",
        "普埃布拉州首府，在墨西哥城东南。卡洛斯·富恩特斯的《阿尔特米奥·克罗斯之死》（1962）里，垂死的大亨躺在自家豪宅的病床上，回想自己腐败的一生：他跑到韦拉克鲁斯参加革命，娶了卡塔利娜，又怎样把普埃布拉地主们的土地据为己有。图钉标在城里"),
    b.ORIG("mx-piedras-negras", "Piedras Negras, Coahuila", "科阿韦拉州彼德拉斯内格拉斯", *C("mx-piedras-negras"),
        "Border city at the north-eastern edge of Coahuila, across the Rio Grande from Eagle Pass, Texas, joined to it by road and railway bridges. In Laura Esquivel's Like Water for Chocolate (1989), Tita de la Garza grows up on the family ranch at Piedras Negras with her domineering mother, Mama Elena, her sisters and the cook, Nacha. The pin is the city",
        "科阿韦拉州东北角的边境城市，隔着格兰德河与美国得克萨斯州的伊格尔帕斯相望，有公路桥和铁路桥相连。劳拉·埃斯基韦尔的《恰似水之于巧克力》（1989）里，蒂塔·德拉加尔萨在彼德拉斯内格拉斯的家族牧场长大，身边是专横的母亲埃莱娜妈妈、两个姐姐和厨娘纳查。图钉标在城里"),
    b.PIL("mx-lagos-de-moreno", "Lagos de Moreno (Mariano Azuela)", "拉戈斯德莫雷诺（马里亚诺·阿苏埃拉）", *C("mx-lagos-de-moreno"),
        "Town in the Altos of Jalisco where Mariano Azuela was born in 1873 and first practised medicine. During the Revolution he served as a field doctor with the forces of Julián Medina, a follower of Pancho Villa; out of that came The Underdogs (1915), first published as a serial in a newspaper in El Paso, Texas. The pin is the town",
        "哈利斯科州的一座小城，马里亚诺·阿苏埃拉 1873 年生在这里，也在这里开始行医。革命期间，他在潘乔·比利亚的追随者胡利安·梅迪纳的部队里当战地医生，《在底层的人们》（1915）就出自这段经历，最先在得克萨斯州埃尔帕索的一家报纸上连载。图钉标在城里",
        ["los-de-abajo"]),
    b.ORIG("mx-villahermosa", "Villahermosa, Tabasco", "塔巴斯科州比亚埃尔莫萨", *C("mx-villahermosa"),
        "Capital of Tabasco, between the Grijalva and Carrizal rivers. The poet José Gorostiza was born here in 1901, when it was called San Juan Bautista; Death without End (1939) is held to be his masterpiece. Graham Greene's The Power and the Glory (1940) is set in Tabasco in the 1930s, when the state enforced its ban on Catholicism more rigorously than any other; Greene had travelled here for his book The Lawless Roads. The pin is the city",
        "塔巴斯科州首府，在格里哈尔瓦河和卡里萨尔河之间。诗人何塞·戈罗斯蒂萨 1901 年生在这里，那时城名还叫圣胡安包蒂斯塔；《无尽的死亡》（1939）被视为他的代表作。格雷厄姆·格林的《权力与荣耀》（1940）发生在 1930 年代的塔巴斯科，当时这个州禁绝天主教比别处都严；格林为写游记《不法之路》来过这里。图钉标在城里"),
    b.ORIG("mx-cuernavaca", "Cuernavaca (Quauhnahuac)", "库埃纳瓦卡（夸纳瓦克）", *C("mx-cuernavaca"),
        "Capital of Morelos, south of Mexico City. In Malcolm Lowry's Under the Volcano (1947) it is Quauhnahuac, where the alcoholic former British consul Geoffrey Firmin lives out his last day, the Day of the Dead in November 1938; he and his wife Yvonne walk through the town past the Palace of Cortés. The pin is the city",
        "莫雷洛斯州首府，在墨西哥城以南。马尔科姆·劳瑞的《火山下》（1947）里，它叫夸纳瓦克：嗜酒的前英国领事杰弗里·弗明在这里度过他的最后一天——1938 年 11 月的亡灵节；他和妻子伊冯娜穿过小城，走过科尔特斯宫。图钉标在城里"),
]

lines = [
    b.S("mx-pp-1", "pedro-paramo", "mx-comala", "The novel as a whole", "全书",
        "Juan Preciado promises his dying mother that he will go to Comala and meet his father, Pedro Páramo, whom he has never seen. He finds a ghost town, and only gradually does it become clear that the voices around him belong to the dead. Their murmurs piece together the story of the cacique who ruled Comala, loved Susana San Juan, and, when he could not have her, crossed his arms and let the town starve.",
        "胡安·普雷西亚多答应临终的母亲，要去科马拉找他从没见过的父亲佩德罗·巴拉莫。他找到的是一座鬼镇，身边的声音原来都属于死人，这一点要慢慢才明白。亡魂们的低语拼出了那位土豪的一生：他统治着科马拉，爱着苏萨娜·圣胡安，得不到她，便袖手旁观，任由小镇饿死。",
        ["Comala"], ["科马拉"], W + "Pedro_P%C3%A1ramo"),
    b.S("mx-ll-1", "el-llano-en-llamas", "mx-san-gabriel", "The collection as a whole", "全书",
        "Rulfo's first book collects his short stories of the Mexican countryside: harsh, spare and realistic, they tell of poor villages, dry land, violence and revenge in the years after the Revolution. With Pedro Páramo it is one of the two works on which his fame rests.",
        "鲁尔福的第一本书，收的是他写墨西哥乡间的短篇：冷峻、简省、写实，写的是革命之后那些年里贫穷的村子、干旱的土地、暴力和复仇。它和《佩德罗·巴拉莫》是他声名所系的两部作品。",
        ["Rulfo's first book"], ["鲁尔福的第一本书"], W + "Juan_Rulfo"),
    b.S("mx-ps-1", "piedra-de-sol", "mx-mexico-city", "The poem as a whole", "全诗",
        "Sunstone, written in Mexico City in 1957, is a single long poem of 584 lines whose last lines return to its first, like the circling calendar of the Aztec sun stone it is named after. The presentation speech of Paz's Nobel Prize in 1990 praised it as a magnificent example of surrealist poetry.",
        "《太阳石》1957 年写于墨西哥城，是一首 584 行的长诗，结尾几行回到开头，就像它借以为名的阿兹特克太阳石上循环往复的历法。1990 年帕斯获诺贝尔奖时，颁奖词称它是超现实主义诗歌“恢弘”的范例。",
        ["Sunstone"], ["《太阳石》"], W + "Octavio_Paz ; " + W + "Sunstone_(poem)"),
    b.S("mx-ls-1", "labyrinth-of-solitude", "mx-mexico-city", "The book as a whole", "全书",
        "In this book-length essay, written in Paris, Paz looks into the minds of his countrymen: he describes them as hidden behind masks of solitude, their identity lost between a pre-Columbian and a Spanish culture that they deny both of.",
        "在这部写于巴黎的长篇随笔里，帕斯审视他的同胞：他说墨西哥人躲在孤独的面具后面，他们的身份迷失在前哥伦布文化和西班牙文化之间，而这两者他们都不肯认。",
        ["masks of solitude"], ["孤独的面具"], W + "Octavio_Paz ; " + W + "The_Labyrinth_of_Solitude"),
    b.S("mx-ac-1", "death-of-artemio-cruz", "mx-puebla", "The novel as a whole", "全书",
        "On his deathbed in his great mansion, Artemio Cruz, a newspaper owner and land baron, thinks about his corrupt life and his failing body. In fragments out of order, the novel goes back over it: the boy who ran away to Veracruz and joined the Revolution, his marriage to Catalina, his betrayals, and the lands in Puebla he took from their owners as the new party rose.",
        "垂死的报业老板兼大地主阿尔特米奥·克罗斯躺在豪宅的病床上，想着自己腐败的一生和衰败的身体。小说以打乱时序的片段回溯这一生：跑去韦拉克鲁斯参加革命的少年，与卡塔利娜的婚姻，一次次背叛，以及在新的执政党崛起时从地主手里夺来的普埃布拉的土地。",
        ["lands in Puebla"], ["普埃布拉的土地"], W + "The_Death_of_Artemio_Cruz"),
    b.S("mx-lw-1", "like-water-for-chocolate", "mx-piedras-negras", "The novel as a whole", "全书",
        "On the family ranch at Piedras Negras, Tita, the youngest daughter, is forbidden to marry Pedro, the man she loves, because by family custom she must look after her mother, Mama Elena, until she dies. Tita pours her feelings into her cooking, and her dishes work strange effects on all who eat them; each chapter opens with a recipe, month by month, in the years of the Revolution.",
        "在彼德拉斯内格拉斯的家族牧场上，小女儿蒂塔不能嫁给心爱的佩德罗，因为按家规，她得照顾母亲埃莱娜妈妈到老死。蒂塔把心情都做进了菜里，吃了她的菜的人都会起奇怪的反应；每一章都以一道菜谱开头，一月一道，时间在革命那几年。",
        ["Piedras Negras"], ["彼德拉斯内格拉斯"], W + "Like_Water_for_Chocolate_(novel)"),
    b.S("mx-lda-1", "los-de-abajo", "mx-lagos-de-moreno", "The novel as a whole", "全书",
        "Demetrio Macías, a peasant hunted by federal soldiers after a quarrel with the local landowner, flees, gathers a band of rebels and is swept up into the Revolution. As his men win battles and loot towns, the cause blurs and the fighting goes on for its own sake. Azuela drew on his own time as a doctor with the revolutionary forces.",
        "农民德梅特里奥·马西亚斯得罪了当地的地主，被政府军追捕，只好出逃，拉起一支起义队伍，被卷进了革命。他的人打了胜仗，洗劫一座座城镇，为什么而战却越来越模糊，仗只是为打而打。阿苏埃拉写的是自己在革命军里当医生时的见闻。",
        ["Demetrio Macías"], ["德梅特里奥·马西亚斯"], W + "The_Underdogs_(novel) ; " + W + "Mariano_Azuela"),
    b.S("mx-msf-1", "muerte-sin-fin", "mx-villahermosa", "The poem as a whole", "全诗",
        "Death without End is a long philosophical poem about form and matter, water held in a glass, and the death that runs through everything. It is held to be Gorostiza's masterpiece, and a Monterrey newspaper's 2002 panel ranked it second among the Mexican classics of the 20th century.",
        "《无尽的死亡》是一首哲理长诗，写形式与物质、盛在杯中的水，以及贯穿万物的死亡。它被视为戈罗斯蒂萨的代表作；2002 年蒙特雷《北方报》组织的评选把它列为 20 世纪墨西哥经典第二名。",
        ["Death without End"], ["《无尽的死亡》"], W + "Jos%C3%A9_Gorostiza ; https://vlex.com.mx/vid/clasicos-mexicanos-siglo-20-78414750"),
    b.S("mx-pg-1", "the-power-and-the-glory", "mx-villahermosa", "The novel as a whole", "全书",
        "In Tabasco in the 1930s, where the state has banned Catholicism and drink alike, the last priest still at large, a 'whisky priest' who has fathered a child, flees from village to village, hunted by an idealistic police lieutenant. Greene had travelled through Tabasco in 1938 for his travel book The Lawless Roads.",
        "1930 年代的塔巴斯科，州里既禁天主教也禁酒，最后一个还在逃的神父——一个“威士忌神父”，还生过一个孩子——从一个村子逃到另一个村子，追捕他的是一位理想主义的警察中尉。格林 1938 年为写游记《不法之路》走过塔巴斯科。",
        ["Tabasco"], ["塔巴斯科"], W + "The_Power_and_the_Glory"),
    b.S("mx-utv-1", "under-the-volcano", "mx-cuernavaca", "The novel as a whole", "全书",
        "Twelve chapters, eleven of them on a single day, the Day of the Dead in 1938: in Quauhnahuac, below the volcanoes, Geoffrey Firmin, a British consul who has resigned his post and is drinking himself to death, is visited by Yvonne, the wife who left him the year before, and his half-brother Hugh. The day ends in his violent death.",
        "十二章，其中十一章都在同一天：1938 年的亡灵节。在火山脚下的夸纳瓦克，已辞去职务、正把自己喝向死亡的英国领事杰弗里·弗明，迎来了一年前离开他的妻子伊冯娜，还有他同母异父的弟弟休。这一天以他的暴死告终。",
        ["Quauhnahuac"], ["夸纳瓦克"], W + "Under_the_Volcano"),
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

HEAD = "// Mexico, hand-written content (tools/content/batches/add_mx1.py, 2026-12-02).\n"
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
