"""12-02: Cuba, the books that qualify under rule v2 (tools/selection/cu.md; the reader chose on 12-01 to open the countries not
yet covered, the great literatures first, 5 to 10 books each). Cuba is the second country of this round, after Mexico.
The national list is the 2017 Postdata.club survey of 106 people in Cuban letters (the ten Cuban books that most
influenced them); its two Carpentier novels set in Haiti and Venezuela are kept for those countries, and Onelio Jorge
Cardoso's Cuentos completos waits for a photo of Calabazar de Sagua (Commons has none). Martí's two books and Cecilia
Valdés are in the public domain, but they are given as scene notes like the rest. Places, with the reason for each:
- Havana: Explosion in a Cathedral, Paradiso and The Novel of My Life are set in the city.
- Loma del Ángel (Old Havana): the Angel Hill of Cecilia Valdés, or Angel Hill; its church is the pin.
- Tropicana (Marianao): Three Trapped Tigers opens with the emcee of the Tropicana's show.
- José Martí's birthplace (Paula Street): The Golden Age and Simple Verses are kept here.
- Cojímar: the fishing village most often linked with The Old Man and the Sea (the book is already in the atlas, at
  Hemingway's house in Key West).
The map of Cuba (data/cu/geo.js) is built from Natural Earth admin-1: 15 provinces and the Isla de la Juventud.
Usage: python3 -I tools/content/batches/add_cu1.py <app_dir> tools/content/batches/coords/add_cu1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "cu", DATE)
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

ES = "https://es.wikipedia.org/wiki/"
books = [
    BK("el-siglo-de-las-luces", "Explosion in a Cathedral", "光明世纪", "El siglo de las luces", "Alejo Carpentier", "阿莱霍·卡彭铁尔", "1962", "es", False, ["El siglo de las luces", "Victor Hugues", "Esteban"]),
    BK("paradiso-lezama", "Paradiso", "天堂", "Paradiso", "José Lezama Lima", "何塞·莱萨马·利马", "1966", "es", False, ["José Cemí"]),
    BK("la-novela-de-mi-vida", "The Novel of My Life", "我生命中的小说", "La novela de mi vida", "Leonardo Padura", "莱昂纳多·帕杜拉", "2002", "es", False, ["La novela de mi vida", "Fernando Terry", "José María Heredia"]),
    BK("cecilia-valdes", "Cecilia Valdés, or Angel Hill", "塞西莉亚·巴尔德斯", "Cecilia Valdés o la Loma del Ángel", "Cirilo Villaverde", "西里洛·比利亚韦尔德", "1882", "es", True, ["Cecilia Valdés", "La Loma del Ángel", "Angel Hill"]),
    BK("tres-tristes-tigres", "Three Trapped Tigers", "三只忧伤的老虎", "Tres tristes tigres", "Guillermo Cabrera Infante", "吉列尔莫·卡夫雷拉·因方特", "1967", "es", False, ["Tres tristes tigres", "TTT", "Bustrófedon"]),
    BK("la-edad-de-oro", "The Golden Age", "黄金时代", "La Edad de Oro", "José Martí", "何塞·马蒂", "1889", "es", True, ["La Edad de Oro"]),
    BK("versos-sencillos", "Simple Verses", "纯朴的诗", "Versos sencillos", "José Martí", "何塞·马蒂", "1891", "es", True, ["Versos sencillos", "Guantanamera", "Yo soy un hombre sincero"]),
]
OLD = ["old-man-sea"]   # already in the atlas (data/us)

places = [
    b.ORIG("cu-havana", "Havana", "哈瓦那", *C("cu-havana"),
        "Capital of Cuba and its chief port, on the island's north coast. Three of the books named in a 2017 survey of Cuban writers and scholars are set here: Alejo Carpentier's Explosion in a Cathedral (1962) starts with three orphaned cousins of a well-off Havana family in the late 18th century; José Lezama Lima's Paradiso (1966) follows José Cemí through a childhood and youth in pre-revolutionary Havana; and in Leonardo Padura's The Novel of My Life (2002) an exile comes back to the city after eighteen years to look for a lost manuscript. Lezama lived and wrote in a house on Trocadero Street, now a museum. The pin is the city",
        "古巴首都和第一大港，在岛的北岸。2017 年一次面向古巴作家和学者的调查里，有三部入选的长篇发生在这里：阿莱霍·卡彭铁尔的《光明世纪》（1962）从 18 世纪末哈瓦那一个富裕人家的三个孤儿写起；何塞·莱萨马·利马的《天堂》（1966）写何塞·塞米在革命前的哈瓦那度过的童年和青年；莱昂纳多·帕杜拉的《我生命中的小说》（2002）里，一个流亡者在十八年后回到这座城市，寻找一部失落的手稿。莱萨马·利马在特罗卡德罗街的一所房子里生活写作，那里现在是纪念馆。图钉标在城里"),
    b.ORIG("cu-loma-del-angel", "Loma del Ángel, Old Havana", "哈瓦那老城的天使山", *C("cu-loma-del-angel"),
        "A small rise in Old Havana crowned by the neo-Gothic church of the Holy Guardian Angel, founded in 1689 and rebuilt from 1866. Cirilo Villaverde's Cecilia Valdés, or Angel Hill (first version 1839, definitive version 1882) takes its subtitle from the hill and places the church and the streets around it among the scenes of its story. José Martí was baptized in this church in 1853. The pin is the church",
        "哈瓦那老城的一处小坡，坡顶是新哥特式的圣守护天使教堂，1689 年始建，1866 年起改建。西里洛·比利亚韦尔德的《塞西莉亚·巴尔德斯，或天使山》（初版 1839，定本 1882）副标题就取自这座小坡，教堂和周围的街巷是小说里的场景。何塞·马蒂 1853 年在这座教堂受洗。图钉标在教堂"),
    b.ORIG("cu-tropicana", "Tropicana, Marianao", "马里亚瑙的热带乐园夜总会", *C("cu-tropicana"),
        "Open-air cabaret in the tropical gardens of the old Villa Mina in Marianao, Havana, opened on 30 December 1939. Guillermo Cabrera Infante's Three Trapped Tigers (1967), set in the summer of 1958, is built like a nightclub show: it opens with the multilingual patter of the Tropicana's master of ceremonies, whose first word is \"Showtime!\". The pin is the club",
        "哈瓦那马里亚瑙区的露天夜总会，设在旧日米娜庄园的热带花园里，1939 年 12 月 30 日开张。吉列尔莫·卡夫雷拉·因方特的《三只忧伤的老虎》（1967）发生在 1958 年夏天，全书像一场夜总会演出：开头是热带乐园主持人夹杂几种语言的开场白，第一个词是“Showtime！”。图钉标在夜总会"),
    b.PIL("cu-marti-birthplace", "Birthplace of José Martí, Havana", "哈瓦那的何塞·马蒂故居", *C("cu-marti-birthplace"),
        "The house in Paula Street, Old Havana, where José Martí was born on 28 January 1853; it is now a museum. Martí, poet and the leading figure of Cuba's struggle for independence, wrote the whole of The Golden Age (1889), a monthly magazine for the children of the Americas, and Simple Verses (1891), most of it written in 1890 while he was recovering in the Catskill Mountains; lines from it became the song \"Guantanamera\". The pin is the house",
        "哈瓦那老城保拉街上的一所房子，何塞·马蒂 1853 年 1 月 28 日生在这里，现在是纪念馆。马蒂是诗人，也是古巴独立斗争的领袖人物。他一人写成了给美洲孩子的月刊《黄金时代》（1889）；《纯朴的诗》（1891）大部分是他 1890 年在卡茨基尔山养病时写的，其中几行后来成了歌曲《关塔那摩姑娘》的歌词。图钉标在故居",
        ["la-edad-de-oro", "versos-sencillos"]),
    b.PIL("cu-cojimar", "Cojímar (Ernest Hemingway)", "科希马尔（欧内斯特·海明威）", *C("cu-cojimar"),
        "Fishing village on the north coast east of Havana, with a small Spanish fort by the water. Ernest Hemingway kept his fishing boat, the Pilar, here and was a regular at the village's La Terraza restaurant. The fishing village of The Old Man and the Sea (1952) is not named, but Cojímar is the one most linked with it, and Hemingway's first mate, Gregorio Fuentes, long played the part of Santiago for visitors. The pin is the village",
        "哈瓦那以东北岸的渔村，海边有一座西班牙人修的小炮台。欧内斯特·海明威的渔船“皮拉尔号”就泊在这里，村里的“露台”餐馆是他常去的地方。《老人与海》（1952）里的渔村没有名字，但人们最常把它和科希马尔联系在一起；海明威的大副格雷戈里奥·富恩特斯多年来在游客面前扮演着圣地亚哥。图钉标在村里",
        ["old-man-sea"]),
]

lines = [
    b.S("cu-sl-1", "el-siglo-de-las-luces", "cu-havana", "The novel as a whole", "全书",
        "In Havana at the end of the 18th century, three well-off orphans, Carlos, his sister Sofía and their cousin Esteban, meet the French adventurer Victor Hugues. He draws them into the revolutionary turmoil of the age: Esteban follows him to France and back across the Caribbean, where Hugues brings the ideas of the Revolution to the islands, and with them its terror.",
        "18 世纪末的哈瓦那，三个家境优裕的孤儿——卡洛斯、他的妹妹索菲娅和表兄埃斯特万——遇到了法国冒险家维克托·于格。他把他们卷进那个时代的革命风暴：埃斯特万跟着他去了法国，又回到加勒比，看着于格把大革命的理念带到海岛上，一同带来的还有恐怖。",
        ["Victor Hugues"], ["维克托·于格"], W + "Explosion_in_a_Cathedral ; https://encuentrohumanista.org/2022/07/19/libros-notables-de-autores-cubanos/"),
    b.S("cu-pa-1", "paradiso-lezama", "cu-havana", "The novel as a whole", "全书",
        "Written in an elaborately baroque style, Paradiso follows José Cemí through childhood and youth in pre-Castro Havana: a mysterious childhood illness, the death of his father, his awakening sexuality and his literary vocation. Many scenes echo Lezama's own life as a young poet in the city. Its frank homosexual scenes made it controversial when it came out in 1966.",
        "《天堂》以繁复的巴洛克文体，写何塞·塞米在卡斯特罗之前的哈瓦那度过的童年和青年：童年时一场神秘的病，父亲的死，觉醒的情欲和文学的志向。许多场景与莱萨马·利马本人在这座城里做青年诗人的经历相呼应。书中直白的同性情爱描写，让它在 1966 年出版时引起争议。",
        ["José Cemí"], ["何塞·塞米"], W + "Paradiso_(novel)"),
    b.S("cu-nv-1", "la-novela-de-mi-vida", "cu-havana", "The novel as a whole", "全书",
        "Fernando Terry, a scholar of the poet José María Heredia, was informed on, thrown out of the university and went into exile in 1980. In 1998 he comes back to Havana for a month, hoping to find Heredia's lost memoir, The Novel of My Life, and to learn which of his old friends betrayed him. Chapters of the memoir itself, with Heredia's own life and exile, alternate with the search.",
        "研究诗人何塞·马里亚·埃雷迪亚的学者费尔南多·特里被人告发，丢了大学的教职，1980 年流亡国外。1998 年他回到哈瓦那住一个月，想找到埃雷迪亚失落的回忆录《我生命中的小说》，也想弄清旧友中是谁出卖了他。回忆录本身的章节——埃雷迪亚的一生和他的流亡——与这场寻找交替出现。",
        ["Fernando Terry"], ["费尔南多·特里"], "https://acontracorriente.chass.ncsu.edu/index.php/acontracorriente/article/view/1436 ; https://crisol.parisnanterre.fr/index.php/crisol/article/download/388/435"),
    b.S("cu-cv-1", "cecilia-valdes", "cu-loma-del-angel", "The novel as a whole", "全书",
        "Cecilia Valdés, a beautiful light-skinned young woman of Havana, is the illegitimate daughter of the slave trader Cándido de Gamboa. His legitimate son Leonardo falls in love with her, not knowing she is his half-sister. When he leaves her to marry a woman of his own class, Cecilia turns to José Dolores Pimienta, a poor musician who loves her, and on the wedding day Leonardo is killed. Around the story the novel shows the classes and races of colonial Havana, and slavery.",
        "塞西莉亚·巴尔德斯是哈瓦那一个美丽的浅肤色姑娘，是奴隶贩子坎迪多·德甘博亚的私生女。甘博亚的嫡子莱昂纳多爱上了她，并不知道她是自己同父异母的妹妹。他抛下她去娶一个门当户对的女子，塞西莉亚便求助于爱她的穷乐师何塞·多洛雷斯·皮缅塔，婚礼那天莱昂纳多被杀。故事之外，小说写出了殖民时代哈瓦那的阶层、种族和奴隶制。",
        ["Cecilia Valdés"], ["塞西莉亚·巴尔德斯"], W + "Cecilia_Vald%C3%A9s ; " + ES + "Iglesia_del_Santo_%C3%81ngel_Custodio"),
    b.S("cu-ttt-1", "tres-tristes-tigres", "cu-tropicana", "The novel as a whole", "全书",
        "Set in the summer of 1958, the novel follows a group of young friends through the nightlife of Havana's last months before the Revolution: photographers, actors, writers, singers in the clubs. After the Tropicana emcee's opening, they take turns to tell it in a whirl of puns and wordplay; Cabrera Infante said the book was written \"in Cuban\".",
        "小说发生在 1958 年夏天，跟着一群年轻朋友穿行于革命前最后几个月的哈瓦那夜生活：摄影师、演员、作家、夜总会里的歌手。热带乐园主持人开场之后，他们轮流讲述，满纸双关和文字游戏；卡夫雷拉·因方特说，这本书是“用古巴话写的”。",
        ["Tropicana"], ["热带乐园"], "https://www.ebsco.com/research-starters/literature-and-writing/three-trapped-tigers-guillermo-cabrera-infante ; " + ES + "Tres_tristes_tigres_(novela)"),
    b.S("cu-eo-1", "la-edad-de-oro", "cu-marti-birthplace", "The magazine as a whole", "全刊",
        "An illustrated monthly \"of recreation and instruction\" for the children of the Americas, written entirely by Martí: stories, poems and articles on history and the wider world, in a plain and musical Spanish. It closed after a few issues in 1889, Martí refusing his backer's demand that it teach Catholic dogma, but it has become a cornerstone of children's literature in Spanish America.",
        "一份给美洲孩子的插图月刊，宗旨是“娱乐与教育”，全部由马蒂一人执笔：故事、诗歌、讲历史和世界的文章，语言朴素而有音乐感。1889 年出了几期就停刊了：出资人要它灌输天主教教义，马蒂拒绝。如今它已是西班牙语美洲儿童文学的基石。",
        ["children of the Americas"], ["美洲孩子"], ES + "La_Edad_de_Oro"),
    b.S("cu-vs-1", "versos-sencillos", "cu-marti-birthplace", "The collection as a whole", "全书",
        "Martí's last book printed in his lifetime, a collection of short poems in simple rhymed verse. It opens \"Yo soy un hombre sincero / de donde crece la palma\" (I am a sincere man from where the palm tree grows); lines pruned from its poems became the folk song \"Guantanamera\", the best-known patriotic song of Cuba.",
        "马蒂生前出版的最后一本书，是一本用朴素的押韵诗句写成的短诗集。开篇是“Yo soy un hombre sincero / de donde crece la palma”（我是一个真诚的人，来自棕榈生长的地方）；从诗里摘出的几行，后来成了古巴最有名的爱国歌曲《关塔那摩姑娘》。",
        ["Yo soy un hombre sincero"], ["Yo soy un hombre sincero"], W + "Simple_Verses"),
    b.S("cu-om-1", "old-man-sea", "cu-cojimar", "The novella as a whole", "全书",
        "Santiago, an old Cuban fisherman who has gone eighty-four days without a catch, rows far out into the Gulf Stream alone and hooks a giant marlin. After a struggle of days and nights he kills it and lashes it to his skiff, but sharks strip it on the way home, and he reaches the village with only the skeleton.",
        "古巴老渔夫圣地亚哥一连八十四天没打到鱼，他独自划船远入湾流，钓上一条巨大的马林鱼。几天几夜的搏斗之后他杀死了鱼，把它绑在小船边，回程却遭鲨鱼一路撕咬，回到渔村时只剩一副骨架。",
        ["Santiago"], ["圣地亚哥"], W + "The_Old_Man_and_the_Sea ; " + W + "Gregorio_Fuentes"),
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

HEAD = "// Cuba, hand-written content (tools/content/batches/add_cu1.py, 2026-12-02).\n"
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
