"""12-02: Iran (tools/selection/ir.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No national list of best books was found, in Persian or English; under rule v2
only The Blind Owl qualifies among Iranian books, plus Bartol's Alamut, which qualified in the Slovenian table on 11-26
and waited for a map of Iran. On 12-02 the reader chose to take the classics as exceptions as well: the Shahnameh,
the Divan of Hafez, Saadi's Gulistan, Khayyam's quatrains and Daneshvar's Savushun. All are given as scene notes.
Places, with the reason for each:
- Rey (Rayy): the narrator of The Blind Owl lives outside Rayy.
- Tomb of Ferdowsi (Tus), Tomb of Hafez and Tomb of Saadi (Shiraz), Mausoleum of Omar Khayyam (Nishapur): each poet
  was born and buried in his city, and his book is kept at the tomb.
- Shiraz: Savushun follows a landowning family of Shiraz in the Second World War.
- Alamut Castle (Qazvin province): the setting of Alamut.
The map of Iran (data/ir/geo.js) is built from Natural Earth admin-1: 31 provinces (Natural Earth gives Tehran and
Alborz the same ISO code, so they are keyed by adm1_code and Alborz is IR-ALB).
Usage: python3 -I tools/content/batches/add_ir1.py <app_dir> tools/content/batches/coords/add_ir1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ir", DATE)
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
    BK("the-blind-owl", "The Blind Owl", "盲枭", "بوف کور", "Sadegh Hedayat", "萨迪克·赫达亚特", "1937", "fa", True, ["Buf-e Kur", "بوف کور"]),
    BK("shahnameh", "Shahnameh (The Book of Kings)", "列王纪", "شاهنامه", "Ferdowsi", "菲尔多西", "1010", "fa", True, ["Shahnama", "The Book of Kings", "Rostam", "Rustam", "Sohrab"]),
    BK("divan-of-hafez", "The Divan of Hafez", "哈菲兹诗集", "دیوان حافظ", "Hafez", "哈菲兹", "14th century", "fa", True, ["Divan-e Hafez", "Hafiz", "ghazals"]),
    BK("gulistan", "Gulistan (The Rose Garden)", "蔷薇园", "گلستان", "Saadi", "萨迪", "1258", "fa", True, ["Golestan", "The Rose Garden", "Sa'di"]),
    BK("rubaiyat-khayyam", "Rubaiyat (Quatrains)", "鲁拜集", "رباعیات", "Omar Khayyam", "欧玛尔·海亚姆", "12th century", "fa", True, ["Rubáiyát of Omar Khayyám", "Rubaiyat of Omar Khayyam", "Khayyam"]),
    BK("savushun", "Savushun", "萨巫颂", "سووشون", "Simin Daneshvar", "西敏·达内希瓦尔", "1969", "fa", False, ["Suvashun", "A Persian Requiem", "Zari"]),
    BK("alamut-bartol", "Alamut", "阿拉穆特", "Alamut", "Vladimir Bartol", "弗拉迪米尔·巴尔托尔", "1938", "sl", False, ["Hassan-i Sabbah", "Halima", "ibn Tahir"]),
]
OLD = []

places = [
    b.ORIG("ir-rey", "Rey (Rayy)", "雷伊", *C("ir-rey"),
        "Once a city of its own, the oldest in Tehran province, known in antiquity as Rhages; it is now part of Greater Tehran. The nameless narrator of Sadegh Hedayat's The Blind Owl (1936-37), a painter of pen-case lids sunk in opium and wine, lives in self-imposed exile outside Rayy. Hedayat wrote the book in Tehran around 1930 and first had it copied in Bombay, expecting the Iranian censors to stop it. The photo shows the Tughrul Tower in Rey. The pin is the city",
        "过去是一座独立的城市，德黑兰省最古老的城，古称拉盖；如今已并入大德黑兰。萨迪克·赫达亚特《盲枭》（1936–1937）里那个无名的叙述者，一个画笔盒的画匠，沉溺于鸦片和酒，自我放逐住在雷伊城外。赫达亚特大约 1930 年在德黑兰写成此书，预料伊朗审查会禁它，先在孟买印了油印本。照片是雷伊的图格鲁勒塔。图钉标在城里"),
    b.PIL("ir-ferdowsi-tomb", "Tomb of Ferdowsi, Tus", "图斯的菲尔多西陵墓", *C("ir-ferdowsi-tomb"),
        "Ferdowsi was born in Tus and died there in 1020. In his native town he finished the Shahnameh on 8 March 1010: the national epic of Iran, some 50,000 couplets long, the longest epic poem by a single author. The present tomb, in white stone after the tomb of Cyrus the Great, was put up in 1934 under Reza Shah. The pin is the tomb",
        "菲尔多西生于图斯，1020 年死在这里。他在故乡于 1010 年 3 月 8 日写完了《列王纪》：伊朗的民族史诗，约五万联，是单个作者写成的最长的史诗。现在的陵墓用白石砌成，仿居鲁士大帝陵的样式，1934 年在礼萨·沙时期建成。图钉标在陵墓",
        ["shahnameh"]),
    b.PIL("ir-hafezieh", "Tomb of Hafez (Hafezieh), Shiraz", "设拉子的哈菲兹墓", *C("ir-hafezieh"),
        "Hafez was born in Shiraz and died there in 1390. His collected poems, above all his ghazals, are held by many Iranians to be one of the highest peaks of Persian literature. The present open pavilion over his marble tombstone, in the Musalla Gardens, was built in 1935 to a design by André Godard, and the tomb is visited all the time by the people of Shiraz. The pin is the tomb",
        "哈菲兹生于设拉子，1390 年死在这里。他的诗集，尤其是其中的加扎勒，被许多伊朗人视为波斯文学的巅峰之一。墓在穆萨拉花园里，大理石墓碑上方的敞亭建于 1935 年，由安德烈·戈达尔设计；设拉子人常来这里凭吊。图钉标在墓前",
        ["divan-of-hafez"]),
    b.PIL("ir-saadi-tomb", "Tomb of Saadi, Shiraz", "设拉子的萨迪墓", *C("ir-saadi-tomb"),
        "Saadi came from Shiraz and returned there in 1257 after nearly thirty years of travel; the next year he wrote the Gulistan, perhaps the single most influential work of Persian prose. The present tomb, with its turquoise dome, was built in 1950-52 to a design by Mohsen Foroughi, inspired by the Chehel Sotoun palace. The pin is the tomb",
        "萨迪是设拉子人，在外游历近三十年后于 1257 年回到故乡；第二年他写成了《蔷薇园》，这也许是波斯散文中影响最大的一部。现在的陵墓有一座蓝绿色的穹顶，1950–1952 年按穆赫辛·福鲁吉的设计建成，灵感来自四十柱宫。图钉标在陵墓",
        ["gulistan"]),
    b.PIL("ir-khayyam-tomb", "Mausoleum of Omar Khayyam, Nishapur", "内沙布尔的欧玛尔·海亚姆陵墓", *C("ir-khayyam-tomb"),
        "Omar Khayyam (1048-1131), poet, mathematician and astronomer, was born in Nishapur. The quatrains attributed to him became famous around the world through Edward FitzGerald's English selection of 1859. His white marble mausoleum south-east of the city, designed by Hooshang Seyhoun, was completed in 1963; a star-shaped opening looks up to the sky. The pin is the mausoleum",
        "欧玛尔·海亚姆（1048–1131）是诗人，也是数学家和天文学家，生于内沙布尔。归在他名下的四行诗，因爱德华·菲茨杰拉德 1859 年的英译选本而闻名世界。他的白色大理石陵墓在城东南，由胡尚·赛洪设计，1963 年建成，顶上星形的镂空向天空敞开。图钉标在陵墓",
        ["rubaiyat-khayyam"]),
    b.ORIG("ir-shiraz", "Shiraz", "设拉子", *C("ir-shiraz"),
        "Capital of Fars province, known as the city of poets, literature and flowers; Hafez and Saadi are buried on its northern edge. Simin Daneshvar's Savushun (1969), the first novel in Persian by a woman, follows a landowning family in Shiraz during the occupation of Iran in the Second World War. The photo shows the Eram Garden. The pin is the city",
        "法尔斯省首府，人称诗人、文学与花的城市，哈菲兹和萨迪都葬在城北。西敏·达内希瓦尔的《萨巫颂》（1969）是第一部由女性写的波斯语长篇，写的是第二次世界大战伊朗被占领期间，设拉子一个地主家庭的生活。照片是埃拉姆花园。图钉标在城里"),
    b.ORIG("ir-alamut", "Alamut Castle", "阿拉穆特城堡", *C("ir-alamut"),
        "Ruined mountain fortress, its name meaning \"Eagle's Nest\", in the Alamut region of Qazvin province, about 200 km from Tehran. Hassan-i Sabbah took it in 1090, and until it surrendered to the Mongols in 1256 it was the seat of the Nizari Ismaili state, fabled for its gardens and library. Vladimir Bartol's Slovene novel Alamut (1938) is set in the fortress in the 11th century. The pin is the castle",
        "加兹温省阿拉穆特地区的一座山间要塞遗址，名字意为“鹰巢”，离德黑兰约 200 公里。哈桑·萨巴赫 1090 年夺得此堡，此后直到 1256 年向蒙古人投降，这里一直是尼扎里派伊斯玛仪国家的中心，以花园和藏书闻名。弗拉迪米尔·巴尔托尔的斯洛文尼亚语小说《阿拉穆特》（1938）就发生在 11 世纪的这座城堡里。图钉标在城堡"),
]

lines = [
    b.S("ir-bo-1", "the-blind-owl", "ir-rey", "The novella as a whole", "全书",
        "Shut away outside Rayy, a nameless painter of pen-case lids, numbing himself with opium and wine, tells his story to his shadow, which looks like an owl: how he glimpsed a girl in black under a cypress tree, offering a flower to an old man, and how the image took hold of him and of his brush. In two halves that mirror each other, the book follows his slide into madness; it is held to be the first modern Persian novel.",
        "一个无名的笔盒画匠躲在雷伊城外，用鸦片和酒麻醉自己，把自己的故事讲给像猫头鹰的影子听：他怎样瞥见柏树下一个黑衣少女把一枝花递给一个老人，那幅景象又怎样占据了他和他的画笔。全书前后两部分互为镜像，写他一步步陷入疯狂；它被视为第一部现代波斯语小说。",
        ["owl"], ["猫头鹰"], W + "The_Blind_Owl ; https://www.visitouriran.com/blog/top-must-read-iranian-books-for-international-tourists/"),
    b.S("ir-sh-1", "shahnameh", "ir-ferdowsi-tomb", "The poem as a whole", "全诗",
        "From the creation of the world to the Arab conquest of Iran, Ferdowsi's epic tells the myths, legends and history of the kings of Iran, drawing on an earlier prose Book of Kings compiled in his native Tus. At its heart are the heroes of Sistan: Zal and his son Rostam, \"the bravest of the brave\", whose deeds include the tragic fight with his own son, Sohrab.",
        "菲尔多西的史诗从开天辟地写到阿拉伯人征服伊朗，讲述伊朗历代国王的神话、传说和历史，取材于早年在家乡图斯编成的一部散文体《列王纪》。史诗的核心是锡斯坦的英雄：扎尔和他的儿子鲁斯塔姆，“勇士中的勇士”，他的事迹里有与亲生儿子苏赫拉布的悲剧之战。",
        ["Rostam"], ["鲁斯塔姆"], W + "Shahnameh ; " + W + "Rostam_and_Sohrab"),
    b.S("ir-ha-1", "divan-of-hafez", "ir-hafezieh", "The collection as a whole", "全集",
        "Fewer than five hundred ghazals are generally accepted as Hafez's own: short lyric poems on wine, love and the beloved, often turning on the hypocrisy of the pious, their meanings shifting between the earthly and the mystical. The Divan is in almost every Iranian home, and people still open it at random to seek an omen, the fal-e Hafez.",
        "一般公认的哈菲兹的加扎勒不到五百首：咏酒、咏爱、咏情人的短小抒情诗，常常讥刺伪善的虔诚者，意思在尘世与神秘之间游移。几乎每个伊朗家庭都有一本他的诗集，人们至今还随手翻开它来占卜，叫“哈菲兹占卜”。",
        ["ghazals"], ["加扎勒"], W + "Div%C3%A2n_of_Hafez ; " + W + "Hafez"),
    b.S("ir-gu-1", "gulistan", "ir-saadi-tomb", "The book as a whole", "全书",
        "Saadi's Rose Garden, written in 1258, is a book of short stories and sayings in prose mixed with verse, on kings and dervishes, contentment, youth and old age, love and the duties of companionship. Admired for its \"inimitable simplicity\", it has long been the book of moral teaching given to the young; Iranian students still meet it in the first lesson of their twelfth-grade Persian textbook.",
        "萨迪的《蔷薇园》写于 1258 年，是一部散文夹诗的短篇故事和格言集，讲国王与苦行僧、知足、少年与老年、爱情以及交友之道。它以“无可模仿的朴素”著称，历来是给年轻人的修身读物；伊朗中学生在十二年级波斯语课本的第一课就会读到它。",
        ["Rose Garden"], ["《蔷薇园》"], W + "Gulistan_(book) ; https://blog.faradars.org/%d8%a2%d8%b1%d8%a7%db%8c%d9%87-%d9%87%d8%a7-%d9%88-%d9%85%d8%b9%d9%86%db%8c-%d8%af%d8%b1%d8%b3-%db%8c%da%a9%d9%85-%d9%81%d8%a7%d8%b1%d8%b3%db%8c-%d8%af%d9%88%d8%a7%d8%b2%d8%af%d9%87%d9%85/"),
    b.S("ir-ru-1", "rubaiyat-khayyam", "ir-khayyam-tomb", "The quatrains as a whole", "全集",
        "Short four-line poems attributed to Khayyam, on the brevity of life, the uncertainty of what lies beyond it, and the wine and company to be enjoyed while it lasts. Edward FitzGerald's free English selection of 1859, at first a commercial failure, has since gone through several hundred editions and inspired translations into many languages.",
        "归在海亚姆名下的四行短诗，写人生短促、身后渺茫，劝人趁活着及时饮酒相聚。爱德华·菲茨杰拉德 1859 年的英文意译选本起初卖不出去，后来却印了几百个版本，又引出许多语言的译本。",
        ["FitzGerald"], ["菲茨杰拉德"], W + "Omar_Khayyam ; " + W + "Rubaiyat_of_Omar_Khayyam"),
    b.S("ir-sa-1", "savushun", "ir-shiraz", "The novel as a whole", "全书",
        "Told through the eyes of Zari, wife of the landowner Yusef, the novel follows their family in Shiraz under the foreign occupation of the Second World War. One of its central figures is killed, and his fate, like that of Siavash, the innocent prince of Persian legend, gives the book its name: Savushun is the rite of mourning for Siavash. Readers have long seen Daneshvar herself in Zari and her husband, the writer Jalal Al-e Ahmad, in Yusef.",
        "小说透过地主尤素福的妻子扎丽的眼睛，写第二次世界大战外国军队占领期间设拉子的这一家人。书中一位核心人物遇害，他的结局与波斯传说中无辜的王子夏沃什相似，书名由此而来：“萨巫颂”就是为夏沃什举行的哀悼仪式。读者一向认为扎丽身上有达内希瓦尔本人的影子，尤素福身上有她的丈夫、作家贾拉勒·阿勒-艾哈迈德的影子。",
        ["Zari"], ["扎丽"], W + "Savushun ; https://fa.wikipedia.org/wiki/%D8%B3%D9%88%D9%88%D8%B4%D9%88%D9%86"),
    b.S("ir-al-1", "alamut-bartol", "ir-alamut", "The novel as a whole", "全书",
        "In the 11th century Hassan-i Sabbah, \"Our Master\", rules from the fortress of Alamut. Halima, a girl bought to become one of the houris of the hidden garden he is building, and the young ibn Tahir, who comes to join the garrison, are drawn into his plan: to persuade his young fighters that the garden is paradise, so that they will die for him without fear.",
        "11 世纪，被尊为“我们的导师”的哈桑·萨巴赫在阿拉穆特城堡发号施令。被买来在他修建的秘密花园里扮作天堂仙女的少女哈莉玛，和前来投奔守军的青年伊本·塔希尔，都被卷进了他的计划：让年轻的战士相信花园就是天堂，从而无所畏惧地为他赴死。",
        ["Halima"], ["哈莉玛"], W + "Alamut_(Bartol_novel)"),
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

HEAD = "// Iran, hand-written content (tools/content/batches/add_ir1.py, 2026-12-02).\n"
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
