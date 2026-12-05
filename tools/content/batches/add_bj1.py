"""12-05: Benin (tools/selection/bj.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Beninese national list was found, and thegreatestbooks.org lists no novel set in
Benin, so both books are taken as recognised classics (the 12-02 rule): Bruce Chatwin's The Viceroy of Ouidah (1980)
and Paul Hazoumé's Doguicimi (1938), called the first historical novel of African literature. Places:
- Ouidah: where Francisco Manoel da Silva rises to power (in the book).
- Abomey: the capital of Dahomey and seat of King Guézo's court (in the book).
The map (data/bj/geo.js) is Natural Earth admin-1: twelve departments.
Usage: python3 -I tools/content/batches/add_bj1.py <app_dir> tools/content/batches/coords/add_bj1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bj", DATE)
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
    BK("the-viceroy-of-ouidah", "The Viceroy of Ouidah", "维达总督", None, "Bruce Chatwin", "布鲁斯·查特文", "1980", "en", False),
    BK("doguicimi", "Doguicimi", "多吉西米", None, "Paul Hazoumé", "保罗·阿祖梅", "1938", "fr", False),
]
OLD = []

places = [
    b.ORIG("bj-ouidah", "Ouidah", "维达", *C("bj-ouidah"),
        "Town on the coast of Benin, once one of the busiest ports of the Atlantic slave trade on the Slave Coast of the Kingdom of Dahomey. Bruce Chatwin's novel The Viceroy of Ouidah (1980) follows Francisco Manoel da Silva, a poor Brazilian loosely based on the real slave trader Francisco Félix de Sousa, who rose to power here. Chatwin was caught up in an attempted coup in Benin while researching the book, and Werner Herzog filmed it as Cobra Verde (1987). Benin has no national list that can be used, so it is taken as a recognised classic. The photo shows the gateway to the historic city of Ouidah. The pin is the town",
        "贝宁沿海的一座小镇，当年是达荷美王国“奴隶海岸”上大西洋奴隶贸易最繁忙的港口之一。布鲁斯·查特文的小说《维达总督》（1980）写一个贫穷的巴西人弗朗西斯科·马诺埃尔·达席尔瓦在这里发迹的故事，人物大致以真实的奴隶贩子弗朗西斯科·费利克斯·德索萨为原型。查特文为写这本书到贝宁考察时卷入了一场未遂政变；沃纳·赫尔佐格后来把它拍成电影《绿色眼镜蛇》（1987）。贝宁没有可用的本国名单，所以作为公认的经典破例收入。照片是维达历史城区的大门。图钉标在镇上"),
    b.ORIG("bj-abomey", "Abomey", "阿波美", *C("bj-abomey"),
        "Town in the south of Benin, the capital of the Kingdom of Dahomey until the French conquest of the 1890s; its royal palaces are a World Heritage Site. Paul Hazoumé, born in Porto-Novo in 1890, wrote Doguicimi (1938) in Cotonou, a long historical novel of the court of King Guézo (reigned 1818-1858) that has been called the first historical novel of African literature. Benin has no national list that can be used, so it is taken as a recognised classic. The photo shows one of the buildings of the Royal Palaces of Abomey. The pin is the town",
        "贝宁南部的一座小镇，在 19 世纪 90 年代法国征服之前是达荷美王国的都城，王宫如今是世界遗产。1890 年生于波多诺伏的保罗·阿祖梅在科托努写下了《多吉西米》（1938），这部长篇历史小说写盖佐国王（1818–1858 年在位）的宫廷，被称为非洲文学的第一部历史小说。贝宁没有可用的本国名单，所以作为公认的经典破例收入。照片是阿波美王宫的一座建筑。图钉标在镇上"),
]

lines = [
    b.S("bj-viceroy-1", "the-viceroy-of-ouidah", "bj-ouidah", "The novel as a whole", "全书",
        "Long after his death, the many descendants of Dom Francisco da Silva gather in Ouidah, as they do every year, to honour his memory with a requiem mass and a lunch. The novel then goes back to his life: escaping a life of poverty in Brazil, he sails in 1812 to the African kingdom of Dahomey, determined to make his fortune in the slave trade. His plans exceed his dreams, and he becomes the king's Viceroy at Ouidah, master of all the slave trading in Dahomey. But his one remaining ambition, to return to Brazil in triumph, is never fulfilled; his friendship with the mad, mercurial king is full of danger, and he ends his life in old age and fallen state.",
        "达席尔瓦先生去世多年以后，他众多的后代照例每年聚到维达，用一台安魂弥撒和一顿午餐来纪念他。小说随后回溯他的一生：为了摆脱在巴西的贫穷日子，他在 1812 年漂洋过海来到非洲的达荷美王国，决心靠贩卖奴隶发财。结果他得到的比梦想的还多，当上了国王派驻维达的总督，掌管达荷美所有的奴隶买卖。可他剩下的唯一心愿——衣锦还乡回巴西——始终没能实现；他和那位喜怒无常、近乎疯狂的国王之间的交情处处凶险，到老落得个潦倒收场。",
        ["Ouidah"], ["维达"], W + "The_Viceroy_of_Ouidah ; https://dannyreviews.com/h/Viceroy_Ouidah.html ; https://www.londonreviewbookshop.co.uk/stock/the-viceroy-of-ouidah-bruce-chatwin ; https://www.penguin.co.uk/books/1036708/the-viceroy-of-ouidah/9781448112630.html ; https://www.powells.com/book/viceroy-of-ouidah-9780140112900/61-0"),
    b.S("bj-doguicimi-1", "doguicimi", "bj-abomey", "The novel as a whole", "全书",
        "In the kingdom of Dahomey in the time of King Guézo, the army of the Danhomè is defeated by the Mahi at Houndjroto, and Prince Toffa does not come back. His beautiful young wife Doguicimi waits for him faithfully, resisting the intrigues of her jealous co-wives, as the kingdom prepares a war of revenge that ends in triumph. Around her story the novel paints the whole life of Guézo's court at Abomey: the splendour of its ceremonies, the consultation of the ancestors, and its cruelties, as when the minister Migan has innocent girls beheaded to frighten English envoys who have come to remonstrate with the king.",
        "盖佐国王在位时的达荷美王国，达荷美人的军队在洪朱罗托被马希人打败，托法王子没有回来。他美丽的年轻妻子多吉西米一面忠贞地等待丈夫，一面抵挡善妒的共妻们的种种阴谋；与此同时，王国筹划着一场复仇之战，最终大获全胜。围绕她的故事，小说描绘了阿波美盖佐宫廷的方方面面：盛大的典礼、向祖先问卜，还有它的残酷——比如大臣米甘为了吓唬前来向国王进言的英国使节，下令砍下无辜少女的头。",
        ["Danhomè"], ["达荷美"], "https://loidici.biz/?p=13153 ; https://www.erudit.org/fr/revue/etudfr/1967/v3/n2/036265ar.pdf ; https://journals.openedition.org/epopee/1635 ; https://www.erudit.org/fr/revues/ela/2022-n53-ela07194/1091423ar ; " + W + "Paul_Hazoumé"),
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

HEAD = "// Benin, hand-written content (tools/content/batches/add_bj1.py, 2026-12-05).\n"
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
