"""12-03: Uzbekistan (tools/selection/uz.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Uzbek national list
was found. One book qualifies: Solzhenitsyn's Cancer Ward (thegreatestbooks.org 1,487, Goodreads). Taken as recognised
classics (the 12-02 rule): Abdulla Qodiriy's Bygone Days, the first Uzbek novel, and Amin Maalouf's Samarkand.
The Baburnama, already in the atlas (data/af), gets a second place in Samarkand.
Places, with the reason for each:
- Tashkent: Cancer Ward's hospital, where Solzhenitsyn was treated in 1954.
- Margilan: Kumush's home town in Bygone Days.
- Samarkand: where Maalouf's Khayyam writes his first quatrains; Babur's Samarkand in the Baburnama.
The map (data/uz/geo.js) is Natural Earth admin-1 (12 regions, Karakalpakstan and the city of Tashkent), which matches
Uzbekistan's outline in the China view.
Usage: python3 -I tools/content/batches/add_uz1.py <app_dir> tools/content/batches/coords/add_uz1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "uz", DATE)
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
    BK("cancer-ward", "Cancer Ward", "癌症楼", "Раковый корпус", "Aleksandr Solzhenitsyn", "亚历山大·索尔仁尼琴", "1968", "ru", False, ["Ward 13", "Kostoglotov", "Rusanov", "Dontsova", "Vera Gangart", "Ush-Terek"]),
    BK("bygone-days", "Bygone Days", "往昔岁月", "O'tkan kunlar", "Abdulla Qodiriy", "阿卜杜拉·卡迪里", "1926", "uz", True, ["O'tgan kunlar", "Days Gone By", "Otabek", "Kumush", "Margilan"]),
    BK("samarkand-maalouf", "Samarkand", "撒马尔罕", "Samarcande", "Amin Maalouf", "阿敏·马卢夫", "1988", "fr", False, ["Samarcande", "Omar Khayyam", "Rubaiyat", "Jahan", "Benjamin Lesage"]),
]
OLD = ["baburnama"]

places = [
    b.ORIG("uz-tashkent", "Tashkent", "塔什干", *C("uz-tashkent"),
        "Capital of Uzbekistan and the largest city of Central Asia. In 1954, released from the labour camps into exile in Kazakhstan, Aleksandr Solzhenitsyn was allowed to come to a hospital in Tashkent for treatment, and his tumour went into remission; that stay became Cancer Ward, written in the 1960s, banned in the Soviet Union and first published abroad in 1968. The novel is 1,487th on thegreatestbooks.org's list and has some 18,000 Goodreads ratings. Abdulla Qodiriy, author of Bygone Days, was born in Tashkent in 1894. The photo shows the city. The pin is the city",
        "乌兹别克斯坦首都，中亚最大的城市。1954 年，刑满后被流放到哈萨克斯坦的亚历山大·索尔仁尼琴获准来塔什干一家医院治疗，肿瘤得到缓解；这段经历成了《癌症楼》——写于 20 世纪 60 年代，在苏联被禁，1968 年首先在国外出版。这部小说在 thegreatestbooks.org 排第 1487，Goodreads 上有约 1.8 万人评分。《往昔岁月》的作者阿卜杜拉·卡迪里 1894 年生在塔什干。照片是这座城市。图钉标在城里"),
    b.ORIG("uz-margilan", "Margilan", "马尔吉兰", *C("uz-margilan"),
        "Old silk-weaving town in the Fergana Valley, still known for its handwoven ikat silks. Abdulla Qodiriy's Bygone Days, serialised from 1922 and published as a book in 1926, is considered the first Uzbek novel; it tells the love story of a young merchant from Tashkent and Kumush, a beauty of Margilan, in the 1840s, some twenty years before the Russian conquest. Qodiriy was shot in 1938 in Stalin's Great Terror; the novel was filmed by Uzbekfilm in 1969 and translated into English in 2018. Uzbekistan has no national list, so it is taken as a recognised classic. The photo shows dyed silk hung out to dry at a silk factory in Margilan. The pin is the town",
        "费尔干纳盆地里的古老丝绸之城，至今以手工织的艾德莱斯绸闻名。阿卜杜拉·卡迪里的《往昔岁月》从 1922 年起连载，1926 年出书，被视为第一部乌兹别克语长篇小说；它讲的是 19 世纪 40 年代、俄国征服前大约二十年，塔什干的一位年轻商人和马尔吉兰的美人库穆什的爱情故事。卡迪里 1938 年在斯大林的大清洗中被枪决；1969 年乌兹别克电影制片厂把小说拍成电影，2018 年它有了英译本。乌兹别克斯坦没有本国名单，所以作为公认的经典破例收入。照片是马尔吉兰一家丝绸厂晾晒的染色丝线。图钉标在城里"),
    b.ORIG("uz-samarkand", "Samarkand", "撒马尔罕", *C("uz-samarkand"),
        "Ancient Silk Road city, the capital of Timur's empire, whose Registan square, mosques and madrasas are a UNESCO World Heritage Site. Amin Maalouf's novel Samarkand (1988), winner of the Prix Maison de la Presse with some 33,000 Goodreads ratings, opens with the young Omar Khayyam arriving in the city in the 11th century. Babur, Timur's descendant, took Samarkand in 1497 and again in 1500 and lost it each time; his Baburnama describes the city at length. Uzbekistan has no national list, so Maalouf's novel is taken as a recognised classic. The photo shows the Registan. The pin is the city",
        "丝绸之路上的古城，帖木儿帝国的都城，雷吉斯坦广场和城里的清真寺、经学院是联合国教科文组织世界遗产。阿敏·马卢夫的小说《撒马尔罕》（1988）获法国新闻之家文学奖，Goodreads 上有约 3.3 万人评分，开头写的就是 11 世纪年轻的欧玛尔·海亚姆来到这座城市。帖木儿的后裔巴布尔 1497 年和 1500 年两次攻下撒马尔罕，又两次失去它；他的《巴布尔回忆录》用了很长的篇幅描写这座城市。乌兹别克斯坦没有本国名单，所以马卢夫的小说作为公认的经典破例收入。照片是雷吉斯坦广场。图钉标在城里"),
]

lines = [
    b.S("uz-cw-1", "cancer-ward", "uz-tashkent", "The novel as a whole", "全书",
        "1955, two years after Stalin's death: in Ward 13, the cancer ward of a hospital in Tashkent, a handful of men undergo crude and frightening treatment. Oleg Kostoglotov, a former soldier and labour-camp prisoner exiled for life to the village of Ush-Terek, arrives near death with a stomach tumour and demands to know what is being done to him. In the next bed lies Pavel Rusanov, a Party official with a tumour on his neck, who defends the police state that sent men like Oleg to the camps. Radiation saves Oleg for now, though the hormone treatment may cost him his manhood; he grows close to the young doctor Vera Gangart, and on the day he is discharged he visits the zoo, then fights his way onto a train back to Ush-Terek, writing Vera a letter of farewell.",
        "1955 年，斯大林死后两年，在塔什干一家医院的癌症病房——第 13 号楼里，几个男人接受着粗糙又可怕的治疗。前军人、劳改犯、被终身流放到乌什捷列克村的奥列格·科斯托格洛托夫因胃部肿瘤奄奄一息地来到这里，坚持要知道医生在对他做什么。邻床是脖子上长了肿瘤的党干部帕维尔·鲁萨诺夫，他为那个把奥列格这样的人送进劳改营的警察国家辩护。放疗暂时救了奥列格，激素治疗却可能让他失去男人的能力；他和年轻的女医生薇拉·冈加尔特渐生情谊。出院那天他去了动物园，然后挤上开往乌什捷列克的火车，给薇拉写了一封告别信。",
        ["Ward 13"], ["第 13 号楼"], "https://en.wikipedia.org/wiki/Cancer_Ward ; https://www.ebsco.com/research-starters/literature-and-writing/cancer-ward-aleksandr-solzhenitsyn ; https://www.ebsco.com/research-starters/literature-and-writing/cancer-ward-analysis-major-characters ; https://medhum.med.nyu.edu/view/401 ; https://en.wikipedia.org/wiki/Aleksandr_Solzhenitsyn"),
    b.S("uz-bd-1", "bygone-days", "uz-margilan", "The novel as a whole", "全书",
        "In the winter of 1847 Otabek, a young merchant from Tashkent and son of Yusufbek Hoji, meets Kumush, daughter of Mirzakarim Qutidor, in Margilan, and they marry. Homid, a jealous rival, has Otabek and his father-in-law falsely accused of plotting against the Kokand khan, and Kumush saves them from execution. Otabek's mother then presses him to take a second wife, Zaynab, in Tashkent; Homid forges a letter of divorce, and Kumush's father drives Otabek away. Otabek defeats Homid's plot to have Kumush kidnapped and wins her back, but in Tashkent the jealous Zaynab poisons Kumush after she gives birth, and she dies. A year later Otabek is killed fighting the Russians.",
        "1847 年冬天，塔什干的年轻商人、优素福别克·霍吉的儿子奥塔别克在马尔吉兰遇见米尔扎卡里姆·库提多尔的女儿库穆什，两人结了婚。心怀嫉妒的情敌霍米德诬告奥塔别克和他的岳父密谋反对浩罕汗，是库穆什救他们免于处决。随后奥塔别克的母亲逼他在塔什干再娶一房妻子扎伊娜卜；霍米德伪造了一封休书，库穆什的父亲把奥塔别克赶了出去。奥塔别克挫败了霍米德绑架库穆什的阴谋，把她重新赢了回来；可在塔什干，嫉妒的扎伊娜卜在库穆什生下孩子后毒死了她。一年后，奥塔别克在与俄国人的战斗中阵亡。",
        ["Margilan"], ["马尔吉兰"], "https://humanitiesinstitute.org/__static/jdj5jdewjgxyvwfon2nzvzjubfe2relb/bygone-Days.pdf ; https://www.calvertjournal.com/articles/show/12898/first-uzbek-novel-abdullah-qodiriys-bygone-days-calvert-reads ; https://en.wikipedia.org/wiki/O%CA%BBtkan_kunlar ; https://www.aramcoworld.com/Resources/Books-and-More/O-tkan-Kunlar-Bygone-Days"),
    b.S("uz-sm-1", "samarkand-maalouf", "uz-samarkand", "Book One, Poets and Lovers", "第一部，诗人与情人",
        "The young Omar Khayyam, newly come to Samarkand from his birthplace of Nishapur, is accused by a mob of impiety and brought before the city's judge, Abu Taher. Recognising his genius, the judge spares him and gives him instead a small blank book, urging him to keep his thoughts to its pages; there Khayyam begins to write his quatrains, the Rubaiyat. In Samarkand he also falls in love with Jahan, a poetess of the court. The manuscript then passes through nine centuries, through the fortress of Hassan Sabbah's Assassins, to an American, Benjamin Lesage, who finds it in Persia, only for it to go down with him on the Titanic in 1912.",
        "年轻的欧玛尔·海亚姆刚从出生地内沙布尔来到撒马尔罕，就被一群人指控亵渎宗教，押到城里的法官阿布·塔希尔面前。法官看出他是天才，放过了他，反而给了他一个空白的小本子，劝他把自己的想法只写在里面；海亚姆就在这里开始写他的四行诗——《鲁拜集》。在撒马尔罕，他还爱上了宫廷女诗人贾汉。此后这份手稿辗转九个世纪，经过哈桑·萨巴赫的阿萨辛派城堡，到了在波斯找到它的美国人本杰明·勒萨日手里，却在 1912 年随他一起沉入了泰坦尼克号沉没的大海。",
        ["Samarkand"], ["撒马尔罕"], "https://en.wikipedia.org/wiki/Samarkand_(novel) ; https://www.supersummary.com/samarkand/summary/ ; https://books.apple.com/book/samarkand/id764687168 ; https://www.hachette.co.uk/titles/amin-maalouf/samarkand/9780748131242/ ; https://www.thedailystar.net/literature/news/samarkand-review-1809517"),
    b.S("uz-bn-1", "baburnama", "uz-samarkand", "Samarkand, 1497-1501", "撒马尔罕，1497—1501",
        "Babur, born in Andijan in 1483 and a great-great-great-grandson of Timur, became ruler of Fergana at twelve and set his heart on Timur's capital. He took Samarkand at fourteen and held it for only a hundred days before losing both it and Fergana; in July 1500 he took the city again by surprise, describing at length the city and the poets of the age, Ali-Sher Nawa'i among them, but in 1501 Muhammad Shaybani defeated him and drove him out. He counted the loss of Samarkand the greatest of his life, and his wanderings would end only in Kabul and India.",
        "1483 年生在安集延的巴布尔是帖木儿的第五代孙，十二岁成为费尔干纳的统治者，一心想得到帖木儿的都城。他十四岁攻下撒马尔罕，只守了一百天，就把它和费尔干纳一起丢了；1500 年 7 月，他又出其不意地夺回这座城，用很长的篇幅写这座城，写那个时代的诗人，其中就有阿里希尔·纳沃伊；可 1501 年穆罕默德·昔班尼打败了他，把他赶了出去。他把失去撒马尔罕看作一生最大的损失，他的漂泊直到喀布尔和印度才结束。",
        ["Samarkand"], ["撒马尔罕"], "https://en.wikipedia.org/wiki/Babur ; https://depts.washington.edu/silkroad/texts/babur/babur1.html ; https://en.wikipedia.org/wiki/Baburnama"),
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

HEAD = "// Uzbekistan, hand-written content (tools/content/batches/add_uz1.py, 2026-12-03).\n"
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
