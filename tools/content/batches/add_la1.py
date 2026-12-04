"""12-04: Laos (tools/selection/la.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No Lao national list was found, thegreatestbooks.org's Laos list holds only reportage
and history, and no book set here has two lines of evidence, so two books are taken as recognised classics (the
12-02 rule): Pang Kham's Sang Sinxay, one of the three masterpieces of Lao literature, and Colin Cotterill's The
Coroner's Lunch (Goodreads about 16,000).
Places, with the reason for each:
- Wat Haysoke, Vientiane: its doors are carved with scenes from Sang Sinxay (pilgrimage).
- Mahosot Hospital, Vientiane: where Dr Siri runs the morgue, and where Cotterill lived.
The map (data/la/geo.js) is Natural Earth admin-1: 17 provinces and Vientiane Prefecture (Xaisomboun, set up in
2013, is not drawn separately). Natural Earth gives Vientiane Prefecture and Vientiane Province the same ISO code, so
the regions are keyed by adm1_code and the prefecture is LA-VT.
Usage: python3 -I tools/content/batches/add_la1.py <app_dir> tools/content/batches/coords/add_la1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "la", DATE)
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
    BK("sang-sinxay", "Sang Sinxay", "信赛", "ສັງສິນໄຊ", "Pang Kham", "邦堪", "16th-17th century", "lo", True, ["Sinxay", "Sinsai", "Sang Sinsai", "Soumountha", "Nyak Koumphan", "Siho", "Sangthong"]),
    BK("coroners-lunch", "The Coroner's Lunch", "验尸官的午餐", None, "Colin Cotterill", "科林·科特里尔", "2004", "en", False, ["Dr. Siri Paiboun", "Siri Paiboun", "Dr Siri", "Nurse Dtui", "Mr Geung"]),
]
OLD = []

places = [
    b.PIL("la-wat-haysoke", "Wat Haysoke, Vientiane", "万象海索寺", *C("la-wat-haysoke"),
        "Buddhist temple in the centre of Vientiane, whose front doors and the window panels on its right side are carved with scenes from Sang Sinxay. The epic, by a poet known only as Pang Kham, was written in the kingdom of Lan Xang some time between the mid-16th and the end of the 17th century, when the arts flourished in Vientiane, and is counted one of the three masterpieces of Lao literature; Laos has no national list, so it is taken as a recognised classic. Its scenes are also found on temples elsewhere in Laos and in the Isan region of Thailand. The photo shows the temple. The pin is the temple",
        "万象市中心的一座佛寺，正门和右侧的窗板上刻着《信赛》里的场景。这部史诗的作者只知道名叫邦堪，大约写于 16 世纪中叶到 17 世纪末之间的澜沧王国，那时万象的艺术十分繁荣；它被视为老挝文学的三大杰作之一。老挝没有本国名单，所以作为公认的经典破例收入。老挝其他地方和泰国伊桑地区的寺庙里也能看到它的场景。照片是这座寺庙。图钉标在寺里",
        ["sang-sinxay"]),
    b.ORIG("la-mahosot", "Mahosot Hospital, Vientiane", "万象玛霍索医院", *C("la-mahosot"),
        "Hospital on Quai Fa Ngum by the Mekong in Vientiane, founded in 1903. Colin Cotterill, a British-Australian teacher who worked in Laos, lived here while collecting the material for his Dr Siri mysteries, and it is where the fictional Dr Siri Paiboun runs the national morgue. The first, The Coroner's Lunch (2004), was a finalist for the Barry Award for best first novel and has about 16,000 Goodreads ratings; Laos has no national list, so it is taken as a widely read classic. The photo shows the hospital. The pin is the hospital",
        "万象湄公河畔法昂码头路上的一家医院，建于 1903 年。曾在老挝工作的英澳籍教师科林·科特里尔为写西里医生系列推理小说收集材料时就住在这里，小说里的西里·派本医生也在这里主管全国唯一的停尸房。系列第一部《验尸官的午餐》（2004）入围巴里奖最佳处女作，Goodreads 上约有 1.6 万人评分；老挝没有本国名单，所以作为广为人知的经典破例收入。照片是这家医院。图钉标在医院"),
]

lines = [
    b.S("la-siri-1", "coroners-lunch", "la-mahosot", "The novel as a whole", "全书",
        "It is 1976. The royal family has been deposed, most of the educated classes have fled across the Mekong, and the communists are in charge. Dr Siri Paiboun, seventy-two, a Party member more by convenience than conviction, wanted to retire, but as the only doctor left in Laos he is made the national coroner, with no training in pathology and almost no equipment. With his sharp nurse Dtui and his loyal morgue assistant Mr Geung, he faces his first cases: the wife of a senior Party official, who has died suddenly, and the bodies of Vietnamese soldiers, bearing signs of torture, that rise to the surface of a Lao lake. As officials press him to sign off quickly, Siri finds that the dead visit him in his dreams and leave him clues, and that he himself is bound up with the spirit world.",
        "1976 年。王室已被废黜，受过教育的人大多逃过了湄公河，共产党掌了权。七十二岁的西里·派本医生入党更多是图方便而不是出于信仰，本想退休，却因为是老挝仅剩的医生而被任命为全国验尸官——他没学过病理，手头也几乎没有设备。他和精明的护士杜依、忠心的停尸房助手耿先生一起，接手了头几桩案子：一位党的高级官员的妻子突然死去；几具带着酷刑痕迹的越南士兵尸体浮上了老挝一个湖的水面。官员们催他赶快签字结案，西里却发现死者会到他的梦里来，给他留下线索，而他自己也和灵界纠缠在一起。",
        ["Dr Siri"], ["西里"], W + "The_Coroner%27s_Lunch ; https://www.wyomingpublicmedia.org/2008-08-14/in-colin-cotterills-laos-dead-men-do-tell-tales ; https://jclao.com/?p=13244 ; https://rainier96.blogspot.com/2016/02/the-coroners-lunch.html"),
    b.S("la-sinxay-1", "sang-sinxay", "la-wat-haysoke", "The epic as a whole", "全诗",
        "Soumountha, sister of King Kousarath of Muang Pengchan, is carried off by Nyak Koumphan, ruler of a distant kingdom of ogres. An abbot tells the king that only someone of the lineage of the Buddha or Indra can defeat the demon, and the king prays for extraordinary sons. His wife Nang Chanta bears Siho, a boy with the body of a lion and the head of an elephant; Sinxay and Sangthong are born to him too, while six other wives give birth to ordinary sons. When they are grown, the king sends the brothers on the quest. Meeting a giant snake, the six flee in terror, while Sinxay and Siho kill it; Sinxay leaves Siho to guard them and goes on with Sangthong past many obstacles to Koumphan's palace. There they find Soumountha in love with the demon and unwilling to come home; they lead her away, defeat the ogre armies and win back her daughter from the king of the nagas. Sinxay at last becomes king.",
        "芒彭占国王古萨拉的妹妹苏蒙塔，被远方夜叉国的国王夜叉坤潘掳走了。一位住持告诉国王，只有佛陀或因陀罗血脉的人才能打败这个恶魔，国王于是祈求得到非凡的儿子。王后南占塔生下了狮身象头的西霍；国王也得了信赛和桑通两个儿子，另外六位王后则都生了普通的儿子。孩子们长大后，国王派兄弟们去营救姑母。途中遇到一条巨蛇，六个兄弟吓得逃走，信赛和西霍杀死了巨蛇；信赛留下西霍保护他们，自己和桑通历经重重险阻来到坤潘的宫殿。他们发现苏蒙塔已经爱上了恶魔，不愿回家；兄弟俩把她带走，打败了夜叉大军，又从那伽王手里救回了她的女儿。信赛最后成了国王。",
        ["Sinxay"], ["信赛"], W + "Sang_Sinxay"),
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

HEAD = "// Laos, hand-written content (tools/content/batches/add_la1.py, 2026-12-04).\n"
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
