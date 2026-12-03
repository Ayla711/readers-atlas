"""12-02: Jamaica (tools/selection/jm.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). Jamaica has a national list: the National Library of Jamaica's 2005 public poll
"My favourite Jamaican fiction" (top ten and next ten, each in alphabetical order). Its top ten qualify outright; of them
The Duppy has no real place in the book and Waiting in Vain is mostly set in New York and London, so eight go in.
A Brief History of Seven Killings (Booker Prize, thegreatestbooks) and Wide Sargasso Sea (thegreatestbooks, Goodreads)
qualify on two kinds of evidence. All given as scene notes. Places, with the reason for each:
- 56 Hope Road, Kingston: the house where the attack at the heart of Seven Killings took place.
- Kingston: The Harder They Come and Hurricane.
- Papine: Sprat Morrison's neighbourhood (no coordinates of its own; pinned at the UTech campus in Papine).
- Moneague: The Lunatic.  - Brown's Town: a stop on the orphans' journey in Escape to Last Man Peak.
- Kendal, Hanover: the village of Palmer's three books (no coordinates; pinned at the parish).
- Spanish Town: Wide Sargasso Sea, Part One.
The map (data/jm/geo.js) is Natural Earth admin-1, which matches Jamaica's outline in the China view.
Usage: python3 -I tools/content/batches/add_jm1.py <app_dir> tools/content/batches/coords/add_jm1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "jm", DATE)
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
    BK("a-brief-history-of-seven-killings", "A Brief History of Seven Killings", "七杀简史", None, "Marlon James", "马龙·詹姆斯", "2014", "en", False, ["the Singer", "Josey Wales", "Papa-Lo"]),
    BK("the-harder-they-come", "The Harder They Come", "来得越凶", None, "Michael Thelwell", "迈克尔·塞尔韦尔", "1980", "en", False, ["Rhygin", "Ivan"]),
    BK("hurricane-salkey", "Hurricane", "飓风", None, "Andrew Salkey", "安德鲁·索尔基", "1964", "en", False, ["Joe Brown"]),
    BK("sprat-morrison", "Sprat Morrison", "斯普拉特·莫里森", None, "Jean D'Costa", "琼·德科斯塔", "1972", "en", False, ["Sprat"]),
    BK("the-lunatic-winkler", "The Lunatic", "疯子", None, "Anthony C. Winkler", "安东尼·温克勒", "1987", "en", False, ["Aloysius"]),
    BK("escape-to-last-man-peak", "Escape to Last Man Peak", "逃往最后一人峰", None, "Jean D'Costa", "琼·德科斯塔", "1975", "en", False, ["Nellie Atkins", "Wuss Wuss"]),
    BK("the-cloud-with-the-silver-lining", "The Cloud with the Silver Lining", "乌云镶银边", None, "C. Everard Palmer", "C. 埃弗拉德·帕尔默", "1966", "en", False, ["Milton and Timmy"]),
    BK("a-cow-called-boy", "A Cow Called Boy", "一头叫“小子”的牛", None, "C. Everard Palmer", "C. 埃弗拉德·帕尔默", "1972", "en", False, ["Josh Mahon"]),
    BK("my-father-sun-sun-johnson", "My Father, Sun-Sun Johnson", "我的父亲“太阳”约翰逊", None, "C. Everard Palmer", "C. 埃弗拉德·帕尔默", "1974", "en", False, ["Sun-Sun Johnson", "Rami"]),
    BK("wide-sargasso-sea", "Wide Sargasso Sea", "藻海无边", None, "Jean Rhys", "琼·里斯", "1966", "en", False, ["Antoinette", "Coulibri"]),
]
OLD = []

places = [
    b.ORIG("jm-hope-road", "56 Hope Road, Kingston: the Singer's house", "金斯敦希望路 56 号：“歌手”的家", *C("jm-hope-road"),
        "The house on Hope Road in Kingston where Bob Marley lived, now the Bob Marley Museum. Gunmen burst in on 3 December 1976, two days before the free Smile Jamaica concert, and wounded Marley, his wife Rita and his manager. Marlon James's A Brief History of Seven Killings, which won the Booker Prize in 2015, is built around that attack; Marley is never named in it and is only ever 'the Singer'. The photo shows the house. The pin is the museum",
        "金斯敦希望路上鲍勃·马利住过的房子，如今是鲍勃·马利博物馆。1976 年 12 月 3 日，免费演唱会“微笑牙买加”开唱前两天，一伙枪手闯进来，打伤了马利、他的妻子丽塔和他的经纪人。马龙·詹姆斯获 2015 年布克奖的《七杀简史》就围绕这次袭击展开；书里从不点马利的名字，只叫他“歌手”。照片是这座房子。图钉标在博物馆"),
    b.ORIG("jm-kingston", "Kingston", "金斯敦", *C("jm-kingston"),
        "Capital and chief port of Jamaica. In Michael Thelwell's The Harder They Come (1980), written after Perry Henzell's 1972 film, the country boy Ivan comes to Kingston to be a singer and turns into the outlaw Rhygin. In Andrew Salkey's children's novel Hurricane (1964), thirteen-year-old Joe Brown and his family sit out a hurricane in their Kingston home. The photo shows a painted shopfront in downtown Kingston. The pin is the city",
        "牙买加的首都和主要港口。迈克尔·塞尔韦尔根据佩里·亨泽尔 1972 年的同名电影写成的《来得越凶》（1980）里，乡下少年伊万来金斯敦想当歌手，最后成了亡命徒“赖金”。安德鲁·索尔基的儿童小说《飓风》（1964）里，13 岁的乔·布朗一家在金斯敦的家里熬过一场飓风。照片是金斯敦市中心一栋刷得五颜六色的店面。图钉标在城里"),
    b.ORIG("jm-papine", "Papine, St Andrew: Sprat Morrison's neighbourhood", "圣安德鲁区帕平：斯普拉特·莫里森住的地方", *C("jm-papine"),
        "Suburb in the hills on the north-eastern edge of Kingston. Jean D'Costa's Sprat Morrison (1972), the adventures of a small boy growing up here, has been read in the first year of Jamaican high schools since it came out. Papine has no coordinates of its own in Wikipedia, so the pin is the University of Technology's campus in Papine. The photo shows the first slopes of the Blue Mountains just north of Kingston",
        "金斯敦东北边缘山里的郊区。琼·德科斯塔的《斯普拉特·莫里森》（1972）写一个在这里长大的小男孩的种种经历，出版以来一直是牙买加中学一年级的读物。帕平在维基百科里没有自己的坐标，所以图钉标在牙买加理工大学的帕平校区。照片是金斯敦北边蓝山山脉起头的山坡"),
    b.ORIG("jm-moneague", "Moneague, St Ann: Aloysius's village", "圣安娜区莫尼格：阿洛伊修斯的村子", *C("jm-moneague"),
        "Small town in the hills of St Ann. Anthony C. Winkler's comic novel The Lunatic (1987) is set in a village near Moneague in the 1970s, where Aloysius, the village madman, lives in the bush and talks with the trees and bushes; it was filmed in 1991. The photo shows fishing boats on the White River at Ocho Rios, on the St Ann coast north of Moneague. The pin is the town",
        "圣安娜区山里的小镇。安东尼·温克勒的喜剧小说《疯子》（1987）发生在 20 世纪 70 年代莫尼格附近的一个村子：村里的疯子阿洛伊修斯住在灌木丛里，跟树和灌木说话。小说 1991 年拍成了电影。照片是莫尼格北边、圣安娜海岸奥乔里奥斯白河上的渔船。图钉标在镇上"),
    b.ORIG("jm-browns-town", "Brown's Town, St Ann", "圣安娜区布朗斯敦", *C("jm-browns-town"),
        "Market town in the hills of St Ann. In Jean D'Costa's Escape to Last Man Peak (1975), ten orphans crossing the island during an epidemic are taken in at Brown's Town by Isaiah, a Rastafarian, and his neighbours the Jarretts, who feed them and send them on with food, water and two calves as a Christmas gift. The photo shows Brown's Town market. The pin is the town",
        "圣安娜区山里的集镇。琼·德科斯塔的《逃往最后一人峰》（1975）里，十个孤儿在一场瘟疫中横穿全岛，在布朗斯敦被拉斯塔法里信徒以赛亚和他的邻居贾雷特夫妇收留；他们款待孩子们一天，送他们上路时给了食物、水和两头小牛，算是圣诞礼物。照片是布朗斯敦的集市。图钉标在镇上"),
    b.ORIG("jm-kendal", "Kendal, Hanover: C. Everard Palmer's village", "汉诺威区肯德尔：帕尔默的村子", *C("jm-kendal"),
        "C. Everard Palmer was born in 1930 in Kendal, a village in Hanover in the far north-west of Jamaica, went to the village school and later wrote children's books set there, among them A Cow Called Boy (1972), My Father, Sun-Sun Johnson (1974) and The Cloud with the Silver Lining (1966), all three in the top ten of the National Library of Jamaica's 2005 poll of favourite Jamaican fiction. Kendal has no coordinates in Wikipedia, so the pin is the parish of Hanover. The photo shows woodland in Hanover",
        "C. 埃弗拉德·帕尔默 1930 年生在牙买加西北角汉诺威区的肯德尔村，在村里上的小学，后来写了好几本以这里为背景的儿童小说，其中《一头叫“小子”的牛》（1972）、《我的父亲“太阳”约翰逊》（1974）和《乌云镶银边》（1966）都进了牙买加国家图书馆 2005 年“我最喜爱的牙买加小说”投票的前十名。肯德尔在维基百科里没有坐标，所以图钉标在汉诺威区。照片是汉诺威的林子"),
    b.ORIG("jm-spanish-town", "Spanish Town", "西班牙镇", *C("jm-spanish-town"),
        "Old capital of Jamaica, west of Kingston. In Jean Rhys's Wide Sargasso Sea (1966), her answer to Jane Eyre, the girl Antoinette Cosway grows up on the ruined Coulibri estate near Spanish Town; after the house is burnt she lives with her Aunt Cora in the town and goes to a convent school there, and her mother marries Mr Mason in Spanish Town. The photo shows the town's main square in a print from James Hakewill's Picturesque Tour of the Island of Jamaica (1825). The pin is the town",
        "牙买加的旧都，在金斯敦西边。琼·里斯的《藻海无边》（1966）是对《简·爱》的回应：女孩安托瓦妮特·科斯韦在西班牙镇附近破败的库利布里庄园长大；庄园的房子被烧后，她住到镇上科拉姨妈家，在镇上的修道院学校读书；她母亲也是在西班牙镇嫁给了梅森先生。照片是詹姆斯·哈克威尔《牙买加岛风景之旅》（1825）里镇中心广场的版画。图钉标在镇上"),
]

lines = [
    b.S("jm-sk-1", "a-brief-history-of-seven-killings", "jm-hope-road", "The novel as a whole", "全书",
        "The book circles the night in December 1976 when gunmen attacked the Singer's house on Hope Road, and follows the men who did it, the ghetto bosses Papa-Lo and Josey Wales, a CIA man, an American journalist and a woman who once slept with the Singer, from Kingston in the 1970s to New York in the 1980s and 1990s, in dozens of voices and much Jamaican patois.",
        "全书围着 1976 年 12 月那一夜打转：枪手闯进希望路上“歌手”的家。小说跟着动手的人、贫民窟老大帕帕-洛和乔西·威尔斯、一个中情局特工、一个美国记者和一个曾和“歌手”有过一夜的女人，从 70 年代的金斯敦一路写到八九十年代的纽约，用了几十个声音和大量牙买加土话。",
        ["Hope Road"], ["希望路"], W + "A_Brief_History_of_Seven_Killings"),
    b.S("jm-hc-1", "the-harder-they-come", "jm-kingston", "The novel as a whole", "全书",
        "It is 1950. Ivan, sixteen, grows up with his grandmother in the hills, and after her funeral he takes the bus to Kingston, sure he can be a singer. The city chews him up; he records a song, is paid next to nothing for it, falls in with the ganja trade and becomes Rhygin, the gunman of his own fantasies. The story goes back to the legend of a real Kingston outlaw of the late 1940s.",
        "1950 年，16 岁的伊万在山里跟着外婆长大；外婆下葬后，他坐上去金斯敦的巴士，认定自己能当歌手。这座城把他嚼碎了：他录了一首歌，却只拿到一点小钱，卷进大麻生意，成了他自己幻想里的枪手“赖金”。这个故事来自 40 年代末金斯敦一个真实亡命徒的传说。",
        ["Kingston"], ["金斯敦"], "https://www.caribbean-beat.com/issue-45/saga-of-a-rude-boy ; " + W + "The_Harder_They_Come"),
    b.S("jm-hu-1", "hurricane-salkey", "jm-kingston", "The novel as a whole", "全书",
        "Thirteen-year-old Joe Brown and his nine-year-old sister Mary meet their first hurricane in Kingston with excitement and curiosity that slowly turn to fear, as the family shuts itself in and waits for the eye of the storm to pass over the house.",
        "13 岁的乔·布朗和 9 岁的妹妹玛丽在金斯敦第一次遇上飓风，起初兴奋又好奇，慢慢变成了害怕；一家人关紧门窗，等风眼从房子上空过去。",
        ["Kingston"], ["金斯敦"], "https://openlibrary.org/books/OL19643963M/Hurricane"),
    b.S("jm-sm-1", "sprat-morrison", "jm-papine", "The book as a whole", "全书",
        "A string of episodes from the boyhood of Sprat, a lively small boy in Papine in the hills above Kingston: his escapades, his heroics, his failures and successes at home and at school.",
        "一连串小故事，写金斯敦上方山里的帕平一个活泼的小男孩斯普拉特：他的胡闹、他的英勇、他在家里和学校的失败与成功。",
        ["Papine"], ["帕平"], W + "Sprat_Morrison"),
    b.S("jm-lu-1", "the-lunatic-winkler", "jm-moneague", "The novel as a whole", "全书",
        "Aloysius, the village madman, does odd jobs and lives in the bush with only the trees and bushes, who talk back, for company, until a German photographer, Inga, comes to the island to photograph its plants and animals, takes up with him and drags him into a run of wild escapades, to the horror of the trees and the disapproval of the village.",
        "村里的疯子阿洛伊修斯打打零工，住在灌木丛里，只有会回嘴的树和灌木陪他说话；直到一个来岛上拍花草动物的德国女摄影师英加看上了他，把他拖进一连串荒唐事，树木吓坏了，村里人也看不下去。",
        ["Aloysius"], ["阿洛伊修斯"], "https://www.akashicbooks.com/catalog/the-lunatic/ ; https://www.librarything.com/work/925272"),
    b.S("jm-el-1", "escape-to-last-man-peak", "jm-browns-town", "The novel as a whole", "全书",
        "An epidemic has thrown Jamaica into chaos. When the matron of the Sunrise Home dies, eleven-year-old Nellie Atkins and nine other orphans, afraid of being sent to a labour camp, set out on foot for Last Man Peak on the other side of the island, where the shy albino boy Wuss Wuss owns a house and land left by his grandfather. They reach it on Christmas Eve.",
        "一场瘟疫让牙买加陷入混乱。日出孤儿院的院长死了，11 岁的内莉·阿特金斯和另外九个孤儿怕被送进劳动营，步行出发，去岛另一头的最后一人峰：害羞的白化病男孩“武斯武斯”在那里有外公留下的房子和地。他们在圣诞夜走到了。",
        ["Last Man Peak"], ["最后一人峰"], W + "Escape_to_Last_Man_Peak"),
    b.S("jm-cl-1", "the-cloud-with-the-silver-lining", "jm-kendal", "The book as a whole", "全书",
        "When their grandfather loses a leg in an accident, two boys, Milton and Timmy, keep his smallholding going, tending the goats and hens and selling the produce, and work to earn the money for a buggy so that he can get to church again.",
        "祖父出事故丢了一条腿，两个男孩米尔顿和蒂米替他把小农场撑下去：放羊、喂鸡、卖收成，还拼命攒钱买一辆轻便马车，好让祖父能再去教堂。",
        ["Milton and Timmy"], ["米尔顿和蒂米"], "https://search.worldcat.org/title/606499943 ; https://www.kirkusreviews.com/book-reviews/c-everard-palmer/big-doc-bitteroot/"),
    b.S("jm-cb-1", "a-cow-called-boy", "jm-kendal", "The book as a whole", "全书",
        "On the first day of the school year in Kendal, Josh's hand-reared bull-calf, Boy, follows him into the classroom. The headmaster complains, Josh's mother has the calf sold to the local storekeeper, and Josh organises his classmates in a demonstration and then a hunger strike until the village comes round and Boy is sold back to him.",
        "肯德尔新学年的第一天，乔希亲手养大的小公牛“小子”跟着他进了教室。校长告了状，乔希的妈妈把小牛卖给了村里的店主；乔希组织同学先示威、再绝食，直到村里人都站到他这边，“小子”又被卖回给他。",
        ["Kendal"], ["肯德尔"], "https://www.kirkusreviews.com/book-reviews/a/c-everard-palmer-2/a-cow-called-boy"),
    b.S("jm-ss-1", "my-father-sun-sun-johnson", "jm-kendal", "The book as a whole", "全书",
        "Told by his eldest son Rami: the open-hearted Sun-Sun Johnson loses his money, his house Robin Hill and his wife to his business rival Jake, and only Rami stays by him while he rebuilds his life. In the end Sun-Sun dies saving Jake from a fire at the very house Jake took from him.",
        "由长子拉米讲述：心肠太好的“太阳”约翰逊把钱财、他的房子罗宾山和妻子都输给了生意对头杰克，只有拉米留在他身边，看他重新过日子。最后，“太阳”死在罗宾山的一场大火里，为的是救出杰克，而那座房子正是杰克从他手里夺走的。",
        ["Rami"], ["拉米"], "https://tvtropes.org/pmwiki/pmwiki.php/Literature/TheRamiJohnsonTrilogy ; https://search.worldcat.org/title/31372323"),
    b.S("jm-ws-1", "wide-sargasso-sea", "jm-spanish-town", "Part One", "第一部",
        "Antoinette tells of her childhood in the years after emancipation on Coulibri, her dead father's run-down estate near Spanish Town. Her mother marries the Englishman Mr Mason in Spanish Town; freed slaves burn the house at Coulibri, and her little brother dies. Antoinette goes to live with Aunt Cora in Spanish Town and to the convent school there, until her stepfather comes to talk of her marriage.",
        "安托瓦妮特讲她废奴之后的童年：她住在西班牙镇附近、亡父留下的破败庄园库利布里。母亲在西班牙镇嫁给了英国人梅森先生；获得自由的奴隶放火烧了库利布里的房子，她的小弟弟死了。安托瓦妮特住到西班牙镇的科拉姨妈家，进了镇上的修道院学校，直到继父来跟她谈婚事。",
        ["Spanish Town"], ["西班牙镇"], W + "Wide_Sargasso_Sea ; https://www.litcharts.com/lit/wide-sargasso-sea/literary-devices/setting"),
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

HEAD = "// Jamaica, hand-written content (tools/content/batches/add_jm1.py, 2026-12-02).\n"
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
