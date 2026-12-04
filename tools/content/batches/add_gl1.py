"""12-04: Greenland (tools/selection/gl.md; on 12-04 the reader asked to cover the rest of the world, Greenland and
Mongolia first, two or three books a country where few qualify). Greenland has no national list and no book set here
has two lines of evidence, so the four books are taken as recognised classics (the 12-02 rule): The Saga of Erik the
Red, Kim Leine's The Prophets of Eternal Fjord (Nordic Council Literature Prize 2013), and Niviaq Korneliussen's
HOMO sapienne / Last Night in Nuuk and Naasuliardarpi / Flower Valley (Nordic Council Literature Prize 2021).
Places, with the reason for each:
- Brattahlid (Qassiarsuk): Erik the Red's farm, where much of the saga's Greenland part happens.
- Evighedsfjord: the fjord of Habakuk and Maria Magdalene, the prophets of Leine's title.
- Nuuk: the city of Last Night in Nuuk.
- Tasiilaq: the town and the Flower Valley of Flower Valley.
The map (data/gl/geo.js) is Natural Earth admin-1: the four municipalities as they were before 2018 (Qaasuitsup was
split into Avannaata and Qeqertalik in 2018) and the unincorporated areas (the National Park and Pituffik). Nuuk sits
on a peninsula the 0.03-degree map cuts short, so it is flagged rough_coast.
Usage: python3 -I tools/content/batches/add_gl1.py <app_dir> tools/content/batches/coords/add_gl1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "gl", DATE)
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
    BK("saga-of-erik-the-red", "The Saga of Erik the Red", "红色埃里克萨迦", "Eiríks saga rauða", "Anonymous", "佚名", "13th century", "non", True, ["Eiríks saga rauða", "Erik the Red", "Leif Erikson", "Gudrid", "Thorfinn Karlsefni", "Vinland sagas", "Brattahlid"]),
    BK("prophets-of-eternal-fjord", "The Prophets of Eternal Fjord", "永恒峡湾的先知", "Profeterne i Evighedsfjorden", "Kim Leine", "金·莱内", "2012", "da", False, ["Profeterne i Evighedsfjorden", "Morten Falck", "Sukkertoppen", "Habakuk"]),
    BK("last-night-in-nuuk", "Last Night in Nuuk", "努克的最后一夜", "HOMO sapienne", "Niviaq Korneliussen", "妮薇雅克·科尔内柳森", "2014", "kl", False, ["HOMO sapienne", "Homo Sapienne", "Crimson"]),
    BK("flower-valley", "Flower Valley", "花谷", "Naasuliardarpi", "Niviaq Korneliussen", "妮薇雅克·科尔内柳森", "2020", "kl", False, ["Naasuliardarpi", "Blomsterdalen", "The Valley of Flowers"]),
]
OLD = []

places = [
    b.ORIG("gl-brattahlid", "Brattahlíð (Qassiarsuk)", "布拉塔赫利兹（卡西亚尔苏克）", *C("gl-brattahlid"),
        "Erik the Red's farm at the head of Eiriksfjord (Tunulliarfik) in south Greenland, founded at the end of the 10th century; the village of Qassiarsuk now stands on the site, which is part of the Kujataa UNESCO World Heritage Site. Here archaeologists found the turf-walled chapel thought to be the church that, in the saga, Erik's wife Thjodhild has built after she becomes a Christian. The Saga of Erik the Red, written in Iceland in the 13th century, is one of the two Vinland sagas and tells of the Norse settlement of Greenland and the voyages from it to North America. Greenland has no national list, so it is taken as a recognised classic. The photo shows Qassiarsuk on the fjord. The pin is the farm site",
        "格陵兰南部埃里克峡湾（今称图努利亚尔菲克峡湾）尽头红色埃里克的农庄，建于 10 世纪末；如今卡西亚尔苏克村就建在旧址上，这里是联合国教科文组织世界遗产“库雅塔”的一部分。考古学家在这里发现了一座草皮墙的小教堂，一般认为就是萨迦里埃里克的妻子肖希尔德信教后让人盖的那座。《红色埃里克萨迦》13 世纪写成于冰岛，是两部“文兰萨迦”之一，讲诺斯人移居格陵兰、又从这里航行到北美的故事。格陵兰没有本地名单，所以作为公认的经典破例收入。照片是峡湾边的卡西亚尔苏克。图钉标在农庄旧址"),
    b.ORIG("gl-evighedsfjord", "Evighedsfjord (Kangerlussuatsiaq Fjord)", "永恒峡湾（坎格卢苏阿齐亚克峡湾）", *C("gl-evighedsfjord"),
        "Fjord about 100 km long north of Maniitsoq in west Greenland, running inland between mountains of almost 2,000 m to glaciers off the Maniitsoq ice cap; its Danish name, Evighedsfjorden, means Eternity Fjord. Late in the 18th century two Greenlandic converts known as Habakuk and Maria Magdalene led a breakaway Christian community here. Kim Leine, a Danish-Norwegian nurse who worked in Greenland for fifteen years, built The Prophets of Eternal Fjord (2012) around them; it won the Nordic Council Literature Prize in 2013. Greenland has no national list, so it is taken as a prize-winning classic. The photo shows a cliff above the fjord. The pin is the fjord",
        "格陵兰西部马尼特索克以北一条约 100 公里长的峡湾，夹在近 2000 米高的群山之间，一直通到马尼特索克冰帽流下的冰川；丹麦语名 Evighedsfjorden 意思是“永恒峡湾”。18 世纪末，两位受洗名叫哈巴谷和抹大拉的马利亚的格陵兰信徒在这里带领一个脱离官方教会的基督徒群体。在格陵兰当过十五年护士的丹麦—挪威作家金·莱内以他们为中心写了《永恒峡湾的先知》（2012），这本书获得 2013 年北欧理事会文学奖。格陵兰没有本地名单，所以作为获奖的经典破例收入。照片是峡湾边的山崖。图钉标在峡湾上",
        ),
    b.ORIG("gl-nuuk", "Nuuk", "努克", *C("gl-nuuk"),
        "Capital of Greenland, on a peninsula at the mouth of the Nuuk Fjord, founded as Godthåb in 1728 and home to about a third of Greenland's people. Niviaq Korneliussen, born in 1990, wrote her first novel, HOMO sapienne (2014), in Greenlandic and then put it into Danish herself; it follows five young queer people in Nuuk and was nominated for the Nordic Council Literature Prize. Published in English as Crimson and Last Night in Nuuk, it has about 5,000 Goodreads ratings; Greenland has no national list, so it is taken as a classic of new Greenlandic writing. The photo shows Nuuk Cathedral and the old town. The pin is the city",
        "格陵兰首府，在努克峡湾口的一个半岛上，1728 年建城时叫戈特霍布，格陵兰约三分之一的人口住在这里。1990 年出生的妮薇雅克·科尔内柳森的第一部小说《HOMO sapienne》（2014）先用格陵兰语写成，再由她自己改写成丹麦语；小说写努克的五个酷儿年轻人，曾获北欧理事会文学奖提名。英译本叫 Crimson 和 Last Night in Nuuk，Goodreads 上约有 5000 人评分；格陵兰没有本地名单，所以作为格陵兰新文学的经典破例收入。照片是努克大教堂和老城。图钉标在城里",
        rough_coast=True),
    b.ORIG("gl-tasiilaq", "Tasiilaq", "塔西拉克", *C("gl-tasiilaq"),
        "Largest town on Greenland's east coast, on Ammassalik Island, ringed by steep mountains; above it lies the Flower Valley, whose graveyard of wooden crosses is decked with bright plastic flowers. Niviaq Korneliussen's second novel, Naasuliardarpi (2020), named after the valley, won the Nordic Council Literature Prize in 2021; she wrote it after time spent with young people in Tasiilaq, and it is about the toll that suicide takes on young Greenlanders. Greenland has no national list, so it is taken as a prize-winning classic. The photo shows the town and the mountains behind it. The pin is the town",
        "格陵兰东海岸最大的城镇，在阿马萨利克岛上，四面是陡峭的群山；镇子上方是花谷，那里的墓地插满木十字架，坟上摆着鲜艳的塑料花。妮薇雅克·科尔内柳森的第二部小说《花谷》（2020）以这个山谷为名，获得 2021 年北欧理事会文学奖；她是在塔西拉克和那里的年轻人相处过一段时间之后写的这本书，写的是自杀给格陵兰年轻人带来的伤痛。格陵兰没有本地名单，所以作为获奖的经典破例收入。照片是小镇和镇后的群山。图钉标在镇上"),
]

lines = [
    b.S("gl-erik-1", "saga-of-erik-the-red", "gl-brattahlid", "Chapters 2-7", "第二至七章",
        "Outlawed first from his district and then from Iceland for killings in a feud, Erik sails west to the land Gunnbjorn had sighted, spends three years exploring it, and calls it Greenland, because people will be keener to go to a land with a good name. He returns with settlers and makes his home at Brattahlid in Eiriksfjord. In a famine winter the seeress Thorbjorg foretells better times and a great future for young Gudrid. Erik's son Leif, sent home by King Olaf to preach Christianity, is blown off course and finds a land of wild wheat and vines; back at Brattahlid his mother Thjodhild becomes a Christian, has a church built some way from the house, and will no longer live with Erik, who keeps to the old faith. At Brattahlid, after a Yule feast, Thorfinn Karlsefni marries Gudrid, and from there they set out for Vinland.",
        "埃里克因为一场仇杀中的人命，先被逐出本区，后又被逐出冰岛。他向西航行，去找贡恩比约恩曾望见过的那片陆地，花三年时间勘察，给它起名“格陵兰”（绿地），因为名字好听，人们才更愿意去。他带着移民回来，在埃里克峡湾的布拉塔赫利兹安了家。一个闹饥荒的冬天，女先知索尔比约格预言好日子会来，年轻的古德丽德会有远大的前程。埃里克的儿子莱夫被奥拉夫国王派回家乡传播基督教，途中被风吹离航线，发现了一片长着野麦和葡萄的土地；回到布拉塔赫利兹后，他的母亲肖希尔德信了基督教，让人在离住宅稍远的地方盖了一座教堂，并且不再和仍守着旧信仰的埃里克同住。在布拉塔赫利兹的一场圣诞宴之后，索尔芬·卡尔塞夫尼娶了古德丽德，他们从这里出发前往文兰。",
        ["Brattahlid"], ["布拉塔赫利兹"], W + "Saga_of_Erik_the_Red ; " + W + "Brattahl%C3%AD%C3%B0"),
    b.S("gl-prophets-1", "prophets-of-eternal-fjord", "gl-evighedsfjord", "The novel as a whole", "全书",
        "Morten Falck, a young Norwegian from Lier, comes to Copenhagen in the early 1780s to study theology and falls into the low life of the city. In 1787, newly ordained, he sails to Greenland as priest and missionary at Sukkertoppen, hoping to bring reason as well as the Gospel. The colony is ruled by a brutal trader, Falck's ambitious Greenlandic catechist resents him, and he grows close to the trader's lonely wife and to a widow he comes to love. Far up Eternal Fjord, Greenlanders from the outlying settlements have gathered round the prophets Habakuk and Maria Magdalene, who preach their own Christianity, trade without Danish oversight and dream of driving the colonists out. Torn between his duty to the Mission and his sympathy for the rebels, Falck goes up to the fjord and lives among them, and the novel follows him back to Copenhagen, where he is caught up in the great fire of 1795.",
        "来自挪威利尔的年轻人莫滕·法尔克 18 世纪 80 年代初到哥本哈根读神学，跌进了这座城市的底层生活。1787 年，刚刚受了圣职的他乘船去格陵兰，在苏克托彭（今马尼特索克）当牧师和传教士，一心要把理性和福音一起带过去。殖民地由一个残暴的商站主管掌控，他那野心勃勃的格陵兰助理牧师对他心怀怨恨，他和商站主管寂寞的妻子、和一位他渐渐爱上的寡妇都走得很近。在永恒峡湾的深处，来自周边定居点的格陵兰人聚集在先知哈巴谷和抹大拉的马利亚身边；他们宣讲自己的基督教，不经丹麦人许可做买卖，梦想把殖民者赶走。法尔克在对传教会的职责和对反叛者的同情之间左右为难，他上到峡湾，在他们中间生活过一段日子；小说最后跟着他回到哥本哈根，他卷入了 1795 年的哥本哈根大火。",
        ["Eternal Fjord"], ["永恒峡湾"], W + "The_Prophets_of_Eternal_Fjord ; https://dublinliteraryaward.ie/the-library/books/the-prophets-of-eternal-fjord/ ; https://bookstoker.com/book/the-prophets-of-eternal-fjord/ ; https://joelseath.wordpress.com/2017/12/17/book-review-the-prophets-of-eternal-fjord-kim-leine/ ; https://books.apple.com/us/book/profeterne-i-evighedsfjorden/id518648702"),
    b.S("gl-nuuk-1", "last-night-in-nuuk", "gl-nuuk", "The novel as a whole", "全书",
        "Five young people in Nuuk each tell one part of the novel, in a tumble of texts, hashtags, parties and hangovers in a small city where everyone knows everyone. Fia, bored with her boyfriend Peter, leaves him and finds herself in love with Sara. Her brother Inuk, a journalist, has been seeing a married politician, and when the affair comes out he flees Greenland. Their friend Arnaq lurches from one drunken party to the next and spills other people's secrets. Ivik, Sara's girlfriend, comes to understand that he is a man, and Sara, who has been struggling just to get through the days, chooses to live. Against Nuuk's narrow judgements, the five find their way to who they are.",
        "努克的五个年轻人各讲小说的一部分，满是短信、话题标签、派对和宿醉，故事发生在一座人人都互相认识的小城里。菲雅厌倦了男友彼得，离开了他，却发现自己爱上了萨拉。她的哥哥伊努克是记者，一直和一位已婚政客交往，事情败露后他逃离了格陵兰。他们的朋友阿尔纳克从一场醉酒派对跌跌撞撞到下一场，把别人的秘密抖了出去。萨拉的女友伊维克渐渐明白自己是男人；一直连日子都熬不过去的萨拉，最终选择活下去。在努克狭隘的眼光下，这五个人各自找到了自己是谁。",
        ["Nuuk"], ["努克"], "https://en.wikipedia.org/wiki/Niviaq_Korneliussen ; https://www.michiganpublic.org/2019-01-17/youthful-angst-is-fresh-and-compelling-in-last-night-in-nuuk ; https://openroadmedia.com/ebook/last-night-in-nuuk/9780802146748 ; https://inuit.uqam.ca/iu/node/236 ; https://fi.librarything.com/author/korneliussenniviaq"),
    b.S("gl-flower-1", "flower-valley", "gl-tasiilaq", "The novel as a whole", "全书",
        "The unnamed narrator, a young woman from Nuuk, seems to have everything ahead of her: a girlfriend, Maliina, whom she loves, a caring family, and a place at Aarhus University in Denmark to study anthropology. When Maliina's cousin dies in Tasiilaq, she goes to the east coast to be with her in her grief, and Maliina's family takes her in. Each chapter opens with news of another young Greenlander who has taken their own life. In Aarhus, among Danish students, and back in Greenland, the narrator feels more and more out of place, and the world slowly closes in on her. In the Flower Valley above Tasiilaq, the bright plastic flowers on the nameless graves stand out against the snow.",
        "没有名字的叙述者是来自努克的年轻女子，前途看上去一片光明：有她深爱的女友马林娜，有关心她的家人，还考进了丹麦奥胡斯大学读人类学。马林娜的表亲在塔西拉克去世后，她到东海岸陪马林娜度过悲痛，马林娜的家人接纳了她。每一章都以又一个格陵兰年轻人自杀的消息开头。在奥胡斯的丹麦同学中间，回到格陵兰也一样，她越来越觉得格格不入，世界一点点向她收紧。塔西拉克上方的花谷里，无名坟墓上鲜艳的塑料花在雪地里格外刺眼。",
        ["Tasiilaq"], ["塔西拉克"], "https://www.svt.se/kultur/recension-blomsterdalen-av-niviaq-korneliussen ; https://lex.dk/Niviaq_Korneliussen ; https://www.norden.org/en/nominee/niviaq-korneliussen ; https://en.ara.cat/culture/the-silenced-culture-of-suicide-in-greenland_1_5303548.html ; https://www.fantasticfiction.com/k/m-niviaq-korneliussen/flower-valley.htm"),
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

HEAD = "// Greenland, hand-written content (tools/content/batches/add_gl1.py, 2026-12-04).\n"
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
