"""12-02: Lebanon (tools/selection/lb.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No Lebanese national list was found; as for Egypt, the two pan-Arab lists count
as A lists: the Arab Writers Union's 105 best Arabic novels of the 20th century (2001) and Banipal's 100 best Arabic
novels (2018). Four books qualify under rule v2: The Prophet, Gate of the Sun, The Story of Zahra and I Live. All are
given as scene notes. Places, with the reason for each:
- Gibran Museum, Bsharri: Gibran's birthplace town; the old monastery of Mar Sarkis holds his tomb; The Prophet is kept
  here.
- Shatila refugee camp, Beirut: the Galilee Hospital of Gate of the Sun.
- Beirut: The Story of Zahra and I Live are set in the city.
The map of Lebanon (data/lb/geo.js) is built from Natural Earth admin-1: six governorates.
Usage: python3 -I tools/content/batches/add_lb1.py <app_dir> tools/content/batches/coords/add_lb1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "lb", DATE)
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
    BK("the-prophet-gibran", "The Prophet", "先知", None, "Kahlil Gibran", "纪伯伦", "1923", "en", True, ["Almustafa", "Orphalese"]),
    BK("gate-of-the-sun", "Gate of the Sun", "太阳之门", "باب الشمس", "Elias Khoury", "埃利亚斯·扈利", "1998", "ar", False, ["Bab al-Shams", "Yunis", "Khalil"]),
    BK("the-story-of-zahra", "The Story of Zahra", "扎赫拉的故事", "حكاية زهرة", "Hanan al-Shaykh", "哈南·谢赫", "1980", "ar", False, ["Hikayat Zahra"]),
    BK("i-live-baalbaki", "I Live", "我活着", "أنا أحيا", "Layla Baalbaki", "莱拉·巴勒贝基", "1958", "ar", False, ["Ana Ahya", "Lina Fayyad"]),
]
OLD = []

places = [
    b.PIL("lb-gibran-museum", "Gibran Museum, Bsharri", "卜舍里的纪伯伦博物馆", *C("lb-gibran-museum"),
        "Kahlil Gibran (1883-1931) was born in Bsharri, high in the mountains of northern Lebanon above the Qadisha Valley. In 1926, still in New York, he wished to buy the old Carmelite monastery of Mar Sarkis here as his retreat and final resting place; his body reached Bsharri in August 1931, and the monastery is now the Gibran Museum, holding his tomb. Here is kept The Prophet (1923), the book of prose poems he wrote in English, translated into over a hundred languages. The pin is the museum",
        "纪伯伦（1883–1931）生于黎巴嫩北部山中的卜舍里，俯临卡迪沙河谷。1926 年他还在纽约时，就想买下这里的加尔默罗会马尔萨基斯修道院，作为隐居和长眠之所；1931 年 8 月他的遗体运回卜舍里。修道院如今是纪伯伦博物馆，他的墓就在里面。地图把他用英文写成、译成一百多种语言的散文诗集《先知》（1923）放在这里。图钉标在博物馆",
        ["the-prophet-gibran"]),
    b.ORIG("lb-shatila", "Shatila refugee camp, Beirut", "贝鲁特沙提拉难民营", *C("lb-shatila"),
        "Camp in southern Beirut set up by the Red Cross in 1949 for Palestinian refugees who came after 1948. Elias Khoury's Gate of the Sun (1998) takes place in a single room of the camp's run-down Galilee Hospital, where Khalil sits through the months at the bedside of the comatose Yunis, telling him stories. The pin is the camp",
        "贝鲁特南部的难民营，1949 年由红十字会为 1948 年后来到这里的巴勒斯坦难民设立。埃利亚斯·扈利的《太阳之门》（1998）发生在营里破旧的“加利利医院”的一个房间：哈利勒几个月守在昏迷的尤尼斯床边，给他讲故事。图钉标在难民营"),
    b.ORIG("lb-beirut", "Beirut", "贝鲁特", *C("lb-beirut"),
        "Capital of Lebanon, on the Mediterranean. Layla Baalbaki's I Live (1958), published when she was 22, follows the rebellion of a young Beirut woman, Lina Fayyad, against her family and society; Hanan al-Shaykh's The Story of Zahra (1980) is set in Beirut before and during the civil war. The photo shows the Pigeon Rocks off the Corniche. The pin is the city",
        "黎巴嫩首都，在地中海边。莱拉·巴勒贝基 22 岁时出版的《我活着》（1958），写贝鲁特年轻女子莉娜·法雅德对家庭和社会的反叛；哈南·谢赫的《扎赫拉的故事》（1980）发生在内战前和内战中的贝鲁特。照片是滨海路外的鸽子岩。图钉标在城里"),
]

lines = [
    b.S("lb-pr-1", "the-prophet-gibran", "lb-gibran-museum", "The book as a whole", "全书",
        "After twelve years in the city of Orphalese, the prophet Almustafa sees the ship that will carry him home come into the harbour. The people beg him to stay, and the seeress Almitra asks him to speak to them before he goes; in 26 prose poems he answers their questions on love, marriage, children, work, joy and sorrow, freedom, friendship, religion and death, and then sails away.",
        "先知亚墨斯达法在阿法利斯城住了十二年，终于看见那艘要载他回乡的船驶进港口。人们求他留下，女预言者爱尔美差请他在离开前对众人讲话；在二十六篇散文诗里，他回答了人们关于爱、婚姻、孩子、工作、欢乐与悲哀、自由、友谊、宗教和死亡的问题，然后扬帆而去。",
        ["Almustafa"], ["亚墨斯达法"], W + "The_Prophet_(book)"),
    b.S("lb-gs-1", "gate-of-the-sun", "lb-shatila", "The novel as a whole", "全书",
        "In the Galilee Hospital of Shatila, the paramedic Khalil keeps vigil for months beside Yunis, an old fighter from Galilee who lies in a coma, and tells him stories to keep him alive: the stories of the villages and the people scattered in 1948, and of Yunis's own life, above all his love for his wife Nahilah, whom he met in secret over the years in a cave in Galilee he called Bab al-Shams, the Gate of the Sun.",
        "在沙提拉的加利利医院，医护员哈利勒几个月守在昏迷的老战士尤尼斯床边，给他讲故事，想让他活下去：讲 1948 年流散的村庄和人们，也讲尤尼斯自己的一生，尤其是他对妻子娜希拉的爱。多年里他们在加利利的一个山洞里秘密相会，尤尼斯把那里叫作“巴卜·沙姆斯”——太阳之门。",
        ["Gate of the Sun"], ["太阳之门"], "https://www.lrb.co.uk/v28/n22/jeremy-harding/jeremy-harding-goes-to-beirut-to-meet-the-novelist-elias-khoury ; https://jewishjournal.com/?p=12709"),
    b.S("lb-sz-1", "the-story-of-zahra", "lb-beirut", "The novel as a whole", "全书",
        "Zahra grows up in Beirut with her mother, father and brother, and her troubles with her family and her country bring her suffering and, in the end, death. She flees for a time to an uncle in an unnamed African country, but returns to Beirut as the civil war takes hold of the city.",
        "扎赫拉和父母、哥哥一起在贝鲁特长大，家庭和国家给她带来的困境让她受尽苦难，最终送了命。她一度逃到一个不具名的非洲国家投靠舅舅，又在内战席卷这座城市时回到了贝鲁特。",
        ["Zahra"], ["扎赫拉"], W + "The_Story_of_Zahra"),
    b.S("lb-il-1", "i-live-baalbaki", "lb-beirut", "The novel as a whole", "全书",
        "In the years after the Second World War, Lina Fayyad, a bold young woman of Beirut, tells in the first person of her protest against her father's authority and the rules of her community, and of her search for a life of her own. Baalbaki published it at 22, her first book.",
        "第二次世界大战之后的几年里，贝鲁特一个大胆的年轻女子莉娜·法雅德，用第一人称讲述她对父亲的权威和社群规矩的反抗，以及她对属于自己的生活的追寻。巴勒贝基出版这本书时只有 22 岁。",
        ["Lina Fayyad"], ["莉娜·法雅德"], W + "Layla_Baalbaki"),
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

HEAD = "// Lebanon, hand-written content (tools/content/batches/add_lb1.py, 2026-12-02).\n"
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
