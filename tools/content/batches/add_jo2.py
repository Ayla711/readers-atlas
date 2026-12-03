"""12-03: Jordan, second pack. Seven Pillars of Wisdom (in the Saudi pack, data/ks) also qualifies for Jordan: it ranks
524th on thegreatestbooks.org (D 1) and has 12,684 Goodreads ratings (E 1), which the first Jordanian table missed by
counting it as Goodreads only. Two of its Jordanian places are added, with scene notes in our own words:
- Aqaba: the port taken from the landward side on 6 July 1917.
- Wadi Rum: the valley Lawrence passed through several times during the revolt.

Usage: python3 -I tools/content/batches/add_jo2.py <app_dir> tools/content/batches/coords/add_jo2.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
EXT = {"seven-pillars-of-wisdom"}  # book already in the app (data/ks/books.js) that gets lines here
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
b.init(APP, "", "jo", DATE)

places = [
    b.ORIG("jo-aqaba", "Aqaba", "亚喀巴", *C("jo-aqaba"),
        "Jordan's only port, at the head of the Gulf of Aqaba on the Red Sea. On 6 July 1917, in the Arab Revolt against the Ottomans, an Arab force led by Sherif Nasir and Auda abu Tayi of the Howeitat, with T. E. Lawrence as adviser, took the port after a long march through the desert, coming at it from the unguarded land side; Lawrence then crossed Sinai to Suez in 49 hours to report in Cairo. The capture is a central episode of his Seven Pillars of Wisdom (1926). The photo shows the gate of Aqaba's old fort. The pin is the city",
        "约旦唯一的港口，在红海亚喀巴湾的顶端。1917 年 7 月 6 日，反抗奥斯曼帝国的阿拉伯起义中，由谢里夫纳西尔和霍威塔特部落的奥达·阿布·塔伊率领、T. E. 劳伦斯任顾问的阿拉伯部队，在沙漠里长途行军之后，从没有设防的陆地一侧攻下了这座港口；随后劳伦斯用 49 个小时穿过西奈半岛赶到苏伊士，去开罗报告。攻占亚喀巴是他的《智慧的七柱》（1926）里的核心情节。照片是亚喀巴老城堡的大门。图钉标在城里"),
    b.ORIG("jo-wadi-rum", "Wadi Rum", "鲁姆谷", *C("jo-wadi-rum"),
        "Desert valley in southern Jordan, walled by sheer sandstone mountains and a UNESCO World Heritage Site since 2011. T. E. Lawrence passed through it several times during the Arab Revolt of 1917–18 and describes it in Seven Pillars of Wisdom, including the spring where he found Nabataean inscriptions; in the 1980s a rock formation here was renamed the Seven Pillars of Wisdom after the book, though the pillars of the title have nothing to do with Rum. David Lean filmed much of Lawrence of Arabia (1962) in the valley. The photo shows its sandstone crags. The pin is the valley",
        "约旦南部的沙漠谷地，四周是陡直的砂岩山，2011 年列入联合国教科文组织世界遗产。T. E. 劳伦斯在 1917—18 年阿拉伯起义期间几次经过这里，在《智慧的七柱》里写过它，也写过他在一处泉水边发现的纳巴泰铭文；20 世纪 80 年代，这里的一处岩石群照着书名改叫“智慧的七柱”，其实书名里的七柱和鲁姆谷毫无关系。大卫·里恩的《阿拉伯的劳伦斯》（1962）有很多场景是在这里拍的。照片是谷中的砂岩山。图钉标在谷地"),
]

lines = [
    b.S("jo-sp-1", "seven-pillars-of-wisdom", "jo-aqaba", "The march on Aqaba, 1917", "进军亚喀巴，1917",
        "Instead of waiting for a landing from the sea, Lawrence argues for striking Aqaba from the east, the unguarded side. With Sherif Nasir and Auda abu Tayi he rides hundreds of miles through the desert, using Wadi Sirhan as a base; the Howeitat clans clear the pass on the road from Maan, blockhouses and bridges fall, and on 6 July 1917 the Arab force rides into Aqaba. Lawrence at once sets off across Sinai to carry the news to Cairo and ask for arms, supplies and gold.",
        "劳伦斯不肯等着从海上登陆，主张从东边——没有设防的一侧——去打亚喀巴。他和谢里夫纳西尔、奥达·阿布·塔伊一起在沙漠里骑行几百英里，以锡尔汉谷为基地；霍威塔特各部打通了马安来的大路上的山口，一座座碉堡和桥梁接连拿下，1917 年 7 月 6 日，阿拉伯部队开进了亚喀巴。劳伦斯马上动身穿越西奈，把消息送到开罗，要求武器、补给和黄金。",
        ["Aqaba"], ["亚喀巴"], "https://en.wikipedia.org/wiki/Battle_of_Aqaba ; https://en.wikipedia.org/wiki/Seven_Pillars_of_Wisdom"),
    b.S("jo-sp-2", "seven-pillars-of-wisdom", "jo-wadi-rum", "Rum", "鲁姆",
        "Riding into Rum, Lawrence is overwhelmed by the valley, a road between great walls of rock topped with domes that seems to him grander than anything he could have imagined. He climbs to a small spring in a cleft of the cliff, where a thin jet of water runs from a crack in the rock under old Nabataean inscriptions, and finds there a tiny paradise.",
        "骑进鲁姆谷时，劳伦斯被这道山谷震住了：两侧是顶着圆丘的巨大岩壁，中间一条大道，在他看来比他能想象的任何东西都更壮观。他爬上崖缝里一处小小的泉眼，一股细细的水从古老的纳巴泰铭文下面的岩缝里涌出来，他在那里找到了一个小小的天堂。",
        ["Rum"], ["鲁姆"], "https://en.wikipedia.org/wiki/Wadi_Rum"),
]

allb = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): allb |= ids_in(f)
assert EXT <= allb, EXT - allb
assert not {p["id"] for p in places} & ids_in(b.data("places.js")) and {p["id"] for p in places} == set(CO)
assert not {l["id"] for l in lines} & ids_in(b.data("lines.js"))
for l in lines: assert l["book_id"] in EXT and l["place_ids"][0] in set(CO), l["id"]

if __name__ == "__main__":
    M = "12-03: second pack, Seven Pillars of Wisdom (tools/content/batches/add_jo2.py)"
    b.append(b.data("places.js"), places, M); b.append(b.data("lines.js"), lines, M)
    print(len(places), "places,", len(lines), "lines")
