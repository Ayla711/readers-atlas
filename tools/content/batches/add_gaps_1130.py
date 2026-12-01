"""11-30: the books found missing when the first 25 of each national list on thegreatestbooks.org were set against
the maps of the UK, the US, France, Russia, Japan and China (tools/selection/verify/src_1130/tgb_portraits_1130.txt).
The reader's rule of that day: a book found missing is added at once.

38 new books and 5 that were only on other countries' maps. Each is put on its own country's map in one of three
ways, whichever is true to the book: a new place (25, all with photos), a scene note at a place the map already had,
or a place in the writer's life that now lists it (book_ids of an existing pilgrimage place).
Not added: Ha Jin's Waiting (its Muji City and Goose Village are invented and no real place could be confirmed).

All notes are scene notes in our own words, no quotations; the facts are from the pages named in fact_source.
Coordinates: coords/add_gaps_1130.json (Wikipedia article coordinates; Commons or Wikidata where there is no article).
China and France are pack countries: what is appended to data/<code> is written into packs/<code> as well, so that a
later re-import keeps it (photos.json is filled by the photo step).

Usage: python3 -I add_gaps_1130.py <app_dir> <coords.json> [country ...]"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
ONLY = sys.argv[3:]
DATE = "2026-11-30"
W, JAW, ZHW, FRW = b.W, "https://ja.wikipedia.org/wiki/", "https://zh.wikipedia.org/wiki/", "https://fr.wikipedia.org/wiki/"
PACKED = {"cn", "fr"}

ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))

def BK(id, title, zh, orig, author, year, lang, pd, aliases=(), author_zh=None, author_orig=None):
    """a book record; an author the atlas already has keeps the spelling and the Chinese name it has there"""
    a = ALL.get(author) or (author, author_zh, author_orig)
    assert a[1], author
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2] or author_orig: d["author_orig"] = a[2] or author_orig
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=None)
    if aliases: d["aliases"] = list(aliases)
    return d

def C(pid):
    c = CO[pid]
    return c["lat"], c["lon"], c["st"], c["su"]
def ORIG(pid, name, zh, en, zhn, ids, src): return b.ORIG(pid, name, zh, *C(pid), en, zhn, book_ids=ids, fact_source=src)
def PROTO(pid, name, zh, en, zhn, ids, src): return b.PROTO(pid, name, zh, *C(pid), en, zhn, book_ids=ids, fact_source=src)
def PIL(pid, name, zh, en, zhn, ids, src): return b.PIL(pid, name, zh, *C(pid), en, zhn, ids, fact_source=src)
S = b.S

def uk():
    books = [BK("under-the-volcano", "Under the Volcano", "火山下", None, "Malcolm Lowry", "1947", "en", False, ["Geoffrey Firmin", "Quauhnahuac", "the Consul"], "马尔科姆·劳瑞"),
             BK("golden-notebook", "The Golden Notebook", "金色笔记", None, "Doris Lessing", "1962", "en", False, ["Anna Wulf", "Free Women"], "多丽丝·莱辛")]
    places = [
        PIL("ripe-churchyard", "Malcolm Lowry's grave, Ripe", "东萨塞克斯 · 赖普村的劳瑞墓",
            "Lowry died in June 1957 in a rented cottage in this Sussex village, where he had come back to live after years abroad, and is buried in the churchyard of St John the Baptist. Under the Volcano (1947) follows the last day of a drunken British consul in a Mexican town, on the Day of the Dead in 1938",
            "1957 年 6 月，在国外漂泊多年后回到英国的劳瑞死在这座萨塞克斯村子租来的小屋里，葬在圣约翰浸礼教堂的墓园。《火山下》（1947）写的是 1938 年亡灵节那天，一个酗酒的英国领事在墨西哥小城里度过的最后一天",
            ["under-the-volcano"], W + "Malcolm_Lowry ; " + W + "Chalvington_with_Ripe"),
        PIL("langham-street", "Langham Street, Fitzrovia", "伦敦 · 朗廷街",
            "From 1958 to 1962 Doris Lessing rented a small flat in a mansion block in this street, and here she wrote The Golden Notebook: the novel of Anna Wulf, a writer in 1950s London who keeps four notebooks for the separate parts of her life and tries to bring them together in a fifth, golden one",
            "1958 到 1962 年，多丽丝·莱辛在这条街的一栋公寓楼里租了一套小房子，《金色笔记》就是在这里写的：五十年代的伦敦，作家安娜·沃尔夫用四本笔记分别记下生活的几个侧面，最后想把它们合进第五本，金色的那一本",
            ["golden-notebook"], "https://fitzrovianews.com/2016/12/01/why-is-there-no-blue-plaque-for-doris-lessing-in-langham-street/ ; https://www.britannica.com/topic/The-Golden-Notebook"),
    ]
    return books, places, [], {}

def us():
    books = [BK("absalom-absalom", "Absalom, Absalom!", "押沙龙，押沙龙！", None, "William Faulkner", "1936", "en", False, ["Thomas Sutpen", "Sutpen's Hundred", "Quentin Compson", "萨德本"]),
             BK("portrait-of-a-lady", "The Portrait of a Lady", "一位女士的画像", None, "Henry James", "1881", "en", True, ["Isabel Archer", "Gilbert Osmond", "伊莎贝尔·阿切尔"]),
             BK("pale-fire", "Pale Fire", "微暗的火", None, "Vladimir Nabokov", "1962", "en", False, ["John Shade", "Charles Kinbote", "Zembla", "New Wye", "金波特"])]
    lines = [
        S("absalom-s1", "absalom-absalom", "oxford-mississippi", "Chapters 1–2", "第一、二章",
          "In 1833 Thomas Sutpen rides into Jefferson, the town Faulkner drew from Oxford, with a band of slaves and a French architect, takes a great tract of land from the Chickasaw and raises a mansion on it. Decades later Quentin Compson pieces the story together from what the town remembers, and in the end with his room-mate Shreve at Harvard.",
          "1833 年，托马斯·萨德本带着一群奴隶和一个法国建筑师骑马来到杰弗生镇（福克纳以牛津为原型），从契卡索人手里弄到一大片土地，在上面盖起一座大宅。几十年后，昆丁·康普生靠镇上人的记忆把这段往事一点点拼起来，最后是在哈佛同室友施里夫一起拼完的。",
          ["Jefferson"], ["杰弗生镇"], W + "Absalom,_Absalom!"),
        S("portrait-s1", "portrait-of-a-lady", "us-albany", "Chapters 3–4", "第三、四章",
          "Isabel Archer, twenty-three and newly orphaned, is found reading alone in her grandmother's old house in Albany by her aunt Mrs Touchett, just arrived from Europe, who decides on the spot to take her there.",
          "二十三岁、刚失去父亲的伊莎贝尔·阿切尔，独自在奥尔巴尼祖母的老房子里看书，从欧洲回来的姨妈杜歇夫人找到了她，当场决定带她去欧洲。",
          ["Albany"], ["奥尔巴尼"], W + "The_Portrait_of_a_Lady"),
        S("catch22-us-s1", "catch-22", "denver", "Chapter 18, 'The Soldier Who Saw Everything Twice'", "第十八章《什么都看见两次的士兵》",
          "Yossarian's memories of training go back to Lowry Field at Denver, where as a private he found out that the hospital was the best place in the Army. He complains of a pain in his liver, stays in bed over Thanksgiving, and when that runs out copies the patient who shouts that he sees everything twice.",
          "约塞连对受训的回忆从丹佛的洛厄里机场开始：还是列兵的时候，他就发现医院是军队里最好的去处。他说自己肝疼，在病床上过了感恩节；这一招不灵了，就学那个嚷着“什么东西都看见两个”的病号。",
          ["Lowry Field"], ["洛厄里机场"], W + "Catch-22"),
    ]
    return books, [], lines, {"us-goldwin-smith-hall": ["pale-fire"], "us-hemingway-house": ["fr-sun-also-rises", "farewell-to-arms"]}

def fr():
    books = [BK("fr-second-sex", "The Second Sex", "第二性", "Le Deuxième Sexe", "Simone de Beauvoir", "1949", "fr", False, ["Le Deuxieme Sexe"], "西蒙娜·德·波伏瓦", "Simone de Beauvoir"),
             BK("fr-mans-fate", "Man's Fate", "人的境遇", "La Condition humaine", "André Malraux", "1933", "fr", False, ["Man's Estate", "Kyo", "Tchen", "人的命运"], "安德烈·马尔罗", "André Malraux"),
             BK("fr-bonjour-tristesse", "Bonjour Tristesse", "你好，忧愁", "Bonjour tristesse", "Françoise Sagan", "1954", "fr", False, ["Cécile", "塞茜尔"], "弗朗索瓦丝·萨冈", "Françoise Sagan"),
             BK("fr-counterfeiters", "The Counterfeiters", "伪币制造者", "Les Faux-monnayeurs", "André Gide", "1925", "fr", True, ["Les Faux-monnayeurs", "Bernard Profitendieu", "Édouard"], "安德烈·纪德", "André Gide"),
             BK("fr-democracy-in-america", "Democracy in America", "论美国的民主", "De la démocratie en Amérique", "Alexis de Tocqueville", "1835–1840", "fr", True, ["De la democratie en Amerique"], "托克维尔", "Alexis de Tocqueville"),
             BK("fr-nausea", "Nausea", "恶心", "La Nausée", "Jean-Paul Sartre", "1938", "fr", False, ["La Nausee", "Roquentin", "Bouville", "罗冈丹", "布维尔"], "让-保罗·萨特", "Jean-Paul Sartre")]
    places = [
        PIL("fr-pantheon", "Panthéon, Paris", "巴黎 · 先贤祠",
            "The domed church on the hill of Sainte-Geneviève that became France's resting place for its great men and women. Victor Hugo was carried to its crypt in 1885 and Alexandre Dumas in 2002; in 1996, twenty years after his death, the ashes of André Malraux were brought here. His Man's Fate follows a handful of revolutionaries through the Shanghai rising of 1927",
            "圣热纳维耶芙山上的圆顶教堂，后来成了法国安葬伟人的地方。雨果 1885 年入葬地下墓室，大仲马 2002 年迁入；1996 年，马尔罗去世二十年后，骨灰也移到这里。他的《人的境遇》写的是 1927 年上海起义中的几个革命者",
            ["fr-mans-fate", "fr-les-miserables", "fr-count-monte-cristo"], W + "Panthéon ; " + W + "André_Malraux"),
        PIL("fr-tocqueville", "Tocqueville, Manche", "芒什省 · 托克维尔村",
            "The Norman village whose name the family bears. The château was Alexis de Tocqueville's home, and he lies in the family vault in the churchyard of Saint-Laurent. Democracy in America grew out of the nine months he spent travelling the United States in 1831 and 1832",
            "诺曼底的一座村子，托克维尔家族的姓氏就来自这里。村里的城堡是亚历克西·德·托克维尔的家，他葬在圣洛朗教堂墓园的家族墓穴里。《论美国的民主》出自他 1831 至 1832 年在美国九个月的旅行",
            ["fr-democracy-in-america"], FRW + "Tocqueville_(Manche) ; " + W + "Alexis_de_Tocqueville"),
        PIL("fr-cajarc", "Cajarc", "洛特省 · 卡雅克",
            "Françoise Sagan was born in this small town on the Lot in 1935 and asked to be buried close by, at Seuzac. She was eighteen when Bonjour Tristesse came out in 1954 and made her famous: a seventeen-year-old's summer in a villa on the Riviera with her father and his mistress",
            "1935 年，弗朗索瓦丝·萨冈出生在洛特河边的这座小镇；按她的遗愿，她葬在不远的瑟扎克。1954 年《你好，忧愁》出版时她才十八岁，一举成名：一个十七岁的女孩，同父亲和他的情人在蓝色海岸的别墅里过的一个夏天",
            ["fr-bonjour-tristesse"], W + "Françoise_Sagan ; " + FRW + "Bonjour_tristesse"),
        PIL("fr-mont-noir", "Marguerite Yourcenar Museum, Saint-Jans-Cappel", "圣让卡佩勒 · 尤瑟纳尔博物馆",
            "A small museum in the Flemish village below the Mont Noir, where Marguerite Yourcenar spent her childhood on the family estate. It gathers photographs, books and papers from those years and from her later visits. Memoirs of Hadrian (1951) made her name, and in 1980 she became the first woman elected to the Académie française",
            "法国佛兰德地区黑山脚下村子里的一座小博物馆。尤瑟纳尔的童年是在黑山上的家族庄园里度过的，馆里收着那些年和她后来几次回访留下的照片、著作和文献。《哈德良回忆录》（1951）让她成名，1980 年她成为法兰西学术院第一位女院士",
            ["hadrian"], FRW + "Musée_Marguerite-Yourcenar ; " + W + "Marguerite_Yourcenar"),
    ]
    lines = [
        S("fr-nausea-s1", "fr-nausea", "fr-le-havre", "The whole diary", "整部日记",
          "Antoine Roquentin, a solitary historian, keeps his diary in Bouville, a port Sartre drew from Le Havre, where he taught in the 1930s. One thing after another begins to sicken him: a pebble on the shore, a glass of beer, and at last, in the public garden, the root of a chestnut tree, before which he sees that things simply exist, for no reason.",
          "独来独往的历史学者安托万·罗冈丹在港口城市布维尔写日记，这座城的原型就是萨特三十年代教过书的勒阿弗尔。一样又一样东西开始让他恶心：海滩上的一块卵石，一杯啤酒，最后是公园里一截栗树的树根；在它面前，他明白了万物只是存在着，没有任何理由。",
          ["Bouville"], ["布维尔"], W + "Nausea_(novel)"),
        S("fr-counterfeiters-s1", "fr-counterfeiters", "fr-luxembourg-gardens", "Part 1, chapter 1", "第一部第一章",
          "Bernard Profitendieu, who has just found out that he is not his father's son and means to leave home, goes to find his friend Olivier in the Luxembourg Gardens, where their set of lycée boys meets on Wednesday afternoons to talk about books. Gide took the false coins of his title from a real case of 1906, when counterfeit gold pieces were passed in this garden.",
          "贝尔纳·普罗菲当第厄刚发现自己不是父亲的亲生儿子，决定离家出走；他到卢森堡公园去找好友奥利维埃，他们那群中学生每周三下午都在这里聚会谈书。书名里的伪币出自 1906 年的一桩真事：有人在这座公园里使用假金币。",
          ["Luxembourg Gardens"], ["卢森堡公园"], FRW + "Les_Faux-monnayeurs"),
    ]
    return books, places, lines, {"fr-montparnasse-cemetery": ["fr-second-sex", "fr-nausea"], "fr-stendhal-museum": ["charterhouse-of-parma"]}

def ru():
    books = [BK("demons", "Demons", "群魔", "Бесы", "Fyodor Dostoevsky", "1871–1872", "ru", True, ["The Possessed", "The Devils", "Stavrogin", "Verkhovensky", "Shatov", "斯塔夫罗金", "附魔者"]),
             BK("ivan-denisovich", "One Day in the Life of Ivan Denisovich", "伊万·杰尼索维奇的一天", "Один день Ивана Денисовича", "Aleksandr Solzhenitsyn", "1962", "ru", False, ["Shukhov", "舒霍夫"]),
             BK("death-of-ivan-ilyich", "The Death of Ivan Ilyich", "伊凡·伊里奇之死", "Смерть Ивана Ильича", "Leo Tolstoy", "1886", "ru", True, ["Ivan Ilych", "Gerasim"]),
             BK("red-cavalry", "Red Cavalry", "红色骑兵军", "Конармия", "Isaac Babel", "1926", "ru", True, ["Konarmiya", "Lyutov", "骑兵军"], "伊萨克·巴别尔", "Исаак Бабель"),
             BK("pnin", "Pnin", "普宁", None, "Vladimir Nabokov", "1957", "en", False, ["Timofey Pnin", "Waindell"])]
    places = [
        PROTO("ru-timiryazev", "Timiryazev Academy (the old Petrovskaya Academy), Moscow", "莫斯科 · 季米里亚泽夫农学院（原彼得罗夫农学院）",
              "In 1869 the student Ivan Ivanov was murdered in the grounds of the Petrovskaya Agricultural Academy by Sergei Nechayev and the members of his revolutionary cell, which Ivanov had meant to leave. Dostoevsky built Demons on the case: the killing of Shatov by Pyotr Verkhovensky's group of five",
              "1869 年，大学生伊万·伊万诺夫想退出涅恰耶夫的革命小组，被涅恰耶夫和小组成员杀害在彼得罗夫农学院的园子里。陀思妥耶夫斯基的《群魔》就是照这桩案子写的：彼得·韦尔霍文斯基的“五人小组”杀死沙托夫",
              ["demons"], W + "Demons_(Dostoevsky_novel)"),
        PIL("ru-donskoy", "Donskoy Monastery and Cemetery, Moscow", "莫斯科 · 顿河修道院与顿河公墓",
            "Solzhenitsyn asked to be buried in the old graveyard of the monastery rather than at Novodevichy, and was laid there in 2008. Next door, at the Donskoye Cemetery, a common grave holds the remains of people shot in Stalin's terror, among them Isaac Babel, who rode with the cavalry in the Polish campaign of 1920 and wrote Red Cavalry out of it",
            "索尔仁尼琴生前要求葬在这座修道院的老墓园，而不是新圣女公墓，2008 年在此下葬。隔壁的顿河公墓里有一处合葬墓，埋着斯大林大清洗中被枪决者的遗骸，其中有伊萨克·巴别尔：1920 年他随骑兵军参加波兰战役，写出了《红色骑兵军》",
            ["ivan-denisovich", "red-cavalry", "gulag-archipelago"], W + "Donskoy_Monastery ; " + W + "Donskoye_Cemetery"),
    ]
    return books, places, [], {"ru-yasnaya-polyana": ["death-of-ivan-ilyich"], "ru-nabokov-house": ["pnin"]}

def jp():
    books = [BK("some-prefer-nettles", "Some Prefer Nettles", "食蓼之虫", "蓼喰ふ虫", "Jun'ichiro Tanizaki", "1929", "ja", False, ["Tade kuu mushi", "Kaname", "Misako", "O-hisa", "各有所好"]),
             BK("norwegian-wood", "Norwegian Wood", "挪威的森林", "ノルウェイの森", "Haruki Murakami", "1987", "ja", False, ["Noruwei no Mori", "Toru Watanabe", "Naoko", "Midori", "渡边", "直子", "绿子"]),
             BK("beauty-and-sadness", "Beauty and Sadness", "美丽与哀愁", "美しさと哀しみと", "Yasunari Kawabata", "1961–1963", "ja", False, ["Utsukushisa to Kanashimi to", "Otoko", "Keiko", "音子", "庆子"]),
             BK("sound-of-the-mountain", "The Sound of the Mountain", "山音", "山の音", "Yasunari Kawabata", "1949–1954", "ja", False, ["Yama no Oto", "Shingo", "Kikuko", "信吾", "菊子", "山之音"]),
             BK("twilight-years", "The Twilight Years", "恍惚的人", "恍惚の人", "Sawako Ariyoshi", "1972", "ja", False, ["Kokotsu no Hito", "Akiko", "昭子"], "有吉佐和子", "有吉佐和子"),
             BK("forbidden-colors", "Forbidden Colors", "禁色", "禁色", "Yukio Mishima", "1951–1953", "ja", False, ["Kinjiki", "Yuichi", "Shunsuke", "悠一", "俊辅"]),
             BK("out-kirino", "Out", "OUT（异常）", "OUT", "Natsuo Kirino", "1997", "ja", False, ["Masako", "Satake", "雅子", "佐竹", "异常"], "桐野夏生", "桐野夏生")]
    places = [
        ORIG("jp-chionin", "Chion-in, Kyoto", "京都 · 知恩院",
             "The head temple of the Jodo sect at the foot of Higashiyama. Its seventy-ton bell is rung on New Year's Eve by a team of seventeen monks. Beauty and Sadness opens with the novelist Oki coming down to Kyoto to hear the bells with Otoko, the painter he seduced and left when she was a girl; she has him shown to a room at Chion-in where her pupil Keiko and some maiko sit with them",
             "东山脚下的净土宗总本山。寺里的大钟重七十吨，除夕夜由十七名僧人合力撞响。《美丽与哀愁》开头，小说家大木专程到京都来，想同音子一起听除夕的钟声：音子如今是画家，少女时曾被他诱惑又抛下。她让人把他领到知恩院的一间屋子里，身边坐着弟子庆子和几个舞伎",
             ["beauty-and-sadness"], JAW + "美しさと哀しみと ; " + JAW + "知恩院"),
        PROTO("jp-amanawa", "Amanawa Shinmei Shrine, Kamakura", "镰仓 · 甘绳神明神社",
              "The old shrine under the hill in Hase, beside the house where Kawabata lived. The Kamakura house of The Sound of the Mountain, where the ageing Shingo hears the hill behind him roar in the night and takes it for a warning of his death, is described after this neighbourhood",
              "镰仓长谷山脚下的古老神社，川端康成的家就在旁边。《山音》里信吾在镰仓的家，周围的景物就是照这一带写的：年老的信吾夜里听见屋后的山发出轰鸣，觉得那是死期将近的预告",
              ["sound-of-the-mountain"], JAW + "甘縄神明神社 ; " + JAW + "山の音"),
        PIL("jp-ariyoshi-museum", "Ariyoshi Sawako Memorial Museum, Wakayama", "和歌山 · 有吉佐和子纪念馆",
            "In the city where she was born, a reconstruction of the house in Suginami, Tokyo, where Ariyoshi lived and wrote, with her papers on show. The Twilight Years (1972), in which a working Tokyo housewife is left to look after a father-in-law sinking into dementia, made the whole country talk about old age",
            "在她出生的和歌山市，按原样复原了她在东京杉并区住过、写作过的家，馆内展出她的资料。《恍惚的人》（1972）写东京一位有工作的主妇，独自照料日渐痴呆的公公，让整个日本开始谈论老年问题",
            ["twilight-years"], JAW + "和歌山市立有吉佐和子記念館 ; " + JAW + "恍惚の人"),
        ORIG("jp-kabukicho", "Kabukicho, Shinjuku", "新宿 · 歌舞伎町",
             "Tokyo's biggest entertainment quarter. In Out, four women on the night shift of a boxed-lunch factory in the suburbs help one of them get rid of the husband she has killed. The police fix on Satake, a Shinjuku gangster with a murder in his past who runs his businesses here, and when he has lost everything he comes after the women",
             "东京最大的欢乐街。《OUT》里，郊区便当工厂上夜班的四个女人，帮其中一人处理掉了被她杀死的丈夫。警方认定凶手是佐竹，一个在新宿做生意、有杀人前科的黑道人物；失去一切之后，他反过来追查这几个女人",
             ["out-kirino"], JAW + "OUT_(桐野夏生) ; " + W + "Out_(novel)"),
    ]
    lines = [
        S("tade-s1", "some-prefer-nettles", "jp-osaka", "Chapters 1–3", "第一至三章",
          "Kaname and Misako have quietly agreed to part, and cannot bring themselves to do it. Her father asks them to the puppet theatre in Osaka; Kaname, who has always preferred things Western, finds himself drawn in by the dolls, and by O-hisa, the old man's young mistress, who seems to him like a doll herself.",
          "要和美佐子早已默默商定分手，却迟迟下不了决心。岳父邀他们去大阪看人形净琉璃；一向偏爱西洋趣味的要，不知不觉被木偶吸引住了，也被岳父年轻的情人阿久吸引：在他眼里，她自己就像一个人偶。",
          ["the puppet theatre"], ["人形净琉璃"], JAW + "蓼喰ふ虫"),
        S("utsukushisa-s1", "beauty-and-sadness", "jp-chionin", "Chapter 1, 'Temple Bells'", "第一章《除夕的钟声》",
          "At the end of the year Oki takes the train to Kyoto to hear the New Year's Eve bells with Otoko, whom he has not seen for more than twenty years. It is her pupil, the beautiful Keiko, who comes to fetch him from his hotel, and in the room at Chion-in the two of them are never alone.",
          "年底，大木坐火车去京都，想同二十多年没见的音子一起听除夕的钟声。到旅馆来接他的是音子的弟子、美貌的庆子；在知恩院的那间屋子里，他和音子始终没有单独相处。",
          ["Chion-in"], ["知恩院"], JAW + "美しさと哀しみと"),
        S("yamanooto-s1", "sound-of-the-mountain", "jp-amanawa", "Chapter 1, 'The Sound of the Mountain'", "第一章《山音》",
          "On a still moonlit night Shingo, past sixty and losing his memory, hears a sound from the hill behind the house, like wind far away but with the depth of a rumbling in the earth. It stops, and he is afraid that he has been told his death is near.",
          "一个无风的月夜，年过六十、记性渐差的信吾听见屋后的山上传来一种声音，像远处的风声，却又有地底轰鸣般的深沉。声音停了，他害怕起来：这是不是在预告他的死期。",
          ["the hill behind the house"], ["屋后的山"], JAW + "山の音"),
    ]
    return books, places, lines, {"jp-waseda-murakami": ["norwegian-wood"], "jp-mishima-museum": ["forbidden-colors"]}

def cn():
    books = [BK("dream-of-the-red-chamber", "Dream of the Red Chamber", "红楼梦", "紅樓夢", "Cao Xueqin", "c. 1791", "zh", True, ["The Story of the Stone", "石头记", "Jia Baoyu", "Lin Daiyu", "贾宝玉", "林黛玉", "大观园"], "曹雪芹", "曹雪芹"),
             BK("tao-te-ching", "Tao Te Ching", "道德经", "道德經", "Laozi", "c. 4th century BC", "zh", True, ["Daodejing", "Lao Tzu", "Lao Tsu", "老子"], "老子", "老子"),
             BK("analects", "The Analects", "论语", "論語", "Confucius", "c. 5th–3rd century BC", "zh", True, ["Analects of Confucius", "Lunyu", "孔子"], "孔子", "孔子"),
             BK("romance-of-the-three-kingdoms", "Romance of the Three Kingdoms", "三国演义", "三國演義", "Luo Guanzhong", "14th century", "zh", True, ["Three Kingdoms", "Sanguo Yanyi", "Zhuge Liang", "Cao Cao", "Liu Bei", "诸葛亮", "曹操", "刘备"], "罗贯中", "羅貫中"),
             BK("art-of-war", "The Art of War", "孙子兵法", "孫子兵法", "Sun Tzu", "c. 5th century BC", "zh", True, ["Sunzi", "Sun Wu", "孙武", "孙子"], "孙武", "孫武"),
             BK("wild-swans", "Wild Swans", "鸿：三代中国女人的故事", None, "Jung Chang", "1991", "en", False, ["Three Daughters of China", "张戎"], "张戎", "Jung Chang"),
             BK("quotations-from-chairman-mao", "Quotations from Chairman Mao Tse-tung", "毛主席语录", "毛主席语录", "Mao Zedong", "1964", "zh", False, ["Little Red Book", "小红书", "红宝书"], "毛泽东", "毛泽东"),
             BK("i-ching", "I Ching (Book of Changes)", "易经", "易經", "Anonymous", "c. 10th–8th century BC", "zh", True, ["Book of Changes", "Yijing", "Zhouyi", "周易"], "佚名", "佚名"),
             BK("plum-in-the-golden-vase", "The Plum in the Golden Vase", "金瓶梅", "金瓶梅", "Lanling Xiaoxiao Sheng", "c. 1610", "zh", True, ["Jin Ping Mei", "The Golden Lotus", "Ximen Qing", "西门庆", "潘金莲"], "兰陵笑笑生", "蘭陵笑笑生"),
             BK("cat-country", "Cat Country", "猫城记", "貓城記", "Lao She", "1932", "zh", True, ["Cat City", "Maocheng ji"]),
             BK("red-sorghum", "Red Sorghum", "红高粱家族", "红高粱家族", "Mo Yan", "1987", "zh", False, ["Red Sorghum Clan", "Hong gaoliang", "我爷爷", "我奶奶"]),
             BK("mencius", "Mencius", "孟子", "孟子", "Mencius", "c. 300 BC", "zh", True, ["Mengzi", "Meng Ke", "孟轲"], "孟子", "孟子"),
             BK("shijing", "The Book of Songs", "诗经", "詩經", "Anonymous", "11th–7th century BC", "zh", True, ["Shijing", "Classic of Poetry", "Book of Odes", "关雎"], "佚名", "佚名"),
             BK("balzac-seamstress", "Balzac and the Little Chinese Seamstress", "巴尔扎克与小裁缝", "Balzac et la Petite Tailleuse chinoise", "Dai Sijie", "2000", "fr", False, ["Luo", "Four-Eyes", "Phoenix of the Sky", "小裁缝"], "戴思杰", "Dai Sijie"),
             BK("soul-mountain", "Soul Mountain", "灵山", "靈山", "Gao Xingjian", "1990", "zh", False, ["Lingshan"], "高行健", "高行健")]
    places = [
        PIL("cn-jiangning-weaving", "Jiangning Imperial Silk Manufacturing Museum, Nanjing", "南京 · 江宁织造博物馆",
            "The museum stands on the site of the west garden of the Jiangning Imperial Silk Office, which Cao Xueqin's family headed for three generations until its ruin, and which is taken as the model for the great household of Dream of the Red Chamber. It opened in 2013 and is given to the silk office and to the novel",
            "博物馆建在清代江宁织造署西花园的遗址上。曹雪芹家三代人执掌江宁织造，直到被抄家；一般认为《红楼梦》里的贾府就是照这里写的。2013 年开馆，以江宁织造和《红楼梦》为主题",
            ["dream-of-the-red-chamber"], ZHW + "南京江宁织造博物馆"),
        PIL("cn-daguanyuan", "Grand View Garden, Beijing", "北京 · 大观园",
            "A garden laid out from 1984 as the set of the television Dream of the Red Chamber, following the Grand View Garden of the novel court by court: Baoyu's Yihong Court, Daiyu's Xiaoxiang Lodge and the rest. It has been kept as a park",
            "1984 年为拍摄电视剧《红楼梦》开始修建的园林，照小说里的大观园一处一处仿建：宝玉的怡红院、黛玉的潇湘馆等等。拍完之后作为公园保留了下来",
            ["dream-of-the-red-chamber"], ZHW + "北京大观园"),
        PIL("cn-louguantai", "Louguantai, Zhouzhi", "周至 · 楼观台",
            "A Taoist temple on a spur of the Zhongnan Mountains, west of Xi'an. Tradition has it that Laozi, travelling west, set out the Tao Te Ching here for Yin Xi, the keeper of the pass, which is why it is also called the Terrace of the Teaching of the Scripture; Taoists count it among their oldest holy places",
            "终南山北麓的道观，在西安以西。相传老子西行途中在这里为关令尹喜讲授《道德经》，所以又叫“说经台”；道教把它看作最早的圣地之一",
            ["tao-te-ching"], ZHW + "楼观台 ; " + W + "Louguantai"),
        PIL("cn-qufu-kong-temple", "Temple of Confucius, Qufu", "曲阜 · 孔庙",
            "The great temple in Confucius's home town. Its Apricot Platform marks the spot where he is said to have taught the disciples whose record of his sayings became the Analects, and its Hall of Poetry and Rites recalls his telling his son that a man who has not studied the Songs has nothing to say",
            "孔子故里的大庙。庙里的杏坛，相传是孔子讲学的地方，弟子们记下他的言行，就是《论语》；诗礼堂纪念的是他对儿子孔鲤说的话：“不学诗，无以言。”",
            ["analects", "shijing"], ZHW + "曲阜孔庙 ; https://zh.wikisource.org/wiki/論語/季氏第十六"),
        ORIG("cn-chibi", "Red Cliff, Chibi", "赤壁 · 赤壁古战场",
             "The cliff on the south bank of the Yangtze, north-west of today's Chibi city, off which the allied fleets of Sun Quan and Liu Bei burned Cao Cao's ships in the winter of 208. Romance of the Three Kingdoms makes the battle its great set piece: the arrows borrowed with straw boats, the ships chained together, Zhuge Liang calling up the east wind",
             "长江南岸的石壁，在今赤壁市西北。建安十三年冬，孙权、刘备的联军在这里火烧曹操的战船。《三国演义》把这一战写成全书最精彩的段落：草船借箭、铁索连舟、诸葛亮借东风",
             ["romance-of-the-three-kingdoms"], W + "Battle_of_Red_Cliffs ; " + ZHW + "赤壁之战"),
        PIL("cn-yinqueshan", "Yinqueshan Han Tombs Bamboo Slips Museum, Linyi", "临沂 · 银雀山汉墓竹简博物馆",
            "In 1972 two Han tombs on this hill gave up nearly five thousand bamboo slips, among them the thirteen chapters of Sun Tzu's Art of War and the long-lost Art of War of Sun Bin. They are the oldest copies of the book that survive, and the museum stands at the tombs",
            "1972 年，这座小山上的两座汉墓出土了近五千枚竹简，其中有《孙子兵法》十三篇和失传已久的《孙膑兵法》，是现存最早的《孙子兵法》抄本。博物馆就建在墓葬所在地",
            ["art-of-war"], ZHW + "银雀山汉墓 ; " + W + "Yinqueshan_Han_Slips"),
        PIL("cn-youli", "Youli City, Tangyin", "汤阴 · 羑里城",
            "The earth platform north of Tangyin held to be the prison where the last king of Shang kept Ji Chang, later King Wen of Zhou. In his captivity, tradition says, he worked out the sixty-four hexagrams of the Book of Changes",
            "汤阴城北的土台遗址，相传是商纣王囚禁姬昌（后来的周文王）的地方。传说文王被囚期间在这里推演出六十四卦，成为《周易》",
            ["i-ching"], ZHW + "羑里城遗址 ; " + W + "Youli"),
        ORIG("cn-linqing", "Linqing, on the Grand Canal", "临清 · 运河码头",
             "A Ming boom town where the Grand Canal meets the Wei River, the seat of one of the canal's great customs houses. The Plum in the Golden Vase is set in Qinghe, a county town of western Shandong, and the Linqing wharves are its gate to the world: late in the book the ruined Chen Jingji ends up at the Yangong temple by the Linqing docks",
             "京杭大运河与卫河交汇处的明代商埠，运河上的大钞关之一就设在这里。《金瓶梅》的故事发生在鲁西的清河县，临清码头是它通向外面世界的门户；小说后半部，败落的陈经济就流落到临清码头的晏公庙",
             ["plum-in-the-golden-vase"], W + "Linqing ; " + ZHW + "晏公 ; " + ZHW + "临清运河钞关"),
        PIL("cn-mengmiao", "Temple of Mencius, Zoucheng", "邹城 · 孟庙",
            "The temple to Mencius, the 'Second Sage', in his home town of Zoucheng, a short way south of Qufu; with the family mansion and the family cemetery it makes up the 'Three Mengs'. The book that carries his name records his arguments with kings and rivals a century and more after Confucius",
            "孟子故里邹城祭祀“亚圣”的庙宇，在曲阜南面不远，同孟府、孟林合称“三孟”。《孟子》一书记录了他在孔子身后一百多年里同各国君主和论敌的辩论",
            ["mencius"], ZHW + "孟庙"),
        ORIG("cn-jinzhou", "Jinzhou", "锦州",
             "The Manchurian city where Wild Swans begins. Jung Chang's grandmother, given as a girl to a warlord general as his concubine, later made a home here with the old doctor Xia, and here her mother grew up; the city was one of the main battlefields of the civil war in the north-east in 1948",
             "《鸿》的故事从这座东北城市讲起。张戎的外祖母少女时被送给一个军阀将军做妾，后来同年长的夏大夫在锦州安了家，张戎的母亲就在这里长大；1948 年，锦州是辽沈战役的主战场之一",
             ["wild-swans"], W + "Wild_Swans ; " + ZHW + "锦州市"),
        PIL("cn-shaoshan", "Mao Zedong's Former Residence, Shaoshan", "韶山 · 毛泽东同志故居",
            "The farmhouse at Shaoshanchong where Mao Zedong was born in 1893. The Quotations from Chairman Mao, first issued in 1964 and known abroad as the Little Red Book, spread across China and round the world during the Cultural Revolution",
            "韶山冲上屋场的农舍，1893 年毛泽东在这里出生。《毛主席语录》1964 年初版，国外称为“小红书”，文化大革命期间在中国和世界各地广泛流传",
            ["quotations-from-chairman-mao"], ZHW + "韶山冲毛泽东同志故居 ; " + ZHW + "毛主席语录"),
        PROTO("cn-yaan", "Ya'an, Sichuan", "四川 · 雅安",
              "The mountain country on the western edge of the Sichuan basin where Dai Sijie was sent for re-education from 1971 to 1974. His novel turns it into a mountain called Phoenix of the Sky, where two city boys are put to work in the coal mine and the rice fields, and get hold of a hidden suitcase of translated novels",
              "四川盆地西缘的山区，1971 至 1974 年戴思杰被下放到这里接受“再教育”。小说里，这里成了一座叫“天凤山”的大山：两个城里少年在山上挖煤、种稻，还弄到了一只藏着外国小说译本的箱子",
              ["balzac-seamstress"], ZHW + "戴思杰 ; " + W + "Balzac_and_the_Little_Chinese_Seamstress"),
        ORIG("cn-shennongjia", "Shennongjia", "神农架",
             "The forested highlands of western Hubei, a nature reserve since the 1980s and the home of China's tales of the Wild Man. It is one of the stops of the 'I' of Soul Mountain, the long journey down the Yangtze that Gao Xingjian made after a wrong diagnosis of lung cancer; here he sets down the animals that are disappearing from the forest",
             "鄂西的林区高地，八十年代起设为自然保护区，也是“野人”传说流传的地方。《灵山》里的“我”沿长江漫游，神农架是其中一站；这次远行源于高行健被误诊为肺癌。在这里，他记下了森林中正在消失的动物",
             ["soul-mountain"], W + "Gao_Xingjian ; https://doi.org/10.1007/s11059-009-0010-8 ; " + ZHW + "神农架林区"),
    ]
    lines = [
        S("cn-hlm-s1", "dream-of-the-red-chamber", "cn-daguanyuan", "Chapters 17–18", "第十七、十八回",
          "The Jia family builds a great garden to receive their daughter Yuanchun, an imperial consort, on her one visit home. Before she comes, Jia Zheng walks through it with his literary hangers-on, testing his son Baoyu on a name and a couplet for each rock and pavilion; after the visit she has Baoyu and his girl cousins move in.",
          "贾府为迎接做了皇妃的女儿元春省亲，修起一座大花园。元春到来之前，贾政带着清客们游园，一路考儿子宝玉，让他给每处山石亭台题匾额、对联；省亲之后，元春让宝玉和姐妹们搬进园中居住。",
          ["a great garden"], ["大花园"], W + "Dream_of_the_Red_Chamber"),
        S("cn-sgyy-s1", "romance-of-the-three-kingdoms", "cn-chibi", "Chapters 43–50", "第四十三至五十回",
          "Cao Cao comes down the Yangtze with a huge fleet. Zhuge Liang talks Sun Quan into an alliance, collects a hundred thousand arrows with boats of straw, and Cao Cao is tricked into chaining his ships together; when the east wind rises, Huang Gai's fire ships sail into them and the whole fleet burns under the Red Cliff.",
          "曹操率大军顺江而下。诸葛亮说动孙权联合抗曹，用草船借来十万支箭，曹操又中计把战船用铁索连在一起；东风一起，黄盖的火船冲入曹营，整支船队在赤壁之下烧成火海。",
          ["the Red Cliff"], ["赤壁"], W + "Battle_of_Red_Cliffs ; " + ZHW + "三国演义"),
        S("cn-ws-s1", "wild-swans", "cn-jinzhou", "The first chapters", "开头几章",
          "Chang's grandmother, her feet bound at two, is given at fifteen to a warlord general as a concubine. When he dies she flees with her baby daughter, and finds a second life as the wife of Dr Xia, an elderly Manchu physician, with whom she makes a home in Jinzhou.",
          "张戎的外祖母两岁缠足，十五岁被送给一个军阀将军做妾。将军死后，她带着襁褓中的女儿逃了出来，嫁给年长的满族医生夏大夫，在锦州安下家，开始了第二段人生。",
          ["Jinzhou"], ["锦州"], W + "Wild_Swans"),
        S("cn-jpm-s1", "plum-in-the-golden-vase", "cn-linqing", "The last chapters", "末尾几回",
          "After Ximen Qing's death his household breaks up. His son-in-law Chen Jingji runs through everything he has, begs in the streets, and is taken in as a Taoist novice at the Yangong temple by the wharves of Linqing, where the canal traffic soon leads him astray again.",
          "西门庆死后，家业四散。女婿陈经济把钱财败光，沦为乞丐，后来被送到临清码头的晏公庙里当了小道士；码头上人来船往，没过多久他又故态复萌。",
          ["the wharves of Linqing"], ["临清码头"], ZHW + "晏公 ; " + W + "Jin_Ping_Mei"),
    ]
    return books, places, lines, {"cn-wuhou-shrine": ["romance-of-the-three-kingdoms"], "cn-lao-she-memorial": ["cat-country"], "cn-mo-yan-museum": ["red-sorghum"]}

def ids(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))

def attach_data(path, pid, new):
    """add book ids to the book_ids of one existing place record (one record per line)"""
    out, hit = [], False
    for line in open(path, encoding="utf-8").read().split("\n"):
        if line.lstrip().startswith('{ id: "%s",' % pid):
            hit = True
            m = re.search(r'book_ids: (\[[^\]]*\])', line)
            if m:
                cur = json.loads(m.group(1))
                line = line[:m.start(1)] + json.dumps(cur + [i for i in new if i not in cur], ensure_ascii=False) + line[m.end(1):]
            else:
                k = line.rstrip().rstrip(",")
                assert k.endswith(" }"), pid
                line = k[:-2] + ", book_ids: " + json.dumps(new, ensure_ascii=False) + " }" + ("," if line.rstrip().endswith(",") else "")
        out.append(line)
    assert hit, pid
    open(path + ".new", "w", encoding="utf-8").write("\n".join(out)); os.replace(path + ".new", path)

def pack(code, name, change):
    p = f"{APP}/packs/{code}/{name}"
    s = open(p, encoding="utf-8").read(); d = json.loads(s)
    assert json.dumps(d, ensure_ascii=False, indent=2) + "\n" == s, p
    change(d)
    open(p + ".new", "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n"); os.replace(p + ".new", p)

def strip(r): return {k: v for k, v in r.items() if k not in ("country", "photo")}

if __name__ == "__main__":
    known = set()
    for f in glob.glob(f"{APP}/data/*/books.js"): known |= ids(f)
    for code, fn in (("uk", uk), ("us", us), ("fr", fr), ("ru", ru), ("jp", jp), ("cn", cn)):
        if ONLY and code not in ONLY: continue
        b.init(APP, "", code, DATE)
        books, places, lines, attach = fn()
        ob, op, ol = ids(b.data("books.js")), ids(b.data("places.js")), ids(b.data("lines.js"))
        nb, np_, nl = {x["id"] for x in books}, {x["id"] for x in places}, {x["id"] for x in lines}
        assert not nb & known and not np_ & op and not nl & ol, (code, nb & known, np_ & op, nl & ol)
        bids, pids = nb | known, np_ | op
        for l in lines: assert l["book_id"] in bids and all(p in pids for p in l["place_ids"]), l["id"]
        for p in places: assert all(i in bids for i in p["book_ids"]), p["id"]
        for pid, new in attach.items(): assert pid in op and all(i in bids for i in new), pid
        covered = {l["book_id"] for l in lines} | {i for p in places for i in p["book_ids"]} | {i for v in attach.values() for i in v}
        assert not nb - covered, (code, nb - covered)
        M = "11-30: books found missing against thegreatestbooks.org (tools/content/batches/add_gaps_1130.py)"
        if books: b.append(b.data("books.js"), books, M)
        if places: b.append(b.data("places.js"), places, M)
        if lines: b.append(b.data("lines.js"), lines, M)
        for pid, new in attach.items(): attach_data(b.data("places.js"), pid, new)
        if code in PACKED:
            pack(code, "books.json", lambda d: d.extend(strip(x) for x in books))
            pack(code, "lines.json", lambda d: d.extend(strip(x) for x in lines))
            def pl(d):
                d.extend(strip(x) for x in places)
                for pid, new in attach.items():
                    r = [x for x in d if x["id"] == pid][0]
                    r["book_ids"] = r.get("book_ids", []) + [i for i in new if i not in r.get("book_ids", [])]
            pack(code, "places.json", pl)
        known |= nb
        print(code, len(books), "books,", len(places), "places,", len(lines), "lines,", sum(len(v) for v in attach.values()), "attached")
