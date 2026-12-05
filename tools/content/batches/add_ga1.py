"""12-05: Gabon (tools/selection/ga.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Albert Schweitzer's On the Edge of the Primeval Forest and Mary Kingsley's Travels in West Africa are taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Lambaréné, Albert Schweitzer Hospital: where Schweitzer worked (memoir).
- Ndjolé and Talagouga: Kingsley's stay at the Talagouga mission and the rapids of the Ogowé (travel book).
The map (data/ga/geo.js) is Natural Earth admin-1: nine provinces.
Usage: python3 -I tools/content/batches/add_ga1.py <app_dir> tools/content/batches/coords/add_ga1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ga", DATE)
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
    BK("on-the-edge-of-the-primeval-forest", "On the Edge of the Primeval Forest", "原始森林的边缘", "Zwischen Wasser und Urwald", "Albert Schweitzer", "阿尔贝特·施韦泽", "1920", "de", False),
    BK("travels-in-west-africa", "Travels in West Africa", "西非游记", None, "Mary Kingsley", "玛丽·金斯利", "1897", "en", True),
]
OLD = []

places = [
    b.ORIG("ga-lambarene", "Lambaréné: Albert Schweitzer Hospital", "兰巴雷内：施韦泽医院", *C("ga-lambarene"),
        "Hospital on the Ogooué at Lambaréné, founded in 1913 by Albert Schweitzer, the Alsatian theologian, organist and philosopher who had trained as a doctor so that he could serve in Africa; he received the Nobel Peace Prize for 1952. His first book about the work, On the Edge of the Primeval Forest (1920; English 1922), tells how he and his wife, a trained nurse, came here and began treating patients at the mission. Gabon has no national list that can be used, so it is taken as a recognised classic. The photo shows the Ogooué at Lambaréné. The pin uses Wikipedia's coordinates for the hospital",
        "奥果韦河畔兰巴雷内的一所医院，由阿尔萨斯神学家、管风琴家、哲学家阿尔贝特·施韦泽于 1913 年创办；他为了到非洲服务专门学了医，后来获得 1952 年度诺贝尔和平奖。他写这段经历的第一本书《原始森林的边缘》（1920；英译本 1922），讲述他和身为护士的妻子来到这里、在传教站开始给病人看病的经过。加蓬没有可用的本国名单，所以作为公认的经典破例收入。照片是兰巴雷内的奥果韦河。图钉用的是维基百科给医院的坐标"),
    b.ORIG("ga-ndjole", "Ndjolé and Talagouga", "恩乔莱和塔拉古加", *C("ga-ndjole"),
        "Town on the Ogooué about 250 miles from the sea, where the river steamers of the 1890s stopped and the hills and rapids begin; Mary Kingsley wrote its name N'Djole. On her second voyage, in 1895, the English traveller went up the river through the country of the Fang, and her chapters on the Talagouga mission and the rapids of the Ogowé are set on this stretch of the river. Travels in West Africa (1897) quickly became a best-seller and is a classic of African travel writing. Gabon has no national list that can be used, so it is taken as a recognised classic. The photo shows the town of Ndjolé among green hills. The pin is the town",
        "奥果韦河畔的一座小镇，离海约 250 英里，是 19 世纪 90 年代内河轮船的终点，再往上就是丘陵和急流；玛丽·金斯利把它写作 N'Djole。1895 年第二次西非之行时，这位英国旅行家沿河而上，穿过芳人的地界；书中写塔拉古加传教站和奥果韦河急流的几章，就发生在这一段河上。《西非游记》（1897）出版后很快成了畅销书，是非洲游记的经典。加蓬没有可用的本国名单，所以作为公认的经典破例收入。照片是青山环抱中的恩乔莱镇。图钉标在镇上"),
]

lines = [
    b.S("ga-primeval-forest-1", "on-the-edge-of-the-primeval-forest", "ga-lambarene", "The book as a whole", "全书",
        "Schweitzer explains why, moved by the suffering he had read about as a young man, he gave up his professorship in Strasbourg to study medicine, and how in the spring of 1913 he and his wife, a nurse, left for the Ogowe. He describes the journey upriver to the mission at Lambaréné, his first impressions and the months of treating patients, the lumbermen and raftsmen of the forest, the social problems of the colony, Christmas in wartime in 1914 and 1915, and the work of the mission.",
        "施韦泽讲述自己年轻时读到非洲人的苦难，深受触动，于是放弃斯特拉斯堡的教职去学医；1913 年春，他和身为护士的妻子动身前往奥果韦河。他写溯河而上到兰巴雷内传教站的旅程、最初的印象和行医的头几个月，写森林里的伐木工和放排工、殖民地的社会问题，写战时的 1914 年和 1915 年圣诞节，还有传教站的工作。",
        ["Ogowe"], ["奥果韦"], "https://www.gutenberg.org/ebooks/50015 ; https://gutenberg.org/cache/epub/50015/pg50015-images.html ; https://medhum.med.nyu.edu/view/11876 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC5033299"),
    b.S("ga-travels-west-africa-1", "travels-in-west-africa", "ga-ndjole", "The book as a whole", "全书",
        "Travelling alone, in long skirts, to collect fishes and to study the religion of West Africans, Kingsley sails down the coast to the Gabon estuary and Libreville, then goes up the Ogowé by steamer and canoe: she stays at the Talagouga mission above N'Djole, shoots the rapids of the river, and goes on through forest and swamp into the country of the Fang, who had a reputation for cannibalism. She tells it all with a dry, self-mocking humour and with strong sympathy for the Africans she meets.",
        "金斯利穿着长裙、孤身一人，为了采集鱼类标本、研究西非人的宗教，沿海岸南下到加蓬河口和利伯维尔，然后乘轮船和独木舟溯奥果韦河而上：她住在恩乔莱上游的塔拉古加传教站，冲过河上的急流，又穿过森林和沼泽，深入以食人闻名的芳人地界。她用一种冷幽默、爱自嘲的笔调写下这一切，对所遇到的非洲人怀有深切的同情。",
        ["Talagouga"], ["塔拉古加"], "https://www.gutenberg.org/ebooks/5891 ; https://www.britannica.com/biography/Mary-Henrietta-Kingsley ; https://www.librarything.com/work/385815 ; https://www.powells.com/book/travels-in-west-africa-9780486424903 ; https://zenodo.org/records/1430411/files/article.pdf"),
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

HEAD = "// Gabon, hand-written content (tools/content/batches/add_ga1.py, 2026-12-05).\n"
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
