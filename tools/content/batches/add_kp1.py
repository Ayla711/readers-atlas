"""12-04: North Korea (tools/selection/kp.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No usable North Korean national list was found. Adam Johnson's The Orphan Master's
Son (2012) qualifies on two lines of evidence (Pulitzer Prize for Fiction 2013; over 100,000 Goodreads ratings). Hwang
Sok-yong's The Guest (2001) is taken as a recognised classic (the 12-02 rule) and Hyeonseo Lee's memoir The Girl with
Seven Names (2015) under the 12-04 rule. Nothing to Envy (reportage) is left out.
Places, with the reason for each:
- Pyongyang: where Jun Do, as Commander Ga, lives with Sun Moon (in the book).
- Sinchon: the town of the 1950 massacre and of the museum the minister visits (in the book). No photo of Sinchon
  itself is on Wikimedia Commons; the photo is of a small town elsewhere in South Hwanghae.
- Hyesan: where Hyeonseo Lee grew up and crossed the Yalu (memoir).
The map (data/kp/geo.js) is Natural Earth admin-1: nine provinces and two cities.
Usage: python3 -I tools/content/batches/add_kp1.py <app_dir> tools/content/batches/coords/add_kp1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "kp", DATE)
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


def with_orig(d, orig):
    out = {}
    for k, v in d.items():
        out[k] = v
        if k == "author_zh": out["author_orig"] = orig
    return out

books = [
    BK("orphan-masters-son", "The Orphan Master's Son", "孤儿院长的儿子", None, "Adam Johnson", "亚当·约翰逊", "2012", "en", False, ["Pak Jun Do", "Commander Ga", "Sun Moon"]),
    with_orig(BK("the-guest-hwang", "The Guest", "客人", "손님", "Hwang Sok-yong", "黄晳暎", "2001", "ko", False, ["Sonnim", "Ryu Yosop"]), "황석영"),
    BK("girl-with-seven-names", "The Girl with Seven Names", "七个名字的女孩", None, "Hyeonseo Lee", "李晛瑞", "2015", "en", False, ["The Girl with Seven Names: A North Korean Defector's Story", "The Girl with Seven Names: Escape from North Korea"]),
]
OLD = []

places = [
    b.ORIG("kp-pyongyang", "Pyongyang", "平壤", *C("kp-pyongyang"),
        "Capital and largest city of North Korea, on the Taedong River. Adam Johnson's novel The Orphan Master's Son (2012) follows Pak Jun Do from an orphans' work camp in Chongjin to Pyongyang, where, under the identity of the national hero Commander Ga, he becomes the husband of the film star Sun Moon. The novel won the Pulitzer Prize for Fiction in 2013 and has more than 100,000 ratings on Goodreads; with these two lines of evidence it qualifies, and thegreatestbooks.org ranks it first among novels set in North Korea (8,304th overall). The photo shows Pyongyang across the Taedong River. The pin is the city",
        "朝鲜的首都和最大城市，在大同江边。亚当·约翰逊的小说《孤儿院长的儿子》（2012）讲朴俊道从清津的孤儿劳动营一路来到平壤，顶着民族英雄嘎司令的身份，成了电影明星善文的丈夫。小说获 2013 年普利策小说奖，在 Goodreads 上有十万多人评分；凭这两项证据够格入选，thegreatestbooks.org 把它排在以朝鲜为背景的小说的第一位（总榜第 8304）。照片是隔着大同江望见的平壤。图钉标在城里"),
    b.ORIG("kp-sinchon", "Sinchon, South Hwanghae", "黄海南道信川", *C("kp-sinchon"),
        "County town in South Hwanghae province in the south-west of North Korea. In the autumn of 1950, as UN forces pushed the North Korean army back, some 35,000 civilians were killed in and around Sinchon; North Korea attributes the killings to American troops and commemorates them in a museum here. Hwang Sok-yong, one of South Korea's best-known novelists, visited that museum, later interviewed survivors who had emigrated to the United States, and wrote The Guest (2001), in which the killing is done by Korean neighbours, Christians and Communists, to one another; the novel provoked fierce controversy in South Korea. Hwang was shortlisted for the International Booker Prize in 2024. North Korea has no national list that can be used, so the novel is taken as a recognised classic. No photo of Sinchon itself is on Wikimedia Commons, so the photo shows a small town elsewhere in South Hwanghae province. The pin is the county town",
        "朝鲜西南部黄海南道的一座郡城。1950 年秋，联合国军把朝鲜军队往北推，信川及其周边约有三万五千名平民被杀；朝鲜把这场屠杀归于美军，并在这里建了一座纪念馆。韩国最知名的小说家之一黄晳暎参观过这座纪念馆，后来又采访了移居美国的幸存者，写成《客人》（2001）——在小说里，屠杀是朝鲜同乡之间、基督徒和共产党人之间的相互残杀；小说在韩国引起激烈争议。黄晳暎 2024 年进入国际布克奖短名单。朝鲜没有可用的本国名单，所以这部小说作为公认的经典破例收入。维基共享资源上没有信川本地的照片，照片是黄海南道另一座小镇。图钉标在郡城"),
    b.ORIG("kp-hyesan", "Hyesan", "惠山", *C("kp-hyesan"),
        "City on the upper Yalu River in Ryanggang province, facing the Chinese town of Changbai across a narrow stretch of river. Hyeonseo Lee grew up here; in December 1997, a few months before her eighteenth birthday, she crossed the frozen Yalu to Changbai meaning to come back after a short visit, could not return, and lived in China for more than ten years before reaching South Korea in 2008. Her memoir The Girl with Seven Names (2015) has more than 100,000 ratings on Goodreads. North Korea has no national list that can be used, so the memoir is taken under the 12-04 rule to cover the rest of the world. The photo shows Hyesan seen across the Yalu from Changbai. The pin is the city",
        "鸭绿江上游两江道的一座城市，隔着一段窄窄的江面与中国的长白县城相望。李晛瑞在这里长大；1997 年 12 月，离十八岁生日还有几个月时，她踩着冰面过了鸭绿江去长白，本想短住几天就回来，却再也回不去了，在中国生活了十多年，2008 年才到达韩国。她的回忆录《七个名字的女孩》（2015）在 Goodreads 上有十万多人评分。朝鲜没有可用的本国名单，这本回忆录按 12-04 的规则（剩下的国家尽量补上）收入。照片是从长白隔江望见的惠山。图钉标在城里"),
]

lines = [
    b.S("kp-orphan-1", "orphan-masters-son", "kp-pyongyang", "The novel as a whole", "全书",
        "Pak Jun Do grows up in Long Tomorrows, a work camp for orphans run by the man he believes is his father, sure that his mother was a singer stolen away to Pyongyang. During the famine the orphans are sent into the army, and he rises through the state's service until he becomes a professional kidnapper, then ends up in a prison mine. There he kills Commander Ga Chol Chun, the national hero and rival of Kim Jong Il, and takes his identity; in Pyongyang he turns up at the house of Ga's wife, the actress Sun Moon, and when the Dear Leader declares him the real Ga, he becomes her replacement husband. In the end he helps Sun Moon and her children defect with a visiting American delegation, at the cost of his own life.",
        "朴俊道在“长明日”长大——一座孤儿劳动营，主事的人他认定是自己的父亲；他也深信母亲是个歌手，被人“偷”到了平壤。饥荒年间孤儿们被送进军队，他在为国家效力的路上一步步往上走，成了职业绑架者，最后落进一座监狱矿井。他在那里杀了民族英雄、金正日的对手嘎哲春司令，顶替了他的身份；在平壤，他出现在嘎的妻子、女演员善文的家门口，等“亲爱的领袖”宣布他就是真正的嘎司令，他便成了她的“替补丈夫”。最后，他帮善文和孩子们随来访的美国代表团出逃，自己却搭上了性命。",
        ["Pyongyang"], ["平壤"], W + "The_Orphan_Master%27s_Son ; https://english.stanford.edu/publications/orphan-masters-son ; https://www.supersummary.com/the-orphan-masters-son/summary/ ; https://www.shmoop.com/study-guides/orphan-masters-son/summary.html ; https://tvtropes.org/pmwiki/pmwiki.php/Literature/TheOrphanMastersSon"),
    b.S("kp-guest-1", "the-guest-hwang", "kp-sinchon", "The novel as a whole", "全书",
        "Ryu Yosop, an elderly Korean American minister who has lived for decades in Brooklyn, returns for the first time to his childhood home in Hwanghae province, near Sinchon. His Party guides take him to the museum that blames the massacre of 1950 on the American army, but Yosop remembers that the bloodshed, fifty-two days of it, was done by his own Christian and Communist neighbours against one another, and that his elder brother Yohan, now dead, played a leading part. Visited by the spirits of the dead, his brother's among them, he meets the survivors and tries to lay his brother's soul to rest.",
        "柳约瑟是一位年迈的韩裔美国牧师，在布鲁克林住了几十年，第一次回到黄海道信川附近的老家。党派来的向导带他参观把 1950 年那场屠杀归于美军的纪念馆，可约瑟记得，那五十二天的流血，是他自己的基督徒乡亲和共产党乡亲之间相互下的手，而他已经去世的哥哥约翰在其中扮演了领头的角色。死者的亡灵、包括哥哥的亡灵一一来访，他与幸存者相见，想让哥哥的魂魄得以安息。",
        ["Sinchon"], ["信川"], "https://www.cambridge.org/core/product/98F2E9857E1CC16AC537399277A5CF89 ; https://books.apple.com/au/book/the-guest/id461009187 ; https://www.adlibris.com/nb/bok/the-guest-9781583227510 ; https://www.marxists.org/history/etol/newspape/isj2/2006/isj2-110/miller.html ; https://apjjf.org/wp-content/uploads/2023/11/article-1919.pdf"),
    b.S("kp-seven-names-1", "girl-with-seven-names", "kp-hyesan", "Part One", "第一部",
        "Hyeonseo grows up in Hyesan, where only the narrow Yalu separates her from the Chinese town of Changbai, whose bright lights she watches at night while her own town suffers power cuts. Her mother runs a profitable side business in goods brought across the river, and as a schoolgirl Hyeonseo tries to avoid the town's frequent public executions, which pupils are made to attend. One winter night in December 1997, months before she turns eighteen, she crosses the frozen river with the help of a friendly border guard, meaning only to see China and her father's relatives and come home; a census at home makes return impossible, and she begins years in China under a series of names. Twelve years pass before she sees her family again.",
        "贤瑞在惠山长大，只隔着窄窄的鸭绿江就是中国的长白；她的城里夜夜停电，她就望着对岸明亮的灯火。母亲靠从江对面倒腾货物做一门赚钱的副业；上学时，镇上常有公开处决，学生被迫去看，她总想躲开。1997 年 12 月的一个冬夜，离十八岁还有几个月，她在一个好心的边防兵帮助下踩冰过了江，只想看看中国、看看父亲那边的亲戚，再回家；可家里的一次人口普查让她再也回不去，她开始在中国用一个又一个名字过日子。十二年后，她才再见到家人。",
        ["Hyesan"], ["惠山"], W + "Lee_Hyeon-seo ; https://litcharts.com/lit/the-girl-with-seven-names/summary ; https://www.aljazeera.com/features/2016/1/8/tales-from-north-korea-a-defectors-story ; https://www.macleans.ca/culture/books/an-inside-view-of-the-hermit-kingdom/ ; https://www.librarycat.org/lib/emersonuumarietta/item/235417362"),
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

HEAD = "// North Korea, hand-written content (tools/content/batches/add_kp1.py, 2026-12-04).\n"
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
