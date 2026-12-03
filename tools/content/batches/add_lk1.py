"""12-03: Sri Lanka (tools/selection/lk.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and said on 12-03 that fewer is fine where few qualify). No national list of Sri
Lankan books was found. Two books qualify under the rules: The Seven Moons of Maali Almeida (Booker Prize 2022,
Goodreads) and Anil's Ghost (Giller Prize 2000, Goodreads). As the reader decided on 12-02, a recognised classic is taken
as an exception: Martin Wickramasinghe's Gamperaliya, the founding modern Sinhala novel. All given as scene notes.
Places, with the reason for each:
- Beira Lake, Colombo: where Maali's body sinks.  - Bandarawela: where Sailor's skeleton is found in Anil's Ghost.
- Koggala: the setting of Gamperaliya and Wickramasinghe's birthplace.
The map (data/lk/geo.js) is Natural Earth admin-1 (25 districts), which matches Sri Lanka's outline in the China view.
Usage: python3 -I tools/content/batches/add_lk1.py <app_dir> tools/content/batches/coords/add_lk1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "lk", DATE)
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
    BK("the-seven-moons-of-maali-almeida", "The Seven Moons of Maali Almeida", "马里·阿尔梅达的七个月亮", None, "Shehan Karunatilaka", "谢翰·卡鲁那提拉卡", "2022", "en", False, ["Maali Almeida", "Chats with the Dead"]),
    BK("anils-ghost", "Anil's Ghost", "阿尼尔的鬼魂", None, "Michael Ondaatje", "迈克尔·翁达杰", "2000", "en", False, ["Anil Tissera", "Sarath", "Sailor"]),
    BK("gamperaliya", "Gamperaliya (The Uprooted)", "乡村巨变", "ගම්පෙරළිය", "Martin Wickramasinghe", "马丁·维克拉马辛哈", "1944", "si", False, ["Gamperaliya", "Piyal", "Nanda", "Uprooted"]),
]
OLD = []

places = [
    b.ORIG("lk-beira-lake", "Beira Lake, Colombo", "科伦坡贝拉湖", *C("lk-beira-lake"),
        "Lake in the centre of Colombo. Shehan Karunatilaka's The Seven Moons of Maali Almeida, winner of the Booker Prize in 2022, opens in Colombo in 1990, in the middle of the civil war: the war photographer Maali Almeida wakes up dead in what looks like a celestial visa office, while his dismembered body sinks in Beira Lake, and he has no idea who killed him. The photo shows the lake. The pin is the lake",
        "科伦坡市中心的湖。谢翰·卡鲁那提拉卡的《马里·阿尔梅达的七个月亮》获 2022 年布克奖，故事开始于 1990 年内战中的科伦坡：战地摄影师马里·阿尔梅达醒来发现自己已经死了，身在一个像是天上签证处的地方，而他被肢解的尸体正沉入贝拉湖，他不知道是谁杀了他。照片是这片湖。图钉标在湖上"),
    b.ORIG("lk-bandarawela", "Bandarawela", "班达拉韦拉", *C("lk-bandarawela"),
        "Hill town in Uva province, in the tea country of the central highlands. In Michael Ondaatje's Anil's Ghost (2000), winner of the Giller Prize, the forensic pathologist Anil Tissera, back in Sri Lanka after years abroad, drives with the archaeologist Sarath towards Bandarawela, where skeletons have been found; one of them, which they call Sailor, is recent, and they set out to prove who he was and who killed him. The photo shows the Peace Pagoda at Bandarawela. The pin is the town",
        "乌沃省的山城，在中部高地的茶区里。迈克尔·翁达杰的《阿尼尔的鬼魂》（2000）获吉勒奖：法医病理学家阿尼尔·蒂塞拉在国外多年后回到斯里兰卡，和考古学家萨拉特一起驱车前往发现了骸骨的班达拉韦拉；其中一具他们叫作“水手”的骸骨是新近的，两人着手查明他是谁、是谁杀了他。照片是班达拉韦拉的和平塔。图钉标在城里"),
    b.ORIG("lk-koggala", "Koggala", "科格勒", *C("lk-koggala"),
        "Coastal town in the south near Galle, where Martin Wickramasinghe was born in 1890; his family home is now a folk museum. His Gamperaliya (1944), widely held to be the first Sinhala novel with a serious intent that can be compared with the great modern novels, is set in Koggala in the early twentieth century and follows the decline of an old landed family as the commercial world of the city reaches the village. The photo shows the coast at Koggala. The pin is the town",
        "南部海岸、加勒附近的小镇，马丁·维克拉马辛哈 1890 年生在这里，他的老家如今是民俗博物馆。他的《乡村巨变》（1944）被普遍认为是第一部可以和现代世界名著相比的严肃僧伽罗语小说，故事发生在 20 世纪初的科格勒，写一个老地主家族在城市商业世界进入村庄时的衰落。照片是科格勒的海岸。图钉标在镇上"),
]

lines = [
    b.S("lk-sm-1", "the-seven-moons-of-maali-almeida", "lk-beira-lake", "The novel as a whole", "全书",
        "Maali Almeida, photographer, gambler and closeted gay man, finds himself dead in Colombo in 1990, at a time when scores are settled by death squads, suicide bombers and hired thugs, so the list of suspects is long. He has seven moons in the afterlife to reach the man and the woman he loves most and lead them to a hidden stash of photographs of the war's atrocities that could bring down the powerful.",
        "马里·阿尔梅达——摄影师、赌徒、没有出柜的同性恋——1990 年在科伦坡死了。那个年代，恩怨靠敢死队、自杀式炸弹和雇来的打手了结，嫌疑人的名单长得让人泄气。他在阴间只有七个月亮的时间，要设法联系上他最爱的那个男人和那个女人，引他们找到一批藏起来的战争暴行照片，这些照片足以让当权者倒台。",
        ["Colombo"], ["科伦坡"], "https://en.wikipedia.org/wiki/The_Seven_Moons_of_Maali_Almeida ; https://blackwells.co.uk/bookshop/product/Siete-Lunas-De-Maali-Almeida-Las-by-Shehan-Karunatilaka/9788492919390"),
    b.S("lk-ag-1", "anils-ghost", "lk-bandarawela", "'Sarath'", "《萨拉特》",
        "Among the skeletons found near Bandarawela, Anil and Sarath single out one they call Sailor, and Anil works on him there, sleeping all night in a chair beside the table where he lies. Believing him a recent victim of the war, they travel across the country to give him a name, helped by Sarath's old teacher Palipana and by Ananda, an artist who rebuilds Sailor's face; the novel ends with Ananda carving the eyes of a Buddha statue.",
        "在班达拉韦拉附近发现的骸骨里，阿尼尔和萨拉特挑出了他们称为“水手”的一具；阿尼尔就在那里研究它，整夜睡在停放骸骨的桌子旁的椅子上。他们认定这是战争中新近的受害者，于是穿越全国去为他找回名字，帮忙的有萨拉特的老师帕利帕纳，还有为“水手”重塑面容的艺人阿南达；小说结尾，阿南达在为一尊佛像雕刻眼睛。",
        ["Bandarawela"], ["班达拉韦拉"], "https://en.wikipedia.org/wiki/Anil%27s_Ghost ; https://ocw.mit.edu/courses/21l-002-foundations-of-western-culture-ii-fall-2002/ec9745f9bf95226495c7cbf1ad9698b9_outline3.pdf ; https://www.nybooks.com/articles/2000/11/02/a-passage-to-colombo/"),
    b.S("lk-gp-1", "gamperaliya", "lk-koggala", "The novel as a whole", "全书",
        "In Koggala early in the twentieth century, Piyal, a young man of lower standing, teaches English to Anula and Nanda, the daughters of Muhandiram Kaisaruwaththa, at their ancestral manor. He falls in love with Nanda, but her family marries her to Jinadasa, of their own caste. Piyal leaves for Colombo and grows rich; the Muhandiram dies, the family sinks, Jinadasa fails in business and dies poor, and in the end Piyal marries Nanda and takes her to live in the city.",
        "20 世纪初的科格勒，出身较低的年轻人皮亚尔在祖传大宅里教穆罕迪拉姆·凯萨鲁瓦塔的两个女儿阿努拉和南达英语。他爱上了南达，但她家把她嫁给了同一种姓的吉纳达萨。皮亚尔去科伦坡发了财；穆罕迪拉姆死了，家道中落，吉纳达萨生意失败、潦倒而死，最后皮亚尔娶了南达，带她到城里生活。",
        ["Koggala"], ["科格勒"], "https://en.wikipedia.org/wiki/Gamperaliya_(novel)"),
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

HEAD = "// Sri Lanka, hand-written content (tools/content/batches/add_lk1.py, 2026-12-03).\n"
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
