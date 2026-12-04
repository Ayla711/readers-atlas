"""12-03: Yemen (tools/selection/ye.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Yemeni national list
was found; as for the other Arab countries, the Arab Writers Union's 105 best Arabic novels of the 20th century (A1),
Banipal's 100 best Arabic novels (A2) and The National's most important novels of the 20th and 21st centuries (A3) count
as A lists. One book qualifies: Zayd Mutee' Dammaj's The Hostage (A1 45th, A3). Taken as recognised classics (the 12-02
rule): Mohammad Abdul-Wali's Sana'a: An Open City (A1 only) and Wajdi al-Ahdal's A Land Without Jasmine (A3 only).
Places, with the reason for each:
- Al-Qahira Castle, Taiz: where The Hostage's narrator is first held; the novel is set in Taiz.
- Aden: Nu'man writes his letters from Aden in Sana'a: An Open City.
- Sanaa University: Jasmine disappears from its campus.
The map (data/ye/geo.js) is Natural Earth admin-1 (20 governorates and the capital, Amanat al-Asimah), which matches
Yemen's outline in the China view.
Usage: python3 -I tools/content/batches/add_ye1.py <app_dir> tools/content/batches/coords/add_ye1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ye", DATE)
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
    BK("the-hostage-dammaj", "The Hostage", "人质", "الرهينة", "Zayd Mutee' Dammaj", "宰德·穆蒂·达马吉", "1984", "ar", False, ["Al-Rahinah", "duwaydar", "Sharifa Hafsa", "Taiz"]),
    BK("sanaa-an-open-city", "Sana'a: An Open City", "萨那，一座敞开的城", "صنعاء مدينة مفتوحة", "Mohammad Abdul-Wali", "穆罕默德·阿卜杜勒-瓦利", "1977", "ar", False, ["Sanaa: An Open City", "Nu'man", "Aden"]),
    BK("a-land-without-jasmine", "A Land Without Jasmine", "没有茉莉的国度", "بلاد بلا سماء", "Wajdi al-Ahdal", "瓦吉迪·阿赫达勒", "2008", "ar", False, ["A Land Without Sky", "Jasmine", "Sanaa University"]),
]
OLD = []

places = [
    b.ORIG("ye-al-qahira-castle", "Al-Qahira Castle, Taiz", "塔伊兹的卡希拉城堡", *C("ye-al-qahira-castle"),
        "Hilltop fortress above the old city of Taiz, which the imams made their capital in the mid-20th century. Zayd Mutee' Dammaj (1943-2000), born in the Ibb countryside, was the son of a leading opponent of Imam Yahya. His novel The Hostage (1984), widely regarded as the most famous Yemeni novel, opens with its boy narrator held in Al-Qahira Castle as a hostage for his family's loyalty, before he is sent to the governor's palace in Taiz. It is 45th on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century and on The National's list of the most important Arabic novels of the century. The photo shows the castle. The pin is the castle",
        "塔伊兹老城上方山头的要塞，20 世纪中叶伊玛目们把塔伊兹定为都城。宰德·穆蒂·达马吉（1943—2000）生在伊卜的乡下，父亲是伊玛目叶海亚的主要反对者之一。他的小说《人质》（1984）被普遍视为最有名的也门小说，开头写的就是少年讲述者作为保证家族忠诚的人质被关在卡希拉城堡，后来又被送进塔伊兹的总督府。它在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 45，也进了《国民报》“20 世纪最重要的阿拉伯语小说”。照片是这座城堡。图钉标在城堡上"),
    b.ORIG("ye-aden", "Aden", "亚丁", *C("ye-aden"),
        "Port city on an old volcanic peninsula at the mouth of the Red Sea, under British rule from 1839 to 1967, where many people from the Yemeni countryside came to find work. Mohammad Abdul-Wali (1939-1973), born in Ethiopia to a Yemeni father, first came to Aden as a teenager to study. His short novel Sana'a: An Open City, written as letters from a young man in Aden, was published in 1977, four years after he died in a plane crash; it is on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century, and when a weekly reprinted it in 2000 its editor was prosecuted for blasphemy. Yemen has no national list, so it is taken as a recognised classic. The photo shows Aden. The pin is the city",
        "红海口一座古老火山半岛上的港城，1839 到 1967 年受英国统治，许多也门乡下人来这里谋生。穆罕默德·阿卜杜勒-瓦利（1939—1973）生在埃塞俄比亚，父亲是也门人；他十几岁才第一次来到亚丁读书。他的小长篇《萨那，一座敞开的城》写成一个亚丁青年的一封封信，1977 年出版，那时他已在一次空难中去世四年；它进了阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”，2000 年一家周刊重印它时，主编被以亵渎宗教罪起诉。也门没有本国名单，所以作为公认的经典破例收入。照片是亚丁。图钉标在城里"),
    b.ORIG("ye-sanaa", "Sanaa University", "萨那大学", *C("ye-sanaa"),
        "Yemen's oldest state university, in the capital, Sanaa, whose walled old city of tall decorated tower houses is a UNESCO World Heritage Site. Wajdi al-Ahdal, born in 1973 near Bajil and a graduate of Sanaa University, set his novella A Land Without Jasmine (2008) on its campus; it is on The National's list of the most important Arabic novels of the 21st century, and William Hutchins's English translation won the Banipal Prize for Arabic Literary Translation in 2013. Yemen has no national list, so it is taken as a recognised classic. The photo shows the old city of Sanaa. The pin is the university",
        "也门最老的公立大学，在首都萨那；萨那有城墙环绕的老城里那些装饰繁复的高塔式房屋是联合国教科文组织世界遗产。1973 年生在巴吉勒附近、毕业于萨那大学的瓦吉迪·阿赫达勒，把中篇小说《没有茉莉的国度》（2008）放在这所大学的校园里；它进了《国民报》“21 世纪最重要的阿拉伯语小说”，威廉·哈钦斯的英译本获 2013 年班尼帕尔阿拉伯文学翻译奖。也门没有本国名单，所以作为公认的经典破例收入。照片是萨那老城。图钉标在大学"),
]

lines = [
    b.S("ye-ho-1", "the-hostage-dammaj", "ye-al-qahira-castle", "The novel as a whole", "全书",
        "Taiz, 1948. A boy from the countryside, never named, has been taken from his mother to be held as a hostage for his father's loyalty to Imam Yahya. From Al-Qahira Castle he is sent to the governor's palace to be trained as a duwaydar, a boy servant who runs between the men's and women's quarters. His only friend is the other duwaydar, a handsome youth dying of tuberculosis. He is given to serve Sharifa Hafsa, the governor's divorced sister, who becomes infatuated with him, has him shackled when he defies her, and draws him into a brief affair. When news comes that the Imam has been assassinated, his friend's spirits lift for a moment before he dies; after the small funeral outside the palace walls the boy runs away, and Sharifa Hafsa, who has begged him to take her with him, throws stones after him as he flees.",
        "1948 年，塔伊兹。一个始终没有名字的乡下男孩从母亲身边被带走，作为人质，保证他父亲对伊玛目叶海亚的忠诚。他先被关在卡希拉城堡，后来被送进总督府，学当“杜瓦伊达尔”——在男宅和女眷之间跑腿的少年仆役。他唯一的朋友是另一个杜瓦伊达尔，一个患了肺结核、奄奄一息的英俊少年。他被派去服侍总督离了婚的妹妹谢里法·哈芙莎，她迷恋上他，在他违抗时叫人给他上镣，又把他拉进一段短暂的私情。伊玛目遇刺的消息传来，朋友的精神振作了片刻，随后便死去；在宫墙外简单的葬礼之后，男孩逃走了，曾求他带自己一起走的谢里法·哈芙莎在他身后扔着石头。",
        ["Taiz"], ["塔伊兹"], "https://en.wikipedia.org/wiki/The_Hostage_(novel) ; https://www.themodernnovel.org/?p=7032 ; https://www.librarything.es/work/375806 ; https://www.simonandschuster.com/books/The-Hostage/Zayd-Mutee-Dammaj/9781566561402 ; https://thenational.shorthandstories.com/best-arabic-books-literature-20th-century-influential-novels/"),
    b.S("ye-so-1", "sanaa-an-open-city", "ye-aden", "The novel as a whole", "全书",
        "Nu'man, a young married man who lives in Aden, writes letters to a Yemeni friend studying in France. Back in his home village for some months, he scorns its gossip and superstitions and no longer loves his wife; he has an affair with a mountain girl whose husband is working abroad, until floods and landslides kill her and many others. In Aden he tells the stories of his friends: a man from Sanaa who lost his wife and daughter in 1948, when the new Imam let the tribes loot the capital as 'an open city', and a sailor who once recited the Qur'an for a governor in Zabid. Word comes that his wife has died in childbirth with the baby; consumed by guilt, Nu'man falls into fever, and the book ends as he sets out for Sanaa.",
        "住在亚丁的已婚青年努曼给一位在法国留学的也门朋友写信。回老家住了几个月，他看不起村里的流言和迷信，也不再爱自己的妻子；他和一个丈夫在外打工的山里姑娘有了私情，直到山洪和塌方夺走了她和许多人的性命。在亚丁，他讲起朋友们的故事：一个萨那人在 1948 年失去了妻女——那一年新伊玛目让部落把首都当作“敞开的城”任意劫掠；还有一个水手，年轻时曾在扎比德为总督诵读《古兰经》。消息传来，他的妻子难产，和孩子一起死了；被愧疚吞噬的努曼病倒发起高烧，小说结束时，他动身前往萨那。",
        ["Aden"], ["亚丁"], "https://en.wikipedia.org/wiki/Sana%27a:_An_Open_City ; https://arablit.org/top-105 ; https://almadaniyamag.com/?p=3748 ; https://en.wikipedia.org/wiki/Mohammad_Abdul-Wali"),
    b.S("ye-lj-1", "a-land-without-jasmine", "ye-sanaa", "The novella as a whole", "全书",
        "Jasmine, a beautiful twenty-year-old student at Sanaa University, disappears, and six narrators in turn try to account for it. Her own diary shows a fully veiled young woman who feels besieged by men, from the grocer and the bus driver to a professor. A police inspector tells the case like a pulp thriller until it slips out of his grasp; the owner of the campus café, who has watched students for twenty years, gives an account that eerily matches her dreams; Ali, a childhood playmate turned stalker, finds her notebook and underclothes at the root of a pomegranate tree on campus and is killed by her brothers; the inspector's deputy turns to Qur'anic exorcism. A year later her mother reads the diary and decides that an ifreet, a spirit, has carried her away. Jasmine is never found.",
        "二十岁的萨那大学美丽女生贾丝敏失踪了，六个讲述者轮流试着解释这件事。她自己的日记显示，这个全身蒙着面纱的姑娘觉得被男人们围困，从杂货商、公交司机到一位教授。警察督察像讲廉价惊悚小说一样讲这桩案子，直到案情脱出他的掌控；看了二十年学生的校园咖啡馆老板给出的证词，和她的梦诡异地吻合；从童年玩伴变成跟踪者的阿里，在校园一棵石榴树的树根下找到她的笔记本和贴身衣物，被她的兄弟们杀死；督察的副手求助于《古兰经》驱邪。一年后，她的母亲读了日记，认定是一个精灵“伊夫里特”把她带走了。贾丝敏再也没有被找到。",
        ["Sanaa University"], ["萨那大学"], "https://www.banipal.co.uk/book_reviews/101/a-land-without-jasmine/ ; https://garnetpublishing.co.uk/product/266-2 ; https://en.wikipedia.org/wiki/Wajdi_al-Ahdal ; https://thenational.shorthandstories.com/top-best-arabic-books-literature-fiction/"),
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

HEAD = "// Yemen, hand-written content (tools/content/batches/add_ye1.py, 2026-12-03).\n"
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
