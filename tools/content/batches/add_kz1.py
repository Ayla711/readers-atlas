"""12-04: Kazakhstan (tools/selection/kz.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No Kazakh national list was found and no book set here has two lines of evidence,
so the three new books are taken as recognised classics (the 12-02 rule): Mukhtar Auezov's The Path of Abai (Lenin
Prize 1959), Chingiz Aitmatov's The Day Lasts More Than a Hundred Years (thegreatestbooks.org 3,534) and Yury
Dombrovsky's The Faculty of Useless Knowledge (4,670). Two books already in the library get places here:
Solzhenitsyn's One Day in the Life of Ivan Denisovich (data/ru) and Dostoevsky's Notes from the House of the Dead.
Places, with the reason for each:
- Zhidebay: Kunanbai's winter quarters in The Path of Abai; Abai's grave and memorial house.
- Dostoevsky Museum, Semey: where he served 1854-1859 and began the House of the Dead (pilgrimage).
- Ekibastuz: Solzhenitsyn's camp, the model for Ivan Denisovich's (real-life model).
- Töretam: the station beside Baikonur, the model for Boranly-Burannyi (real-life model).
- Almaty: Alma-Ata in 1937, the setting of The Faculty of Useless Knowledge.
The map (data/kz/geo.js) is Natural Earth admin-1, the 14 regions as they were before 2018/2022 and the cities of
Almaty and Astana; the Baikonur lease, which Natural Earth draws apart, is folded into Kyzylorda so the outline
matches Kazakhstan's in the China view.
Usage: python3 -I tools/content/batches/add_kz1.py <app_dir> tools/content/batches/coords/add_kz1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "kz", DATE)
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
    BK("path-of-abai", "The Path of Abai", "阿拜之路", "Абай жолы", "Mukhtar Auezov", "穆赫塔尔·阿乌埃佐夫", "1942-1956", "kk", False, ["Abai Zholy", "Abai Joly", "Abai", "Abai Kunanbayev", "Kunanbai", "Zhidebay"]),
    BK("day-lasts-more-than-a-hundred-years", "The Day Lasts More Than a Hundred Years", "一日长于百年", "И дольше века длится день", "Chingiz Aitmatov", "钦吉斯·艾特玛托夫", "1980", "ru", False, ["The Buranny Railway Stop", "Burannyi Yedigei", "Sary-Ozek", "mankurt", "Ana-Beiit"]),
    BK("faculty-of-useless-knowledge", "The Faculty of Useless Knowledge", "无用之物系", "Факультет ненужных вещей", "Yury Dombrovsky", "尤里·东布罗夫斯基", "1978", "ru", False, ["Fakultet nenuzhnykh veshchey", "Zybin", "Alma-Ata"]),
]
OLD = ["ivan-denisovich", "house-of-the-dead"]

places = [
    b.ORIG("kz-zhidebay", "Zhidebay", "日代拜", *C("kz-zhidebay"),
        "Valley by the Karauyl river below the Chingiz hills in east Kazakhstan, where Abai's father Kunanbai had his winter quarters in the mid-19th century; it is now part of the Abai museum reserve, with the poet's memorial house and the graves of Abai, his nephew the poet Shakarim and their family. Mukhtar Auezov, born nearby in 1897 into a family close to Abai's, spent some fifteen years writing The Path of Abai, a four-book novel of the poet's life and of Kazakh life on the 19th-century steppe; it won the Lenin Prize in 1959. Kazakhstan has no national list, so it is taken as a prize-winning classic. The photo shows the Abai and Shakarim mausoleums. The pin is the reserve",
        "哈萨克斯坦东部成吉思山下、卡拉吾尔河边的一片谷地，19 世纪中叶阿拜的父亲库南拜的冬营地就在这里；如今它是阿拜博物馆保护区的一部分，有诗人的纪念故居，还有阿拜、他的侄子诗人沙卡里姆以及家人的墓。1897 年出生在附近、家里和阿拜家关系很近的穆赫塔尔·阿乌埃佐夫，用了大约十五年写成四卷本小说《阿拜之路》，写诗人的一生，也写 19 世纪草原上的哈萨克生活；这部小说获得 1959 年列宁奖。哈萨克斯坦没有本国名单，所以作为获奖的经典破例收入。照片是阿拜和沙卡里姆的陵墓。图钉标在保护区"),
    b.PIL("kz-semey-dostoevsky", "Dostoevsky Museum, Semey", "塞米伊 · 陀思妥耶夫斯基纪念馆", *C("kz-semey-dostoevsky"),
        "After four years of penal servitude in Omsk, Dostoevsky was sent in 1854 to serve as a private in a Siberian line battalion at Semipalatinsk, now Semey, on the Irtysh; he stayed almost five years, made friends with the Kazakh scholar Chokan Valikhanov, and married Maria Isaeva. Here he went back to writing, finishing Uncle's Dream and The Village of Stepanchikovo and beginning Notes from the House of the Dead. The wooden house he rented from 1857 to 1859 became a literary memorial museum in 1971, for the 150th anniversary of his birth. The photo shows the house. The pin is the city",
        "陀思妥耶夫斯基在鄂木斯克服完四年苦役后，1854 年被派到额尔齐斯河边的塞米巴拉金斯克（今塞米伊），在一个西伯利亚边防营当列兵；他在这里待了将近五年，和哈萨克学者乔坎·瓦利汉诺夫成了朋友，还娶了玛丽亚·伊萨耶娃。他在这里重新开始写作，完成了《舅舅的梦》和《斯捷潘奇科沃村及其居民》，并动笔写《死屋手记》。他 1857 年到 1859 年租住的木屋，在他诞辰 150 周年的 1971 年成了文学纪念馆。照片是这座木屋。图钉标在城里",
        ["house-of-the-dead"]),
    b.PROTO("kz-ekibastuz", "Ekibastuz", "埃基巴斯图兹", *C("kz-ekibastuz"),
        "Coal-mining town in the steppe of north-eastern Kazakhstan, the site of a special camp for political prisoners in the Gulag. Solzhenitsyn was held here from 1950 to 1953, working as a bricklayer and then in the foundry, and this is the camp of One Day in the Life of Ivan Denisovich (1962); the camp ground is now the town's Shakhtyor stadium. The photo shows the Ekibastuz power station on the steppe. The pin is the town",
        "哈萨克斯坦东北部草原上的煤矿城，古拉格的一座政治犯特别营地曾设在这里。1950 年到 1953 年索尔仁尼琴被关在这里，先在瓦工队，后来在铸造车间干活；《伊万·杰尼索维奇的一天》（1962）写的就是这座营地。营地旧址如今是城里的矿工体育场。照片是草原上的埃基巴斯图兹发电厂。图钉标在城里"),
    b.PROTO("kz-toretam", "Töretam", "托列塔姆", *C("kz-toretam"),
        "Railway station on the line across the Kazakh steppe from Orenburg to Tashkent, named after the grave of Töre-Baba, a descendant of Genghis Khan; the Baikonur Cosmodrome was built beside it in 1955. It is the model for Boranly-Burannyi, the lonely junction in Chingiz Aitmatov's The Day Lasts More Than a Hundred Years (1980), with its fictional cosmodrome Sary-Ozek-1 close by. Kazakhstan has no national list, so the novel is taken as a recognised classic. The photo shows the luggage office at Töretam station. The pin is the station",
        "哈萨克大草原上从奥伦堡到塔什干那条铁路上的车站，名字来自成吉思汗后裔托雷巴巴的坟墓；1955 年拜科努尔航天发射场就建在它旁边。它是钦吉斯·艾特玛托夫《一日长于百年》（1980）里那个荒凉的博兰雷—布兰内会让站的原型，小说里虚构的萨雷奥泽克一号航天发射场就在附近。哈萨克斯坦没有本国名单，所以这部小说作为公认的经典破例收入。照片是托列塔姆车站的行李房。图钉标在车站"),
    b.ORIG("kz-almaty", "Almaty (Alma-Ata)", "阿拉木图", *C("kz-almaty"),
        "Kazakhstan's largest city, at the foot of the Trans-Ili Alatau, the capital of Soviet Kazakhstan from 1929 to 1997. Yury Dombrovsky was exiled here from Moscow in 1933 and arrested again in 1936 and 1939. His novel The Faculty of Useless Knowledge, written from 1964 to 1975, is set in Alma-Ata in the summer of 1937; published in Paris in 1978, it appeared in the Soviet Union only in 1988. It is 4,670th on thegreatestbooks.org's list; Kazakhstan has no national list, so it is taken as a recognised classic. The photo shows the wooden Ascension Cathedral, which after the revolution housed the Central State Museum. The pin is the city",
        "哈萨克斯坦最大的城市，在外伊犁阿拉套山脚下，1929 年到 1997 年是苏联时期和独立后哈萨克斯坦的首都。尤里·东布罗夫斯基 1933 年被从莫斯科流放到这里，1936 年和 1939 年又两次被捕。他 1964 年到 1975 年写成的小说《无用之物系》，故事发生在 1937 年夏天的阿拉木图；1978 年在巴黎出版，直到 1988 年才在苏联问世。这本书在 thegreatestbooks.org 排第 4670；哈萨克斯坦没有本国名单，所以作为公认的经典破例收入。照片是木结构的耶稣升天大教堂，革命后这里曾是中央国家博物馆。图钉标在城里"),
]

lines = [
    b.S("kz-abai-1", "path-of-abai", "kz-zhidebay", "The novel as a whole", "全书",
        "The novel opens with the boy Abai hurrying home on horseback from his madrasa in Semipalatinsk to his family's aul, where he soon sees old Kodar and his widowed daughter-in-law Kamka put to death on a rumour, under the harsh justice of his stern father Kunanbai. Over four books he grows from a brash, gifted youth into a poet and a wise elder of the Tobykty clan. He falls in love with Togzhan, and later with Aigerim. More and more he refuses to side with Kunanbai and the powerful clans in their feuds over pastures and winter quarters, and stands up for the poor, such as the herdsman Darkembai, who has lost his livestock. Around him Auezov sets out the whole life of the steppe: matchmaking and weddings, migrations, famine after a long spring blizzard, funeral rites.",
        "小说开头，少年阿拜骑着马，急着从塞米巴拉金斯克的经学院赶回家里的阿乌尔；回去不久，他就看到老人科达尔和他守寡的儿媳卡姆卡因为一句流言，在他那严厉的父亲库南拜的严酷裁决下被处死。四卷书里，他从一个莽撞而有天分的少年长成诗人，成为托布克特部族里有智慧的长者。他爱上了托格然，后来又爱上艾格丽姆。在部族之间争夺牧场和冬营地的纷争里，他越来越拒绝站在库南拜和有权势的部族一边，转而为穷人说话，比如失去了牲畜的牧民达尔肯拜。阿乌埃佐夫围绕着他写出了草原生活的全貌：说亲和婚礼、转场迁徙、春天一场漫长的暴风雪之后的饥荒、丧葬礼俗。",
        ["Kunanbai"], ["库南拜"], "https://themodernnovel.org/?p=4902 ; https://irajbashiri.com/Authors/Abai.html ; https://adebiportal.kz/en/news/view/20622 ; https://ru.wikipedia.org/wiki/%D0%9F%D1%83%D1%82%D1%8C_%D0%90%D0%B1%D0%B0%D1%8F ; " + W + "Mukhtar_Auezov"),
    b.S("kz-ivan-1", "ivan-denisovich", "kz-ekibastuz", "The novella as a whole", "全篇",
        "The novella follows one winter day in a special camp on the Kazakh steppe, from reveille at five in the morning to lights out, through the eyes of Ivan Denisovich Shukhov, prisoner Shch-854, a peasant and former soldier sentenced to ten years as a supposed spy because he was briefly held by the Germans. Feeling ill, he lies in a moment too long and is made to wash the guardhouse floor. Then come the thin breakfast, the count in the frost, and the march with his squad, the 104th under its leader Tyurin, to the building site of a power station, where Shukhov lays cinder blocks with such care that he forgets the cold. He smuggles a scrap of hacksaw blade through the search, buys tobacco, and does small favours for the well-off prisoner Tsezar. By evening he counts it an almost happy day, one of the 3,653 days of his sentence.",
        "这部中篇写哈萨克草原上一座特别营地里冬天的一天，从早上五点起床号写到熄灯，透过伊万·杰尼索维奇·舒霍夫的眼睛来看。他是编号Щ-854的囚犯，一个农民出身的老兵，只因被德国人短暂俘虏过，就被当作间谍判了十年。他觉得不舒服，多躺了一会儿，被罚去擦看守室的地板。接下来是稀薄的早饭、寒风里的点名，然后随第 104 小队，在队长秋林带领下走到一座发电站的工地；舒霍夫在那里砌煤渣砖，砌得那么用心，连冷都忘了。他把一小截钢锯条夹带过了搜身，买了烟草，又替日子过得宽裕的囚犯采扎尔跑腿。到了晚上，他觉得这几乎是幸福的一天，是他刑期里三千六百五十三天中的一天。",
        ["Ivan Denisovich"], ["伊万·杰尼索维奇"], W + "One_Day_in_the_Life_of_Ivan_Denisovich ; https://solzhenitsyncenter.org/one-day-in-the-life-of-ivan-denisovich ; https://www.britannica.com/topic/One-Day-in-the-Life-of-Ivan-Denisovich"),
    b.S("kz-day-1", "day-lasts-more-than-a-hundred-years", "kz-toretam", "The novel as a whole", "全书",
        "At the lonely junction of Boranly-Burannyi in the Sary-Ozek steppe, the old railwayman Burannyi Yedigei learns that his friend Kazangap has died, and sets out with a camel, a tractor and a few mourners to bury him in the ancient cemetery of Ana-Beiit, as Kazangap wished. On the long ride he remembers his life: the war, coming to the junction with his wife, the camel Karanar that Kazangap gave him, and Abutalip Kuttybaev, a teacher and former prisoner of war who settled there with his family in 1951, wrote down the steppe legends, and was taken away by the security police. He tells the legend of Ana-Beiit, a mother whose son was captured and turned into a mankurt, a slave stripped of memory, who did not know her and killed her. Meanwhile, at the nearby cosmodrome, Soviet and American cosmonauts have made contact with another civilisation, and the two powers decide to seal the Earth off. When the mourners reach Ana-Beiit, it lies behind the cosmodrome's barbed wire and they are turned back.",
        "在萨雷奥泽克草原上荒凉的博兰雷—布兰内会让站，老铁路工布兰内·叶吉盖得知老朋友卡赞加普去世了。他带着一峰骆驼、一台拖拉机和几个送葬的人出发，要照卡赞加普的心愿，把他葬到古老的阿纳贝伊特墓地。漫长的路上，他回想自己的一生：战争，和妻子来到会让站，卡赞加普送给他的骆驼卡拉纳尔，还有阿布塔利普·库特巴耶夫。阿布塔利普是当过战俘的教师，1951 年带着一家人来到会让站，记下了草原上的传说，后来被安全部门带走。叶吉盖讲起阿纳贝伊特的传说：一位母亲的儿子被掳走，被做成失去记忆的奴隶“曼库特”，他认不出母亲，还杀了她。与此同时，在附近的航天发射场，苏联和美国的宇航员与另一个文明取得了联系，两个大国决定把地球封锁起来。送葬的人赶到阿纳贝伊特时，墓地已被圈进航天发射场的铁丝网里，他们被挡了回去。",
        ["Boranly-Burannyi"], ["博兰雷—布兰内"], W + "The_Day_Lasts_More_Than_a_Hundred_Years ; https://ru.wikipedia.org/wiki/%D0%98_%D0%B4%D0%BE%D0%BB%D1%8C%D1%88%D0%B5_%D0%B2%D0%B5%D0%BA%D0%B0_%D0%B4%D0%BB%D0%B8%D1%82%D1%81%D1%8F_%D0%B4%D0%B5%D0%BD%D1%8C ; https://www.asiabythebook.com/blog/tag/Kazakhstan ; https://www.themodernnovel.org/?p=4928"),
    b.S("kz-faculty-1", "faculty-of-useless-knowledge", "kz-almaty", "The novel as a whole", "全书",
        "In the summer of 1937 in Alma-Ata, Georgy Zybin, a thirty-year-old historian at the city's museum, tries to live apart from his time, ignoring the arrests, the show trials and the hysteria around him and telling himself he is only a keeper of antiquities. Then a hoard of gold plaques turned up by two workmen goes missing before it reaches the museum, and the secret police are told. Zybin is arrested and, in the cellars of the NKVD, interrogated night after night by investigators who need him to confess to a crime that does not exist. He refuses. Around him the novel sets the people drawn in: Kornilov, a young scholar exiled from Moscow who is pressed into informing, the museum's director, the old carpenter who drinks with Zybin, and the interrogators themselves, for whom law and conscience have become the useless knowledge of the title.",
        "1937 年夏天的阿拉木图，三十岁的历史学家格奥尔吉·济宾在城里的博物馆工作。他想过一种和时代隔开的日子，对身边的逮捕、公审和狂热视而不见，告诉自己他不过是个古物保管员。后来，两个工人挖出的一批金饰片还没送到博物馆就不见了，有人向秘密警察报了案。济宾被捕，在内务人民委员部的地下室里一夜又一夜地受审，审讯者要他承认一桩根本不存在的罪行。他拒绝了。小说围绕他写了被卷进来的一群人：从莫斯科流放来、被逼着当告密者的年轻学者科尔尼洛夫，博物馆馆长，和济宾一起喝酒的老木匠，还有审讯者本人；在他们眼里，法律和良心已经成了书名里所说的“无用之物”。",
        ["Alma-Ata"], ["阿拉木图"], W + "The_Faculty_of_Useless_Knowledge ; https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%BA%D1%83%D0%BB%D1%8C%D1%82%D0%B5%D1%82_%D0%BD%D0%B5%D0%BD%D1%83%D0%B6%D0%BD%D1%8B%D1%85_%D0%B2%D0%B5%D1%89%D0%B5%D0%B9"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
new_b, new_p = {x["id"] for x in books}, {x["id"] for x in places}
assert not new_b & all_books, new_b & all_books
assert all(o in all_books for o in OLD)
assert new_p == set(CO), new_p ^ set(CO)
for l in lines: assert l["book_id"] in new_b | set(OLD) and l["place_ids"][0] in new_p, l["id"]
assert {l["book_id"] for l in lines} == new_b | {"ivan-denisovich"}   # house-of-the-dead gets a pilgrimage place only

HEAD = "// Kazakhstan, hand-written content (tools/content/batches/add_kz1.py, 2026-12-04).\n"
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
