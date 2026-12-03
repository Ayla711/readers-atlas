"""12-03: Guatemala (tools/selection/gt.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and said on 12-03 that fewer is fine where few qualify). A1 is Prensa Libre's
"ten books Guatemalans like" (22 April 2015, chosen from readers' answers on social media, not ranked, so no top-ten
bonus); A2 is El Mundo's 2001 list of the hundred best Spanish-language novels of the twentieth century. Under the rules
two books qualify: Asturias's Mister President (El Mundo, thegreatestbooks) and Men of Maize (both lists, and the Nobel
Prize counted on his highest-scoring book). As the reader decided on 12-02, two recognised classics are taken as
exceptions: the Popol Vuh and José Milla's La hija del Adelantado (Prensa Libre list only). All given as scene notes.
Places, with the reason for each:
- Guatemala City (prototype): the unnamed capital of Mister President.  - San Miguel Acatán: Nicho Aquino's town.
- Chichicastenango (pilgrimage): where Ximénez copied out the Popol Vuh.
- Ciudad Vieja: the old capital destroyed in 1541, where La hija del Adelantado is set.
The map (data/gt/geo.js) is Natural Earth admin-1 (22 departments), which matches Guatemala's outline in the China view.
Usage: python3 -I tools/content/batches/add_gt1.py <app_dir> tools/content/batches/coords/add_gt1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "gt", DATE)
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
    BK("el-senor-presidente", "Mister President", "总统先生", "El Señor Presidente", "Miguel Ángel Asturias", "米格尔·安赫尔·阿斯图里亚斯", "1946", "es", False, ["El Señor Presidente", "The President", "Cara de Ángel", "Pelele"]),
    BK("hombres-de-maiz", "Men of Maize", "玉米人", "Hombres de maíz", "Miguel Ángel Asturias", "米格尔·安赫尔·阿斯图里亚斯", "1949", "es", False, ["Gaspar Ilóm", "Nicho Aquino", "María Tecún"]),
    BK("popol-vuh", "Popol Vuh", "波波尔·乌", None, "Anonymous", "佚名", "c. 1550", "quc", True, ["Book of the Community", "Hunahpú", "Xbalanqué", "Popol Wuj"]),
    BK("la-hija-del-adelantado", "The Governor's Daughter", "总督的女儿", "La hija del Adelantado", "José Milla y Vidaurre", "何塞·米利亚-比道雷", "1866", "es", True, ["Leonor de Alvarado", "Pedro de Alvarado", "Beatriz de la Cueva", "Salomé Jil"]),
]
OLD = []

places = [
    b.PROTO("gt-guatemala-city", "Guatemala City (Mister President)", "危地马拉城（《总统先生》的原型）", *C("gt-guatemala-city"),
        "Capital of Guatemala and Miguel Ángel Asturias's home city, where he was born in 1899 and lived through the earthquake of 1917. His Mister President (1946), one of the founding dictator novels and on El Mundo's list of the hundred best Spanish-language novels of the twentieth century, never names its city or its country, but the President was drawn from Manuel Estrada Cabrera, who ruled Guatemala from 1898 to 1920. Asturias finished the book in 1933; censorship kept it unpublished until 1946, when it came out in Mexico. He won the Nobel Prize in Literature in 1967. The photo shows the Metropolitan Cathedral, whose porch opens the novel, seen from the air. The pin is the city",
        "危地马拉首都，米格尔·安赫尔·阿斯图里亚斯的家乡，他 1899 年生在这里，也在这里经历了 1917 年的大地震。他的《总统先生》（1946）是独裁者小说的开山之作之一，也进了《世界报》“20 世纪 100 部最佳西语小说”；书里从不点出城市和国家的名字，但总统的原型是 1898 到 1920 年统治危地马拉的曼努埃尔·埃斯特拉达·卡夫雷拉。阿斯图里亚斯 1933 年写完这本书，因为审查拖到 1946 年才在墨西哥出版。他 1967 年获诺贝尔文学奖。照片是从空中看的大教堂，小说就从它的门廊开始。图钉标在城里"),
    b.ORIG("gt-san-miguel-acatan", "San Miguel Acatán", "圣米格尔阿卡坦", *C("gt-san-miguel-acatan"),
        "Mountain town of the Akateko Maya in the department of Huehuetenango. In Miguel Ángel Asturias's Men of Maize (1949), usually considered his masterpiece and on El Mundo's list of the hundred best Spanish-language novels of the twentieth century, the last part follows Nicho Aquino, the postman of San Miguel Acatán, whose wife has left him; sent off to the capital with the town's letters, he turns into a coyote, his guardian spirit. No photo of the town itself could be found; the photo shows the Sierra de los Cuchumatanes, the mountain range of Huehuetenango. The pin is the town",
        "韦韦特南戈省山里的小城，住着阿卡特克玛雅人。米格尔·安赫尔·阿斯图里亚斯的《玉米人》（1949）通常被看作他的代表作，也进了《世界报》“20 世纪 100 部最佳西语小说”；小说最后一部分写的是圣米格尔阿卡坦的邮差尼乔·阿基诺：妻子离他而去，他带着全城的信件上首都，路上变成了一只郊狼，也就是他的守护神灵。找不到这座小城本身的照片；照片是韦韦特南戈的库丘马塔内斯山脉。图钉标在城里"),
    b.PIL("gt-chichicastenango", "Chichicastenango: where the Popol Vuh was written down", "奇奇卡斯特南戈：《波波尔·乌》被记录下来的地方", *C("gt-chichicastenango"),
        "K'iche' Maya market town in the highlands of Quiché. The Popol Vuh, the sacred book of the K'iche', with its creation myth, the adventures of the Hero Twins Hunahpú and Xbalanqué and the history of the K'iche' kings, survives because the Dominican friar Francisco Ximénez came to Santo Tomás Chichicastenango in 1701 and copied it out, probably here, in K'iche' with a Spanish translation beside it. His manuscript is now in the Newberry Library in Chicago. The photo shows the church of Santo Tomás. The pin is the town",
        "基切省高原上基切玛雅人的集镇。《波波尔·乌》是基切人的圣书，写了创世神话、英雄双子乌纳普和斯巴兰克的历险和基切诸王的历史；它能流传下来，是因为多明我会修士弗朗西斯科·希门尼斯 1701 年来到圣托马斯奇奇卡斯特南戈，很可能就在这里，把它用基切语抄下来，旁边附上西班牙语译文。他的手稿现藏芝加哥纽伯里图书馆。照片是圣托马斯教堂。图钉标在镇上",
        ["popol-vuh"]),
    b.ORIG("gt-ciudad-vieja", "Ciudad Vieja (old Santiago de los Caballeros)", "旧城（老圣地亚哥-德洛斯卡瓦列罗斯）", *C("gt-ciudad-vieja"),
        "Town in the Almolonga valley below the Volcán de Agua, on the site of the second Spanish capital of Guatemala, Santiago de los Caballeros, founded in 1527 and destroyed in 1541 by a torrent of mud and water from the volcano, which killed the governor, Beatriz de la Cueva. The Governor's Daughter (1866), by José Milla, regarded as the founder of Guatemalan fiction, is one of the ten books chosen by Prensa Libre's readers in 2015. It is set in this capital and ends with its destruction. The photo shows the town square. The pin is the town",
        "阿瓜火山下阿莫隆加河谷里的小城，原址是西班牙人在危地马拉的第二座首都圣地亚哥-德洛斯卡瓦列罗斯：1527 年建城，1541 年被火山冲下的泥石洪流毁掉，女总督贝亚特丽斯·德拉奎瓦也死于这场灾难。何塞·米利亚被看作危地马拉小说的开创者，他的《总督的女儿》（1866）是《自由新闻报》2015 年读者选出的十本书之一，故事就发生在这座首都，以它的毁灭收尾。照片是城里的广场。图钉标在城里"),
]

lines = [
    b.S("gt-sp-1", "el-senor-presidente", "gt-guatemala-city", "Part one: the Cathedral Porch", "第一部：教堂门廊",
        "The novel opens on the cathedral porch where the city's beggars sleep. Taunted about his dead mother by Colonel Parrales Sonriente, one of the President's men, the simpleton called the Zany kills him; the regime tortures the beggars into blaming the murder on the President's enemies, General Canales and the lawyer Carvajal, and sends the President's favourite, Miguel Angel Face, to help Canales flee, since flight will look like guilt.",
        "小说开头是城里乞丐们过夜的教堂门廊。总统的亲信帕拉莱斯·松列恩特上校拿死去的母亲取笑一个叫“傻子”的乞丐，傻子一时激愤把他杀了；当局用酷刑逼乞丐们把罪名安到总统的政敌——卡纳莱斯将军和律师卡瓦哈尔——头上，又派总统的宠臣“天使脸”米格尔去帮卡纳莱斯出逃，因为逃跑就等于认罪。",
        ["cathedral porch"], ["教堂门廊"], "https://en.wikipedia.org/wiki/El_Se%C3%B1or_Presidente"),
    b.S("gt-hm-1", "hombres-de-maiz", "gt-san-miguel-acatan", "'Correo-Coyote'", "《邮差郊狼》",
        "The novel begins with Gaspar Ilóm, who leads his people against the ladinos who burn the forest to plant maize for sale, and who is killed for it. In its last part Nicho Aquino, the postman of San Miguel Acatán, comes home to find his wife gone, one more 'tecuna' in the legend of María Tecún; carrying the town's mail to the capital, he follows an old man into the caves and becomes a coyote.",
        "小说从加斯帕尔·伊隆写起：他带领族人反抗为卖玉米而烧林的拉迪诺人，因此被杀。最后一部分，圣米格尔阿卡坦的邮差尼乔·阿基诺回到家，发现妻子走了，又一个“特库娜”，应了玛丽亚·特昆的传说；他带着全城的信件去首都，跟着一个老人走进山洞，变成了一只郊狼。",
        ["San Miguel Acatán"], ["圣米格尔阿卡坦"], "https://es.wikipedia.org/wiki/Hombres_de_ma%C3%ADz ; https://www.encyclopedia.com/arts/culture-magazines/men-maize ; https://guillermomaynez.com/un-nuevo-popol-vuh-hombres-de-maiz-de-miguel-angel-asturias/"),
    b.S("gt-pv-1", "popol-vuh", "gt-chichicastenango", "The book as a whole", "全书",
        "The Popol Vuh begins before the world, with the gods trying again and again to make beings who would speak and praise them, first from mud, then from wood, until at last they shape people from maize. Between those attempts it tells of the Hero Twins, Hunahpú and Xbalanqué, who go down to the underworld of Xibalba and outwit its lords, and it ends with the wanderings and the lineages of the K'iche' kings.",
        "《波波尔·乌》从世界诞生之前讲起：众神一次又一次想造出会说话、会赞美他们的生灵，先用泥，再用木头，最后才用玉米造出了人。其间还讲了英雄双子乌纳普和斯巴兰克下到冥界希巴尔巴、智胜冥王的故事，最后以基切诸王的迁徙和世系收尾。",
        ["maize"], ["玉米"], "https://en.wikipedia.org/wiki/Popol_Vuh"),
    b.S("gt-ha-1", "la-hija-del-adelantado", "gt-ciudad-vieja", "The novel as a whole", "全书",
        "Pedro de Alvarado, the conqueror of Guatemala, returns to the capital as governor with his wife, Beatriz de la Cueva, and his mestiza daughter Leonor. Leonor secretly loves Alvarado's loyal captain Pedro de Portocarrero, whom the jealous widow Agustina Córdoba wants back, helped by the scheming herbalist; the intrigues, duels and poisonings run on until the disaster that destroys the city.",
        "征服危地马拉的佩德罗·德阿尔瓦拉多以总督身份回到首都，带着妻子贝亚特丽斯·德拉奎瓦和混血女儿莱昂诺尔。莱昂诺尔暗恋阿尔瓦拉多的忠实部将佩德罗·德波托卡雷罗，而善妒的寡妇阿古斯蒂娜·科尔多瓦想把他夺回来，帮她的是诡计多端的草药师；阴谋、决斗和下毒接连不断，直到那场毁灭全城的灾难。",
        ["Leonor"], ["莱昂诺尔"], "https://es.wikipedia.org/wiki/La_hija_del_Adelantado ; https://en.wikipedia.org/wiki/Ciudad_Vieja"),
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

HEAD = "// Guatemala, hand-written content (tools/content/batches/add_gt1.py, 2026-12-03).\n"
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
