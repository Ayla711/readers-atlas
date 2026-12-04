"""12-04: Mozambique (tools/selection/mz.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Mozambican national list was found and no book set here has two lines of evidence, so
the three books are taken as recognised classics (the 12-02 rule): Mia Couto's Sleepwalking Land (National Fiction
Prize of the Mozambican Writers' Association 1995), Paulina Chiziane's Niketche (José Craveirinha Prize 2003) and Luís
Bernardo Honwana's We Killed Mangy-Dog (thegreatestbooks.org 4,745, first of its Mozambique books).
Places, with the reason for each:
- Maputo: where Rami and Tony live in Niketche.
- Beira: Mia Couto's birthplace and home town (pilgrimage).
- Moamba: the town where Honwana grew up (pilgrimage).
The map (data/mz/geo.js) is Natural Earth admin-1: Mozambique's ten provinces, with Maputo City split from Maputo
Province by Natural Earth's adm1_code (both carry MZ-L).
Usage: python3 -I tools/content/batches/add_mz1.py <app_dir> tools/content/batches/coords/add_mz1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mz", DATE)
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
    BK("sleepwalking-land", "Sleepwalking Land", "梦游之地", "Terra Sonâmbula", "Mia Couto", "米亚·科托", "1992", "pt", False, ["Terra Sonâmbula", "Muidinga", "Tuahir", "Kindzu"]),
    BK("niketche-chiziane", "The First Wife: A Tale of Polygamy", "尼凯切：一个一夫多妻的故事", "Niketche: Uma História de Poligamia", "Paulina Chiziane", "保利娜·希齐亚内", "2002", "pt", False, ["Niketche", "The First Wife", "Rami"]),
    BK("we-killed-mangy-dog", "We Killed Mangy-Dog and Other Stories", "我们杀了癞皮狗", "Nós Matámos o Cão Tinhoso", "Luís Bernardo Honwana", "路易斯·贝尔纳多·洪瓦纳", "1964", "pt", False, ["Nós Matámos o Cão Tinhoso", "We Killed Mangy Dog", "Cão-Tinhoso", "Ginho"]),
]
OLD = []

places = [
    b.ORIG("mz-maputo", "Maputo", "马普托", *C("mz-maputo"),
        "Capital of Mozambique, on Maputo Bay; called Lourenço Marques in colonial times. In Paulina Chiziane's Niketche (2002) Rami, the narrator, lives here with her husband Tony, a senior police officer, whose other wives and children turn out to be spread across the country. The novel won the José Craveirinha Prize in 2003, and Chiziane, the first Mozambican woman to publish a novel, received the Camões Prize in 2021. David Brookshaw's English translation, The First Wife, came out in 2016. It has about 2,800 Goodreads ratings; Mozambique has no national list, so it is taken as a prize-winning classic. The photo shows Maputo from the bay. The pin is the city",
        "莫桑比克首都，位于马普托湾畔，殖民时期叫洛伦索-马贵斯。保利娜·希齐亚内的《尼凯切》（2002）里，叙述者拉米和丈夫托尼住在这里；托尼是警界的高级官员，他的另外几个妻子和孩子原来散布在全国各地。这部小说获得 2003 年若泽·克拉韦里尼亚文学奖；希齐亚内是第一位出版长篇小说的莫桑比克女性，2021 年获得卡蒙斯奖。大卫·布鲁克肖的英译本《第一个妻子》2016 年出版。这本书在 Goodreads 上约有 2800 人评分；莫桑比克没有本国名单，所以作为获奖的经典破例收入。照片是从海湾上看马普托。图钉标在城里"),
    b.PIL("mz-beira", "Beira, Mia Couto's home town", "米亚·科托的故乡贝拉", *C("mz-beira"),
        "Port city on the coast of Sofala, where Mia Couto was born in 1955 and grew up and went to school until he moved to the capital in 1971; his first poems were printed in a Beira newspaper, Notícias da Beira, when he was fourteen. His first novel, Sleepwalking Land (1992), set on the roads of Mozambique during the civil war, won the National Fiction Prize of the Mozambican Writers' Association in 1995, and a jury at the Zimbabwe International Book Fair named it one of the twelve best African books of the twentieth century. Couto received the Camões Prize in 2013 and the Neustadt Prize in 2014. The novel has about 6,600 Goodreads ratings; Mozambique has no national list, so it is taken as a prize-winning classic. The photo shows the centre of Beira. The pin is the city",
        "索法拉海岸上的港口城市。米亚·科托 1955 年生在这里，在这里长大、上学，1971 年才搬到首都；他十四岁时，第一批诗作就登在贝拉的报纸《贝拉新闻》上。他的第一部长篇《梦游之地》（1992）以内战中莫桑比克的道路为背景，1995 年获得莫桑比克作家协会国家小说奖，津巴布韦国际书展的评委会把它评为 20 世纪最好的十二部非洲图书之一。科托 2013 年获得卡蒙斯奖，2014 年获得纽斯塔特文学奖。这部小说在 Goodreads 上约有 6600 人评分；莫桑比克没有本国名单，所以作为获奖的经典破例收入。照片是贝拉市中心。图钉标在城里",
        ["sleepwalking-land"]),
    b.PIL("mz-moamba", "Moamba, where Luís Bernardo Honwana grew up", "洪瓦纳长大的莫安巴", *C("mz-moamba"),
        "Small town in the interior of Maputo Province, on the old road from the capital to the border town of Ressano Garcia. Luís Bernardo Honwana, born in Lourenço Marques (now Maputo) in 1942, grew up here, where his father worked as an interpreter for the colonial administration; he moved to the capital at seventeen. His only book of stories, We Killed Mangy-Dog (1964), set among the people of southern Mozambique under Portuguese rule, came out when he was twenty-two; he was arrested by the Portuguese political police, PIDE, and the book was banned. Dorothy Guedes's English translation appeared in Heinemann's African Writers Series in 1969. It is 4,745th on thegreatestbooks.org's list and first among its books set in Mozambique; Mozambique has no national list, so it is taken as a recognised classic. The photo, an old one from a Rijksmuseum album, shows the railway station probably at Pessene, in Moamba district. The pin is Moamba",
        "马普托省内陆的小镇，在从首都通往边境小镇雷萨诺加西亚的老路上。路易斯·贝尔纳多·洪瓦纳 1942 年生于洛伦索-马贵斯（今马普托），在这里长大，他父亲在殖民政府里当翻译；十七岁时他搬到首都。他唯一的短篇小说集《我们杀了癞皮狗》（1964）写的是葡萄牙统治下莫桑比克南部的人们，出版时他二十二岁；他被葡萄牙政治警察（PIDE）逮捕，书也遭查禁。多萝西·吉德斯的英译本 1969 年收入海涅曼“非洲作家丛书”。这本书在 thegreatestbooks.org 排第 4745，在以莫桑比克为背景的书里排第一；莫桑比克没有本国名单，所以作为公认的经典破例收入。照片是荷兰国立博物馆相册里的一张老照片，拍的大概是莫安巴县佩塞内的火车站。图钉标在莫安巴",
        ["we-killed-mangy-dog"]),
]

lines = [
    b.S("mz-niketche-1", "niketche-chiziane", "mz-maputo", "The novel as a whole", "全书",
        "Rami has been married for twenty years to Tony, a senior police officer in Maputo, when she discovers that he is a polygamist: besides her he has four other women and a crowd of children, the women scattered across the country, from Inhambane to Zambézia, Nampula and Cabo Delgado. Instead of giving up, Rami tries everything to win him back, from a school that teaches the arts of love to magic, and then sets out to find the other wives. She comes to know them, at first as rivals and then as allies, and helps them set up small businesses of their own. Through their lives the novel sets the patriarchal customs of the south against the matriarchal traditions of the north, and asks what polygamy, and monogamy, mean for the women of Mozambique.",
        "拉米和托尼结婚已经二十年；托尼是马普托警界的高级官员。有一天拉米发现他是个一夫多妻者：除了她，他还有四个女人和一大群孩子，这些女人散布在全国各地，从伊尼扬巴内到赞比西亚、楠普拉和德尔加杜角。拉米没有就此放手，她想尽办法要把丈夫挽回来，去上教人恋爱之道的学校，又求助于巫术，后来干脆动身去找另外几个妻子。她结识了她们，起先当她们是对手，后来成了同盟，还帮她们做起了自己的小生意。小说借这些女人的生活，把南方的父权习俗和北方的母系传统放在一起对照，追问一夫多妻——还有一夫一妻——对莫桑比克的女人究竟意味着什么。",
        ["Maputo"], ["马普托"], "https://www.ub.edu/lletradedona/node/411 ; https://www.wordswithoutborders.org/book-review/the-first-wife-a-tale-of-polygamy-by-paulina-chiziane ; https://archipelagobooks.org/?p=18841 ; " + W + "Paulina_Chiziane"),
    b.S("mz-sleepwalking-1", "sleepwalking-land", "mz-beira", "The novel as a whole", "全书",
        "During Mozambique's civil war, the old man Tuahir rescues a boy, Muidinga, who has lost his memory, and the two wander together, fleeing the fighting. On a road they take shelter in a burnt-out bus full of charred bodies; beside it lies another dead man, and Muidinga finds his notebooks. They are the diary of Kindzu, the son of a sleepwalking fisherman, who set out from his coastal village after the war began to look for the Naparamas, warriors blessed by healers, whom he saw as the only hope against the warlords, and on his journey met Farida, the mother of a boy named Gaspar. As Muidinga reads the notebooks aloud to Tuahir, the two journeys, past and present, run side by side until in the last notebook Kindzu reaches the burnt bus and sees a boy holding his notebooks; the boy is Gaspar, and perhaps Muidinga himself.",
        "莫桑比克内战期间，老人图阿伊尔救下了一个失去记忆的男孩穆伊丁加，两人一起四处流浪，躲避战火。他们在路上躲进一辆烧毁的公共汽车，车里满是烧焦的尸体；车旁还躺着一个死人，穆伊丁加在他身边发现了几本笔记。那是金祖的日记：他是一个梦游的渔夫的儿子，战争爆发后离开海边的村子，去寻找纳帕拉马——受过巫医祝福的战士，他把他们看作对抗军阀的唯一希望；路上他遇见了法丽达，她有个儿子叫加斯帕尔。穆伊丁加把笔记念给图阿伊尔听，过去和现在两段旅程并行向前，直到最后一本笔记里，金祖走到那辆烧毁的汽车前，看见一个男孩捧着他的笔记——那是加斯帕尔，也许就是穆伊丁加。",
        ["Muidinga"], ["穆伊丁加"], "https://pt.wikipedia.org/wiki/Terra_Son%C3%A2mbula ; " + W + "Mia_Couto"),
    b.S("mz-mangydog-1", "we-killed-mangy-dog", "mz-moamba", "The title story, \"We Killed Mangy-Dog\"", "同名短篇《我们杀了癞皮狗》",
        "Ginho, a Black boy who has been brought up in Portuguese ways and is kept at a distance by the other children, tells the story of Mangy-Dog, a diseased, helpless stray that is slowly dying and is shunned even by the other dogs. Ginho pities it, partly because a girl, Isaura, loves the dog. One day the veterinarian asks Ginho and his schoolmates, white, Indian, Arab and Chinese boys led by the white boy Quim, to kill the dog, presenting it as a hunt among friends. Ginho alone says he does not want to; the others make him shoot first, and when he misses they shoot the dog themselves, while Quim shouts at Isaura to go away as she tries to stop them.",
        "金尼奥是个按葡萄牙方式教养长大的黑人男孩，别的孩子都和他疏远。他讲的是“癞皮狗”的故事：一条生了病、无依无靠的野狗，正在慢慢死去，连别的狗都躲着它。金尼奥可怜它，一半也是因为一个叫伊莎乌拉的女孩爱这条狗。有一天，兽医要金尼奥和他的同学们——白人、印度人、阿拉伯人和华人男孩，领头的是白人男孩金——去杀掉这条狗，说得像是朋友们一起去打猎。只有金尼奥说他不想去；别人逼他先开枪，他没打中，他们便自己开枪打死了狗，而伊莎乌拉想拦住他们时，金冲她大喊，叫她走开。",
        ["Mangy-Dog"], ["癞皮狗"], W + "We_Killed_Mangy_Dog_and_Other_Stories ; " + W + "Luis_Bernardo_Honwana"),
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

HEAD = "// Mozambique, hand-written content (tools/content/batches/add_mz1.py, 2026-12-04).\n"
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
