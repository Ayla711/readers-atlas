"""12-05: Hawaii (United States) (tools/selection/hi.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so James A. Michener's Hawaii and Alan Brennert's Moloka'i and Jack London's The House of Pride, and Other Tales of Hawaii and James Jones's From Here to Eternity are taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- Lahaina: where Abner Hale's mission is sent (in the book).
- Kalaupapa: the leprosy settlement where Rachel grows up (in the book).
- Kalalau Valley: Koolau's refuge (in the book).
- Schofield Barracks: Prewitt's post (in the book; moved from the United States entry).
The map (data/hi/geo.js) is Natural Earth admin-1: the four counties of the main islands, split by island from Natural Earth's single US-HI unit (tools/hi_admin1.py); the Northwestern Hawaiian Islands are left out, and Kalawao County is counted in Maui County.
Usage: python3 -I tools/content/batches/add_hi1.py <app_dir> tools/content/batches/coords/add_hi1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "hi", DATE)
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
    BK("hawaii-michener", "Hawaii", "夏威夷", None, "James A. Michener", "詹姆斯·米切纳", "1959", "en", False, ["Hawaii: A Novel"]),
    BK("molokai-brennert", "Moloka'i", "莫洛凯", None, "Alan Brennert", "艾伦·布伦纳特", "2003", "en", False, ["Molokai", "Molokaʻi"]),
    BK("house-of-pride", "The House of Pride, and Other Tales of Hawaii", "骄傲之家：夏威夷故事集", None, "Jack London", "杰克·伦敦", "1912", "en", True, ["Koolau the Leper", "The House of Pride"]),
]
OLD = ["from-here-eternity"]

places = [
    b.ORIG("hi-lahaina", "Lahaina, Maui", "拉海纳（茂宜岛）", *C("hi-lahaina"),
        "Old harbour town on the west coast of Maui, the royal capital of the Hawaiian Kingdom in the early nineteenth century and a port for the Pacific whaling fleet; the first American missionaries settled here from 1823. In James A. Michener's Hawaii (1959), published in the year Hawaii became the fiftieth state, the young New England missionary Abner Hale and his wife Jerusha land here. Much of the town burned in the wildfire of August 2023. The photo, taken before the 2023 fire, shows the waterfront of Front Street. The pin is the town",
        "茂宜岛西岸的老港镇，19 世纪初曾是夏威夷王国的王都，也是太平洋捕鲸船队停靠的港口；1823 年起，美国最早的一批传教士在这里落脚。詹姆斯·米切纳的《夏威夷》（1959）出版于夏威夷成为美国第 50 个州的那一年，书中年轻的新英格兰传教士艾布纳·黑尔和妻子杰鲁莎就在这里登岸。2023 年 8 月的山火烧毁了镇上的大部分建筑。照片摄于 2023 年山火之前，是前街的海滨。图钉标在镇上"),
    b.ORIG("hi-kalaupapa", "Kalaupapa, Molokai", "卡劳帕帕（莫洛凯岛）", *C("hi-kalaupapa"),
        "Village on a low peninsula on the north coast of Molokai, walled off from the rest of the island by some of the highest sea cliffs in the world. From 1866 the Hawaiian government sent people with leprosy (Hansen's disease) here, first to Kalawao and later to Kalaupapa: more than 8,000 over a century, until the isolation law was repealed in 1969. Father Damien worked at the settlement from 1873; it is now Kalaupapa National Historical Park, reached on foot or by small plane. Alan Brennert's Moloka'i (2003), a book-club favourite, follows a girl sent here from Honolulu in the 1890s. The photo shows the peninsula from the cliffs above it. The pin is the village",
        "莫洛凯岛北岸一处低矮半岛上的村子，被世界上最高的一些海崖与岛上其他地方隔开。从 1866 年起，夏威夷政府把麻风病（汉森病）患者送到这里，先是卡拉瓦奥，后来是卡劳帕帕：一百年间送来了八千多人，直到 1969 年隔离法被废除。达米安神父从 1873 年起在这里服务；如今这里是卡劳帕帕国家历史公园，只能徒步或乘小飞机进出。艾伦·布伦纳特的《莫洛凯》（2003）是读书会的热门书，写一个 19 世纪 90 年代从檀香山被送到这里的女孩。照片是从上方悬崖俯瞰的半岛。图钉标在村里"),
    b.ORIG("hi-kalalau", "Kalalau Valley, Kauai", "卡拉劳谷（考艾岛）", *C("hi-kalalau"),
        "Deep valley on the Na Pali coast of Kauai, closed in by sheer ridges and reachable only from the sea or by a long cliff trail. In 1893 Kaluaikoolau, a Kauai cowboy and hunter with leprosy, hid here with his wife Piilani and their son rather than be sent to Molokai; he shot and killed the deputy sheriff Louis Stolz, held off the soldiers of the Provisional Government, and lived in the valley until his death in 1896. Jack London, who visited the islands in 1907, retold the story as 'Koolau the Leper' (1909), collected in The House of Pride (1912). The photo shows the valley opening to the sea, seen from the lookout. The pin is the valley",
        "考艾岛纳帕利海岸的一条深谷，四周是陡峭的山脊，只能从海上或走一条漫长的悬崖小径进去。1893 年，患麻风病的考艾牛仔、猎手卡卢艾科奥劳带着妻子皮伊拉尼和儿子躲进这里，不愿被送往莫洛凯岛；他开枪打死了副治安官路易斯·斯托尔茨，击退了临时政府的士兵，在谷中一直生活到 1896 年去世。1907 年到过夏威夷的杰克·伦敦把这段故事写成短篇《麻风病人库劳》（1909），收入《骄傲之家》（1912）。照片是从观景台望见的、向大海敞开的山谷。图钉标在谷里"),
    b.ORIG("hi-schofield", "Schofield Barracks, Oahu", "瓦胡岛 · 斯科菲尔德兵营", *C("hi-schofield"),
        "James Jones was a soldier at Schofield Barracks on Oahu before Pearl Harbor. From Here to Eternity is set in the barracks in 1941: Private Prewitt, who refuses to box for his company, is hounded by his officers, and the novel moves to its end with the Japanese attack of 7 December. Schofield is still a US Army post, home to the 25th Infantry Division's Tropic Lightning Museum. (Moved here from the United States entry on 12-05, when Hawaii got its own entry.) The photo shows one of the barracks quadrangles in 1925. The pin is the post",
        "詹姆斯·琼斯珍珠港事件前就在瓦胡岛的斯科菲尔德兵营当兵。《乱世忠魂》写 1941 年的这座兵营：拒绝再上拳击台的二等兵普鲁伊特被连队百般刁难，小说在 12 月 7 日日军空袭中走向结局。兵营至今仍是美国陆军基地，营区里有第 25 步兵师的热带闪电博物馆。（12-05 夏威夷单独成条后，从美国条目移到这里。）照片是 1925 年兵营的一座营房大楼。图钉标在兵营"),

]

lines = [
    b.S("hi-hawaii-1", "hawaii-michener", "hi-lahaina", "“From the Farm of Bitterness”", "《来自苦涩的农场》",
        "Abner Hale, a stiff, sallow young divinity student from a strict Congregationalist family, volunteers for the mission to the Sandwich Islands and hastily marries Jerusha Bromley, who is still waiting for her absent sea-captain sweetheart, Rafer Hoxworth. After a terrible voyage round Cape Horn the missionaries reach the islands, and Abner is sent to Lahaina, where he sets about converting the island's rulers and battling the whalers who come ashore. The novel follows the islands from their volcanic birth to statehood, through the Polynesian voyagers, the missionaries, and the Chinese and Japanese immigrants.",
        "艾布纳·黑尔是个出身严格公理会家庭、刻板而面色蜡黄的年轻神学生；他报名去三明治群岛传教，匆匆娶了杰鲁莎·布罗姆利——她还在等她出海未归的船长恋人拉弗·霍克斯沃斯。绕过合恩角的艰难航程之后，传教士们抵达群岛，艾布纳被派到拉海纳，在那里努力让岛上的统治者皈依，并和上岸的捕鲸水手们作对。小说从群岛的火山诞生写到建州，依次写了波利尼西亚航海者、传教士，以及中国和日本移民。",
        ["Lahaina"], ["拉海纳"], W + "Hawaii_(novel) ; " + W + "Hawaii_(1966_film) ; https://www.ebsco.com/research-starters/literature-and-writing/hawaii-james-michener ; https://www.supersummary.com/hawaii/part-3-pages-199-399-summary ; https://www.supersummary.com/hawaii/character-list/"),
    b.S("hi-molokai-1", "molokai-brennert", "hi-kalaupapa", "The novel as a whole", "全书",
        "Rachel Kalama is a spirited seven-year-old in 1890s Honolulu who dreams of seeing the far-off lands her father, a merchant seaman, visits. After first her uncle Pono and then she show the signs of leprosy, she is taken from her family and shipped to Kalaupapa, where her life is supposed to end. Instead she grows up there, among nuns and other exiles, makes friends, falls in love and marries; the story follows her for decades, into the 1960s, through Hawaiian legends and customs and the changes in the islands beyond the cliffs.",
        "瑞秋·卡拉马是 19 世纪 90 年代檀香山一个活泼的七岁女孩，梦想去看看当商船水手的父亲去过的远方。先是舅舅波诺、后是她自己身上出现了麻风病的征兆，她被从家人身边带走，送上船去卡劳帕帕——人们以为她的一生就要在那里结束。可她在那里长大了，生活在修女和其他被放逐的人中间，交到朋友，恋爱，结婚；故事跟着她走过几十年，一直写到 20 世纪 60 年代，其间穿插着夏威夷的传说和习俗，以及悬崖之外群岛的变化。",
        ["Kalaupapa"], ["卡劳帕帕"], "https://www2.publishersweekly.com/9780312304348 ; https://www.kirkusreviews.com/book-reviews/alan-brennert/molokai/ ; https://academic.macmillan.com/academictrade/9780312304355/molokai ; https://bookshop.org/p/books/moloka-i-a-novel-alan-brennert/61935571097f062d ; " + W + "Kalaupapa,_Hawaii"),
    dict(id="hi-koolau-1", book_id="house-of-pride", place_ids=["hi-kalalau"], location="Koolau the Leper", location_zh="《麻风病人库劳》",
         text_en="In fine weather a boat could land on the rocky beach that marked the entrance of Kalalau Valley, but the weather must be very fine. And a cool-headed mountaineer might climb from the beach to the head of Kalalau Valley, to this pocket among the peaks where Koolau ruled; but such a mountaineer must be very cool of head, and he must know the wild-goat trails as well. The marvel was that the mass of human wreckage that constituted Koolau's people should have been able to drag its helpless misery over the giddy goat-trails to this inaccessible spot.",
         highlight_en=["Kalalau Valley"],
         text_zh="天气好的时候，船可以在卡拉劳谷入口那片多石的海滩上靠岸，但天气必须非常好。一个头脑冷静的登山者也许能从海滩一直爬到卡拉劳谷的尽头，爬到库劳统治的这块群峰间的凹地；可这样的登山者必须头脑非常冷静，还得熟悉野山羊走的小路。奇怪的是，构成库劳子民的那一群残破的人，竟能拖着他们无助的苦难，越过令人目眩的山羊小径，来到这个人迹难至的地方。",
         highlight_zh=["卡拉劳谷"], translation="original", status="draft", checked="Project Gutenberg #2416 (double spaces after full stops written as single), 2026-12-05"),
    b.S("hi-eternity-1", "from-here-eternity", "hi-schofield", "Throughout", "全书",
        "Schofield Barracks, Hawaii, 1941. Private Robert E. Lee Prewitt, a career soldier and a gifted bugler, transfers to G Company, whose captain, Dana Holmes, coaches the regimental boxing team and wants Prew, once a fine welterweight, to box for him. Prew has sworn off boxing after blinding a sparring partner and refuses, and is given “the Treatment”, daily hazing meant to break him. First Sergeant Milt Warden, who runs the company, comes to respect him, and begins a dangerous affair with Holmes's wife, Karen. Prew falls in love with Lorene, a prostitute who plans to go home to Oregon and marry respectably; after a fight he is sent to the stockade, where he sees prisoners beaten, and on his release he kills the brutal guard Judson in a knife fight and hides with Lorene. When the Japanese attack Pearl Harbor on 7 December, Prew tries to rejoin his unit, runs from guards who stop him and is shot dead.",
        "1941 年，夏威夷斯科菲尔德兵营。职业军人、出色的号手、二等兵罗伯特·E. 李·普鲁伊特调到 G 连，连长达纳·霍姆斯是团里拳击队的教练，想让当年拳打得很好的普鲁伊特替他上场。普鲁伊特打拳时误伤一个陪练、弄瞎了对方的眼睛，从此发誓不再上拳台，便一口回绝，于是被施以“特殊待遇”，天天受折磨，要把他整垮。实际掌管连队的上士米尔特·沃登渐渐敬重他，自己则和霍姆斯的妻子卡伦开始了一段危险的私情。普鲁伊特爱上了妓女洛琳，她打算攒够钱回俄勒冈老家，体体面面地嫁人；一场斗殴后，他被关进禁闭营，亲眼看见犯人遭毒打，出来后在一场刀斗中杀了残暴的看守贾德森，躲到洛琳那里。12 月 7 日日军偷袭珍珠港，普鲁伊特想回连队，路上被卫兵拦下，他转身就跑，被开枪打死。",
        ["Schofield Barracks"], ["斯科菲尔德兵营"], W + "From_Here_to_Eternity_(novel)"),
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

HEAD = "// Hawaii (United States), hand-written content (tools/content/batches/add_hi1.py, 2026-12-05).\n"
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
