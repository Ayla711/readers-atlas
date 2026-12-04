"""12-04: Mali (tools/selection/ml.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No Malian national list was found and no new book set here has two lines of evidence, so
two books are taken as recognised classics (the 12-02 rule): Maryse Condé's Segu (1984; thegreatestbooks.org 2,561) and
Amadou Hampâté Bâ's The Fortunes of Wangrin (1973; Grand prix littéraire d'Afrique noire 1974). Ousmane Sembène's God's
Bits of Wood, already in the Senegal pack (thegreatestbooks.org 771, first of its Mali books), gains Bamako, where it
opens.
Places, with the reason for each:
- Bamako: the Bamako strand of God's Bits of Wood, Bakayoko's family compound.
- Ségou: the capital of the Bambara kingdom where Segu is set.
- Bandiagara: Hampâté Bâ's birthplace (pilgrimage).
The map (data/ml/geo.js) is Natural Earth admin-1: Mali's eight regions and the capital district of Bamako, as they
were before the regional reforms of 2016 and 2023.
Usage: python3 -I tools/content/batches/add_ml1.py <app_dir> tools/content/batches/coords/add_ml1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ml", DATE)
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
    BK("segu-conde", "Segu", "塞古", "Ségou : les murailles de terre", "Maryse Condé", "玛丽斯·孔戴", "1984", "fr", False, ["Ségou", "Dousika Traoré", "Tiekoro"]),
    BK("fortunes-of-wangrin", "The Fortunes of Wangrin", "旺格兰的奇特命运", "L'Étrange Destin de Wangrin", "Amadou Hampâté Bâ", "阿马杜·昂帕泰·巴", "1973", "fr", False, ["L'Étrange Destin de Wangrin", "Wangrin"]),
]
OLD = ["gods-bits-of-wood"]

places = [
    b.ORIG("ml-bamako", "Bamako", "巴马科", *C("ml-bamako"),
        "Capital of Mali, on the Niger, and a station on the railway from Dakar to the Niger. Ousmane Sembène's God's Bits of Wood (1960), the novel of the Dakar–Niger railway strike of 1947–48, follows the strike in three places along the line, Bamako, Thiès and Dakar, and it opens here, in the family compound of Bakayoko, the strike's leader, who has gone away. The novel, already in the atlas at Thiès in Senegal, is 771st on thegreatestbooks.org's list and first among its books set in Mali, and it is widely read in Mali as well as in Senegal. The photo shows the Niger at Bamako. The pin is the city",
        "马里首都，濒临尼日尔河，也是从达喀尔通往尼日尔河的铁路上的一站。乌斯曼·塞姆班的《神的儿女》（1960）写的是 1947 至 1948 年达喀尔—尼日尔铁路大罢工，在铁路沿线的巴马科、捷斯、达喀尔三处跟踪罢工的进程，而小说就是在这里开场的：罢工领袖巴卡约科一家的院落，巴卡约科本人已经出门在外。这部小说已作为塞内加尔捷斯的条目收入图集，它在 thegreatestbooks.org 排第 771，在以马里为背景的书里排第一，在马里和塞内加尔都广为阅读。照片是巴马科的尼日尔河。图钉标在城里"),
    b.ORIG("ml-segou", "Ségou", "塞古", *C("ml-segou"),
        "Town on the Niger, once the capital of the Bambara kingdom of Ségou. Maryse Condé, the novelist from Guadeloupe, set Segu (1984) here: beginning in 1797 and running to 1860, it follows the family of Dousika Traoré, a trusted counsellor of the king, as the slave trade, Islam, Christianity and European colonisation break over the kingdom. Barbara Bray's English translation came out in 1987, and the New York Times called it the most significant novel about black Africa in many a year; it is 2,561st on thegreatestbooks.org's list, second among its books set in Mali. Mali has no national list, so it is taken as a recognised classic. The photo shows a great tree on the bank of the Niger at Ségou. The pin is the town",
        "尼日尔河畔的小城，曾是班巴拉人塞古王国的都城。瓜德罗普小说家玛丽斯·孔戴把《塞古》（1984）放在这里：故事从 1797 年开始，一直写到 1860 年，跟随国王的亲信谋臣杜西卡·特拉奥雷一家，看奴隶贸易、伊斯兰教、基督教和欧洲殖民相继冲击这个王国。芭芭拉·布雷的英译本 1987 年出版，《纽约时报》称它是多年来关于黑非洲最重要的小说；它在 thegreatestbooks.org 排第 2561，在以马里为背景的书里排第二。马里没有本国名单，所以作为公认的经典破例收入。照片是塞古尼日尔河岸边的一棵大树。图钉标在城里"),
    b.PIL("ml-bandiagara", "Bandiagara, Amadou Hampâté Bâ's birthplace", "昂帕泰·巴的出生地班贾加拉", *C("ml-bandiagara"),
        "Town on the plateau above the Bandiagara escarpment, in the Dogon country. Amadou Hampâté Bâ was born here in 1900 or 1901 into an aristocratic Fula family, and went to the Qur'anic school of Tierno Bokar and then to the French school in the town. He spent twenty years as a clerk in the colonial administration, then became a scholar of West African oral traditions at IFAN in Dakar, and at UNESCO in 1960 he pleaded for them to be saved before the old men who carried them died. His only novel, The Fortunes of Wangrin (1973), the life of a colonial interpreter he had known, won the Grand prix littéraire d'Afrique noire in 1974. It is third among thegreatestbooks.org's books set in Mali (5,466th overall); Mali has no national list, so it is taken as a recognised classic. The photo shows granaries in Bandiagara. The pin is the town",
        "邦贾加拉断崖之上高原上的小城，在多贡人的土地上。阿马杜·昂帕泰·巴 1900 或 1901 年生在这里一个富拉贵族家庭，先进蒂埃尔诺·博卡尔的古兰经学校，后来又进了城里的法语学校。他在殖民政府当了二十年文员，后来在达喀尔的法属黑非洲研究所研究西非口头传统；1960 年他在联合国教科文组织呼吁，趁承载这些传统的老人还在世，赶紧把它们保存下来。他唯一的小说《旺格兰的奇特命运》（1973）写的是他认识的一位殖民地翻译的一生，1974 年获黑非洲文学大奖。它在 thegreatestbooks.org 以马里为背景的书里排第三（总榜第 5466）；马里没有本国名单，所以作为公认的经典破例收入。照片是班贾加拉的谷仓。图钉标在城里",
        ["fortunes-of-wangrin"]),
]

lines = [
    b.S("ml-godsbits-1", "gods-bits-of-wood", "ml-bamako", "The chapters set in Bamako", "巴马科部分",
        "The novel opens in Bamako, on the Niger, in the compound of Ibrahim Bakayoko, the railwaymen's leader and the soul of the strike, who is away. His old mother Niakoro, who remembers the first strike in 1938 and what it cost her family, fears what is coming; the little girl Ad'jibid'ji, clever and eager, follows the strikers' meetings; and the old man Fa Keïta, whom she calls grandfather, believes the strike will be short. As the weeks pass and hunger sets in, the militant Tiémoko leads the punishment of the men who break the strike, and the workers put one of them on trial: Diara, a ticket collector, Tiémoko's own uncle.",
        "小说在尼日尔河畔的巴马科开场，在铁路工人领袖、罢工的灵魂伊布拉希马·巴卡约科的院落里，而他本人不在家。他的老母亲尼亚科罗还记得 1938 年的第一次罢工，以及那次罢工让她家付出的代价，她担心即将到来的一切；院里聪明好学的小女孩阿吉比吉跟着去听罢工者开会；被她叫作“爷爷”的老人法·凯塔则以为罢工很快就会结束。几个星期过去，饥饿来临，激进的蒂埃莫科带人惩罚破坏罢工的人，工人们还审判了其中一个：查票员迪亚拉，蒂埃莫科自己的舅舅。",
        ["Bamako"], ["巴马科"], "https://www.supersummary.com/gods-bits-of-wood/chapters-1-3 ; https://www.supersummary.com/gods-bits-of-wood/chapters-7-9 ; https://msuweb.montclair.edu/~furrg/wl/gbwchars.html ; https://wordswithoutborders.org/dispatches/article/gods-bits-of-wood ; https://www.buzzfeednews.com/article/tomiobaro/gods-bits-of-wood-ousmane-sembene-review"),
    b.S("ml-segu-1", "segu-conde", "ml-segou", "The novel as a whole", "全书",
        "In 1797 Dousika Traoré is the most trusted counsellor of the king of Segu, a proud Bambara kingdom on the Niger. Over the next sixty years the novel follows him and his four sons as the outside world breaks into their lives. Tiekoro turns from his people's religion to Islam; Siga clings to tradition but becomes a trader; Naba is seized by slave traders and carried off; Malobali becomes a mercenary and a half-hearted Christian. Through their fates, scattered far from Segu, the novel shows what the slave trade, Islam, Christianity and the coming of the whites did to one royal family and to the kingdom it served.",
        "1797 年，杜西卡·特拉奥雷是塞古国王最信任的谋臣；塞古是尼日尔河上一个骄傲的班巴拉王国。在此后六十年里，小说跟随他和他的四个儿子，看外面的世界如何闯进他们的生活。蒂埃科罗背弃祖先的宗教，皈依伊斯兰教；西加固守传统，却做了商人；纳巴被奴隶贩子掳走；马洛巴利当了雇佣兵，成了一个半心半意的基督徒。小说通过他们散落在远离塞古之地的命运，写出奴隶贸易、伊斯兰教、基督教和白人的到来对一个王族、对它所效忠的王国做了什么。",
        ["Segu"], ["塞古"], W + "Segu_(novel)"),
    b.S("ml-wangrin-1", "fortunes-of-wangrin", "ml-bandiagara", "The novel as a whole", "全书",
        "Wangrin, the son of a prominent family in what is now Mali, is sent to the colonial school, learns French and becomes an interpreter between the French administrators and the people they rule. Since the colonial masters depend entirely on him, the interpreter holds real power, and Wangrin, clever, funny and unscrupulous, uses it to the full, hustling the French and his own people alike, slipping out of one brush with the law after another, and growing rich in trade. Told as the true story of a man the author knew, the book follows him from his rise as an interpreter through his success in business to his final collapse, cheated by a lover or by fate, and through his adventures it lays bare the workings and the prejudices of colonial rule.",
        "旺格兰出身于今天马里一个有名望的家庭，被送进殖民学校，学会了法语，成了法国行政官员和他们所统治的百姓之间的翻译。殖民主子完全依赖他，翻译因此握有实权，而聪明、风趣又不择手段的旺格兰把这份权力用到了极致：法国人和自己的同胞他都骗，一次又一次躲过法律的追究，还靠做生意发了财。这本书被当作作者熟识的一个人的真实故事来讲，从他当翻译发迹写到生意兴隆，再写到他最后的败落——或是被情人所骗，或是命运使然；借着他的种种经历，书中揭示了殖民统治的运作方式和种种偏见。",
        ["Wangrin"], ["旺格兰"], "https://www.themodernnovel.org/?p=5289 ; https://periodicos.ufpb.br/index.php/graphos/article/download/60517/34672/174180 ; https://kennys.ie/history/africa/the-fortunes-of-wangrin ; https://www.goodreads.com/book/show/152595 ; " + W + "Amadou_Hamp%C3%A2t%C3%A9_B%C3%A2"),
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

HEAD = "// Mali, hand-written content (tools/content/batches/add_ml1.py, 2026-12-04).\n"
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
