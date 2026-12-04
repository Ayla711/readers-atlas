"""12-04: Singapore (tools/selection/sg.md; on 12-04 the reader asked to cover the rest of the world). Singapore has
two national lists from The Straits Times: Akshita Nanda's ten classic Singapore novels (2015) and Olivia Ho's 50
greatest works of Singapore literature (2021; read from its Goodreads copy). Under rule v2 three novels set in
Singapore qualify:
- Goh Poh Seng, If We Dream Too Long: both lists (and the National Book Development Council fiction award, 1976).
- Suchen Christine Lim, Fistful of Colours: both lists and the first Singapore Literature Prize (1992).
- Jeremy Tiang, State of Emergency: the 2021 list and the Singapore Literature Prize (2018).
Places: the Padang (Kwang Meng's walk through the civic district), Great World Amusement Park (now Great World
City), and Tiong Bahru (Siew Li's home).
The map (data/sg/geo.js) is Natural Earth admin-1: Singapore's five community development council districts.
Usage: python3 -I tools/content/batches/add_sg1.py <app_dir> tools/content/batches/coords/add_sg1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sg", DATE)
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
    BK("if-we-dream-too-long", "If We Dream Too Long", "如果我们梦得太久", None, "Goh Poh Seng", "吴宝星", "1972", "en", False, ["Kwang Meng", "Goh Poh Seng"]),
    BK("fistful-of-colours", "Fistful of Colours", "一把颜色", None, "Suchen Christine Lim", "林宝音", "1993", "en", False, ["Suwen", "Suchen Christine Lim", "Great World"]),
    BK("state-of-emergency-tiang", "State of Emergency", "紧急状态", None, "Jeremy Tiang", "程异", "2017", "en", False, ["Siew Li", "Jeremy Tiang", "Tiong Bahru"]),
]
OLD = []

places = [
    b.ORIG("sg-padang", "The Padang", "政府大厦大草场", *C("sg-padang"),
        "Open field at the heart of Singapore's colonial civic district, ringed by City Hall, the old Supreme Court and St Andrew's Cathedral, with the Singapore Cricket Club, founded in 1852, on its western edge. Goh Poh Seng's If We Dream Too Long, finished in 1968 and published in 1972, is often called the first true Singaporean novel; in its opening pages its young clerk Kwang Meng walks through this district, past the cricket club at the corner of the Padang, the Victoria Memorial Hall and the Fullerton Building. It won the National Book Development Council's fiction award in 1976 and is on both of The Straits Times' lists, the ten classic Singapore novels of 2015 and the 50 greatest works of Singapore literature of 2021. The photo shows the Padang. The pin is the field",
        "新加坡殖民时期市政区中心的一片大草场，四周是市政厅、旧最高法院和圣安德烈座堂，西边是 1852 年成立的新加坡板球俱乐部。吴宝星的《如果我们梦得太久》1968 年写成、1972 年出版，常被称为第一部真正的新加坡小说；小说开头，年轻的文员光明就穿过这片市政区，走过草场一角的板球俱乐部、维多利亚纪念堂和浮尔顿大厦。这部小说获得 1976 年国家书籍发展理事会小说奖，并同时入选《海峡时报》的两份名单：2015 年的十部新加坡经典小说和 2021 年的新加坡文学 50 部最伟大作品。照片是大草场。图钉标在草场上"),
    b.ORIG("sg-great-world", "Great World Amusement Park (now Great World City)", "大世界游艺场（今大世界城）", *C("sg-great-world"),
        "Amusement park between Zion Road, River Valley Road and Kim Seng Road, open from 1929 to 1978, with cinemas, stages and stalls for the city's working people; during the Japanese occupation it held Australian prisoners of war. The site is now the Great World City mall. In Suchen Christine Lim's Fistful of Colours, the first winner of the Singapore Literature Prize in 1992, Great World comes back to life with its cinema, getai stage, ronggeng platform, Chinese opera theatre and hawkers. The novel is on both of The Straits Times' lists, the ten classic Singapore novels of 2015 and the 50 greatest works of 2021. The photo shows the park's entrance around 1950. The pin is the site",
        "位于锡安路、里峇峇利路和金声路之间的游乐园，1929 年开张，1978 年关闭，有电影院、戏台和摊档，是城里劳动阶层的消遣去处；日据时期这里关押过澳大利亚战俘。旧址如今是大世界城商场。在林宝音 1992 年获得首届新加坡文学奖的《一把颜色》里，大世界重新热闹起来：电影院、歌台、龙岭舞台、华人戏院和小贩。这部小说同时入选《海峡时报》2015 年的十部新加坡经典小说和 2021 年的 50 部最伟大作品两份名单。照片是 1950 年前后游艺场的大门。图钉标在旧址"),
    b.ORIG("sg-tiong-bahru", "Tiong Bahru", "中峇鲁", *C("sg-tiong-bahru"),
        "Singapore's oldest public housing estate, built by the colonial Singapore Improvement Trust between the wars; its pre-war walk-up flats are now conserved. In Jeremy Tiang's State of Emergency (2017), Siew Li leaves her husband and children in Tiong Bahru to join the guerrillas fighting for freedom in the jungles of Malaya. The novel won the Singapore Literature Prize in 2018 and is on The Straits Times' list of the 50 greatest works of Singapore literature. The photo shows the estate's walk-up flats. The pin is the estate",
        "新加坡最古老的公共住宅区，由殖民政府的新加坡改良信托局在两次大战之间建造；那些战前的步行式组屋如今受到保护。在程异的《紧急状态》（2017）里，秀丽把丈夫和孩子留在中峇鲁，去马来亚的丛林里加入争取自由的游击队。这部小说获得 2018 年新加坡文学奖，并入选《海峡时报》新加坡文学 50 部最伟大作品名单。照片是这里的步行式组屋。图钉标在住宅区"),
]

lines = [
    b.S("sg-dream-1", "if-we-dream-too-long", "sg-padang", "The novel as a whole", "全书",
        "Kwang Meng is eighteen and has just finished school, and like his father he has become a clerk, in a job he hates for its monotony. His school friends move ahead: Hock Lai sets out to climb the corporate ladder and marries Cecilia, the daughter of one of Singapore's richest tycoons, while Nadarajah, nicknamed Portia, plans to study in Britain. Kwang Meng, who grew up above a provision shop in Chinatown, drifts. He wanders the city alone, past the colonial buildings of the civic district, swims far out in the sea among the ships, drinks and smokes in bars, and has an affair with Lucy, a bar girl at the Paradise Bar, who ends it because their worlds are too far apart. An uncle proposes a logging venture in Sabah; he never goes. At the end his father has a stroke, and the burden of supporting the family falls on him.",
        "光明十八岁，刚刚毕业，和父亲一样当了文员，干着一份单调得让他厌恶的工作。他的同学都在往前走：福来一心往公司上层爬，还娶了新加坡顶级富豪的女儿塞西莉亚；外号“波西亚”的纳达拉惹打算去英国深造。在牛车水一间杂货店楼上长大的光明却随波逐流。他独自在城里游荡，走过市政区的殖民建筑，在船只之间游向远海，在酒吧里抽烟喝酒，还和天堂酒吧的吧女露西谈过一段恋爱——因为两人的世界差得太远，露西提出了分手。一个舅舅提议去沙巴做伐木生意，他终究没去。小说结尾，父亲中风，养家的担子落到了他身上。",
        ["Kwang Meng"], ["光明"], W + "If_We_Dream_Too_Long ; https://biblioasia.nlb.gov.sg/chapters-on-asia-2019/representations-space-fistful-colours ; https://theridge.sg/2015/03/05/book-review-if-we-dream-too-long/"),
    b.S("sg-fistful-1", "fistful-of-colours", "sg-great-world", "The novel as a whole", "全书",
        "The novel follows a single day in the life of Suwen, a young art teacher who has come home from studying in Britain and finds her life settling into a bland routine, as she struggles to define herself as a woman and as an artist. Around her, her friends argue about art, love, freedom and betrayal: Zul, a Malay artist, waits in a housing-estate car park while his fiancée Jan confronts her father over their marriage across race. Interleaved with the present is the story of the Chinese immigrants who came to Singapore in the years after Raffles founded it, and of the city they made, from pre-war Geylang to the noise and colour of the Great World amusement park, places that modern Singapore has swept away but that linger in memory.",
        "小说写的是苏文一天的生活。她是从英国留学回来的年轻美术老师，发现日子渐渐落入平淡的常规，正努力想弄清自己作为女人、作为艺术家是谁。她身边的朋友们争论着艺术、爱情、自由和背叛：马来画家祖尔在组屋停车场里等着，他的未婚妻简正在家里为两人的异族婚事和父亲摊牌。与当下交织在一起的，是莱佛士开埠之后那些年来到新加坡的华人移民的故事，以及他们建起的城市——从战前的芽笼，到大世界游艺场的喧闹与色彩；这些地方已被现代新加坡扫除，却仍留在记忆里。",
        ["Great World"], ["大世界"], "https://suchenchristinelim.com/fistful-of-colours/ ; https://biblioasia.nlb.gov.sg/chapters-on-asia-2019/representations-space-fistful-colours ; https://ayearofreadingtheworld.com/2012/04/24/singapore/ ; https://www.nac.gov.sg/docs/default-source/singapore-arts-scene-files/cultural-medallion/2023/suchen-christine-lim.pdf"),
    b.S("sg-emergency-1", "state-of-emergency-tiang", "sg-tiong-bahru", "The novel as a whole", "全书",
        "Siew Li walks out on her husband and her children in Tiong Bahru to join the fight for freedom in the jungles of Malaya, where the British have declared a state of emergency against the communist insurgents. Her choice echoes through her extended family for sixty years, from the 1940s to the present, as the novel moves between Singapore and Malaysia before, during and after independence, and between the people caught up in the region's political currents. Decades later a Malaysian journalist goes back to her homeland to piece together what happened. In its interlocking stories the novel asks whether the truth can be grasped after the fact, and insists on the importance of trying.",
        "秀丽丢下中峇鲁的丈夫和孩子，到马来亚的丛林里去参加争取自由的斗争——英国人已在那里宣布紧急状态，围剿共产党游击队。她的选择在整个大家庭里回响了六十年，从 20 世纪 40 年代一直到今天；小说在独立前、独立中、独立后的新加坡与马来西亚之间来回，也在被这一地区政治潮流卷进去的人们之间来回。几十年后，一位马来西亚记者回到故乡，想把当年发生的事拼凑起来。在一个个环环相扣的故事里，小说追问事后能否把握真相，又坚持认为努力去把握是重要的。",
        ["Tiong Bahru"], ["中峇鲁"], "https://nus.edu.sg/newshub/pressrel/2021/2021-07/2021_0715_Annex.pdf ; https://newsouthbooks.com.au/books/state-of-emergency/ ; https://www.librarything.fr/work/20213391 ; https://en.wikipedia.org/wiki/Singapore_Literature_Prize"),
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

HEAD = "// Singapore, hand-written content (tools/content/batches/add_sg1.py, 2026-12-04).\n"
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
