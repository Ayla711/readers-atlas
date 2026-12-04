"""12-04: Nepal (tools/selection/np.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No Nepali national list was found. Peter Matthiessen's The Snow Leopard qualifies on its
own evidence (National Book Award; thegreatestbooks.org 1,184; Goodreads about 22,000). Three more are taken as
recognised classics (the 12-02 rule): Maurice Herzog's Annapurna, Laxmi Prasad Devkota's Muna Madan and Parijat's
Blue Mimosa (Madan Puraskar 1965).
Places, with the reason for each:
- Shey Gompa: the Crystal Monastery, the goal of Matthiessen and Schaller's walk.
- Annapurna: the first eight-thousander climbed, in 1950.
- Kathmandu: Madan's home in Muna Madan and the setting of Blue Mimosa.
The map (data/np/geo.js) is Natural Earth admin-1: Nepal's 14 zones, abolished in 2015 when the seven provinces were
set up; Natural Earth has not redrawn them.
Usage: python3 -I tools/content/batches/add_np1.py <app_dir> tools/content/batches/coords/add_np1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "np", DATE)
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
    BK("snow-leopard", "The Snow Leopard", "雪豹", None, "Peter Matthiessen", "彼得·马修森", "1978", "en", False, ["Matthiessen", "George Schaller", "Dolpo", "Shey Gompa", "Crystal Mountain"]),
    BK("annapurna-herzog", "Annapurna", "安纳布尔纳峰", "Annapurna, premier 8000", "Maurice Herzog", "莫里斯·埃尔佐格", "1951", "fr", False, ["Annapurna: First Conquest of an 8000-meter Peak", "Herzog", "Lachenal", "Annapurna, premier 8000"]),
    BK("muna-madan", "Muna Madan", "穆纳与马丹", "मुनामदन", "Laxmi Prasad Devkota", "拉克斯米·普拉萨德·德夫科塔", "1936", "ne", False, ["मुनामदन", "Devkota", "Munamadan"]),
    BK("blue-mimosa", "Blue Mimosa", "合欢花", "शिरीषको फूल", "Parijat", "帕里贾特", "1964", "ne", False, ["Shirishko Phool", "Shirish Ko Phool", "The Blue Mimosa", "Sakambari", "Suyogbir"]),
]
OLD = []

places = [
    b.ORIG("np-shey-gompa", "Shey Gompa (the Crystal Monastery)", "雪寺（水晶寺）", *C("np-shey-gompa"),
        "Buddhist monastery at about 4,200 m in Upper Dolpo, in Nepal's far north-west near the Tibetan border, founded in the 11th century; its name means Crystal Monastery, and it stands below Crystal Mountain. In the autumn of 1973 Peter Matthiessen walked here with the field biologist George Schaller, who wanted to study the Himalayan blue sheep; Matthiessen also hoped to see the rarely seen snow leopard that hunts them. The Snow Leopard (1978) won the National Book Award; it is 1,184th on thegreatestbooks.org's list and has about 22,000 Goodreads ratings. The photo shows Shey Gompa above its valley. The pin is the monastery",
        "尼泊尔西北角、靠近西藏边境的上多尔波地区一座海拔约 4200 米的佛寺，建于 11 世纪；寺名意为“水晶寺”，坐落在水晶山下。1973 年秋天，彼得·马修森和野外生物学家乔治·夏勒一起徒步来到这里；夏勒要研究喜马拉雅岩羊，马修森还希望能见到捕食岩羊、难得一见的雪豹。《雪豹》（1978）获得美国国家图书奖；在 thegreatestbooks.org 排第 1184，Goodreads 上约有 2.2 万人评分。照片是山谷上方的雪寺。图钉标在寺院"),
    b.ORIG("np-annapurna", "Annapurna", "安纳布尔纳峰", *C("np-annapurna"),
        "Mountain of 8,091 m in the Annapurna range of north-central Nepal, the tenth-highest in the world and one of the most dangerous to climb. On 3 June 1950 Maurice Herzog and Louis Lachenal of the French expedition reached its summit, the first time anyone had climbed an eight-thousand-metre peak and come back. Herzog's account, Annapurna (1951), has sold more copies than any other mountaineering book and is counted a classic of the genre. It is 7,646th on thegreatestbooks.org's list with about 11,000 Goodreads ratings; Nepal has no national list, so it is taken as a recognised classic. The photo shows the Annapurna massif. The pin is the summit",
        "尼泊尔中北部安纳布尔纳山脉的主峰，海拔 8091 米，世界第十高峰，也是攀登最危险的山峰之一。1950 年 6 月 3 日，法国登山队的莫里斯·埃尔佐格和路易·拉什纳尔登上峰顶，这是人类第一次登上八千米高峰并活着下来。埃尔佐格的记述《安纳布尔纳峰》（1951）是销量最大的登山书，被视为这类书的经典。它在 thegreatestbooks.org 排第 7646，Goodreads 上约有 1.1 万人评分；尼泊尔没有本国名单，所以作为公认的经典破例收入。照片是安纳布尔纳山群。图钉标在峰顶"),
    b.ORIG("np-kathmandu", "Kathmandu", "加德满都", *C("np-kathmandu"),
        "Capital of Nepal, in the Kathmandu Valley. In Laxmi Prasad Devkota's Muna Madan (1936), the best-known poem in Nepali, Madan leaves his young wife Muna and his old mother here to trade in Lhasa. In Parijat's Blue Mimosa (Shirishko Phool, 1964), a Gurkha veteran drinks away the days in 1960s Kathmandu; it won the Madan Puraskar in 1965, the first time the prize went to a woman. Nepal has no national list, so both are taken as recognised classics. The photo shows a pagoda-roofed tower of the old royal palace on Durbar Square. The pin is the city",
        "尼泊尔首都，在加德满都谷地。在拉克斯米·普拉萨德·德夫科塔的《穆纳与马丹》（1936）——尼泊尔语里最有名的一首诗——中，马丹把年轻的妻子穆纳和年迈的母亲留在这里，去拉萨做买卖。在帕里贾特的《合欢花》（1964）里，一个廓尔喀老兵在 20 世纪 60 年代的加德满都借酒度日；这部小说获得 1965 年马丹奖，是第一次有女作家获奖。尼泊尔没有本国名单，所以两本书都作为公认的经典破例收入。照片是杜巴广场上旧王宫的一座宝塔顶楼阁。图钉标在城里"),
]

lines = [
    b.S("np-snow-1", "snow-leopard", "np-shey-gompa", "The book as a whole", "全书",
        "Some time after his wife Deborah has died of cancer, Matthiessen sets out in the autumn of 1973 with George Schaller, a string of porters and the Sherpas who guide them, on a long walk west and north across the Himalaya to the Tibetan plateau of Dolpo. Schaller wants to watch the blue sheep in their autumn rut; Matthiessen, a student of Zen, also hopes to glimpse the snow leopard, which only two Westerners have seen in twenty-five years, and to meet the lama of the Crystal Monastery. The journal follows them over high passes in early snow to Shey Gompa, where they settle for weeks among the blue sheep. They find the leopard's tracks and droppings but never see it, and Matthiessen comes to accept that not seeing it is part of what he came for. Throughout he returns to memories of Deborah, and to the Buddhist teaching that form is emptiness.",
        "妻子德博拉因癌症去世之后，马修森在 1973 年秋天和乔治·夏勒一起，带着一队挑夫和领路的夏尔巴人出发，向西再向北，徒步穿过喜马拉雅山，走上多尔波的西藏高原。夏勒要观察岩羊秋天的发情期；学禅的马修森还希望能看一眼雪豹——二十五年里只有两个西方人见过它——并拜见水晶寺的喇嘛。日记跟着他们在早雪中翻过一座座高山垭口，来到雪寺，在岩羊中间一住就是好几个星期。他们找到了雪豹的足迹和粪便，却始终没有见到它；马修森渐渐接受了，看不见它也是他此行的一部分。书中他一再回想德博拉，回想“色即是空”的佛教教诲。",
        ["Crystal Monastery"], ["水晶寺"], W + "The_Snow_Leopard_(book) ; " + W + "Shey_Gompa ; " + W + "Peter_Matthiessen"),
    b.S("np-annapurna-1", "annapurna-herzog", "np-annapurna", "The book as a whole", "全书",
        "In the spring of 1950 Nepal opens its borders and a French team led by Herzog, with Louis Lachenal, Lionel Terray and Gaston Rébuffat, sets out to climb Dhaulagiri or Annapurna, though their maps barely show where the mountains are. Weeks go into reconnaissance before they give up on Dhaulagiri and find a route up Annapurna's north face, racing the coming monsoon. On 3 June Herzog and Lachenal reach the summit without oxygen. On the way down Herzog loses his gloves; with Terray and Rébuffat they spend a night in a crevasse, are caught by an avalanche and stagger down snow-blind and badly frostbitten. The retreat through the monsoon rains, carried on porters' backs while the expedition doctor amputates fingers and toes, ends the book, with Herzog's words that there are other Annapurnas in the lives of men.",
        "1950 年春天，尼泊尔刚刚开放国门，埃尔佐格率领一支法国登山队，队员有路易·拉什纳尔、利奥内尔·泰雷和加斯东·雷比法，出发去攀登道拉吉里峰或安纳布尔纳峰，可他们的地图几乎标不出山在哪里。花了几个星期侦察之后，他们放弃了道拉吉里，在安纳布尔纳北壁找到一条路线，赶在季风到来之前抢攀。6 月 3 日，埃尔佐格和拉什纳尔不用氧气登顶。下山时埃尔佐格丢了手套；他们和泰雷、雷比法一起在冰裂缝里过了一夜，又遭遇雪崩，在雪盲和严重冻伤中跌跌撞撞地撤下来。全书以冒着季风雨的撤退作结：埃尔佐格被挑夫背着走，随队医生一路为他截去手指和脚趾。书末他写道，人的一生中还有别的安纳布尔纳。",
        ["Annapurna"], ["安纳布尔纳"], W + "Annapurna_(book) ; " + W + "1950_French_Annapurna_expedition ; " + W + "Maurice_Herzog"),
    b.S("np-muna-1", "muna-madan", "np-kathmandu", "The poem as a whole", "全诗",
        "Madan, a young Chhetri man of Kathmandu, newly married to Muna, decides to go to Lhasa to make his fortune, though Muna and his old mother beg him to stay. He means to be away only a few weeks but stays on to earn more, until he can no longer bear the Tibetan cold. On the way home he falls sick with jaundice, and his companion Ram goes back to Kathmandu and tells Muna that her husband is dead. But a Tibetan, a man a devout Hindu would have called untouchable, finds Madan and nurses him back to health, and Madan, touching his feet, says that a man is great not by caste but by his heart; the lines have become a Nepali proverb. When he at last reaches Kathmandu, his mother has died of old age and Muna of grief. Seeing that riches are worth nothing with no one to share them, he resolves to follow them, and dies.",
        "加德满都的年轻刹帝利男子马丹刚娶了穆纳，就决定去拉萨发财，尽管穆纳和年迈的母亲都求他留下。他本想只去几个星期，却为多挣些钱一再滞留，直到再也受不了西藏的寒冷。回家路上他得了黄疸病倒，同伴拉姆回到加德满都，告诉穆纳她的丈夫死了。可是一个藏人——在虔诚的印度教徒眼里是“不可接触”的人——发现了马丹，把他照料痊愈；马丹触碰他的脚，说人的伟大不在种姓而在心地，这几句诗后来成了尼泊尔的俗语。等他终于回到加德满都，母亲已经老死，穆纳也伤心而死。他明白了财富无人分享便一文不值，决意随她们而去，终于死去。",
        ["Kathmandu"], ["加德满都"], W + "Muna_Madan ; " + W + "Laxmi_Prasad_Devkota"),
    b.S("np-mimosa-1", "blue-mimosa", "np-kathmandu", "The novel as a whole", "全书",
        "Suyogbir Singh, a middle-aged Gurkha veteran who fought in Burma in the Second World War, spends his days in Kathmandu drinking with his friend Shivaraj. Through him he meets Shivaraj's three sisters: the gentle Mujura, whom he sees as the perfect wife; the youngest, Sanu; and Sakambari, called Bari, a fierce, independent young woman who refuses every expectation of how a woman should behave. Drawn to Bari and unsettled by her, he begins to look back on his life, and comes to see as crimes the things he did to women in the war that he had once excused. Over two years and the turning seasons of the mimosa tree, he decides that Bari must either accept him or punish him, and seizes and kisses her. She only looks at him and walks away into the house. Months later he learns that she has died.",
        "苏约格比尔·辛格是个中年廓尔喀老兵，二战时在缅甸打过仗，如今在加德满都整天和朋友希瓦拉杰喝酒。经由希瓦拉杰，他认识了希瓦拉杰的三个妹妹：温顺的穆朱拉，他觉得是最理想的妻子；最小的萨努；还有萨坎巴丽，人称巴丽，一个倔强独立、不肯按别人对女人的期望行事的年轻女子。他被巴丽吸引，又被她搅得心神不宁，开始回头审视自己的一生，终于把战争中他对女人做过、曾经替自己开脱的那些事看作罪行。两年里，随着合欢树的四季变化，他认定巴丽要么接受他，要么惩罚他，于是抓住她吻了她。她只是看了他一眼，转身走进屋里。几个月后，他得知她死了。",
        ["Kathmandu"], ["加德满都"], W + "Shirishko_Phool ; https://sikkimproject.org/what-hope-is-there-in-life/ ; https://elibrary.tucl.edu.np/bitstream/123456789/16212/2/Chapter.pdf"),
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

HEAD = "// Nepal, hand-written content (tools/content/batches/add_np1.py, 2026-12-04).\n"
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
