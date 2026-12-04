"""12-04: Malaysia (tools/selection/my.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Malaysian national list was found and no book set here has two lines of evidence, so
the three books are taken as recognised classics (the 12-02 rule): the Hikayat Hang Tuah, the Malay epic of the
Malacca Sultanate, and Tan Twan Eng's The Garden of Evening Mists (Man Asian Literary Prize; Goodreads about 32,000)
and The Gift of Rain (Booker longlist; about 20,000).
Places, with the reason for each:
- Malacca: the court of the sultans in the Hikayat Hang Tuah.
- Cameron Highlands: Aritomo's garden Yugiri (fictional); the pin is Tanah Rata.
- George Town, Penang: the Huttons' Penang in The Gift of Rain.
The map (data/my/geo.js) is Natural Earth admin-1: the 13 states and the federal territories of Kuala Lumpur,
Putrajaya and Labuan.
Usage: python3 -I tools/content/batches/add_my1.py <app_dir> tools/content/batches/coords/add_my1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "my", DATE)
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
    BK("hikayat-hang-tuah", "The Epic of Hang Tuah", "杭·杜阿传奇", "Hikayat Hang Tuah", "Anonymous", "佚名", "17th-18th century", "ms", True, ["Hikayat Hang Tuah", "Hang Tuah", "Hang Jebat", "Malacca", "Melaka"]),
    BK("garden-of-evening-mists", "The Garden of Evening Mists", "夕雾花园", None, "Tan Twan Eng", "陈团英", "2011", "en", False, ["Yugiri", "Teoh Yun Ling", "Aritomo", "Cameron Highlands"]),
    BK("gift-of-rain", "The Gift of Rain", "雨之赐", None, "Tan Twan Eng", "陈团英", "2007", "en", False, ["Philip Hutton", "Hayato Endo", "Penang"]),
]
OLD = []

places = [
    b.ORIG("my-malacca", "Malacca", "马六甲", *C("my-malacca"),
        "Port city on the Strait of Malacca, seat of the Malacca Sultanate, the great Malay trading kingdom of the 15th century, until the Portuguese took it in 1511. The Hikayat Hang Tuah, compiled by several unknown authors from the 17th to the early 18th century, tells of the warrior Hang Tuah and his four companions at the sultan's court here; it was first printed in Singapore in 1908 and entered UNESCO's Memory of the World register in 2001. Malaysia has no national list, so it is taken as a recognised classic. The photo shows the Malacca River. The pin is the city",
        "马六甲海峡边的港口城市，15 世纪伟大的马来贸易王国马六甲苏丹国的都城，1511 年被葡萄牙人攻占。《杭·杜阿传奇》由几位不知名的作者在 17 世纪到 18 世纪初陆续编写而成，讲述武士杭·杜阿和他的四个伙伴在这里的苏丹宫廷中的故事；它 1908 年在新加坡首次印行，2001 年列入联合国教科文组织《世界记忆名录》。马来西亚没有本国名单，所以作为公认的经典破例收入。照片是马六甲河。图钉标在城里"),
    b.ORIG("my-cameron-highlands", "Cameron Highlands", "金马伦高原", *C("my-cameron-highlands"),
        "Hill district in the Main Range of Pahang, cool enough for the tea estates the British planted here. In Tan Twan Eng's The Garden of Evening Mists (2011), Teoh Yun Ling, a survivor of a Japanese prison camp, comes here in the early 1950s, during the Malayan Emergency, to apprentice herself to Aritomo, once the Japanese emperor's gardener, in his garden Yugiri; the garden is fictional. The novel won the Man Asian Literary Prize and the Walter Scott Prize and has about 32,000 Goodreads ratings; Malaysia has no national list, so it is taken as a recognised classic. The photo shows the tea plantations. The pin is Tanah Rata, the main town",
        "彭亨州蒂迪旺沙山脉中的高原县，气候凉爽，英国人在这里开辟了茶园。在陈团英的《夕雾花园》（2011）里，从日本战俘营里活下来的张云林在 20 世纪 50 年代初的马来亚紧急状态时期来到这里，拜曾为日本天皇造园的有朋为师，在他的花园“夕雾”里做学徒；这座花园是虚构的。这部小说获得曼亚洲文学奖和沃尔特·司各特历史小说奖，Goodreads 上约有 3.2 万人评分；马来西亚没有本国名单，所以作为公认的经典破例收入。照片是这里的茶园。图钉标在高原上的主镇丹那拉打"),
    b.ORIG("my-george-town", "George Town, Penang", "槟城乔治市", *C("my-george-town"),
        "Capital of Penang, founded by the British East India Company in 1786; its old town of shophouses, clan houses and temples is a UNESCO World Heritage Site. Tan Twan Eng's first novel, The Gift of Rain (2007), is set on Penang before and during the Japanese occupation, around the half-English, half-Chinese son of a trading family and the Japanese diplomat who teaches him aikido. It was longlisted for the Booker Prize and has about 20,000 Goodreads ratings; Malaysia has no national list, so it is taken as a recognised classic. The photo shows shophouses in George Town. The pin is the city",
        "槟城州首府，1786 年由英国东印度公司建立；城中由店屋、宗祠和庙宇组成的老城区是联合国教科文组织世界遗产。陈团英的第一部小说《雨之赐》（2007）以日据之前和日据时期的槟城为背景，写一个商人家庭里中英混血的小儿子，和教他合气道的日本外交官。它入围了布克奖长名单，Goodreads 上约有 2 万人评分；马来西亚没有本国名单，所以作为公认的经典破例收入。照片是乔治市的店屋。图钉标在城里"),
]

lines = [
    b.S("my-tuah-1", "hikayat-hang-tuah", "my-malacca", "The epic as a whole", "全书",
        "Hang Tuah and his four sworn companions, Hang Jebat, Hang Kasturi, Hang Lekir and Hang Lekiu, rise from humble beginnings to become the most famous warriors of the Malacca Sultanate, serving their sultan in war and on embassies abroad. Then jealous rivals at court accuse Hang Tuah of an affair with one of the king's women, and the sultan orders his death without asking for proof. The Bendahara, the chief minister told to carry out the sentence, secretly hides him instead. Hang Jebat, outraged at the injustice to his friend, rises against the sultan and takes over the palace, and no one can dislodge him. When the sultan regrets the sentence, the Bendahara reveals that Hang Tuah is alive; Hang Tuah is pardoned and called back, and after seven days of fighting he kills Jebat, choosing loyalty to his king over loyalty to his friend.",
        "杭·杜阿和他结拜的四个伙伴——杭·惹拔、杭·卡斯图里、杭·勒基尔和杭·勒基乌——出身寒微，后来成了马六甲苏丹国最有名的武士，为苏丹征战，出使外国。后来宫中嫉妒他们的对手诬告杭·杜阿和国王的一名侍女私通，苏丹不问证据就下令处死他。奉命行刑的首相盘陀诃罗暗中把他藏了起来。杭·惹拔为朋友受冤愤愤不平，起兵反抗苏丹，占了王宫，谁也赶不走他。苏丹后悔自己的判决时，首相说出杭·杜阿还活着；杭·杜阿被赦免召回，激战七天后杀死了惹拔——他选择了忠于君王，而不是忠于朋友。",
        ["Malacca"], ["马六甲"], W + "Hikayat_Hang_Tuah ; " + W + "Hang_Tuah"),
    b.S("my-garden-1", "garden-of-evening-mists", "my-cameron-highlands", "The novel as a whole", "全书",
        "In the late 1980s Teoh Yun Ling, newly retired from the Supreme Court and beginning to lose her words to aphasia, returns to Yugiri, the Japanese garden in the Cameron Highlands where she spent some months more than thirty years before. During the war she and her elder sister Yun Hong were held in a Japanese camp, and only Yun Ling came out alive. Afterwards, while she worked on war crimes trials, she came up to the highlands to ask Nakamura Aritomo, once the emperor's gardener, to design a garden in her sister's memory; he refused, but took her on as his apprentice while communist guerrillas fought the British in the jungle around them. She learned to look at land, water and stone, and he tattooed a design across her back. Then Aritomo walked into the mountains and was never seen again. Now, with a Japanese scholar who is writing about him, she sets down her memories before they are gone.",
        "20 世纪 80 年代末，刚从最高法院退休、因失语症渐渐说不出话来的张云林，回到金马伦高原上的日本庭园“夕雾”——三十多年前她在这里待过几个月。战争期间，她和姐姐张云红被关在日本人的营地里，只有云林活了下来。战后她参与审理战争罪行案件，其间上山请曾为日本天皇造园的中村有朋为姐姐设计一座纪念花园；他拒绝了，却收她做学徒，而周围的丛林里，共产党游击队正和英国人作战。她学会了观看土地、水和石头，有朋还在她背上刺了一幅纹身。后来有朋走进山里，从此再没人见过他。如今，她和一位研究有朋的日本学者一起，趁记忆还没消失，把往事写下来。",
        ["Cameron Highlands"], ["金马伦高原"], W + "The_Garden_of_Evening_Mists ; " + W + "Tan_Twan_Eng"),
    b.S("my-rain-1", "gift-of-rain", "my-george-town", "The novel as a whole", "全书",
        "Philip Hutton, the youngest son of the English head of a Penang trading house by his Chinese second wife, grows up feeling he belongs to neither side of his family. Shortly before the war he meets Hayato Endo, a Japanese diplomat who has come to live on Penang, and becomes his pupil in aikido. When the Japanese invade, Philip works for them, hoping to protect his family, while secretly passing intelligence to the guerrillas of Force 136, among them his best friend Kon; his half-sister Isabel helps the resistance too. When his double game is found out, his father takes his place before a firing squad. At the war's end Endo asks Philip to spare him the war crimes trials and help him take his own life. Decades later the old Philip tells the story to Michiko, a Japanese widow who loved Endo.",
        "菲利普·哈顿是槟城一家英国商行老板和中国续弦妻子生的小儿子，从小觉得自己哪边都不属于。战前不久，他认识了来槟城居住的日本外交官远藤隼人，拜他为师学合气道。日军入侵后，菲利普为日本人做事，想以此保护家人，同时暗中把情报传给 136 部队的游击队员，其中有他最好的朋友阿昆；他同父异母的姐姐伊莎贝尔也在帮抵抗组织。他的两面行动败露后，父亲替他走上了刑场。战争结束时，远藤请菲利普让他免受战犯审判，帮他了结自己的生命。几十年后，年老的菲利普把这段往事讲给爱过远藤的日本寡妇美智子听。",
        ["Penang"], ["槟城"], W + "The_Gift_of_Rain ; " + W + "Tan_Twan_Eng"),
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

HEAD = "// Malaysia, hand-written content (tools/content/batches/add_my1.py, 2026-12-04).\n"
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
