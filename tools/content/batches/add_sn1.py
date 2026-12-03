"""12-03: Senegal (tools/selection/sn.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No national poll or critics' list of the best Senegalese books was found. Three
books qualify by the rubric itself: So Long a Letter (Noma Award, thegreatestbooks, Goodreads), The Most Secret Memory
of Men (Prix Goncourt, Goodreads) and At Night All Blood Is Black (International Booker Prize, Goodreads). Under the
reader's rule of 12-02 for countries with no national list, four recognised classics are taken as exceptions: God's
Bits of Wood, Ambiguous Adventure, Senghor's Chants d'ombre and The Belly of the Atlantic. All given as scene notes.
Places, with the reason for each:
- Dakar: So Long a Letter; one stop of Diégane's search in The Most Secret Memory of Men.
- Gandiol: Alfa Ndiaye's village.  - Thiès: the strike and the women's march.  - Joal: Senghor's poem 'Joal'.
- Matam (pilgrimage): Kane's birthplace; the Diallobé country of the novel is invented.
- Niodior: Fatou Diome's island and Salie's.
The map (data/sn/geo.js) is Natural Earth admin-1, which matches Senegal's outline in the China view.
Usage: python3 -I tools/content/batches/add_sn1.py <app_dir> tools/content/batches/coords/add_sn1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sn", DATE)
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
    BK("so-long-a-letter", "So Long a Letter", "一封如此长的信", "Une si longue lettre", "Mariama Bâ", "玛丽亚玛·芭", "1979", "fr", False, ["Une si longue lettre", "Ramatoulaye"]),
    BK("the-most-secret-memory-of-men", "The Most Secret Memory of Men", "人类最秘密的记忆", "La plus secrète mémoire des hommes", "Mohamed Mbougar Sarr", "穆罕默德·姆布加尔·萨尔", "2021", "fr", False, ["La plus secrète mémoire des hommes", "T. C. Elimane", "Diégane Latyr Faye"]),
    BK("at-night-all-blood-is-black", "At Night All Blood Is Black", "灵魂兄弟", "Frère d'âme", "David Diop", "达维德·迪奥普", "2018", "fr", False, ["Frère d'âme", "Alfa Ndiaye"]),
    BK("gods-bits-of-wood", "God's Bits of Wood", "上帝的木片", "Les Bouts de bois de Dieu", "Ousmane Sembène", "乌斯曼·塞姆班", "1960", "fr", False, ["Les Bouts de bois de Dieu", "Bakayoko"]),
    BK("ambiguous-adventure", "Ambiguous Adventure", "模棱两可的冒险", "L'Aventure ambiguë", "Cheikh Hamidou Kane", "谢赫·哈米杜·卡纳", "1961", "fr", False, ["L'Aventure ambiguë", "Samba Diallo"]),
    BK("chants-dombre", "Chants d'ombre", "阴影之歌", "Chants d'ombre", "Léopold Sédar Senghor", "利奥波德·塞达·桑戈尔", "1945", "fr", False, ["Songs of Shadow", "Joal"]),
    BK("the-belly-of-the-atlantic", "The Belly of the Atlantic", "大西洋的肚腹", "Le Ventre de l'Atlantique", "Fatou Diome", "法图·迪奥姆", "2003", "fr", False, ["Le Ventre de l'Atlantique", "Salie", "Madické"]),
]
OLD = []

places = [
    b.ORIG("sn-dakar", "Dakar", "达喀尔", *C("sn-dakar"),
        "Capital of Senegal, on the Cape Verde peninsula. Mariama Bâ was born here in 1929 and died here in 1981; her So Long a Letter (1979), the first winner of the Noma Award for Publishing in Africa, is the letter a Dakar headmistress, Ramatoulaye, writes to her friend Aissatou after her husband's death. In Mohamed Mbougar Sarr's The Most Secret Memory of Men, which won the Prix Goncourt in 2021, the young writer Diégane Latyr Faye's search for a vanished author takes him from Paris to Amsterdam, to Dakar and to Buenos Aires. The photo is an aerial view of the city. The pin is the city",
        "塞内加尔首都，在佛得角半岛上。玛丽亚玛·芭 1929 年生在这里，1981 年死在这里；她的《一封如此长的信》（1979）是首届非洲出版野间奖的得主，全书是达喀尔一位小学校长拉玛图莱在丈夫死后写给好友阿伊萨杜的信。穆罕默德·姆布加尔·萨尔获 2021 年龚古尔奖的《人类最秘密的记忆》里，年轻作家迪耶加内·拉蒂尔·法耶寻找一位消失的作家，从巴黎追到阿姆斯特丹、达喀尔和布宜诺斯艾利斯。照片是城市的航拍。图钉标在城里"),
    b.ORIG("sn-gandiol", "Gandiol", "冈迪奥勒", *C("sn-gandiol"),
        "Coastal village south of Saint-Louis, near the mouth of the Senegal River. In David Diop's At Night All Blood Is Black (2018), winner of the International Booker Prize in 2021, it is the home village of Alfa Ndiaye, a Senegalese rifleman in the trenches of the First World War, and of his 'more than brother' Mademba Diop; the novel keeps going back to his childhood there. The photo shows birds on the water at Gandiol. The pin is the village",
        "圣路易以南、塞内加尔河口附近的海边村子。达维德·迪奥普的《灵魂兄弟》（2018，2021 年获国际布克奖）里，这是一战战壕里的塞内加尔步兵阿尔法·恩迪亚耶和他“胜过兄弟”的马德姆巴·迪奥普的家乡；小说一次次回到他在这里的童年。照片是冈迪奥勒水面上的鸟群。图钉标在村里"),
    b.ORIG("sn-thies", "Thiès", "捷斯", *C("sn-thies"),
        "Railway and union town east of Dakar, the junction of the Dakar–Niger line. Ousmane Sembène's God's Bits of Wood (1960) tells the story of the strike of 1947–48 on that line in three places, Bamako, Thiès and Dakar; it climaxes in the march of the women of Thiès to Dakar. The photo shows Thiès railway station. The pin is the town",
        "达喀尔以东的铁路和工会重镇，达喀尔—尼日尔铁路的枢纽。乌斯曼·塞姆班的《上帝的木片》（1960）在巴马科、捷斯和达喀尔三地写 1947—48 年这条铁路上的大罢工，高潮是捷斯的妇女步行到达喀尔的大游行。照片是捷斯火车站。图钉标在城里"),
    b.PIL("sn-matam", "Matam: Cheikh Hamidou Kane's birthplace", "马塔姆：谢赫·哈米杜·卡纳的故乡", *C("sn-matam"),
        "Town on the Senegal River in the Fouta Toro, where Cheikh Hamidou Kane was born in 1928. His novel Ambiguous Adventure (1961), which won the Grand prix littéraire d'Afrique noire in 1962 and which he admitted was partly autobiographical, follows Samba Diallo, a boy of the invented Diallobé country, from Koranic school to a French school and to Paris. The photo, an old postcard by François-Edmond Fortier, shows the banks of the river near Matam. The pin is the town",
        "富塔托罗地区塞内加尔河畔的小城，谢赫·哈米杜·卡纳 1928 年生在这里。他的小说《模棱两可的冒险》（1961）获 1962 年黑非洲文学大奖，他承认部分是自传：写虚构的迪亚洛贝地区的男孩桑巴·迪亚洛，从古兰经学堂走进法国学校，再到巴黎。照片是弗朗索瓦-埃德蒙·福尔捷的老明信片，拍的是马塔姆附近的河岸。图钉标在城里",
        ["ambiguous-adventure"]),
    b.ORIG("sn-joal", "Joal", "若阿勒", *C("sn-joal"),
        "Coastal town about 110 km south of Dakar, now Joal-Fadiouth, where Léopold Sédar Senghor, poet of Negritude and first president of Senegal, was born in 1906. His first collection, Chants d'ombre (1945), contains the poem 'Joal', in which he calls up the town of his childhood. The photo shows the sea off Joal-Fadiouth. The pin is the town",
        "达喀尔以南约 110 公里的海边小城，今属若阿勒-法迪乌斯；“黑人性”诗人、塞内加尔首任总统利奥波德·塞达·桑戈尔 1906 年生在这里。他的第一部诗集《阴影之歌》（1945）里有一首《若阿勒》，召唤童年的这座小城。照片是若阿勒-法迪乌斯外的海面。图钉标在城里"),
    b.ORIG("sn-niodior", "Niodior", "尼奥迪奥尔", *C("sn-niodior"),
        "Island village in the Sine-Saloum Delta, where Fatou Diome was born in 1968. Her first novel, The Belly of the Atlantic (2003), moves between Strasbourg and Niodior, where young men dream of playing football in Europe. The photo shows mangroves on the shore of Niodior island. The pin is the village",
        "锡内-萨卢姆三角洲的岛上村子，法图·迪奥姆 1968 年生在这里。她的第一部小说《大西洋的肚腹》（2003）在斯特拉斯堡和尼奥迪奥尔之间来回，岛上的年轻人梦想去欧洲踢球。照片是尼奥迪奥尔岛岸边的红树林。图钉标在村里"),
]

lines = [
    b.S("sn-sl-1", "so-long-a-letter", "sn-dakar", "The novel as a whole", "全书",
        "Ramatoulaye, a Dakar schoolteacher and mother of a large family, begins a long letter to her lifelong friend Aissatou, now far away, in the days of mourning after her husband Modou Fall dies of a heart attack. Through it she goes back over their marriage, Modou's taking of a young second wife, Binetou, the best friend of their eldest daughter, and Aissatou's own choice to leave her husband rather than share him.",
        "达喀尔的小学教师、一大家子的母亲拉玛图莱，在丈夫莫杜·法勒死于心脏病后的服丧日子里，开始给远方的老友阿伊萨杜写一封长信。信里她回顾自己的婚姻：莫杜娶了年轻的第二个妻子比内图，那是他们大女儿最好的朋友；而阿伊萨杜当年宁可离开丈夫，也不愿和别人分享他。",
        ["Ramatoulaye"], ["拉玛图莱"], W + "So_Long_a_Letter ; https://fr.allafrica.com/stories/202507030476.html"),
    b.S("sn-sm-1", "the-most-secret-memory-of-men", "sn-dakar", "The novel as a whole", "全书",
        "In 2018 Diégane Latyr Faye, a young Senegalese writer in Paris, is handed a legendary book of 1938, The Labyrinth of Inhumanity, by a T. C. Elimane, who was praised to the skies, accused of plagiarism and then vanished. Diégane sets out to find what became of him, and the trail leads across three continents and back to Senegal.",
        "2018 年，在巴黎的塞内加尔青年作家迪耶加内·拉蒂尔·法耶拿到一本 1938 年的传奇小说《非人的迷宫》，作者 T. C. 埃利马内曾被捧上天，又被指控抄袭，随后销声匿迹。迪耶加内动身去追查他的下落，线索穿过三个大陆，又回到塞内加尔。",
        ["Elimane"], ["埃利马内"], "https://www.universalis.fr/encyclopedie/la-plus-secrete-memoire-des-hommes/ ; https://search.worldcat.org/oclc/1269504870"),
    b.S("sn-ab-1", "at-night-all-blood-is-black", "sn-gandiol", "The novel as a whole", "全书",
        "Alfa Ndiaye, who speaks no French, is fighting in the French army beside his childhood friend Mademba Diop. When Mademba is disembowelled on the battlefield and takes a long time to die, Alfa begins to slip out alone into no man's land at night. In his memories he goes back to Gandiol: his father, who let the Fula herdsmen use his wells, and Fary Thiam, the chief's daughter, who chose him the night before he left.",
        "不会说法语的阿尔法·恩迪亚耶和发小马德姆巴·迪奥普一起在法国军队里打仗。马德姆巴在战场上被刺刀开膛，挣扎了很久才死，此后阿尔法开始在夜里独自摸进两军之间的无人地带。回忆里他一次次回到冈迪奥勒：让富拉族牧人用自家水井的父亲，还有村长的女儿法丽·蒂亚姆——在他出发的前一夜选择了他。",
        ["Gandiol"], ["冈迪奥勒"], "https://supersummary.com/at-night-all-blood-is-black/summary ; https://themodernnovel.org/?p=35092"),
    b.S("sn-gb-1", "gods-bits-of-wood", "sn-thies", "The novel as a whole", "全书",
        "The African workers of the Dakar–Niger railway walk off the job for higher wages, pensions and family allowances. The strike, led by the absent Bakayoko against the French manager Dejean, lasts months; as hunger sets in, the women become the breadwinners, and in the end they march some sixty kilometres from Thiès to Dakar, led by Penda.",
        "达喀尔—尼日尔铁路的非洲工人罢工，要求提高工资、发养老金和家庭补贴。由不在场的巴卡约科领导、对抗法国经理德让的罢工持续了几个月；饥饿来临，妇女们挑起了养家的担子，最后在彭达带领下从捷斯步行约六十公里到达喀尔。",
        ["Thiès"], ["捷斯"], W + "God%27s_Bits_of_Wood ; https://www.themodernnovel.org/?p=5950"),
    b.S("sn-aa-1", "ambiguous-adventure", "sn-matam", "The novel as a whole", "全书",
        "Samba Diallo, a boy of the Diallobé, learns the Koran by the fire of his strict teacher, the Thierno, until his kinswoman La Grande Royale persuades the people to send him to the new French school, to learn how the strangers win. He goes on to study philosophy in Paris, loses touch with his faith and his roots, and comes home torn between two worlds.",
        "迪亚洛贝的男孩桑巴·迪亚洛在严厉的老师“蒂埃尔诺”的火堆旁背诵古兰经，直到他的族中长辈“大王妃”说服族人送他进新开的法国学校，去学外来人是怎么取胜的。后来他到巴黎读哲学，与自己的信仰和根渐渐疏离，回到家乡时已被两个世界撕扯。",
        ["Samba Diallo"], ["桑巴·迪亚洛"], W + "L%27Aventure_ambigu%C3%AB ; https://www.themodernnovel.org/?p=25023"),
    b.S("sn-co-1", "chants-dombre", "sn-joal", "'Joal'", "《若阿勒》",
        "In the poem 'Joal' the poet, far away in Europe, cries out the name of his birthplace and remembers it image by image: the signares, the old Creole ladies, in the green shade of their verandas, the splendour of the sunsets.",
        "在《若阿勒》这首诗里，身在欧洲的诗人喊出故乡的名字，一个画面接一个画面地回忆：游廊绿荫下的“西纳尔”——当地的克里奥尔贵妇，落日的盛景。",
        ["Joal"], ["若阿勒"], "https://lesoleil.sn/actualites/arts-et-culture/joal-poeme-de-leopold-sedar-senghor-souvenirs-du-royaume-denfance-symphonie-du-vers-libere/"),
    b.S("sn-ba-1", "the-belly-of-the-atlantic", "sn-niodior", "The novel as a whole", "全书",
        "Salie, who grew up on Niodior, now lives in Strasbourg. Her half-brother Madické, back on the island, dreams of being signed by a European football club and counts on her to help him come to France; she reports football matches to him by telephone, while trying to make him see what life in Europe is really like for immigrants.",
        "在尼奥迪奥尔长大的萨莉如今住在斯特拉斯堡。她留在岛上的同父异母弟弟马迪凯梦想被欧洲球队签下，指望她帮他来法国；她在电话里给他讲足球比赛，同时想让他明白移民在欧洲的日子到底是什么样。",
        ["Madické"], ["马迪凯"], W + "The_Belly_of_the_Atlantic ; https://www.afrik.com/de-l-atlantique-a-la-france"),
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

HEAD = "// Senegal, hand-written content (tools/content/batches/add_sn1.py, 2026-12-02).\n"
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
