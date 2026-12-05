"""12-05: Liberia (tools/selection/lr.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Liberian national list was found, so both books are taken as recognised classics
(the 12-02 rule): Helene Cooper's memoir The House at Sugar Beach (2008; National Book Critics Circle Award finalist)
and Graham Greene's travel book Journey Without Maps (1936). Places, with the reason for each:
- Monrovia: Cooper's house at Sugar Beach stood eleven miles outside the city (memoir); the pin is the city.
- Ganta: on Greene's route, where he crossed into and out of French Guinea (travel book).
Allah Is Not Obliged (Kourouma) is set partly in Liberia but its places could not be checked, so it waits.
The map (data/lr/geo.js) is Natural Earth admin-1: fifteen counties (Natural Earth's placeholder codes for Gbarpolu and
River Gee are replaced by LR-GP and LR-RG).
Usage: python3 -I tools/content/batches/add_lr1.py <app_dir> tools/content/batches/coords/add_lr1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "lr", DATE)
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
    BK("the-house-at-sugar-beach", "The House at Sugar Beach", "糖滩之屋", None, "Helene Cooper", "海伦·库珀", "2008", "en", False),
    BK("journey-without-maps", "Journey Without Maps", "没有地图的旅行", None, "Graham Greene", "格雷厄姆·格林", "1936", "en", False),
]
OLD = []

places = [
    b.ORIG("lr-monrovia", "Monrovia", "蒙罗维亚", *C("lr-monrovia"),
        "Capital of Liberia, founded in the 1820s by freed slaves from the United States. Helene Cooper, born here in 1966 into one of the old Americo-Liberian families descended from those settlers, grew up in a twenty-two-room house her father built by the ocean at Sugar Beach, eleven miles outside the city, until the military coup of 1980 drove the family to America when she was thirteen. Her memoir The House at Sugar Beach (2008) was a finalist for the National Book Critics Circle Award; she later shared a Pulitzer Prize with colleagues at The New York Times for reporting on the Ebola epidemic of 2014. Liberia has no national list that can be used, so the memoir is taken as a recognised classic. The photo shows a fishing canoe on the shore at Monrovia. The pin is the city",
        "利比里亚首都，19 世纪 20 年代由来自美国的获释奴隶建立。海伦·库珀 1966 年生在这里，出身于这些移民后裔中的一个老牌美裔利比里亚家族；她在父亲盖在海边的一座二十二个房间的大宅里长大——宅子在城外十一英里的糖滩——直到 1980 年的军事政变迫使全家逃往美国，那年她十三岁。她的回忆录《糖滩之屋》（2008）入围美国国家书评人协会奖决选；后来她和《纽约时报》的同事因报道 2014 年埃博拉疫情共同获得普利策奖。利比里亚没有可用的本国名单，所以这本回忆录作为公认的经典破例收入。照片是蒙罗维亚海边的一条渔船。图钉标在城里"),
    b.ORIG("lr-ganta", "Ganta", "甘塔", *C("lr-ganta"),
        "Town in Nimba County, in the north-east of Liberia, close to the border with Guinea. In 1935 Graham Greene and his cousin Barbara walked some 350 miles (560 km) in four weeks through the forests of the Liberian interior, from the Sierra Leone border near Kailahun south-east through the highlands, crossing a stretch of French Guinea between Zorzor and Ganta, and then south-west to the coast at Grand Bassa. Greene's account, Journey Without Maps (1936), was his first travel book; Barbara published her own, Land Benighted, in 1938. Liberia has no national list that can be used, so the book is taken as a recognised classic. The photo shows rice fields near Ganta. The pin is the town",
        "利比里亚东北部宁巴县的一座小镇，靠近几内亚边境。1935 年，格雷厄姆·格林和表妹芭芭拉用四个星期在利比里亚内陆的森林里走了大约 350 英里（560 公里）：从塞拉利昂边境的凯拉洪附近出发，向东南穿过高地，在佐佐和甘塔之间穿过一段法属几内亚，然后折向西南，走到大巴萨的海岸。格林的记述《没有地图的旅行》（1936）是他的第一本游记；芭芭拉也在 1938 年出版了自己的记述。利比里亚没有可用的本国名单，所以这本书作为公认的经典破例收入。照片是甘塔附近的稻田。图钉标在镇上"),
]

lines = [
    b.S("lr-sugar-beach-1", "the-house-at-sugar-beach", "lr-monrovia", "The memoir as a whole", "全书",
        "Helene Cooper is descended from settlers who sailed from New York in 1820 to found the colony that became Liberia, and she grows up among the privileged \"Congo\" elite: luxury cars, private school, and a vast house by the sea at Sugar Beach. Afraid to sleep alone there, she is given a companion when she is eight: the Coopers take in Eunice, a Bassa girl, who becomes known as Mrs Cooper's daughter. On 12 April 1980 soldiers led by Samuel Doe kill President William Tolbert and execute his ministers; relatives and friends of the Coopers are imprisoned and shot, and after soldiers attack the house in daylight and rape her mother, Helene, her sister Marlene and their mother flee to America, leaving Eunice behind. Years later, as a reporter who has covered every part of the world except Africa, she nearly dies in Iraq in 2003, and goes back to Liberia at last to find Eunice.",
        "海伦·库珀的祖上是 1820 年从纽约启航、去建立后来的利比里亚殖民地的移民；她在享尽特权的“刚果人”精英圈子里长大：豪车、私立学校，还有糖滩海边的一座大宅。她不敢一个人睡，八岁那年，家里收养了一个巴萨族女孩尤妮斯给她作伴，人们都叫尤妮斯“库珀太太的女儿”。1980 年 4 月 12 日，塞缪尔·多伊率领的士兵杀死总统威廉·托尔伯特，处决了他的部长们；库珀家的亲友被关押、枪杀。士兵们大白天闯进宅子，强暴了她的母亲；之后海伦、妹妹玛琳和母亲逃到美国，把尤妮斯留在了身后。多年后，她成了跑遍世界、唯独避开非洲的记者；2003 年在伊拉克九死一生之后，她终于回到利比里亚去找尤妮斯。",
        ["Sugar Beach"], ["糖滩"], "https://www.simonandschuster.com/books/The-House-at-Sugar-Beach/Helene-Cooper/9780743266253 ; https://bookbrowse.com/bb_briefs/detail/index.cfm/ezine_preview_number/3068/the-house-at-sugar-beach ; https://csmonitor.com/Books/Book-Reviews/2008/0902/the-house-at-sugar-beach ; https://www.letemps.ch/culture/une-enfance-doree-liberia-dechiree-guerre-civile ; https://m.barnesandnoble.com/w/house-at-sugar-beach/helene-cooper/1100643916 ; " + W + "Helene_Cooper"),
    b.S("lr-journey-1", "journey-without-maps", "lr-ganta", "The book as a whole", "全书",
        "In 1935 Greene sets out with his cousin Barbara to cross Liberia on foot, through an interior for which there are hardly any maps. In four weeks they walk some 350 miles from village to village through the forest, from the Sierra Leone border near Kailahun south-east through the highlands and across a corner of French Guinea between Zorzor and Ganta, then south-west to the sea. At Zigi's Town Greene falls ill with fever. They reach the coast at Grand Bassa and go on by sea to Monrovia. The journey became Greene's first travel book; Barbara told it her own way in Land Benighted (1938), later reissued as Too Late to Turn Back.",
        "1935 年，格林和表妹芭芭拉动身徒步穿越利比里亚——那里的内陆几乎没有地图。四个星期里，他们在森林中一个村子接一个村子地走了大约 350 英里：从凯拉洪附近的塞拉利昂边境出发，向东南穿过高地，在佐佐和甘塔之间穿过法属几内亚的一角，再折向西南走向大海。在齐吉镇，格林发起了高烧。他们走到大巴萨的海岸，又坐船去了蒙罗维亚。这趟旅程成了格林的第一本游记；芭芭拉也用自己的方式写下了它，即《蒙昧之地》（1938），后来以《回头已晚》为名重版。",
        ["Ganta"], ["甘塔"], W + "Journey_Without_Maps"),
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

HEAD = "// Liberia, hand-written content (tools/content/batches/add_lr1.py, 2026-12-05).\n"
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
