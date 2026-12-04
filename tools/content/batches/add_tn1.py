"""12-03: Tunisia (tools/selection/tn.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Tunisian national
list was found; as for the other Arab countries, the Arab Writers Union's 105 best Arabic novels of the 20th century
(A1), Banipal's 100 best Arabic novels (A2) and The National's most important novels of the 20th and 21st centuries
(A3) count as A lists, and the International Prize for Arabic Fiction counts as C. Two books qualify: Thus Spoke Abu
Huraira (9th on the Arab Writers Union list) and The Italian (A3, IPAF 2015). Albert Memmi's The Pillar of Salt (A3
only) is taken as a recognised classic (no national list, so the 12-02 rule on classics applies).
Places, with the reason for each:
- Tazarka (author's place): Messadi's birthplace; his novel's only setting is an imagined Mecca.
- Tunis: The Italian, and the Jewish quarter and lycee of The Pillar of Salt.
The map (data/tn/geo.js) is Natural Earth admin-1 (23 governorates; Ariana is not a separate unit there), which matches
Tunisia's outline in the China view.
Usage: python3 -I tools/content/batches/add_tn1.py <app_dir> tools/content/batches/coords/add_tn1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "tn", DATE)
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
    BK("thus-spoke-abu-huraira", "Thus Spoke Abu Huraira", "阿布·胡莱赖如是说", "حدّث أبو هريرة قال", "Mahmoud Messadi", "马哈茂德·米萨迪", "1973", "ar", False, ["Haddatha Abu Hurayra Qal", "Abu Hurayra"]),
    BK("the-italian-mabkhout", "The Italian", "意大利人", "الطلياني", "Shukri Mabkhout", "舒克里·马布胡特", "2014", "ar", False, ["Al-Talyani", "El-Talyani", "Abdel Nasser", "Zeina"]),
    BK("the-pillar-of-salt", "The Pillar of Salt", "盐柱", "La Statue de sel", "Albert Memmi", "阿尔贝·梅米", "1953", "fr", False, ["La Statue de sel", "Alexandre Mordekhai Benillouche", "Hara"]),
]
OLD = []

places = [
    b.PIL("tn-tazarka", "Tazarka: Mahmoud Messadi's birthplace", "塔扎尔卡：马哈茂德·米萨迪的出生地", *C("tn-tazarka"),
        "Coastal town in Nabeul governorate, on the Cap Bon peninsula, beside a wetland that is now a nature reserve. Mahmoud Messadi (1911–2004) was born here; he became Tunisia's minister of education (1958–1968), minister of culture and later speaker of parliament. His philosophical novel Thus Spoke Abu Huraira, begun in the late 1930s and published in 1973, is ninth on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century. Its only setting is a Mecca of the author's imagining, so the pin is his birthplace. The photo shows black-winged stilts over the Tazarka nature reserve. The pin is the town",
        "纳布勒省邦角半岛上的海边小城，旁边一片湿地如今是自然保护区。马哈茂德·米萨迪（1911—2004）生在这里，后来当过突尼斯教育部长（1958—1968）、文化部长和议长。他的哲理小说《阿布·胡莱赖如是说》20 世纪 30 年代末动笔，1973 年出版，在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 9。书里唯一的地点是作者想象中的麦加，所以图钉标在他的出生地。照片是塔扎尔卡自然保护区上空飞过的黑翅长脚鹬。图钉标在城里",
        ["thus-spoke-abu-huraira"]),
    b.ORIG("tn-tunis", "Tunis", "突尼斯城", *C("tn-tunis"),
        "Capital of Tunisia, whose walled medina, the old Arab city, has been a UNESCO World Heritage Site since 1979. Albert Memmi (1920–2020) grew up on the edge of the Hara, the old Jewish quarter of the city, and won a place at the Lycée Carnot; his autobiographical first novel, The Pillar of Salt (1953), published with a preface by Albert Camus and on The National's list of the most important novels of the Arab world in the 20th century, follows its hero from those alleys to the lycée. Shukri Mabkhout, born in 1962 and later head of Manouba University, set The Italian (2014), winner of the International Prize for Arabic Fiction in 2015 and on The National's 21st-century list, among the students, leftists and journalists of Tunis in the last years of Bourguiba and the first of Ben Ali. The photo shows the roofs of the medina. The pin is the city",
        "突尼斯首都，城墙环绕的麦地那（阿拉伯老城）1979 年列入联合国教科文组织世界遗产。阿尔贝·梅米（1920—2020）在城里老犹太区“哈拉”的边上长大，后来考进卡诺中学；他带自传色彩的第一部小说《盐柱》（1953）由加缪作序，进了《国民报》“20 世纪阿拉伯世界最重要的小说”名单，写主人公从那些小巷走进那所中学。1962 年出生、后来当上马努巴大学校长的舒克里·马布胡特，把《意大利人》（2014）放在布尔吉巴执政末年和本·阿里上台之初突尼斯城的学生、左派和记者中间；这部小说获 2015 年阿拉伯小说国际奖，也进了《国民报》21 世纪名单。照片是麦地那的屋顶。图钉标在城里"),
]

lines = [
    b.S("tn-ah-1", "thus-spoke-abu-huraira", "tn-tazarka", "The novel as a whole", "全书",
        "Abu Huraira lives in Mecca, where religion sets the pattern of every social tie. On a trip with a friend he comes upon a girl and a boy dancing naked; he tries to resist, going back to prayer and family life, but in the end he leaves Mecca for a journey into pleasure and the search for himself. The book is made of twenty-two tales told in the manner of the hadith, the sayings handed down from narrator to narrator, and its characters stand for types and ideas.",
        "阿布·胡莱赖住在麦加，那里宗教规定着一切社会关系。他和一个朋友出门，撞见一个姑娘和一个少年赤身裸体地跳舞；他想抵挡诱惑，回到祈祷和家庭生活中去，但最后还是离开麦加，踏上一条追求欢乐、寻找自我的路。全书由二十二个故事组成，用圣训那种由一代代传述人转述的方式讲出来，书中人物各自代表一种类型、一种观念。",
        ["Mecca"], ["麦加"], "https://leila-arabicliterature.com/?p=2702 ; https://en.wikipedia.org/wiki/Mahmoud_Messadi ; https://thegreatestbooks.org/books/15520"),
    b.S("tn-ps-1", "the-pillar-of-salt", "tn-tunis", "The novel as a whole", "全书",
        "Alexandre Mordekhai Benillouche, eldest son of a poor saddler and an illiterate Berber mother, grows up in an alley of the poor Jewish quarters of Tunis under French rule. A scholarship sends him to the French lycée, where French culture, and a teacher who seems living proof that a poor African boy can remake himself, promise a way out; but as a Jew in a Muslim country and an African among the French he belongs nowhere. In the Second World War he is sent to a labour camp and escapes back to Tunis.",
        "亚历山大·莫德海·贝尼卢什是一个穷马鞍匠和一个不识字的柏柏尔母亲的长子，在法国统治下突尼斯城贫穷的犹太街区的一条小巷里长大。一份奖学金把他送进了法国人的中学，法国文化，还有一位让他相信穷苦的非洲孩子也能脱胎换骨的老师，似乎给他指了一条出路；可他是穆斯林国家里的犹太人，是法国人中间的非洲人，哪里都不属于。二战期间他被送进劳工营，又逃回了突尼斯城。",
        ["Tunis"], ["突尼斯城"], "https://lrb.co.uk/the-paper/v42/n16/adam-shatz/on-albert-memmi ; https://www.librarything.com/work/29350 ; https://yadvashem.org/education/educational-materials/books/pillar-salt ; https://encyclopedia.com/arts/culture-magazines/pillar-salt"),
    b.S("tn-it-1", "the-italian-mabkhout", "tn-tunis", "The novel as a whole", "全书",
        "In the summer of 1990, at the funeral of Hajj Mahmoud, head of a respected Tunis family, his son Abdel Nasser, nicknamed the Italian for his film-star looks, attacks the imam at the graveside. A friend sets out to explain why, retracing Abdel Nasser's life: a law student and leader in the students' union in the last years of Bourguiba, caught between Islamists and leftists; his love for Zeina, a brilliant, rebellious philosophy student from a Berber village in the north-west; his rise as a journalist on a government paper after the change of power in 1987; and the slow collapse of their marriage.",
        "1990 年夏天，突尼斯城一个受人尊敬的人家的家长哈只·马哈茂德出殡，他的儿子、因为长得像电影明星而被叫作“意大利人”的阿卜杜·纳赛尔，在墓边动手打了伊玛目。一个朋友想弄明白其中的缘故，回头讲述阿卜杜·纳赛尔的一生：布尔吉巴执政末年，他是法律系学生、学生会领袖，夹在伊斯兰主义者和左派之间；他爱上了来自西北部柏柏尔村庄、聪明叛逆的哲学系学生泽娜；1987 年政权更替之后，他在一家官方报纸上一路升为出色的记者；而他们的婚姻慢慢走向破裂。",
        ["Tunis"], ["突尼斯城"], "https://arabicfiction.org/en/node/24 ; https://www.marefa.org/%D8%A7%D9%84%D8%B7%D9%84%D9%8A%D8%A7%D9%86%D9%8A ; https://themodernnovel.org/?p=34761 ; https://www.alarabiya.net/culture-and-art/2015/05/02/-الطلياني-رواية-عن-الوجع-التونسي-ترشح-لجائزة-بوكر-العربية-"),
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

HEAD = "// Tunisia, hand-written content (tools/content/batches/add_tn1.py, 2026-12-03).\n"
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
