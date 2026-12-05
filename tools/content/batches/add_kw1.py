"""12-04: Kuwait (tools/selection/kw.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No Kuwaiti national list was found. Saud Alsanousi's The Bamboo Stalk (2012) qualifies on two
lines of evidence (International Prize for Arabic Fiction 2013; over 60,000 Goodreads ratings). Ghassan Kanafani's Men in
the Sun (1962; already in the Iraq pack, first among fiction set in Kuwait on thegreatestbooks.org) gets a second line as a
recognised classic (the 12-02 rule), and Susan Abulhawa's Against the Loveless World (2020) is taken under the 12-04 rule.
Places, with the reason for each:
- Kuwait City: where The Bamboo Stalk's Kuwaiti family lives; no district is given (in the book).
- Hawalli: where Nahr is born and grows up (in the book).
- Mutla Ridge: near al-Mutlaa, the Kuwaiti customs station where the men in the tank die (in the book).
The map (data/kw/geo.js) is Natural Earth admin-1: six governorates.
Usage: python3 -I tools/content/batches/add_kw1.py <app_dir> tools/content/batches/coords/add_kw1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "kw", DATE)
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


def with_orig(d, orig):
    out = {}
    for k, v in d.items():
        out[k] = v
        if k == "author_zh": out["author_orig"] = orig
    return out

books = [
    with_orig(BK("bamboo-stalk", "The Bamboo Stalk", "竹竿", "ساق البامبو", "Saud Alsanousi", "萨乌德·萨努西", "2012", "ar", False, ["Saq al-Bambu", "José Mendoza", "Isa al-Tarouf"]), "سعود السنعوسي"),
    BK("against-the-loveless-world", "Against the Loveless World", "对抗无爱的世界", None, "Susan Abulhawa", "苏珊·阿布哈瓦", "2020", "en", False, ["Nahr"]),
]
OLD = ["men-in-the-sun"]

places = [
    b.ORIG("kw-kuwait-city", "Kuwait City", "科威特城", *C("kw-kuwait-city"),
        "Capital and largest city of Kuwait, on the south shore of Kuwait Bay. Saud Alsanousi, a Kuwaiti novelist and journalist who lives in Kuwait City, won the International Prize for Arabic Fiction in 2013 with The Bamboo Stalk (2012), the first Kuwaiti to win it; the novel had already won Kuwait's State Prize for Literature in 2012, and it has more than 60,000 ratings on Goodreads. With these two lines of evidence it qualifies. The novel moves between the Philippines and Kuwait, where its centre is the house of the al-Tarouf family; the book places it in no particular district, so the pin is the city. The photo shows the skyline of Kuwait City across Kuwait Bay. The pin is the city",
        "科威特的首都和最大城市，在科威特湾南岸。住在科威特城的科威特小说家、记者萨乌德·萨努西，以《竹竿》（2012）获 2013 年阿拉伯小说国际奖，是第一个获此奖的科威特人；这部小说 2012 年已获科威特国家文学奖，在 Goodreads 上有六万多人评分。凭这两项证据够格入选。小说在菲律宾和科威特之间来回，在科威特的中心是塔鲁夫家的宅子；书里没有说它在哪个区，所以图钉标在城里。照片是隔着科威特湾望见的科威特城天际线。图钉标在城里"),
    b.ORIG("kw-hawalli", "Hawalli", "哈瓦利", *C("kw-hawalli"),
        "District south-east of central Kuwait City, the seat of the Hawalli governorate; before the Gulf War of 1990–91 it was home to many Palestinians, most of whom left during and after the war. Susan Abulhawa, a Palestinian-American writer known for Mornings in Jenin, begins Against the Loveless World (2020) here: its narrator, Nahr, is born in Hawalli in the 1970s to Palestinian refugees. The novel won the Palestine Book Award and has more than 35,000 ratings on Goodreads. Kuwait has no national list, so it is taken under the 12-04 rule to cover the rest of the world. The photo shows the Imam Baqir Mosque in Hawalli. The pin is the district",
        "科威特城中心东南的一个区，哈瓦利省的首府；1990—1991 年海湾战争之前，这里住着很多巴勒斯坦人，他们大多在战争期间和战后离开了。以《哭泣的橄榄树》闻名的巴勒斯坦裔美国作家苏珊·阿布哈瓦，让《对抗无爱的世界》（2020）从这里开始：叙述者纳赫尔 20 世纪 70 年代在哈瓦利出生，父母是巴勒斯坦难民。小说获巴勒斯坦图书奖，在 Goodreads 上有三万五千多人评分。科威特没有本国名单，这部小说按 12-04 的规则（剩下的国家尽量补上）收入。照片是哈瓦利的伊玛目巴吉尔清真寺。图钉标在这个区"),
    b.ORIG("kw-mutla", "Mutla Ridge, Al Jahra", "贾赫拉的穆特拉岭", *C("kw-mutla"),
        "Escarpment north-west of Kuwait Bay in the Al Jahra governorate, the most prominent hill in Kuwait at about 140 m, near the area of al-Mutlaa on the way from the Iraqi border to Kuwait City. In Ghassan Kanafani's Men in the Sun (1962), the last checkpoint on the smugglers' road is the Kuwaiti customs station at Mutlaa, where the driver is kept talking while his three passengers die in the empty water tank of his lorry. Kanafani had lived and taught in Kuwait in the late 1950s. thegreatestbooks.org ranks the novella first among works of fiction set in Kuwait (5,697th overall). Kuwait has no national list; the novella, already in the Iraq pack, gets a second line here as a recognised classic. The photo shows the view from the Mutla Ridge. The pin is the ridge",
        "科威特湾西北、贾赫拉省的一道陡崖，海拔约 140 米，是科威特最显眼的山岭，靠近从伊拉克边境去科威特城路上的穆特拉地区。在格桑·卡纳法尼的《阳光下的人们》（1962）里，偷渡路上的最后一个检查站就是穆特拉的科威特海关站：司机在这里被人缠住闲扯，他的三个乘客死在了卡车空水罐里。卡纳法尼 20 世纪 50 年代后期在科威特生活、教书。thegreatestbooks.org 把这部中篇排在以科威特为背景的小说的第一位（总榜第 5697）。科威特没有本国名单；这部中篇已在伊拉克收入，这里作为公认的经典再加一句。照片是从穆特拉岭上望去的景色。图钉标在山岭"),
]

lines = [
    b.S("kw-bamboo-1", "bamboo-stalk", "kw-kuwait-city", "The novel as a whole", "全书",
        "Josephine leaves her studies and her family in the Philippines to work as a maid in Kuwait, in the house of the al-Tarouf family, where she falls in love with Rashid, the spoiled only son, a young man with literary ambitions. They marry on condition that the marriage stays secret, and when their son is born his grandmother Ghanima will not accept him; Josephine takes the baby back to the Philippines. José, the narrator, grows up there a Catholic, called \"the Arab\", while his mother promises him the paradise of his father's country. When he finally comes to Kuwait, with a Kuwaiti passport and the name Isa al-Tarouf, he is \"the Filipino\", and when he is at last invited into his grandmother's house, he is expected to live in the servants' quarters.",
        "约瑟芬放下学业、告别家人，离开菲律宾到科威特的塔鲁夫家当女佣，在那里爱上了被宠坏的独生子拉希德——一个有文学抱负的年轻人。两人结了婚，条件是婚事必须保密；儿子出生后，祖母加尼玛不肯接受这个孩子，约瑟芬只好带着婴儿回到菲律宾。叙述者何塞在那里长大，信天主教，被人叫作“阿拉伯人”，母亲则一直向他许诺父亲的国家是天堂。等他终于带着科威特护照、顶着“伊萨·塔鲁夫”这个名字来到科威特，他又成了“菲律宾人”；祖母家好不容易请他进门，却要他住在佣人房里。",
        ["Kuwait"], ["科威特"], W + "The_Bamboo_Stalk ; https://arabicfiction.org/en/node/256 ; https://www.banipal.co.uk/book_reviews/117/the-bamboo-stalk-by-saud-alsanousi/ ; https://www.themodernnovel.org/?p=14877 ; https://kitaab.org/2018/06/12/book-review-the-bamboo-stalk-by-saud-alsanousi-translated-by-jonathan-wright/"),
    b.S("kw-loveless-1", "against-the-loveless-world", "kw-hawalli", "The chapters set in Kuwait", "写科威特的各章",
        "Nahr, born in the 1970s in Hawalli to Palestinian refugees, grows up in Kuwait with her mother, her brother and her grandmother Sitti Wasfiyeh, longing for a prince, children and a home of her own. She marries young and is abandoned by her husband; an older woman, Um Buraq, then forces her into working as an escort for Kuwait's rich and powerful men. On the night in 1990 when Iraq invades Kuwait, the invasion breaks up a party at which she is being assaulted, and in the upheaval that follows her family must flee to Jordan, refugees once more. She tells all this years later from the Cube, an isolation cell in an Israeli prison.",
        "纳赫尔 20 世纪 70 年代生在哈瓦利，父母是巴勒斯坦难民；她和母亲、哥哥、祖母瓦斯菲耶在科威特长大，盼着有一个白马王子、几个孩子和一个自己的家。她很早结婚，又被丈夫抛弃；随后一个年长的女人乌姆·布拉格逼她给科威特的有钱有势的男人做陪侍。1990 年伊拉克入侵科威特的那个夜晚，入侵打断了一场她正遭受侵犯的聚会；在随之而来的动荡里，她一家被迫逃往约旦，再一次成了难民。多年以后，她在以色列监狱里一间叫“立方体”的隔离牢房里讲述这一切。",
        ["Hawalli"], ["哈瓦利"], "https://teachmideast.org/against-the-loveless-world-book-review/ ; https://litofexile.nd.edu/news/against-the-loveless-world-br-an-interview-with-susan-abulhawa/ ; https://www.arabnews.pk/node/1805811 ; https://booksthatslay.com/?p=37318 ; https://www.supersummary.com/against-the-loveless-world/summary"),
    b.S("kw-ms-1", "men-in-the-sun", "kw-mutla", "The last chapters", "最后几章",
        "Past the Iraqi post at Safwan, where the three men endure a few minutes in the tank, Abul Khaizuran drives on across the desert to the Kuwaiti customs station at Mutlaa. There Abu Baqir, a customs official, keeps him talking, teasing him about a woman named Kawkab, while the men wait in the tank in the heat of the day. When he gets away and opens the tank beyond the post, Abu Qais, Assad and Marwan are dead. He thinks of burying them in the desert but leaves the bodies on a rubbish heap in Kuwait for the municipality to find, and cries out into the night, asking why they did not bang on the walls of the tank.",
        "过了萨夫万的伊拉克哨卡——三个人在水罐里熬过了几分钟——阿布·海祖兰穿过沙漠，开到穆特拉的科威特海关站。在那里，海关官员阿布·巴吉尔缠着他闲扯，拿一个叫考卡布的女人取笑他，而三个人在白天的酷热里等在水罐中。等他脱身、在关卡外打开水罐，阿布·盖斯、阿萨德和马尔万已经死了。他想过把他们埋在沙漠里，最后却把尸体丢在科威特的一处垃圾堆上，留给市政的人去发现；他对着夜空喊叫，问他们为什么不敲水罐的壁。",
        ["Mutlaa"], ["穆特拉"], W + "Men_in_the_Sun ; https://www.bookrags.com/studyguide-men-in-the-sun/ ; https://literariness.org/2023/08/01/analysis-of-ghassan-kanafanis-men-in-the-sun/ ; https://radicalteacher.library.pitt.edu/ojs/radicalteacher/article/download/905/742/"),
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

HEAD = "// Kuwait, hand-written content (tools/content/batches/add_kw1.py, 2026-12-04).\n"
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
