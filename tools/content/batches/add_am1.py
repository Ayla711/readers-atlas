"""12-02: Armenia (tools/selection/am.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No national poll or critics' list of the best Armenian books was found, so
under the reader's rule of 12-02 for such countries the atlas takes recognised classics as exceptions: Abovian's
Wounds of Armenia (the first Armenian novel), Tumanyan's Anush, Charents's Land of Nairi and Isahakyan's
Abu Lala Mahari. Narine Abgaryan's Three Apples Fell from the Sky (written in Russian) qualifies by the rubric itself
(Yasnaya Polyana Prize, Goodreads). All given as scene notes. Places, with the reason for each:
- Kanaker, Yerevan: Abovian's village, where the incident behind Wounds of Armenia took place; his house is a museum.
- Dsegh (pilgrimage): Tumanyan's birthplace in Lori, the region of Anush.
- Charents House-Museum, Yerevan (pilgrimage): Land of Nairi is set in Kars, now in Turkey.
- Gyumri (pilgrimage): Isahakyan's birthplace.
- Berd (pilgrimage): Abgaryan's birthplace in Tavush; the novel's village of Maran is invented.
The map (data/am/geo.js) is Natural Earth admin-1, which matches Armenia's outline in the China view.
Usage: python3 -I tools/content/batches/add_am1.py <app_dir> tools/content/batches/coords/add_am1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "am", DATE)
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
    BK("wounds-of-armenia", "Wounds of Armenia", "亚美尼亚的创伤", "Վերք Հայաստանի", "Khachatur Abovian", "哈恰图尔·阿博维扬", "1841", "hy", True, ["Verk Hayastani", "Aghasi"]),
    BK("anush-tumanyan", "Anush", "阿努什", "Անուշ", "Hovhannes Tumanyan", "霍万内斯·图马尼扬", "1892", "hy", True, ["Anoush", "Saro", "Mosi"]),
    BK("land-of-nairi", "Land of Nairi", "奈里之国", "Երկիր Նաիրի", "Yeghishe Charents", "叶吉舍·恰连茨", "1926", "hy", True, ["Yerkir Nairi", "Kars"]),
    BK("abu-lala-mahari", "Abu Lala Mahari", "阿布·拉拉·马哈里", "Աբու-Լալա Մահարի", "Avetik Isahakyan", "阿韦季克·伊萨哈基扬", "1911", "hy", False, ["Abu-Lala Mahari"]),
    BK("three-apples-fell-from-the-sky", "Three Apples Fell from the Sky", "天上掉下三个苹果", "С неба упали три яблока", "Narine Abgaryan", "纳里涅·阿布加良", "2015", "ru", False, ["Maran"]),
]
OLD = []

places = [
    b.ORIG("am-kanaker", "Kanaker, Yerevan: Khachatur Abovian's village", "埃里温卡纳克尔：阿博维扬的故乡", *C("am-kanaker"),
        "Old village north-east of Yerevan, absorbed by the city in the 20th century, where Khachatur Abovian was born in 1809, when it was still part of Qajar Iran; his family house is now a museum. His Wounds of Armenia, written in 1841 and published in Tiflis in 1858, ten years after he vanished on a morning walk, is the first Armenian novel and the founding work of modern Eastern Armenian; its story grows out of an incident in Kanaker during the Russo-Persian War of 1826–28. The photo shows a hall of the museum. The pin is the house",
        "埃里温东北的老村子，20 世纪被并入城区；哈恰图尔·阿博维扬 1809 年生在这里，那时它还属于卡扎尔王朝的伊朗。他的家宅如今是博物馆。他的《亚美尼亚的创伤》写于 1841 年，1858 年才在梯弗里斯出版，那时他已在一次清晨散步后失踪十年；这是第一部亚美尼亚长篇，也是现代东亚美尼亚语的奠基之作，故事源自 1826—28 年俄波战争期间卡纳克尔发生的一件事。照片是博物馆的展厅。图钉标在故居"),
    b.PIL("am-dsegh", "Dsegh: Hovhannes Tumanyan's birthplace", "德谢格：图马尼扬的故乡", *C("am-dsegh"),
        "Village in Lori province on the high right bank of the Debed gorge, where Hovhannes Tumanyan was born in 1869; it was called Tumanyan from 1938 to 1969, and one of his two museums is here. His poem Anush (1892), a tragedy of village life in Lori, became the libretto of Armen Tigranian's opera Anoush. The photo shows old houses in the village. The pin is the village",
        "洛里省德贝德峡谷右岸高处的村子，霍万内斯·图马尼扬 1869 年生在这里；1938 到 1969 年间村子曾叫“图马尼扬村”，他的两座纪念馆之一就在这里。他的长诗《阿努什》（1892）写洛里乡村的一场悲剧，后来成了阿尔缅·季格拉尼扬的歌剧《阿努什》的脚本。照片是村里的老房子。图钉标在村里",
        ["anush-tumanyan"]),
    b.PIL("am-charents", "Yeghishe Charents House-Museum, Yerevan", "埃里温恰连茨故居博物馆", *C("am-charents"),
        "House-museum of Yeghishe Charents in Yerevan. Charents, born in Kars in 1897, was arrested by the NKVD in the Great Purge and died in 1937. His satirical novel Land of Nairi (1926), a great success also in Russian, is set in Kars, which is now in Turkey, so the atlas places the book at his house. The photo shows the entrance of the museum. The pin is the house",
        "叶吉舍·恰连茨在埃里温的故居博物馆。恰连茨 1897 年生于卡尔斯，在大清洗中被内务人民委员部逮捕，1937 年死去。他的讽刺小说《奈里之国》（1926）在俄语世界也大获成功，故事发生在如今属于土耳其的卡尔斯，所以地图把这本书放在他的故居。照片是博物馆的入口。图钉标在故居",
        ["land-of-nairi"]),
    b.PIL("am-gyumri", "Gyumri: Avetik Isahakyan's birthplace", "久姆里：伊萨哈基扬的故乡", *C("am-gyumri"),
        "Second city of Armenia, capital of Shirak province, called Alexandropol in Russian times, when at the end of the 19th century it was larger than Yerevan and a cultural centre. The lyric poet Avetik Isahakyan was born here in 1875; his philosophical poem Abu Lala Mahari (1909–1911) is among his best-known works. The photo shows Holy Saviour's Church. The pin is the city",
        "亚美尼亚第二大城，希拉克省首府，俄国统治时叫亚历山德罗波尔；19 世纪末它比埃里温还大，是一个文化中心。抒情诗人阿韦季克·伊萨哈基扬 1875 年生在这里；他的哲理长诗《阿布·拉拉·马哈里》（1909—1911）是他最知名的作品之一。照片是救世主教堂。图钉标在城里",
        ["abu-lala-mahari"]),
    b.PIL("am-berd", "Berd: Narine Abgaryan's birthplace", "别尔德：阿布加良的故乡", *C("am-berd"),
        "Small town in Tavush province in the north-east of Armenia, near the ruins of the 10th-century Tavush fortress, where Narine Abgaryan was born in 1971. She writes in Russian; her novel Three Apples Fell from the Sky (2015), which won Russia's Yasnaya Polyana Prize in 2016, is set in Maran, an invented mountain village like those of the north-east where she grew up. The photo shows a view over the town. The pin is the town",
        "亚美尼亚东北部塔武什省的小城，附近有 10 世纪塔武什要塞的遗址；纳里涅·阿布加良 1971 年生在这里。她用俄语写作；长篇《天上掉下三个苹果》（2015）获 2016 年俄罗斯“亚斯纳亚·波利亚纳”文学奖，故事发生在虚构的山村马兰，像她长大的东北部山区的那些村子。照片是小城的全景。图钉标在城里",
        ["three-apples-fell-from-the-sky"]),
]

lines = [
    b.S("am-wa-1", "wounds-of-armenia", "am-kanaker", "The novel as a whole", "全书",
        "During the Russo-Persian War of 1826–28, Aghasi, a young man of Kanaker, kills the men of the Persian Sardar to save a girl they have taken; the Sardar's brother Hasan sets out to punish him and lays waste one Armenian town after another. Abovian wrote it in the Araratian dialect spoken around Yerevan.",
        "1826—28 年俄波战争期间，卡纳克尔的青年阿加西杀死波斯总督的手下，救出了被他们掳走的姑娘；总督的弟弟哈桑要惩罚他，一座又一座亚美尼亚城镇因此遭到蹂躏。阿博维扬用埃里温一带的阿拉拉特方言写成这部小说。",
        ["Aghasi"], ["阿加西"], W + "Wounds_of_Armenia ; https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D0%BD%D1%8B_%D0%90%D1%80%D0%BC%D0%B5%D0%BD%D0%B8%D0%B8"),
    b.S("am-an-1", "anush-tumanyan", "am-dsegh", "The poem as a whole", "全诗",
        "Anush, a village girl, loves the shepherd Saro. At a wedding Saro wrestles her brother Mosi and, instead of letting the friendly bout end in a draw as custom demands, pins him to the ground. Mosi swears vengeance; the lovers run away, and when Anush comes back to the village to seek a reconciliation, Mosi finds Saro and shoots him.",
        "村姑阿努什爱上了牧人萨罗。一场婚宴上，萨罗和她的哥哥莫西摔跤，按规矩这种友谊赛要以平局收场，萨罗却把莫西压倒在地。莫西发誓报仇；两个恋人私奔，阿努什回村想求和解时，莫西找到萨罗，开枪打死了他。",
        ["Saro"], ["萨罗"], W + "Anoush ; " + W + "Hovhannes_Tumanyan"),
    b.S("am-ln-1", "land-of-nairi", "am-charents", "The novel as a whole", "全书",
        "The first part portrays the public figures and places of Kars and its Armenian public life; the second shows the town and its leaders during the First World War; the third tells of the fall of Kars and the end of the dream of 'Nairi', a land that, Charents wrote, is not visible, a horrifying secret and an amazing amazement.",
        "第一部描写卡尔斯的头面人物和街巷，以及那里亚美尼亚人的公共生活；第二部写一战中的这座城和它的领袖们；第三部写卡尔斯的陷落和“奈里”之梦的破灭。恰连茨说，这个奈里之国是看不见的，是一个可怕的秘密、一个惊人的奇迹。",
        ["Kars"], ["卡尔斯"], W + "Yeghishe_Charents"),
    b.S("am-al-1", "abu-lala-mahari", "am-gyumri", "The poem as a whole", "全诗",
        "A philosophical poem named after the 11th-century Arab poet Abu al-Ala al-Maarri, which follows the poet as he turns his back on Baghdad and the society of men and goes out into the desert with a caravan.",
        "一首以 11 世纪阿拉伯诗人阿布·阿拉·马阿里命名的哲理长诗，写诗人背弃巴格达和人间社会，随一支驼队走进沙漠。",
        ["Baghdad"], ["巴格达"], W + "Avetik_Isahakyan"),
    b.S("am-ta-1", "three-apples-fell-from-the-sky", "am-berd", "The novel as a whole", "全书",
        "Maran, high on the slope of Manish-kar, has dwindled to a few dozen old people after earthquake, locusts, famine and war. The book opens as Anatolia Sevoyants, fifty-eight and the youngest person left in the village, lies down to wait for death; instead she marries Vasily and, against all odds, gives birth to a daughter, Voske. The title comes from the ending of Armenian fairy tales: three apples fell from the sky, one for the teller, one for the listener and one for whoever was eavesdropping.",
        "马兰村高踞在马尼什卡尔山坡上，经过地震、蝗灾、饥荒和战争，只剩几十个老人。小说开篇，58 岁、村里最年轻的阿纳托利娅·谢沃扬茨躺下来等死；结果她却嫁给了瓦西里，还出人意料地生下女儿沃斯凯。书名来自亚美尼亚童话的结尾：天上掉下三个苹果，一个给讲故事的人，一个给听故事的人，一个给偷听的人。",
        ["Maran"], ["马兰"], W + "Narine_Abgaryan"),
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

HEAD = "// Armenia, hand-written content (tools/content/batches/add_am1.py, 2026-12-02).\n"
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
