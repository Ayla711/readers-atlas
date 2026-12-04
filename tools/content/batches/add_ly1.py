"""12-03: Libya (tools/selection/ly.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Libyan national
list was found; as for the other Arab countries, the Arab Writers Union's 105 best Arabic novels of the 20th century
(A1), Banipal's 100 best Arabic novels (A2) and The National's most important novels of the 20th and 21st centuries
(A3) count as A lists, and the International Prize for Arabic Fiction and the Pulitzer Prize count as C. Two books
qualify: Bread on Uncle Milad's Table (A3, IPAF 2022) and Hisham Matar's memoir The Return (Pulitzer 2017, Goodreads).
Ibrahim al-Koni's The Bleeding of the Stone (A3 only) is taken as a recognised classic (no national list, so the 12-02
rule on classics applies).
Places, with the reason for each:
- Tajoura (author's place): Alnaas's birthplace; the novel's village, Bir Hussein, is not on the map.
- Benghazi: where Matar's return in March 2012 begins.
- Ghadames (author's place): al-Koni's birthplace; the novel is set in the open desert of southern Libya.
The map (data/ly/geo.js) is Natural Earth admin-1 (22 districts of the 2007 division), which matches Libya's outline in
the China view.
Usage: python3 -I tools/content/batches/add_ly1.py <app_dir> tools/content/batches/coords/add_ly1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ly", DATE)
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
    BK("bread-on-uncle-milads-table", "Bread on Uncle Milad's Table", "米拉德舅舅桌上的面包", "خبز على طاولة الخال ميلاد", "Mohammed Alnaas", "穆罕默德·纳斯", "2021", "ar", False, ["Bread on the Table of Uncle Milad", "Milad al-Osta", "Zainab", "Bir Hussein"]),
    BK("the-return-matar", "The Return", "归来", None, "Hisham Matar", "希沙姆·马塔尔", "2016", "en", False, ["The Return: Fathers, Sons and the Land in Between", "Jaballa Matar", "Abu Salim"]),
    BK("the-bleeding-of-the-stone", "The Bleeding of the Stone", "石头在流血", "نزيف الحجر", "Ibrahim al-Koni", "易卜拉欣·库尼", "1990", "ar", False, ["Nazif al-Hajar", "Asouf", "waddan"]),
]
OLD = []

places = [
    b.PIL("ly-tajoura", "Tajoura: Mohammed Alnaas's birthplace", "塔朱拉：穆罕默德·纳斯的出生地", *C("ly-tajoura"),
        "Coastal town just east of Tripoli, now a suburb of the capital, with the Ottoman-era mosque of Murad Agha. Mohammed Alnaas was born in Tajoura in 1991 and studied electrical engineering at the University of Tripoli; he wrote his first novel, Bread on Uncle Milad's Table (2021), in six months during the lockdown, while Tripoli was under bombardment. It won the International Prize for Arabic Fiction in 2022, the first Libyan novel to do so, and at 31 Alnaas was the youngest winner; it is also on The National's list of the most important Arabic novels of the 21st century. The novel's village, Bir Hussein, is not on the map, so the pin is the author's birthplace. The photo shows the mosque of Murad Agha. The pin is the town",
        "的黎波里东边的海边小城，如今是首都的一个郊区，城里有奥斯曼时代的穆拉德·阿迦清真寺。穆罕默德·纳斯 1991 年生在塔朱拉，在的黎波里大学读电气工程；他的第一部小说《米拉德舅舅桌上的面包》（2021）是在疫情封锁期间、的黎波里遭受炮击的时候用六个月写成的。这部小说获 2022 年阿拉伯小说国际奖，是第一部获奖的利比亚小说，31 岁的纳斯也是最年轻的得主；它还进了《国民报》“21 世纪最重要的阿拉伯语小说”。小说里的村子比尔侯赛因在地图上找不到，所以图钉标在作者的出生地。照片是穆拉德·阿迦清真寺。图钉标在城里",
        ["bread-on-uncle-milads-table"]),
    b.ORIG("ly-benghazi", "Benghazi", "班加西", *C("ly-benghazi"),
        "Libya's second city, on the Mediterranean coast of Cyrenaica, where the uprising against Qaddafi began in 2011. In March 2012, five months after Qaddafi's death, Hisham Matar, born in New York in 1970 and in exile since his family fled Libya in 1979, flew from Cairo to Benghazi with his mother and his wife to see his family again after 33 years. The Return (2016), his account of that journey and of the search for his father, Jaballa Matar, abducted in Cairo in 1990 and held in Tripoli's Abu Salim prison, won the 2017 Pulitzer Prize for Biography or Autobiography and has some 17,000 Goodreads ratings. The photo shows the city from above. The pin is the city",
        "利比亚第二大城市，在昔兰尼加的地中海岸边，2011 年反卡扎菲的起义就是从这里开始的。2012 年 3 月，卡扎菲死后五个月，1970 年生在纽约、1979 年随家人逃离利比亚后一直流亡的希沙姆·马塔尔，和母亲、妻子一起从开罗飞到班加西，33 年后第一次和家族重聚。他写这次归来、写寻找父亲贾巴拉·马塔尔的《归来》（2016）获 2017 年普利策传记奖，Goodreads 上有约 1.7 万人评分；他的父亲 1990 年在开罗被绑架，关进了的黎波里的阿布萨利姆监狱。照片是俯瞰的班加西城。图钉标在城里"),
    b.PIL("ly-ghadames", "Ghadames: Ibrahim al-Koni's birthplace", "古达米斯：易卜拉欣·库尼的出生地", *C("ly-ghadames"),
        "Oasis town near Libya's borders with Tunisia and Algeria, whose old town of whitewashed houses and covered lanes is a UNESCO World Heritage Site. Ibrahim al-Koni, a Tuareg, was born here in 1948 and grew up in the desert; he studied at the Gorky Literature Institute in Moscow, has lived in Switzerland since 1993 and has published more than 80 books. The Bleeding of the Stone (1990), on The National's list of the most important Arabic novels of the 20th century, is set in the remote mountain desert of southern Libya rather than in any town, so the pin is the author's birthplace. Libya has no national list, so the novel is taken as a recognised classic. The photo shows a lane in old Ghadames. The pin is the town",
        "利比亚靠近突尼斯和阿尔及利亚边境的绿洲小城，老城里刷白的房屋和带顶的小巷是联合国教科文组织世界遗产。图阿雷格人易卜拉欣·库尼 1948 年生在这里，在沙漠里长大，后来在莫斯科高尔基文学院读书，1993 年起住在瑞士，出版了八十多部书。《石头在流血》（1990）进了《国民报》“20 世纪最重要的阿拉伯语小说”，故事发生在利比亚南部偏远的山地沙漠里，不在哪座城镇，所以图钉标在作者的出生地。利比亚没有本国名单，所以这部小说作为公认的经典破例收入。照片是古达米斯老城的一条小巷。图钉标在城里",
        ["the-bleeding-of-the-stone"]),
]

lines = [
    b.S("ly-bm-1", "bread-on-uncle-milads-table", "ly-tajoura", "The novel as a whole", "全书",
        "Milad al-Osta tells his own story. When he was fourteen his family moved back to Bir Hussein, his grandfather's village, where they had inherited land and set up a bakery, and baking became his passion. He marries Zainab, an educated, ambitious woman; she goes out to work while he keeps house and bakes, and the village, ruled by proverbs about what makes a man, laughs at him behind his back until a young relative tells him so. Through Milad's confession the novel takes apart the masculinity forced on him and follows Libya's upheavals through the Qaddafi years.",
        "米拉德·奥斯塔自己讲他的故事。他十四岁那年，一家人搬回祖父的村子比尔侯赛因，在那里继承了土地，开了一家面包房，烤面包成了他的心头所爱。他娶了受过教育、有抱负的泽娜卜；她出去工作，他在家操持家务、烤面包，而这个被“男人该怎样”的俗语统治的村子在背后嘲笑他，直到一个年轻的亲戚把这话告诉了他。小说借米拉德的自白，拆解强加在他身上的男子气概，也写出了卡扎菲时代利比亚的动荡。",
        ["Bir Hussein"], ["比尔侯赛因"], "https://themarkaz.org/?p=9525 ; https://www.arabnews.pk/node/2087771 ; https://english.alarabiya.net/life-style/art-and-culture/2022/05/23/-Bread-on-Uncle-Milad-s-Table-by-debut-Libyan-novelist-wins-top-Arabic-Fiction-prize ; https://lareviewofbooks.org/article/bread-uncle-milads-table-mohammed-alnaas-libya-patriarchy/ ; https://www.audible.co.uk/pd/Bread-on-Uncle-Milads-Table-Audiobook/B0GFBLN7KL"),
    b.S("ly-rt-1", "the-return-matar", "ly-benghazi", "The book as a whole", "全书",
        "March 2012: in a lounge at Cairo airport, Matar, his mother and his wife wait for the flight to Benghazi, his first return to Libya in 33 years. There he meets again the uncles and cousins who spent 21 years in Abu Salim prison alongside his father, and visits Ajdabiya, his father's home town. He pieces together what he can: his father taken from the family's Cairo flat in 1990, handed to Qaddafi's regime, letters smuggled out of Abu Salim, and then silence after 1996, the year some 1,270 prisoners were massacred there. His father's fate is never known.",
        "2012 年 3 月，开罗机场的候机厅里，马塔尔和母亲、妻子在等飞往班加西的航班，这是他 33 年来第一次回利比亚。在那里，他和曾与父亲一起在阿布萨利姆监狱里关了 21 年的叔伯、堂兄弟重逢，又去了父亲的家乡艾季达比亚。他尽力拼凑出能知道的一切：父亲 1990 年从开罗的家里被带走，交给卡扎菲政权，从阿布萨利姆偷偷送出过几封信，然后在 1996 年之后便没了音信——那一年，约 1270 名囚犯在那里遭到屠杀。父亲的下落始终无人知晓。",
        ["Benghazi"], ["班加西"], "https://www.dawn.com/news/1283461 ; https://jordantimes.com/node/295273 ; https://qantara.de/en/article/book-review-hisham-matar%E2%80%B2s-%E2%80%B3-return%E2%80%B3-painful-void ; https://brooklynrail.org/2016/07/books/father-figures/ ; https://www.npr.org/transcripts/484820866"),
    b.S("ly-bs-1", "the-bleeding-of-the-stone", "ly-ghadames", "The novel as a whole", "全书",
        "Asouf, a lone Bedouin, herds his goats in the mountain desert of southern Libya, in the first half of the 20th century, and guides the occasional foreigner to the ancient rock paintings on the walls of the wadis. He alone knows where the waddan, the wild sheep prized for its meat, still survives. Two hunters, who have already wiped out the desert's gazelles, come and demand that he lead them to it, and Asouf must choose between his own kind and his bond with the waddan; the story is intercut with flashbacks to his earlier life.",
        "20 世纪上半叶，孤身一人的贝都因人阿苏夫在利比亚南部的山地沙漠里放羊，偶尔领外国人去看干河谷岩壁上的古老岩画。只有他知道，肉质鲜美的野羊“瓦丹”还在哪里活着。两个已经把沙漠里的瞪羚杀光的猎人找上门来，逼他带路去找瓦丹，阿苏夫必须在同类和他与瓦丹之间的情谊之间作出选择；故事中间穿插着他早年生活的回忆。",
        ["waddan"], ["瓦丹"], "https://www.newint.org/columns/media/books/2004/05/01/bleeding-stone/ ; https://www.simonandschuster.ca/books/The-Bleeding-of-the-Stone/Ibrahim-al-Koni/9781623710767 ; https://heracliteanfire.net/tag/ibrahim-al-koni/"),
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

HEAD = "// Libya, hand-written content (tools/content/batches/add_ly1.py, 2026-12-03).\n"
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
