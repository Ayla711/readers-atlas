"""12-04: Oman (tools/selection/om.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Omani national list was found. Jokha Alharthi's Celestial Bodies (2010) qualifies on
two lines of evidence (Man Booker International Prize 2019; over 18,000 Goodreads ratings). Wilfred Thesiger's travel
book Arabian Sands (1959; second among books set in Oman on thegreatestbooks.org) is taken as a recognised classic (the
12-02 rule) and James Rollins's Sandstorm (2004) under the 12-04 rule.
Places, with the reason for each:
- Muscat: the capital of Celestial Bodies; its village, al-Awafi, is invented, so the pin is in Muscat (in the book).
- Salalah: where Thesiger's first crossing of the Empty Quarter starts and ends (travel book).
- Shisr: the site linked with Ubar, the lost city Sandstorm is about (in the book).
The map (data/om/geo.js) is Natural Earth admin-1: eleven governorates.
Usage: python3 -I tools/content/batches/add_om1.py <app_dir> tools/content/batches/coords/add_om1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "om", DATE)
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


def with_orig(d, orig):
    out = {}
    for k, v in d.items():
        out[k] = v
        if k == "author_zh": out["author_orig"] = orig
    return out

books = [
    with_orig(BK("celestial-bodies", "Celestial Bodies", "天体", "سيدات القمر", "Jokha Alharthi", "乔哈·阿尔哈西", "2010", "ar", False, ["Sayyidat al-Qamar", "Ladies of the Moon", "al-Awafi"]), "جوخة الحارثي"),
    BK("arabian-sands", "Arabian Sands", "阿拉伯沙地", None, "Wilfred Thesiger", "威尔弗雷德·塞西杰", "1959", "en", False, ["Empty Quarter", "Rub' al Khali"]),
    BK("sandstorm-rollins", "Sandstorm", "沙暴", None, "James Rollins", "詹姆斯·罗林斯", "2004", "en", False, ["Sigma Force", "Ubar"]),
]
OLD = []

places = [
    b.ORIG("om-muscat", "Muscat", "马斯喀特", *C("om-muscat"),
        "Capital of Oman, on the Gulf of Oman, its old harbour and the merchant quarter of Muttrah set between bare mountains and the sea. Jokha Alharthi, who teaches Arabic at Sultan Qaboos University in Muscat, set her novel Celestial Bodies (2010) mainly in al-Awafi, a village she invented just outside the capital, and in Muscat, where Abdallah, the merchant's son who marries Mayya, does business and where the family later moves. In Marilyn Booth's translation it won the Man Booker International Prize in 2019, the first novel written in Arabic to do so, and it has more than 18,000 ratings on Goodreads; with these two lines of evidence it qualifies. Because al-Awafi is not a real place, the pin is in Muscat. The photo shows the Muttrah Corniche. The pin is the city",
        "阿曼的首都，临阿曼湾，老港和穆特拉商业区夹在光秃的群山和大海之间。在马斯喀特苏丹卡布斯大学教阿拉伯语的乔哈·阿尔哈西，把她的小说《天体》（2010）主要放在首都郊外一个她虚构的村子阿瓦菲，也放在马斯喀特——娶了玛雅的富商之子阿卜杜拉在这里做生意，一家人后来也搬到了这里。小说由玛丽琳·布思译成英文，2019 年获曼布克国际奖，是第一部获此奖的阿拉伯语小说，在 Goodreads 上有一万八千多人评分；凭这两项证据够格入选。阿瓦菲不是真实的地方，所以图钉放在马斯喀特。照片是穆特拉滨海大道。图钉标在城里"),
    b.ORIG("om-salalah", "Salalah", "塞拉莱", *C("om-salalah"),
        "Capital of Dhofar on Oman's southern coast, below the Qara mountains, which the summer monsoon, the khareef, turns green. Wilfred Thesiger first came here in 1945 for the Middle East Anti-Locust Unit, and in October 1946 set out from Salalah with Rashid and Bait Kathir Bedouin on his first crossing of the Empty Quarter, coming back to Salalah in February 1947. Arabian Sands (1959), his account of his travels in and around the Empty Quarter from 1945 to 1950, ranks second among books set in Oman on thegreatestbooks.org (5,265th overall). Oman has no national list, so the travel book is taken as a recognised classic. The photo shows the beach at Salalah at sunset. The pin is the city",
        "阿曼南部海岸佐法尔省的首府，背靠盖拉山，夏季季风（“哈里夫”）一来，山就绿了。威尔弗雷德·塞西杰 1945 年为中东灭蝗组织第一次来到这里；1946 年 10 月，他和拉希德部落、拜特卡锡尔部落的贝都因人从塞拉莱出发，第一次穿越鲁卜哈利沙漠（“空白之地”），1947 年 2 月回到塞拉莱。《阿拉伯沙地》（1959）记述他 1945 至 1950 年在空白之地内外的旅行，thegreatestbooks.org 把它排在以阿曼为背景的书的第二位（总榜第 5265）。阿曼没有本国名单，所以这部游记作为公认的经典破例收入。照片是日落时的塞拉莱海滩。图钉标在城里"),
    b.ORIG("om-shisr", "Shisr (Ubar), Dhofar", "佐法尔的希斯尔（乌巴尔）", *C("om-shisr"),
        "Archaeological site beside the village of Shisr in Dhofar, on the edge of the sands: an inland trading post and former oasis, part of the UNESCO World Heritage Site Land of Frankincense since 2000. Some have identified it with Ubar, the lost city of Arabian legend, though not all scholars accept this; the site may have inspired the legend when its spring dried up and it was abandoned. Thesiger met his Rashid companions at the well of Shisr in 1946. James Rollins's thriller Sandstorm (2004), the first of his Sigma Force novels, sends an expedition into the Omani desert in search of Ubar; it has more than 56,000 ratings on Goodreads. Oman has no national list, so the novel is taken under the 12-04 rule to cover the rest of the world. The photo shows the ruins at Shisr. The pin is the site",
        "佐法尔省希斯尔村旁的考古遗址，在沙漠边缘：这里曾是一处内陆贸易站和绿洲，2000 年起作为“乳香之路”的一部分列入联合国教科文组织世界遗产。有人认为它就是阿拉伯传说中的失落之城乌巴尔，但学者们并不都接受；也许正是泉水干涸、人们离去之后，这处遗址催生了那个传说。1946 年塞西杰就是在希斯尔井边和拉希德部落的同伴会合的。詹姆斯·罗林斯的惊险小说《沙暴》（2004，“西格玛部队”系列第一部）让一支探险队深入阿曼沙漠寻找乌巴尔，在 Goodreads 上有五万六千多人评分。阿曼没有本国名单，这部小说按 12-04 的规则（剩下的国家尽量补上）收入。照片是希斯尔的遗址。图钉标在遗址"),
]

lines = [
    b.S("om-celestial-1", "celestial-bodies", "om-muscat", "The novel as a whole", "全书",
        "In the village of al-Awafi, Mayya, the eldest of three sisters, marries Abdallah, the son of a wealthy merchant, after her first heartbreak; her sister Asma marries out of duty, and Khawla refuses every offer, waiting for the man she loves, who has emigrated to Canada. Mayya scandalises the village by naming her daughter London. After the wedding Abdallah divides his time between Muscat, where he does business, and the family house in al-Awafi, and later the family moves to the capital. Moving back and forth in time, through Abdallah's memories on a flight and through chapters given to other voices, the novel follows the families across the generations in which Oman changes.",
        "在阿瓦菲村，三姐妹中的大姐玛雅初恋受挫后，嫁给了富商之子阿卜杜拉；二妹阿斯玛出于责任出嫁，三妹哈乌拉回绝了所有提亲，等着已经移民加拿大的心上人。玛雅给女儿取名“伦敦”，惊动了整个村子。婚后阿卜杜拉来回于做生意的马斯喀特和阿瓦菲的老宅之间，后来一家人搬去了首都。小说在时间里来回穿梭，时而是阿卜杜拉在飞机上的回忆，时而把一章交给另一个声音，写两个家族几代人在阿曼的变迁中走过的日子。",
        ["Muscat"], ["马斯喀特"], "https://www.librarything.com/work/22289661 ; https://www.supersummary.com/celestial-bodies/chapters-1-15 ; https://www.nybooks.com/articles/2019/12/05/jokha-alharthi-celestial-bodies/ ; https://www.dawn.com/news/1534469 ; https://www.csmonitor.com/Books/Book-Reviews/2019/1231/Celestial-Bodies-reveals-cracks-in-the-patriarchy"),
    b.S("om-arabian-sands-1", "arabian-sands", "om-salalah", "Chapters 5 to 8, from \"The Approach to the Empty Quarter\" to \"Return to Salala\"", "第五至八章，从“走近空白之地”到“回到塞拉莱”",
        "In October 1946 Thesiger leaves Salalah with a party of Rashid and Bait Kathir Bedouin, crosses the Qara mountains and follows the wadis inland to the well of Shisr, where he meets more Rashid, and on to Mughshin on the edge of the Empty Quarter. One of the Rashid falls from his camel and breaks his leg, and the party splits; with only four companions, short of food and water, he crosses the great dunes of the Uruq al Shaiba to Khaba well near the Liwa Oasis. He comes back to Salalah in February 1947, held by the Bedouin and the hard life of the sands, and the book follows him on to a second crossing, the Trucial Coast, Buraimi and the Wahiba Sands.",
        "1946 年 10 月，塞西杰带着拉希德部落和拜特卡锡尔部落的贝都因人离开塞拉莱，翻过盖拉山，沿着干河谷进入内陆，到希斯尔井和更多拉希德人会合，再到空白之地边缘的穆格欣。一个拉希德人从骆驼上摔下来摔断了腿，队伍分裂；他只带着四个同伴，缺粮少水，越过乌鲁格沙伊巴的大沙丘，到达利瓦绿洲附近的哈巴井。1947 年 2 月他回到塞拉莱，已经离不开贝都因人和沙漠里的苦日子；书接着写他第二次穿越，写特鲁西尔海岸、布赖米和瓦希巴沙漠。",
        ["Salalah"], ["塞拉莱"], W + "Arabian_Sands ; https://thesiger.prm.ox.ac.uk/index.php/thesigers-journeys/11-thesigers-journeys-in-arabia-first-empty-quarter-crossing-1946-7.html ; https://blogs.fu-berlin.de/expertsandknowledges/files/2011/10/INtroduction.pdf ; https://thesiger.prm.ox.ac.uk/index.php/thesigers-journeys/12-thesigers-journeys-in-arabia-salalah-oman-to-al-mukalla-yemen-1947.html"),
    b.S("om-sandstorm-1", "sandstorm-rollins", "om-shisr", "The novel as a whole", "全书",
        "An unexplained explosion wrecks the Arabian gallery of the British Museum in London, a gallery that Lady Kara Kensington's family paid dearly to found. Twenty years earlier her father, a wealthy financier, disappeared near Ubar, the fabled lost city buried beneath the sands of Oman. Searching for answers, Kara, her friend Safia al-Maaz, the gallery's curator, and the adventurer Omaha Dunn follow the trail to Oman and into the desert in search of Ubar, pursued by others who want what is hidden there: in the story, a store of antimatter buried under the sands since ancient times.",
        "一场无法解释的爆炸毁掉了伦敦大英博物馆的阿拉伯展厅——这个展厅是卡拉·肯辛顿夫人的家族花了大价钱建起来的。二十年前，她的父亲、一位富有的金融家，在乌巴尔附近失踪；乌巴尔是传说中埋在阿曼沙漠下的失落之城。为了找到答案，卡拉和她的朋友、展厅馆长萨菲娅·马阿兹，以及冒险家奥马哈·邓恩，循着线索来到阿曼，深入沙漠寻找乌巴尔，身后追着另一伙同样觊觎那里秘密的人——故事里，那是自远古起就埋在沙下的一批反物质。",
        ["Ubar"], ["乌巴尔"], "https://www.powells.com/book/sandstorm-9780062066527 ; https://books.apple.com/book/sandstorm/id360610746 ; https://www.abebooks.com/products/isbn/9780062017581 ; https://www.curledup.com/sandstor.htm"),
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

HEAD = "// Oman, hand-written content (tools/content/batches/add_om1.py, 2026-12-04).\n"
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
