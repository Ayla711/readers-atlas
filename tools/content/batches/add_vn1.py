"""12-02: Vietnam (tools/selection/vn.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). The two lists come from one poll, Zzz Review's 50 best Vietnamese novels of the
20th century (autumn 2022): one ranked by 149 writers, poets, translators and critics, one by 339 readers. Seven novels
are in both top tens; four of them (The Crossroads and the Street Lamps, Time Far Past, Chết mòn/Sống mòn and A Tale for
2000) have no place we could confirm and wait. Three foreign books qualify: Duras's The Lover, Greene's The Quiet
American and Nguyen's The Sympathizer (already in the atlas, at its Los Angeles places). All given as scene notes.
Places, with the reason for each:
- Hanoi: The Sorrow of War (Kien writes in his Hanoi flat) and Dumb Luck are set in the city.
- Haiphong: Bỉ vỏ (The Pickpocket's Wife) follows Tám Bính into the underworld of Haiphong.
- Sa Đéc: the girl of The Lover crosses the Mekong from her family home here.
- Hotel Continental, Saigon: the hotel of The Quiet American.
- Saigon (Ho Chi Minh City): The Sympathizer opens with the fall of Saigon.
The map of Vietnam (data/vn/geo.js) is built from Natural Earth admin-1: the 63 provinces and cities before the
merger of July 2025; three wrong names in Natural Earth are corrected (VN-39 Đồng Nai, VN-53 Bắc Kạn, VN-66 Hưng Yên).
Usage: python3 -I tools/content/batches/add_vn1.py <app_dir> tools/content/batches/coords/add_vn1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "vn", DATE)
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

VI = "https://vi.wikipedia.org/wiki/"
books = [
    BK("sorrow-of-war", "The Sorrow of War", "战争哀歌", "Nỗi buồn chiến tranh", "Bảo Ninh", "保宁", "1990", "vi", False, ["Nỗi buồn chiến tranh", "Kien", "Phuong", "Jungle of Screaming Souls"]),
    BK("dumb-luck", "Dumb Luck", "红运", "Số đỏ", "Vũ Trọng Phụng", "武重凤", "1936", "vi", True, ["Số đỏ", "Red-Haired Xuân", "Xuân Tóc Đỏ"]),
    BK("bi-vo", "The Pickpocket's Wife", "扒手之妻", "Bỉ vỏ", "Nguyên Hồng", "元鸿", "1938", "vi", False, ["Bỉ vỏ", "Tám Bính", "Năm Sài Gòn"]),
    BK("the-lover-duras", "The Lover", "情人", "L'Amant", "Marguerite Duras", "玛格丽特·杜拉斯", "1984", "fr", False, ["L'Amant", "Huỳnh Thủy Lê"]),
    BK("the-quiet-american", "The Quiet American", "文静的美国人", None, "Graham Greene", "格雷厄姆·格林", "1955", "en", False, ["Fowler", "Pyle", "Phuong"]),
]
OLD = ["the-sympathizer"]   # already in the atlas (data/us)

places = [
    b.ORIG("vn-hanoi", "Hanoi", "河内", *C("vn-hanoi"),
        "Capital of Vietnam, on the Red River. Vũ Trọng Phụng's Dumb Luck (serialised from 1936), which the 2022 Zzz Review poll ranked second among the century's Vietnamese novels, satirises the Westernising petty bourgeoisie of colonial Hanoi; Bảo Ninh's The Sorrow of War (1990), ranked first, is written by Kien in his Hanoi flat years after the war. The photo shows Hoàn Kiếm Lake. The pin is the city",
        "越南首都，在红河边。武重凤的《红运》（1936 年起连载）在 2022 年 Zzz Review 的评选中名列 20 世纪越南长篇第二，讽刺的是殖民时期河内追逐欧化的小资产阶级；名列第一的保宁《战争哀歌》（1990），是阿坚在战后多年于河内的寓所里写下的。照片是还剑湖。图钉标在城里"),
    b.ORIG("vn-haiphong", "Haiphong", "海防", *C("vn-haiphong"),
        "Port city of northern Vietnam. In Nguyên Hồng's Bỉ vỏ (1938), Tám Bính, a country girl abandoned with a child, runs away to Haiphong, is ransomed out of a brothel by Năm Sài Gòn, the boss of the city's underworld, and becomes a thief's wife. The photo shows the Haiphong Opera House. The pin is the city",
        "越南北部的港口城市。元鸿的《扒手之妻》（1938）里，乡下姑娘八炳被人抛弃，逃到海防，被海防黑道头子五西贡从妓院赎出，成了一个贼的妻子。照片是海防大剧院。图钉标在城里"),
    b.ORIG("vn-sa-dec", "Sa Đéc", "沙沥", *C("vn-sa-dec"),
        "Town in the Mekong Delta. In Marguerite Duras's The Lover (1984, Prix Goncourt), a fifteen-year-old French girl, crossing the Mekong by ferry in 1929 from her family's home in Sa Đéc to her boarding school in Saigon, meets the 27-year-old son of a rich Chinese businessman. Duras's real lover was Huỳnh Thủy Lê, whose family house in Sa Đéc can still be visited. The photo shows that house. The pin is the town",
        "湄公河三角洲的小城。玛格丽特·杜拉斯的《情人》（1984，龚古尔奖）里，1929 年，一个十五岁的法国女孩从沙沥的家乘渡轮过湄公河，回西贡的寄宿学校，遇见了一位华人富商二十七岁的儿子。杜拉斯真实的情人名叫黄水梨，他家在沙沥的老宅至今可以参观，照片就是这座宅子。图钉标在城里",
        region="VN-45"),
    b.ORIG("vn-continental", "Hotel Continental, Saigon", "西贡大陆酒店", *C("vn-continental"),
        "Colonial-era hotel in the centre of Ho Chi Minh City. Graham Greene stayed here for long periods in room 214 while reporting on the French war, and the hotel features prominently in The Quiet American (1955), narrated by the British journalist Thomas Fowler. The pin is the hotel",
        "胡志明市中心一家殖民时代的老酒店。格雷厄姆·格林报道法国人的战争时，长期住在这里的 214 号房，《文静的美国人》（1955）里这家酒店的戏份很重，小说的叙述者是英国记者托马斯·福勒。图钉标在酒店"),
    b.ORIG("vn-saigon", "Saigon (Ho Chi Minh City)", "西贡（胡志明市）", *C("vn-saigon"),
        "Largest city of Vietnam, called Saigon until 1976. Viet Thanh Nguyen's The Sympathizer (2015, Pulitzer Prize 2016), published forty years to the month after the fall of Saigon, opens in the city in April 1975 as the South Vietnamese government collapses. The photo shows the Central Post Office. The pin is the city",
        "越南第一大城，1976 年以前叫西贡。阮清越的《同情者》（2015，2016 年普利策奖）出版时恰逢西贡陷落四十周年，小说开篇就是 1975 年 4 月南越政府崩溃时的西贡。照片是中心邮局。图钉标在城里"),
]

lines = [
    b.S("vn-sw-1", "sorrow-of-war", "vn-hanoi", "The novel as a whole", "全书",
        "In 1976 Kien, a former scout of the 27th Battalion, rides with a team gathering the remains of fallen soldiers into the \"Jungle of Screaming Souls\" in the Central Highlands, where his battalion was all but wiped out. Back in his Hanoi flat, he writes and rewrites, out of order, his war and his love for his childhood sweetheart Phuong, until one day he leaves without a word.",
        "1976 年，第 27 营的前侦察兵阿坚随收殓阵亡将士遗骨的小队，乘车进入西原的“招魂丛林”，他的营几乎全军覆没在那里。回到河内的寓所后，他打乱时序，一遍遍写他的战争，写他和青梅竹马的阿芳的爱情，直到有一天不告而别。",
        ["Jungle of Screaming Souls"], ["招魂丛林"], W + "The_Sorrow_of_War ; https://www.supersummary.com/the-sorrow-of-war/pages-76-108 ; https://www.counterpunch.org/2021/05/28/the-long-silence-of-bao-ninh/"),
    b.S("vn-dl-1", "dumb-luck", "vn-hanoi", "The novel as a whole", "全书",
        "Red-Haired Xuân, a street urchin who picks up balls at a tennis court, is taken up by the widow Phó Đoan, set to work in the Europeanisation tailor's shop, and rises by sheer luck through the fashionable society of 1930s Hanoi. A chapter of it, \"Xuân Tóc Đỏ Saves the Nation\", is read in Vietnamese twelfth-grade literature.",
        "红发阿春本是网球场上捡球的街头混混，被寡妇副端太太看中，安排到“欧化”裁缝店做事，凭着一路好运，混进了 1930 年代河内的上流社会。书中一章《红发阿春救国》被选入越南十二年级语文课本。",
        ["Red-Haired Xuân"], ["红发阿春"], W + "Dumb_Luck_(novel) ; " + VI + "S%E1%BB%91_%C4%91%E1%BB%8F"),
    b.S("vn-bv-1", "bi-vo", "vn-haiphong", "The novel as a whole", "全书",
        "Tám Bính, a village girl seduced and left with a child, runs away to Haiphong hoping to find her lover. Ransomed from a brothel by Năm Sài Gòn, the boss of the city's thieves, she becomes his wife and a thief herself; even when she finds a quiet life with another man, she is pulled back into the underworld, longing all the while for an honest life.",
        "乡下姑娘八炳被人引诱后怀了孩子，又被抛弃，她逃到海防，想找到那个情人。海防贼帮的头子五西贡把她从妓院赎出来，她做了他的妻子，自己也当了贼；后来她跟了另一个男人，过上安稳日子，却又被拉回黑道，心里始终渴望着清白的生活。",
        ["Tám Bính"], ["八炳"], VI + "B%E1%BB%89_v%E1%BB%8F"),
    b.S("vn-lo-1", "the-lover-duras", "vn-sa-dec", "The novel as a whole", "全书",
        "On the ferry across the Mekong, a fifteen-year-old girl from a poor French family catches the eye of a wealthy young Chinese man; their secret affair in Saigon runs against her family and his father alike. Duras wrote it at seventy, fifty-five years after she met Huỳnh Thủy Lê.",
        "在横渡湄公河的渡轮上，一个出身法国穷人家的十五岁女孩，引起了一个华人富家青年的注意；他们在西贡秘密幽会，既违背她的家人，也违背他父亲的意愿。杜拉斯七十岁时写下这本书，距她遇见黄水梨已经五十五年。",
        ["ferry"], ["渡轮"], W + "The_Lover_(Duras_novel)"),
    b.S("vn-qa-1", "the-quiet-american", "vn-continental", "The novel as a whole", "全书",
        "Thomas Fowler, a British journalist in his fifties who has covered the French war for more than two years, tells of Alden Pyle, a young American so sure of his ideas about a \"third force\" that he cannot see the harm he brings, and of Phuong, the young Vietnamese woman both men want. Greene conceived the book in 1951, driving back to Saigon from Bến Tre with an American aid worker.",
        "五十多岁的英国记者托马斯·福勒报道法国人的战争已经两年多。他讲述年轻的美国人奥尔登·派尔——此人对“第三种力量”的设想深信不疑，看不见自己带来的灾难——以及两个男人都想要的越南姑娘阿凤。1951 年格林和一位美国援助人员从槟椥开车回西贡，路上萌生了写这本书的念头。",
        ["third force"], ["第三种力量"], W + "The_Quiet_American ; " + W + "Hotel_Continental_Saigon"),
    b.S("vn-sy-1", "the-sympathizer", "vn-saigon", "The opening", "开篇",
        "In April 1975, as Saigon falls, the unnamed narrator, a captain and aide-de-camp to a South Vietnamese general but secretly a communist agent, arranges a last-minute flight out for the General, himself and his best friend Bon. The rest of the book, told as a forced confession, follows them into exile in Los Angeles and back.",
        "1975 年 4 月西贡陷落之际，无名的叙述者——一位南越将军的上尉副官，暗中却是共产党的特工——为将军、他自己和他最好的朋友阿邦安排了最后一班撤离的飞机。全书以被迫写下的供词形式，跟着他们流亡洛杉矶，又辗转回来。",
        ["Saigon falls"], ["西贡陷落"], W + "The_Sympathizer"),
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

HEAD = "// Vietnam, hand-written content (tools/content/batches/add_vn1.py, 2026-12-02).\n"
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
