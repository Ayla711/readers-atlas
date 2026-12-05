"""12-04: Botswana (tools/selection/bw.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Botswana national list was found. Norman Rush's Mating (1991) qualifies on two lines
of evidence (National Book Award; first among books set in Botswana on thegreatestbooks.org, 1,162nd); two more books
are taken as recognised classics (the 12-02 rule): Alexander McCall Smith's The No. 1 Ladies' Detective Agency (1998;
over 280,000 Goodreads ratings) and Bessie Head's A Question of Power (1973; 1,289th on thegreatestbooks.org).
Places, with the reason for each:
- Kgale Hill, Gaborone: the agency at the foot of the hill (in the book).
- Gaborone: where the narrator of Mating lives before setting out for Tsau (in the book).
- Serowe: the model for the novel's village of Motabeng, where Head lived (real-life model).
The map (data/bw/geo.js) is Natural Earth admin-1: nine districts and six cities and towns.
Usage: python3 -I tools/content/batches/add_bw1.py <app_dir> tools/content/batches/coords/add_bw1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bw", DATE)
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
    BK("no1-ladies-detective-agency", "The No. 1 Ladies' Detective Agency", "第一女子侦探所", None, "Alexander McCall Smith", "亚历山大·麦考尔·史密斯", "1998", "en", False, ["Mma Ramotswe", "No. 1 Ladies Detective Agency"]),
    BK("mating-rush", "Mating", "交配", None, "Norman Rush", "诺曼·拉什", "1991", "en", False, ["Tsau", "Nelson Denoon"]),
    BK("question-of-power", "A Question of Power", "权力问题", None, "Bessie Head", "贝西·黑德", "1973", "en", False, ["Motabeng"]),
]
OLD = []

places = [
    b.ORIG("bw-kgale", "Kgale Hill, Gaborone", "哈博罗内的卡莱山", *C("bw-kgale"),
        "Hill on the edge of Gaborone, nicknamed \"the Sleeping Giant\", with its summit at 1,287 m; its Setswana name means \"the place that dried up\", and it is now a tourist destination. In Alexander McCall Smith's The No. 1 Ladies' Detective Agency (1998), the first of a long series, Precious Ramotswe sells the cattle her father left her and opens the first detective agency in Botswana in a small building at the foot of Kgale Hill, on the edge of town off the Lobatse Road. The books have more than 280,000 ratings on Goodreads, and literary tours in Gaborone take readers to the places of the series. Botswana has no national list, so the novel is taken as a recognised popular classic. The photo shows Kgale Hill. The pin is the hill",
        "哈博罗内边上的一座山，绰号“沉睡的巨人”，山顶海拔 1287 米；它的茨瓦纳语名字意思是“干涸的地方”，如今是游览地。在亚历山大·麦考尔·史密斯的《第一女子侦探所》（1998，一个长系列的第一部）里，普蕾舍丝·拉莫茨维卖掉父亲留给她的牛，在城边洛巴策路旁、卡莱山脚下的一座小房子里开了博茨瓦纳第一家侦探所。这部书在 Goodreads 上有二十八万多人评分，哈博罗内还有带读者走访书中地点的文学游。博茨瓦纳没有本国名单，所以这部小说作为公认的通俗经典破例收入。照片是卡莱山。图钉标在山上"),
    b.ORIG("bw-gaborone", "Gaborone", "哈博罗内", *C("bw-gaborone"),
        "Capital and largest city of Botswana, between Kgale Hill and Oodi Hill near the South African border; it was planned as the capital in the mid-1960s, when the Bechuanaland Protectorate became independent, and is named after Chief Gaborone of the Tlokwa. Norman Rush, who served in the Peace Corps in Botswana from 1978 to 1983, drew on those years for his first novel, Mating (1991), whose narrator, an American anthropologist adrift in Gaborone around 1980, sets off across the Kalahari in search of a utopian community run by women. The novel won the National Book Award for Fiction in 1991, and thegreatestbooks.org ranks it first among books set in Botswana (1,162nd overall); with these two lines of evidence it qualifies. The photo shows the central business district. The pin is the city",
        "博茨瓦纳的首都和最大城市，位于卡莱山和奥迪山之间，靠近南非边境；20 世纪 60 年代中期贝专纳保护地独立时规划为首都，以特洛夸人的酋长哈博罗内命名。诺曼·拉什 1978 至 1983 年在博茨瓦纳做和平队志愿者，把这些年的经历写进了他的第一部长篇《交配》（1991）：叙述者是一个 1980 年前后在哈博罗内无所适从的美国人类学研究生，她独自穿越卡拉哈里沙漠，去寻找一个由女人主持的乌托邦社区。小说获 1991 年美国国家图书奖小说奖，thegreatestbooks.org 把它排在以博茨瓦纳为背景的书的第一位（总榜第 1162），凭这两项证据够格入选。照片是中央商务区。图钉标在城里"),
    b.PROTO("bw-serowe", "Serowe", "塞罗韦", *C("bw-serowe"),
        "Large village in the Central District, capital of the Bamangwato people in the early twentieth century and birthplace of several of Botswana's presidents. Bessie Head, born in Pietermaritzburg in South Africa in 1937, made her home in Serowe after she left South Africa and died there in 1986; she is usually counted Botswana's most influential writer. Many of her works are set in Serowe, including A Question of Power (1973), in which it is the village of Motabeng, where a South African exile struggles through madness while working in a communal garden. thegreatestbooks.org ranks the novel second among books set in Botswana (1,289th overall); Botswana has no national list, so it is taken as a recognised classic. The photo shows Serowe from the air in the 1920s. The pin is the village",
        "中部区的一座大村镇，20 世纪初是巴曼瓦托人的首府，博茨瓦纳好几位总统都出生在这里。贝西·黑德 1937 年生于南非彼得马里茨堡，离开南非后在塞罗韦安了家，1986 年在这里去世；她通常被认为是博茨瓦纳最有影响力的作家。她的许多作品都以塞罗韦为背景，包括《权力问题》（1973）——书里它叫莫塔本，一个南非流亡者在这里一边在公共菜园里干活，一边挣扎着走过疯狂。thegreatestbooks.org 把这部小说排在以博茨瓦纳为背景的书的第二位（总榜第 1289）；博茨瓦纳没有本国名单，所以作为公认的经典破例收入。照片是 20 世纪 20 年代航拍的塞罗韦。图钉标在村镇"),
]

lines = [
    b.S("bw-ladies-1", "no1-ladies-detective-agency", "bw-kgale", "Chapter 1", "第一章",
        "Precious Ramotswe's detective agency stands at the foot of Kgale Hill. When her father, Obed Ramotswe, dies, she sells the big herd of cattle he left her, buys a house on Zebra Drive in Gaborone and a small building on the edge of town, and puts up a brightly painted sign for it off the Lobatse Road. All the agency owns is a tiny white van, two desks, two chairs, a telephone and an old typewriter. Proud of her country and its old courtesy, Botswana's first lady detective hires a secretary, Mma Makutsi, and starts to solve the cases her clients bring her.",
        "普蕾舍丝·拉莫茨维的侦探所就在卡莱山脚下。父亲奥贝德·拉莫茨维死后，她卖掉了他留下的一大群牛，在哈博罗内的斑马路买了一栋房子，又在城边买下一座小房子，在洛巴策路旁立起一块颜色鲜亮的招牌。侦探所的全部家当是一辆白色小货车、两张桌子、两把椅子、一部电话和一台旧打字机。这位为自己的国家和它古老的礼数而骄傲的博茨瓦纳第一位女侦探，雇了秘书马库茨太太，开始替委托人破解他们带来的案子。",
        ["Kgale Hill"], ["卡莱山"], W + "The_No._1_Ladies%27_Detective_Agency_(novel) ; https://lovereading.co.uk/extract/3529/The-No-1-Ladies-Detective-Agency-by-Alexander-McCall-Smith.html ; https://valsec.barnesandnoble.com/w/no-1-ladies-detective-agency/alexander-mccall-smith/1100321500 ; https://www.bookreporter.com/reviews/the-full-cupboard-of-life-more-from-the-no-1-ladies-detective-agency/excerpt"),
    b.S("bw-mating-1", "mating-rush", "bw-gaborone", "The novel as a whole", "全书",
        "In Gaborone around 1980, an unnamed American anthropologist of thirty-two, stalled on her thesis in nutritional anthropology, mulls over the many ways Africa has disappointed her and decides she is ready to find a mate. In the capital she learns of Nelson Denoon, a celebrated specialist in rural development who for eight years has been quietly building Tsau, a secret, self-sustaining community in the Kalahari governed by Batswana women. She sets off alone across the desert from Gaborone to find him, and at the heart of the novel, in Tsau, she lives out her love affair with Denoon and her long argument with him about love, utopia and power.",
        "1980 年前后的哈博罗内，一个三十二岁、没有名字的美国人类学研究生，营养人类学论文写不下去了，她把非洲让她失望的种种想了个遍，决定自己该找个伴侣了。在首都，她听说了纳尔逊·德农——一位著名的农村发展专家，八年来一直在卡拉哈里沙漠里悄悄建设一个由茨瓦纳妇女管理、自给自足的秘密社区“曹”。她独自从哈博罗内出发穿越沙漠去找他；在小说的核心部分，在“曹”，她和德农相恋，也和他就爱情、乌托邦和权力展开了一场漫长的争论。",
        ["Gaborone"], ["哈博罗内"], W + "Mating_(novel) ; https://www.publishersweekly.com/9780394544724 ; https://www.nybooks.com/articles/1991/10/10/good-intentions/ ; https://thepointmag.com/?p=176002"),
    b.S("bw-qop-1", "question-of-power", "bw-serowe", "The novel as a whole", "全书",
        "Elizabeth, a South African of mixed race, takes a one-way exit visa and comes with her small son to Motabeng, a village in Botswana, where she teaches. There her mind is invaded by two men of the village she hardly knows: Sello, a farmer and cattle breeder who stands for goodness and compassion but also shows her the power of evil, and Dan Molomo, a sadistic cattle tycoon who mocks her for not being truly African. Twice she breaks down, and the second time she is sent to a mental hospital. What holds her to life is her son and the vegetable garden of the village co-operative, run by Eugene, an Afrikaner exile who founded Motabeng Secondary School, where she works beside the villagers until she comes through.",
        "伊丽莎白是一个混血的南非人，拿着单程出境签证，带着年幼的儿子来到博茨瓦纳的村子莫塔本，在那里教书。她的心智被村里两个她几乎不认识的男人侵占：塞洛是个农夫兼养牛人，代表善良和慈悲，却也让她见识了恶的力量；丹·莫洛莫是个虐待狂般的养牛大亨，嘲笑她不是真正的非洲人。她两次精神崩溃，第二次被送进了精神病院。把她系在生活上的，是她的儿子，和村里合作社的菜园——菜园由创办莫塔本中学的阿非利卡流亡者尤金主持，她在那里和村民一起干活，直到熬了过来。",
        ["Motabeng"], ["莫塔本"], "https://www.ebsco.com/research-starters/literature-and-writing/question-power-analysis-major-characters ; https://gale.com/intl/databases-explored/literature/bessie-head ; https://www.bookrags.com/studyguide-a-question-of-power/ ; https://www.encyclopedia.com/arts/culture-magazines/head-bessie-1937-1986-0"),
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

HEAD = "// Botswana, hand-written content (tools/content/batches/add_bw1.py, 2026-12-04).\n"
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
