"""12-04: Somalia (tools/selection/so.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). Following China's point of view, the north-west that Natural Earth draws as Somaliland
is part of Somalia (one region, "Northwestern regions"). No Somali national list was found. Three books are taken as
recognised classics (the 12-02 rule) or to cover the country (the 12-04 rule): Nuruddin Farah's Maps (1986; first
among books set in Somalia on thegreatestbooks.org), Ayaan Hirsi Ali's memoir Infidel (2006; third on that list, over
90,000 Goodreads ratings) and Nadifa Mohamed's The Orchard of Lost Souls (2013).
Places, with the reason for each:
- Mogadishu: where Askar is sent in Maps (in the book); where Hirsi Ali was born and grew up (memoir).
- Hargeisa: where The Orchard of Lost Souls is set (in the book).
The map (data/so/geo.js) is Natural Earth admin-1: thirteen regions, plus the north-west as one region.
Usage: python3 -I tools/content/batches/add_so1.py <app_dir> tools/content/batches/coords/add_so1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "so", DATE)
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
    BK("maps-farah", "Maps", "地图", None, "Nuruddin Farah", "努鲁丁·法拉赫", "1986", "en", False, ["Askar", "Misra", "Blood in the Sun"]),
    BK("infidel-hirsi-ali", "Infidel", "异教徒", "Mijn vrijheid", "Ayaan Hirsi Ali", "阿亚安·希尔西·阿里", "2006", "nl", False, ["Infidel: My Life", "Mijn Vrijheid"]),
    BK("orchard-of-lost-souls", "The Orchard of Lost Souls", "失落灵魂的果园", None, "Nadifa Mohamed", "纳迪法·穆罕默德", "2013", "en", False, ["Kawsar", "Deqo", "Filsan"]),
]
OLD = []

places = [
    b.ORIG("so-mogadishu", "Mogadishu", "摩加迪沙", *C("so-mogadishu"),
        "Capital and largest city of Somalia, on the Indian Ocean coast in the Banadir region; known in Somali as Xamar, it has been a trading port for centuries. In Nuruddin Farah's Maps (1986), the first novel of his Blood in the Sun trilogy, the orphan Askar is sent here from the Ogaden during the war of 1977 to live with his uncle and go to school. Farah won the Neustadt International Prize for Literature in 1998, and thegreatestbooks.org ranks Maps first among books set in Somalia (3,253rd overall). Ayaan Hirsi Ali was born here in 1969, and her memoir Infidel (2006; in English 2007) begins with her childhood in the city; it ranks third on the same list and has more than 90,000 ratings on Goodreads. Somalia has no national list, so both books are taken as recognised classics. The photo shows the city's fishing harbour from the Aruba Hotel. The pin is the city",
        "索马里的首都和最大城市，位于印度洋岸边的巴纳迪尔州；索马里语称它“哈马尔”，几百年来一直是贸易港口。在努鲁丁·法拉赫的《地图》（1986，“太阳之血”三部曲的第一部）里，孤儿阿斯卡尔在 1977 年的战争中从欧加登被送到这里，投靠舅舅、上学读书。法拉赫 1998 年获纽斯塔特国际文学奖，thegreatestbooks.org 把《地图》排在以索马里为背景的书的第一位（总榜第 3253）。阿亚安·希尔西·阿里 1969 年生在这里，她的回忆录《异教徒》（2006，英文版 2007）从她在这座城市的童年写起；这本书在同一榜单上排第三，在 Goodreads 上有九万多人评分。索马里没有本国名单，所以两本书都作为公认的经典破例收入。照片是从阿鲁巴酒店望见的城中渔港。图钉标在城里"),
    b.ORIG("so-hargeisa", "Hargeisa", "哈尔格萨", *C("so-hargeisa"),
        "City in the northwest of Somalia and the country's second-largest city, capital of the Woqooyi Galbeed region; in 1988, during the civil war, it was bombarded by the forces of Siad Barre's government and largely destroyed. Nadifa Mohamed was born here in 1981 and moved to England as a child in 1986; she was named one of Granta's Best of Young British Novelists in 2013, and her later novel The Fortune Men was shortlisted for the Booker Prize. Her second novel, The Orchard of Lost Souls (2013), is set in Hargeisa in 1987 and 1988, as the city slides into war. Somalia has no national list, so the novel is taken under the 12-04 rule to cover the rest of the world. The photo shows Hargeisa from the air at dawn. The pin is the city",
        "索马里西北部的城市，全国第二大城市，西北州的首府；1988 年内战期间，西亚德·巴雷政府的军队炮轰这座城市，城区大半被毁。纳迪法·穆罕默德 1981 年生在这里，1986 年幼年时去了英国；2013 年她入选《格兰塔》“最佳英国青年小说家”，后来的长篇《财富之人》进入布克奖短名单。她的第二部长篇《失落灵魂的果园》（2013）写的就是 1987 至 1988 年间一步步滑向战争的哈尔格萨。索马里没有本国名单，这部小说按 12-04 的规则（剩下的国家尽量补上）收入。照片是黎明时航拍的哈尔格萨。图钉标在城里"),
]

lines = [
    b.S("so-maps-1", "maps-farah", "so-mogadishu", "The novel as a whole", "全书",
        "Askar's father died in the fighting over the Ogaden and his mother died giving birth to him, and he is raised in Kallafo by Misra, a woman who is not his kin. When the war between Somalia and Ethiopia breaks out in 1977, he is sent away from her to Mogadishu, the capital, to escape the fighting and go to school, and lives there with his maternal uncle Hilaal and Hilaal's wife Salaado, a childless couple who make him the centre of their home. In Mogadishu he draws maps on which the Ogaden is crossed out and renamed Western Somalia, and talks with his uncle about what such maps can and cannot say, until Misra herself turns up among the refugees streaming into the city.",
        "阿斯卡尔的父亲死在欧加登的战事里，母亲生他时死去，他在卡拉福由一个跟他并无血缘的女人米斯拉带大。1977 年索马里和埃塞俄比亚开战，他被从米斯拉身边送走，到首都摩加迪沙躲避战火、上学读书，住在舅舅希拉尔和舅妈萨拉多家里——这对没有孩子的夫妇把他当成了家里的中心。在摩加迪沙，他画的地图上把“欧加登”划掉，改写成“西索马里”，又和舅舅谈论这样的地图能说明什么、不能说明什么；直到米斯拉本人也夹在涌进城里的难民中间出现了。",
        ["Mogadishu"], ["摩加迪沙"], W + "Maps_(novel) ; https://escholarship.org/uc/item/5hd4r1fq ; https://www.themodernnovel.org/africa/other-africa/somalia/farah/maps/ ; https://geography.wisc.edu/histcart/wp-content/uploads/sites/12/2017/04/brdsht6c.pdf"),
    b.S("so-infidel-1", "infidel-hirsi-ali", "so-mogadishu", "Part One, \"My Childhood\"", "第一部“我的童年”",
        "Ayaan Hirsi Ali was born in Mogadishu in November 1969. Her father, Hirsi Magan, an educated man and an opponent of Siad Barre's government, spent much of her early childhood in prison, and she grew up in the city with her mother, her brother and sister and her grandmother. Her grandmother drills the five-year-old to recite her bloodline, the names of her forefathers back many generations, telling her the names will keep her alive. The memoir then follows the family out of Somalia to Saudi Arabia, Ethiopia and Kenya, and Hirsi Ali's flight in 1992 from an arranged marriage to the Netherlands, where she later studied at Leiden and became a member of parliament.",
        "阿亚安·希尔西·阿里 1969 年 11 月生于摩加迪沙。父亲希尔西·马甘是个受过教育的人，反对西亚德·巴雷政府，她幼年时父亲大半时间都在坐牢，她在城里跟着母亲、哥哥、妹妹和祖母长大。祖母逼着五岁的她背诵自己的血脉——往上好多代祖先的名字，告诉她这些名字能保住她的命。回忆录接着写全家离开索马里，辗转沙特阿拉伯、埃塞俄比亚和肯尼亚，以及她 1992 年为逃避包办婚姻去了荷兰，后来在莱顿大学读书，当上了国会议员。",
        ["Mogadishu"], ["摩加迪沙"], W + "Infidel_(book) ; " + W + "Ayaan_Hirsi_Ali ; https://muse.jhu.edu/article/232554 ; https://www.kirkusreviews.com/book-reviews/ayaan-hirsi-ali/infidel/ ; https://medhum.med.nyu.edu/view/16893"),
    b.S("so-orchard-1", "orchard-of-lost-souls", "so-hargeisa", "Part One", "第一部",
        "On 21 October 1987 the people of Hargeisa are herded into the stadium to celebrate the anniversary of the coup that brought Siad Barre to power. Deqo, a nine-year-old orphan brought from the refugee camp at Saba'ad and promised a new pair of shoes if she dances, loses her steps and is beaten. Kawsar, a widow in her late fifties who has come reluctantly, rushes to help her and is arrested, and Filsan, a young soldier sent from the capital to put down the rebellion growing in the north, beats her so badly that she will never walk again. As the city slides into war, Deqo survives on the streets, Filsan's career unravels, and the three meet again behind the walls of Kawsar's home near the orchard.",
        "1987 年 10 月 21 日，哈尔格萨的居民被赶进体育场，庆祝把西亚德·巴雷送上台的那场政变的周年。九岁的孤儿德各从萨巴德难民营被带来，人家答应她跳了舞就给她一双新鞋，她跳乱了步子，挨了打。不情不愿来到场上的五十多岁寡妇考萨尔冲上去护她，被抓了起来；年轻的女兵菲尔桑刚从首都派来镇压北方日益壮大的叛乱，把她打得再也站不起来。城市一步步滑向战争：德各在街头求生，菲尔桑的前程一点点瓦解，最后三个人在果园旁考萨尔家的院墙里再度相遇。",
        ["Hargeisa"], ["哈尔格萨"], "https://www.publishersweekly.com/9780374209148 ; https://macleans.ca/culture/books/a-lead-up-to-somalias-civil-war ; https://gulfnews.com/general/the-orchard-of-lost-souls-review-1.1252288 ; https://yle.fi/a/7-932763"),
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

HEAD = "// Somalia, hand-written content (tools/content/batches/add_so1.py, 2026-12-04).\n"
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
