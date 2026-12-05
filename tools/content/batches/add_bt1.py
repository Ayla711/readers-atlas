"""12-04: Bhutan (tools/selection/bt.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No Bhutanese national list was found and no book qualifies. Kunzang Choden's The Circle of
Karma (2005), the first novel in English by a Bhutanese woman, is taken as a recognised classic (the 12-02 rule); Jamie
Zeppa's memoir Beyond the Sky and the Earth (1999) and Lisa Napoli's memoir Radio Shangri-La (2011) are taken under the
12-04 rule.
Places, with the reason for each:
- Sherubtse College, Kanglung: where Zeppa taught and met Tshewang (memoir). Pema Gatshel, her first post, has no
  usable photo on Wikimedia Commons, so the pin is the college.
- Tang valley, Bumthang: where Tsomo grows up (in the book), Choden's birthplace.
- Thimphu: where Napoli worked at Kuzoo FM (memoir).
The map (data/bt/geo.js) is Natural Earth admin-1: twenty districts (dzongkhags).
Usage: python3 -I tools/content/batches/add_bt1.py <app_dir> tools/content/batches/coords/add_bt1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bt", DATE)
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
    BK("beyond-sky-and-earth", "Beyond the Sky and the Earth", "天地之外", None, "Jamie Zeppa", "杰米·泽帕", "1999", "en", False, ["Beyond the Sky and the Earth: A Journey into Bhutan", "Beyond the Sky and Earth", "Tshewang"]),
    BK("circle-of-karma", "The Circle of Karma", "业力之轮", None, "Kunzang Choden", "衮桑·曲珍", "2005", "en", False, ["Tsomo"]),
    BK("radio-shangri-la", "Radio Shangri-La", "香格里拉电台", None, "Lisa Napoli", "丽莎·纳波利", "2011", "en", False, ["Radio Shangri-La: What I Learned in Bhutan, the Happiest Kingdom on Earth", "Kuzoo FM"]),
]
OLD = []

places = [
    b.ORIG("bt-sherubtse", "Sherubtse College, Kanglung", "康隆的舍鲁布策学院", *C("bt-sherubtse"),
        "College on a ridge at Kanglung in the eastern district of Trashigang, the country's first college and now part of the Royal University of Bhutan. Jamie Zeppa, a Canadian from Sault Ste. Marie, came to Bhutan in 1989 to teach and was first posted to the remote village of Pema Gatshel; several months later she was moved to Sherubtse College, where she taught English and fell in love with one of her students, Tshewang. Her memoir Beyond the Sky and the Earth (1999) was on the Maclean's bestseller list and has more than 4,500 ratings on Goodreads. Bhutan has no national list, so the memoir is taken under the 12-04 rule to cover the rest of the world. The photo shows the clock tower and main block of the college. The pin is the college",
        "东部塔希冈宗康隆山脊上的一所学院，不丹的第一所学院，如今属于不丹皇家大学。加拿大苏圣玛丽人杰米·泽帕 1989 年来不丹教书，先被派到偏远的村子佩马加策尔，几个月后调到舍鲁布策学院教英语，并爱上了自己的学生策旺。她的回忆录《天地之外》（1999）上过加拿大《麦克林》杂志的畅销书榜，在 Goodreads 上有四千五百多人评分。不丹没有本国名单，这本回忆录按 12-04 的规则（剩下的国家尽量补上）收入。照片是学院的钟楼和主楼。图钉标在学院"),
    b.ORIG("bt-tang", "Tang valley, Bumthang", "布姆唐的当谷", *C("bt-tang"),
        "Valley of scattered villages and farmhouses in Bumthang district in central Bhutan, a gewog of the district. Kunzang Choden was born in Tang in 1952 into a family of landholders, was sent to school in India at nine and later studied at the University of Nebraska–Lincoln; since 1990 she has been writing down Bhutanese folklore and oral traditions. Her first novel, The Circle of Karma (2005), is the first novel in English by a Bhutanese woman, and its heroine, Tsomo, begins her life in the Tang valley. Bhutan has no national list, so the novel is taken as a recognised classic. The photo shows traditional houses in the Tang valley. The pin is the valley",
        "不丹中部布姆唐宗的一道山谷，村落和农舍零星散布，是该宗的一个格窝（乡）。衮桑·曲珍 1952 年生在当谷一个地主家庭，九岁被送到印度上学，后来在美国内布拉斯加大学林肯分校读书；1990 年起她一直在记录不丹的民间故事和口头传统。她的第一部长篇《业力之轮》（2005）是不丹女性写的第一部英语小说，女主人公措莫的一生就从当谷开始。不丹没有本国名单，所以作为公认的经典破例收入。照片是当谷的传统房屋。图钉标在山谷"),
    b.ORIG("bt-thimphu", "Thimphu", "廷布", *C("bt-thimphu"),
        "Capital and largest city of Bhutan, in a valley in the west-central part of the country, with the seat of government at Tashichho Dzong. Lisa Napoli, a radio reporter from Los Angeles, came here in 2007 for six weeks as a volunteer at Kuzoo FM, a new radio station for young people, at the dawn of Bhutan's democratic rule; her memoir Radio Shangri-La (2011) tells the story. The heroine of The Circle of Karma also ends her days in Thimphu. Bhutan has no national list, so the memoir is taken under the 12-04 rule to cover the rest of the world. The photo shows central Thimphu, with Tashichho Dzong beyond. The pin is the city",
        "不丹的首都和最大城市，位于国家中西部的一道山谷里，政府设在扎西曲宗。洛杉矶的电台记者丽莎·纳波利 2007 年来到这里，在一家面向年轻人的新电台 Kuzoo FM 做了六周志愿者——那时不丹刚开始走向民主；她的回忆录《香格里拉电台》（2011）讲的就是这段经历。《业力之轮》的女主人公措莫也在廷布度过晚年。不丹没有本国名单，这本回忆录按 12-04 的规则（剩下的国家尽量补上）收入。照片是廷布市中心，远处是扎西曲宗。图钉标在城里"),
]

lines = [
    b.S("bt-zeppa-1", "beyond-sky-and-earth", "bt-sherubtse", "The book as a whole", "全书",
        "At twenty-four, Jamie Zeppa leaves her fiancé and her plans for graduate school in Canada to teach in Bhutan. Posted first to the tiny, remote village of Pema Gatshel to teach young children, she is moved several months later to Sherubtse College in Kanglung, where living is easier and her students are close to her own age. There she falls in love with one of them, Tshewang, a romance that is supposed to be forbidden; she goes home to Canada to give birth to their son, Pema Dorji, comes back, and in 1993 marries Tshewang. The book takes its title from a Bhutanese expression of thanks: I am thankful to you beyond the earth and sky.",
        "二十四岁的杰米·泽帕告别未婚夫，放下在加拿大读研究生的打算，去不丹教书。她先被派到小而偏远的村子佩马加策尔教小孩子，几个月后调到康隆的舍鲁布策学院，那里生活条件好一些，学生和她年纪相仿。她在那里爱上了其中一个学生策旺——一段本不被允许的恋情；她回加拿大生下他们的儿子佩马·多吉，又回到不丹，1993 年和策旺结婚。书名来自不丹语里一句道谢的话：对你的感激，超越天地。",
        ["Sherubtse"], ["舍鲁布策"], W + "Beyond_the_Sky_and_Earth ; https://www.kirkusreviews.com/book-reviews/jamie-zeppa/beyond-the-sky-and-the-earth/ ; https://www.goodreads.com/book/show/145249 ; https://www.litcharts.com/lit/beyond-the-sky-and-the-earth/chapter-19 ; https://rikkuwrites.blogspot.com/2022/"),
    b.S("bt-karma-1", "circle-of-karma", "bt-tang", "The novel as a whole", "全书",
        "Tsomo grows up in the Tang valley of Bumthang in the 1950s, when Bhutan is beginning to modernise but a woman's lot is still hard; she cannot read, and her life is ruled by the rituals and beliefs around her. When her mother dies, she sets off for a faraway village to light butter lamps in her memory, and the journey becomes her life: an unhappy marriage, years of work far from home, a trip to Kalimpong with a fellow worker to look for her brother, and travels to lamas for their blessings, across Bhutan and into India. At the far end of her life she comes back to Bhutan and settles in Thimphu to practise her religion.",
        "措莫 20 世纪 50 年代在布姆唐的当谷长大，那时不丹刚开始走向现代，女人的日子依旧艰难；她不识字，一生被身边的仪轨和信仰支配。母亲死后，她动身去一个遥远的村子为母亲点酥油灯，这趟路后来成了她的一生：一段不幸的婚姻，多年在远离家乡的地方做工，和一个工友去噶伦堡寻找哥哥，又四处去求喇嘛的加持，走遍不丹，走进印度。到了晚年，她回到不丹，在廷布住下，一心修行。",
        ["Tang"], ["当谷"], W + "Kunzang_Choden ; https://journal.rtc.bt/index.php/rigtshoel/article/download/59/78/63 ; https://www.powells.com/book/circle-of-karma-9789381017883 ; https://www.themodernnovel.org/?p=1827 ; https://www.librarything.com/work/3390697"),
    b.S("bt-radio-1", "radio-shangri-la", "bt-thimphu", "The book as a whole", "全书",
        "In her early forties, unhappy with her work in public radio in Los Angeles, Lisa Napoli meets by chance a man whose friend needs help with Kuzoo FM, a new station for Bhutan's young people and a project of the young king; she takes leave and goes to Thimphu for six weeks in 2007. The station, run by young Bhutanese, becomes mostly a channel for global pop music and a new Bhutanese pop culture, and Napoli helps it along while wrestling with what the medium will do to a country that had been shielded from it. She goes back to Bhutan several more times and thinks of moving there for good.",
        "四十出头的丽莎·纳波利对自己在洛杉矶公共电台的工作心生厌倦，偶然认识的一个男人说，他的朋友需要人帮忙办 Kuzoo FM——一家面向不丹年轻人的新电台，是年轻国王的项目；她请了假，2007 年到廷布待了六周。电台由不丹的年轻人主持，后来大多在播全球流行音乐和刚刚兴起的不丹流行文化；纳波利一边帮忙，一边琢磨这种媒体会给一个长期与之隔绝的国家带来什么。后来她又几次回到不丹，还想过干脆搬去长住。",
        ["Thimphu"], ["廷布"], "https://research.ssl.berkeley.edu/~jmcd/book/revs5/rsla.html ; https://csmonitor.com/Books/Book-Reviews/2011/0209/Radio-Shangri-La ; https://books.apple.com/us/book/radio-shangri-la/id419923098 ; https://www.penguinrandomhouse.com/books/119770/radio-shangri-la-by-lisa-napoli/9780307453037/ ; https://hudson.org/research/7714-blissful-transmissions-book-review-of-radio-shangri-la-by-lisa-napoli"),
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

HEAD = "// Bhutan, hand-written content (tools/content/batches/add_bt1.py, 2026-12-04).\n"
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
