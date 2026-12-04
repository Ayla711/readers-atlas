"""12-03: Kyrgyzstan (tools/selection/kg.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Kyrgyz national
list was found. One book qualifies: Chingiz Aitmatov's Jamilia (Lenin Prize 1963 for Tales of the Mountains and
Steppes, which includes it; Goodreads). Aitmatov's The White Steamship and the oral Epic of Manas are taken as
recognised classics (no national list, so the 12-02 rule on classics applies).
Places, with the reason for each:
- Sheker (author's place): Aitmatov's birthplace; Jamilia's village is not on the map.
- Issyk-Kul: The White Steamship is set at a forest cordon above its shore.
- Manas Ordo (pilgrimage): the mausoleum held by tradition to be the tomb of Manas, in the Talas valley.
The map (data/kg/geo.js) is Natural Earth admin-1 (7 regions and the city of Bishkek), which matches Kyrgyzstan's
outline in the China view.
Usage: python3 -I tools/content/batches/add_kg1.py <app_dir> tools/content/batches/coords/add_kg1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "kg", DATE)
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
    BK("jamilia", "Jamilia", "查密莉雅", "Джамиля", "Chingiz Aitmatov", "钦吉斯·艾特玛托夫", "1958", "ru", False, ["Jamila", "Dzhamilia", "Seit", "Daniyar", "Sadyk"]),
    BK("the-white-steamship", "The White Steamship", "白轮船", "Белый пароход", "Chingiz Aitmatov", "钦吉斯·艾特玛托夫", "1970", "ru", False, ["The White Ship", "Momun", "Orozkul", "Horned Mother Deer"]),
    BK("epic-of-manas", "The Epic of Manas", "玛纳斯", "Манас", "Anonymous", "佚名", "oral tradition; first written down in the 19th century", "ky", False, ["Manas", "Semetey", "Seytek", "manaschi"]),
]
OLD = []

places = [
    b.PIL("kg-sheker", "Sheker: Chingiz Aitmatov's birthplace", "舍克尔：钦吉斯·艾特玛托夫的出生地", *C("kg-sheker"),
        "Village in Kyrgyzstan's Talas Region, in the north-west of the country. Chingiz Aitmatov was born here on 12 December 1928; he became the best-known Kyrgyz writer of the Soviet era, wrote in both Kyrgyz and Russian, and died in Nuremberg in 2008. His novella Jamilia (1958) made his name abroad after Louis Aragon translated it into French and called it the most beautiful love story in the world; the collection Tales of the Mountains and Steppes, which includes it, won the Lenin Prize in 1963. The story's village is not on the map, so the pin is the author's birthplace. The photo, titled on Wikimedia Commons as Aitmatov and Manas peaks at sunset, shows the Talas Ala-Too. The pin is the village",
        "吉尔吉斯斯坦西北部塔拉斯州的村子。钦吉斯·艾特玛托夫 1928 年 12 月 12 日生在这里；他后来成了苏联时代最有名的吉尔吉斯作家，用吉尔吉斯文和俄文写作，2008 年在纽伦堡去世。他的中篇小说《查密莉雅》（1958）经路易·阿拉贡译成法文、被阿拉贡称作“世界上最美的爱情故事”，从此闻名国外；收入这篇小说的《群山和草原的故事》1963 年获列宁奖。小说里的村子在地图上找不到，所以图钉标在作者的出生地。照片在维基共享资源上的标题是“艾特玛托夫峰和玛纳斯峰的日落”，拍的是塔拉斯阿拉套山。图钉标在村里",
        ["jamilia"]),
    b.ORIG("kg-issyk-kul", "Issyk-Kul", "伊塞克湖", *C("kg-issyk-kul"),
        "Large lake high in the Tien Shan mountains of north-eastern Kyrgyzstan, ringed by snow-capped ranges. Aitmatov's novella The White Steamship (1970) takes place at a remote forest cordon in the mountains above its shore, from where a boy watches the white ships out on the lake; it was filmed in 1976. The book has about 8,000 Goodreads ratings and no second line of evidence; Kyrgyzstan has no national list, so it is taken as a recognised classic. The photo shows the lake at sunset. The pin is the lake",
        "吉尔吉斯斯坦东北部天山深处的大湖，四周是积雪的群山。艾特玛托夫的中篇小说《白轮船》（1970）发生在湖岸上方山里一个偏僻的护林站，一个男孩在那里眺望湖上的白轮船；1976 年拍成了电影。这本书在 Goodreads 上有约 8000 人评分，没有第二项证据；吉尔吉斯斯坦没有本国名单，所以作为公认的经典破例收入。照片是日落时的伊塞克湖。图钉标在湖上"),
    b.PIL("kg-manas-ordo", "Manas Ordo: the tomb of Manas", "玛纳斯陵园：玛纳斯之墓", *C("kg-manas-ordo"),
        "Park and museum east of the town of Talas, built around a medieval brick mausoleum with Kufic script that tradition holds to be the tomb of Manas, the hero of the Kyrgyz national epic. The inscription on the mausoleum in fact names a woman, Kenizek-Khatun, daughter of the emir Abuka; legend says Manas's widow Kanykey had it written to keep his enemies from desecrating the grave. The epic was passed down orally by bards called manaschi; Sayakbay Karalaev's version alone runs to about 500,000 lines. Kyrgyzstan has no national list, so the epic is taken as a recognised classic. The photo shows the mausoleum. The pin is the mausoleum",
        "塔拉斯城东边的公园和博物馆，围绕一座刻着库法体铭文的中世纪砖砌陵墓修建；民间相传这里是吉尔吉斯民族史诗英雄玛纳斯的墓。其实陵墓上的铭文写的是一位女性——埃米尔阿布卡的女儿克尼泽克可敦；传说是玛纳斯的遗孀卡妮凯特意这样写，免得敌人来毁坏他的坟墓。这部史诗靠被称为“玛纳斯奇”的歌手口口相传，光是萨雅克拜·卡拉拉耶夫唱的版本就有约 50 万行。吉尔吉斯斯坦没有本国名单，所以这部史诗作为公认的经典破例收入。照片是这座陵墓。图钉标在陵墓上",
        ["epic-of-manas"]),
]

lines = [
    b.S("kg-jm-1", "jamilia", "kg-sheker", "The novella as a whole", "全篇",
        "Seit, now an artist, looks back on a summer during the Second World War, when only the old, the disabled and children were left to work the collective farm in his Kyrgyz village. At fifteen he is the man of the family, charged with watching over Jamilya, his sister-in-law, while her husband Sadyk is away at the front. Jamilya, who brushes off every admirer, is sent with Seit and Daniyar, a silent soldier sent home wounded, to haul grain from the threshing floor to the railway station. On the long rides across the steppe Daniyar sings, and Jamilya falls in love with him. Seit keeps their secret, and years later paints the two of them on the road.",
        "已经成了画家的赛依特回忆起第二次世界大战时的一个夏天：那时他所在的吉尔吉斯村庄里，只剩下老人、残疾人和孩子在集体农庄干活。十五岁的他是家里的男子汉，负责看着嫂子查密莉雅——她的丈夫萨迪克上了前线。对谁的殷勤都不理睬的查密莉雅，和赛依特、从前线负伤回来的沉默士兵丹尼亚尔一起，被派去把粮食从打谷场运到火车站。在穿过草原的漫长路上，丹尼亚尔唱起歌来，查密莉雅爱上了他。赛依特替他们保守了秘密，多年以后把路上的这两个人画了下来。",
        ["Daniyar"], ["丹尼亚尔"], "https://en.wikipedia.org/wiki/Jamila_(novel) ; https://www.encyclopedia.com/arts/encyclopedias-almanacs-transcripts-and-maps/jamila-jamila-chingiz-aitmatov-1959 ; https://irajbashiri.com/Aitmatov/jamilaanalysis.pdf ; https://www.themodernnovel.org/?p=4929 ; https://www.swarthmore.edu/muslim-russia/chingiz-aitmatovs-jamilia"),
    b.S("kg-ws-1", "the-white-steamship", "kg-issyk-kul", "The novella as a whole", "全篇",
        "A seven-year-old boy with no name lives with his grandfather Momun at a forest cordon in the mountains above Issyk-Kul, among a few families of the Bugu clan ruled by the forester Orozkul, his aunt's brutal husband. Through the old man's binoculars he watches the white steamships on the lake and imagines his absent father as a sailor on one of them; he dreams of turning into a fish and swimming out to him. Momun tells him the legend of the Horned Mother Deer, from whom the Bugu are descended. When deer return to the forest, Orozkul forces Momun to shoot one, and the men feast on it. Heartbroken, the boy goes into the river to swim to the lake and does not come back.",
        "一个没有名字的七岁男孩，和外公莫蒙住在伊塞克湖上方山里的一个护林站，那里只有几户布古族人，管事的是护林员奥罗兹库尔——男孩姨妈那个粗暴的丈夫。男孩用外公给的望远镜眺望湖上的白轮船，想象从没见过的父亲就是船上的水手；他梦想变成一条鱼，游过去找父亲。外公给他讲长角鹿妈妈的传说，布古族人就是她的后代。鹿重新回到林子里，奥罗兹库尔逼着莫蒙开枪打死了一只，大人们分吃了鹿肉。伤透了心的男孩走进河里，要游到湖里去，再也没有回来。",
        ["Issyk-Kul"], ["伊塞克湖"], "https://en.wikipedia.org/wiki/The_White_Ship_(Aitmatov_novel) ; https://www.kirkusreviews.com/book-reviews/chingiz-aitmatov/the-white-ship-2/ ; https://paperspast.natlib.govt.nz/newspapers/CHP19721209.2.73.9 ; https://kniga.lv/en/shop/belii-parohod-70214837"),
    b.S("kg-mn-1", "epic-of-manas", "kg-manas-ordo", "The epic as a whole", "整部史诗",
        "The epic is a trilogy. Its first and longest part follows Manas, who unites the scattered Kyrgyz tribes, leads them against their enemies, and settles in the Talas valley; after his death his wife Kanykey flees to Bukhara with their son Semetey, whose deeds fill the second part, and the third belongs to Semetey's son Seytek. There is no fixed text: each manaschi sings his own version, and some sixty have been written down, the earliest in the 19th century. Tradition holds that Manas was buried in the Talas valley, at the mausoleum now inside Manas Ordo.",
        "这部史诗是三部曲。第一部也是最长的一部写玛纳斯：他把分散的吉尔吉斯部落联合起来，率领他们抗击敌人，在塔拉斯河谷安下家来；他死后，妻子卡妮凯带着儿子赛麦台逃往布哈拉，第二部写的就是赛麦台的事迹，第三部写赛麦台的儿子赛依台克。史诗没有固定的文本：每个玛纳斯奇唱自己的版本，记录下来的约有六十种，最早的记于 19 世纪。民间相传玛纳斯葬在塔拉斯河谷，就是如今玛纳斯陵园里的那座陵墓。",
        ["Talas"], ["塔拉斯"], "https://en.wikipedia.org/wiki/Epic_of_Manas ; https://en.wikipedia.org/wiki/Manas_Ordo ; https://ecourse.auca.kg/mod/resource/view.php?id=98158 ; https://cbtkyrgyzstan.kg/destinations/manas-ordo/ ; https://www.orexca.com/kyrgyzstan/legends/manas.htm"),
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

HEAD = "// Kyrgyzstan, hand-written content (tools/content/batches/add_kg1.py, 2026-12-03).\n"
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
