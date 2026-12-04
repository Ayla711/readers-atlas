"""12-04: Côte d'Ivoire (tools/selection/ci.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No Ivorian national list was found and no book set here has two lines of evidence,
so two books are taken as recognised classics (the 12-02 rule): Bernard Binlin Dadié's Climbié (1956), often called the
first Ivorian novel, and Ahmadou Kourouma's The Suns of Independence (1968; thegreatestbooks.org 5,093).
Places, with the reason for each:
- Grand-Bassam: where Climbié comes to school, and whose wharf he tries to reach.
- Boundiali: Kourouma's birthplace (pilgrimage).
The map (data/ci/geo.js) is Natural Earth admin-1: its 19 regions of 2000-2011, merged into the 12 districts of 2011
(the autonomous districts of Abidjan and Yamoussoukro are not separate in Natural Earth).
Usage: python3 -I tools/content/batches/add_ci1.py <app_dir> tools/content/batches/coords/add_ci1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ci", DATE)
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
    BK("climbie-dadie", "Climbié", "克林比耶", "Climbié", "Bernard Binlin Dadié", "贝尔纳·比兰·达迪耶", "1956", "fr", False, ["Climbié"]),
    BK("suns-of-independence", "The Suns of Independence", "独立的太阳", "Les Soleils des indépendances", "Ahmadou Kourouma", "阿马杜·库鲁马", "1968", "fr", False, ["Les Soleils des indépendances", "Fama", "Togobala"]),
]
OLD = []

places = [
    b.ORIG("ci-grand-bassam", "Grand-Bassam", "大巴萨姆", *C("ci-grand-bassam"),
        "Old port on the coast east of Abidjan, the first capital of the French colony of Côte d'Ivoire. Bernard Binlin Dadié, born in 1916 at Assinie, went to school here, and Climbié (1956), his autobiographical novel, often called the first Ivorian novel, brings its young hero here from the countryside to school. Dadié later spent sixteen months in the prison of Grand-Bassam for his part in the struggle for independence; he served as minister of culture from 1977 to 1986 and died in Abidjan in 2019, aged 103. Côte d'Ivoire has no national list, so the book is taken as a recognised classic. The photo, an old postcard, shows the wharf and ships off the beach at Grand-Bassam. The pin is the town",
        "阿比让以东海岸上的老港口，法属科特迪瓦殖民地的第一座首府。贝尔纳·比兰·达迪耶 1916 年生于阿西尼，在这里上学；他的自传体小说《克林比耶》（1956）常被称为第一部科特迪瓦长篇小说，书里的少年主人公就是从乡下来到这里上学的。后来达迪耶因参加争取独立的斗争，在大巴萨姆监狱里关了十六个月；他 1977 至 1986 年任文化部长，2019 年在阿比让去世，享年 103 岁。科特迪瓦没有本国名单，所以作为公认的经典破例收入。照片是一张老明信片，拍的是大巴萨姆海滩外的栈桥和船只。图钉标在城里"),
    b.PIL("ci-boundiali", "Boundiali, Ahmadou Kourouma's birthplace", "库鲁马的出生地本迪亚利", *C("ci-boundiali"),
        "Town in the savanna of northern Côte d'Ivoire, where Ahmadou Kourouma was born in 1927 into a prominent Malinké family; he was brought up by an uncle. After school in Bamako he served with the French army in Indochina from 1950 to 1954, then studied mathematics in Lyon. His first novel, The Suns of Independence, the story of the last prince of a Malinké lineage, was first published in Montreal in 1968 after winning a manuscript prize, and in Paris in 1970; it is widely seen as a turning point in African fiction. After years of exile in Algeria, Cameroon and Togo he won the Prix Renaudot in 2000 for Allah Is Not Obliged, and he died in Lyon in 2003. The Suns of Independence is second among thegreatestbooks.org's books set in Côte d'Ivoire (5,093rd overall); Côte d'Ivoire has no national list, so it is taken as a recognised classic. The photo shows Boundiali below one of its rocky hills. The pin is the town",
        "科特迪瓦北部稀树草原上的小城。阿马杜·库鲁马 1927 年生于这里一个显赫的马林凯家族，由叔父抚养长大。他在巴马科读书，1950 至 1954 年随法军在印度支那服役，后来到里昂学数学。他的第一部长篇《独立的太阳》写一个马林凯世家的末代王子，1968 年获一项书稿奖后先在蒙特利尔出版，1970 年在巴黎出版，被普遍视为非洲小说的一个转折点。他流亡阿尔及利亚、喀麦隆和多哥多年，2000 年以《安拉没有义务》获勒诺多奖，2003 年在里昂去世。《独立的太阳》在 thegreatestbooks.org 以科特迪瓦为背景的书里排第二（总榜第 5093）；科特迪瓦没有本国名单，所以作为公认的经典破例收入。照片是一座岩石山下的本迪亚利。图钉标在城里",
        ["suns-of-independence"]),
]

lines = [
    b.S("ci-climbie-1", "climbie-dadie", "ci-grand-bassam", "The novel as a whole", "全书",
        "Climbié, a boy from the Ivory Coast countryside, leaves his family's farm settlement for Grand-Bassam, then the colony's capital, to go to the French school, and little by little forgets the village life he came from. He works hard for good marks; time and again he tries to slip past the customs officers to the end of the wharf to see the ships up close. He wins a place at the regional school, then at the upper primary school in Bingerville, and finally passes the entrance examination for the École William Ponty on Gorée in Senegal, where the future clerks and teachers of French West Africa were trained. He stays on in Dakar as a clerk, and through his growing up the novel recreates the life of colonial Côte d'Ivoire and the colonial order he grows up under.",
        "克林比耶是科特迪瓦乡下的孩子，他离开家人的农庄，到当时的殖民地首府大巴萨姆上法国人办的学校，一点点忘掉了他出身的乡村生活。他为了好分数拼命用功；一次又一次，他想溜过海关的人，跑到栈桥尽头，近处看看那些船。他考进了地区学校，又考进宾热维尔的高级小学，最后考取了塞内加尔戈雷岛上的威廉·蓬蒂学校——法属西非未来的文员和教师都在那里培养。毕业后他留在达喀尔当文员。小说借他的成长，重现了殖民时代科特迪瓦的生活，以及他在其中长大的殖民秩序。",
        ["Grand-Bassam"], ["大巴萨姆"], "https://medcraveonline.com/JHAAS/climbie-bernard-b-dadi-a-scriptural-rhetoric-meacutetachronique-of-afropolitanism.html ; https://africanreviewofbooks.com/100best/100bestsamples/dadie ; https://www.goodreads.com/book/show/2784310 ; https://www.britannica.com/biography/Bernard-Binlin-Dadie"),
    b.S("ci-suns-1", "suns-of-independence", "ci-boundiali", "The novel as a whole", "全书",
        "Fama Doumbouya is the last legitimate prince of the Malinké Doumbouya, the hereditary chiefs of the Horodougou, whose capital is Togobala. Independence has ruined him: the new borders have cut his ancestral lands off across the frontier of a neighbouring socialist republic, he has no son, and an old prophecy said that the line would end when a certain sun came. In the capital of the Republic of the Ebony Coast, a thinly veiled Côte d'Ivoire, he lives in poverty, earning a little by attending funerals, while his wife Salimata, marked by the violence done to her in her youth, keeps them with her small trade. When his cousin Lacina dies, Fama goes back to Togobala, rediscovers the land and history of his ancestors, and decides to settle there with his second wife, Mariam, against the warnings of Balla, the old fetish priest of the family. Soon after, he is arrested, accused of plotting against the president, and sentenced to twenty years for failing to report a dream; released without warning, he dies soon after, and the dynasty dies with him.",
        "法马·敦布亚是马林凯族敦布亚家族最后一位正统王子，这个家族世代统治霍罗杜古，都城是托戈巴拉。独立毁了他：新划的国界把他祖传的土地隔到了邻国——一个社会主义共和国——的边界那一边；他没有儿子；而一个古老的预言说过，等某一个“太阳”来临，这一脉就会断绝。在“乌木海岸共和国”——一个几乎不加掩饰的科特迪瓦——的首都，他过着穷日子，靠出席葬礼挣点小钱，妻子萨利玛塔年轻时遭受过暴力，留下终生的创伤，如今靠做点小买卖养活两人。堂兄拉西纳死后，法马回到托戈巴拉，重新发现了祖先的土地和历史，不顾家族老巫师巴拉的警告，决定带着第二个妻子玛丽亚姆在那里定居。不久他被捕，被控密谋反对总统，因为没有报告一个梦而被判二十年；他又突然获释，不久便死去，这个王朝也随他一同终结。",
        ["Fama"], ["法马"], "https://fr.wikipedia.org/wiki/Les_Soleils_des_ind%C3%A9pendances ; " + W + "The_Suns_of_Independence ; " + W + "Ahmadou_Kourouma"),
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

HEAD = "// Côte d'Ivoire, hand-written content (tools/content/batches/add_ci1.py, 2026-12-04).\n"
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
