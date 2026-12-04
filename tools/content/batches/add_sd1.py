"""12-03: Sudan (tools/selection/sd.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Sudanese national
list was found; as for the other Arab countries, the Arab Writers Union's 105 best Arabic novels of the 20th century
(A1), Banipal's 100 best Arabic novels (A2) and The National's most important Arabic novels of the 20th and 21st
centuries (A3) count as A lists, and the Naguib Mahfouz Medal counts as C. Two books qualify: Season of Migration to
the North (first on Banipal's list, A1, A3, thegreatestbooks.org, Goodreads) and The Longing of the Dervish (A2, A3,
Mahfouz Medal). Tayeb Salih's The Wedding of Zein (A3 only) is taken as a recognised classic (no national list, so the
12-02 rule on classics applies).
Places, with the reason for each:
- Karmakol (author's place): Wad Hamid, the village of both Salih books, is invented; Karmakol, Salih's village, has no
  coordinates of its own, so the pin is nearby Al Dabbah.
- Omdurman: The Longing of the Dervish opens as the city falls in 1898.
The map (data/sd/geo.js) is Natural Earth admin-1 clipped to Sudan's outline in the China view (tools/sd_admin1.py).
Usage: python3 -I tools/content/batches/add_sd1.py <app_dir> tools/content/batches/coords/add_sd1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sd", DATE)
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
    BK("season-of-migration-to-the-north", "Season of Migration to the North", "移居北方的时节", "موسم الهجرة إلى الشمال", "Tayeb Salih", "塔伊卜·萨利赫", "1966", "ar", False, ["Mawsim al-Hijra ila al-Shamal", "Wad Hamid", "Mustafa Sa'eed", "Hosna"]),
    BK("the-wedding-of-zein", "The Wedding of Zein", "宰因的婚礼", "عرس الزين", "Tayeb Salih", "塔伊卜·萨利赫", "1966", "ar", False, ["Urs al-Zayn", "Zein", "Ni'ma", "Haneen", "Wad Hamid"]),
    BK("the-longing-of-the-dervish", "The Longing of the Dervish", "苦修者的思念", "شوق الدرويش", "Hammour Ziada", "哈穆尔·齐亚达", "2014", "ar", False, ["Shawq al-Darwish", "Bakhit Mandil", "Theodora"]),
]
OLD = []

places = [
    b.PIL("sd-karmakol", "Karmakol, Northern State: Tayeb Salih's village", "北方州卡尔马库勒：塔伊卜·萨利赫的村子", *C("sd-karmakol"),
        "Village on the Nile near Al Dabbah, in the far north of Sudan. Tayeb Salih was born here in 1929; he went on to work for the BBC's Arabic Service in London and later for UNESCO, died in London in 2009 and was buried in Sudan. His novels are set in Wad Hamid, an invented village on the Nile in northern Sudan drawn from the village life of his youth. Season of Migration to the North (1966) came first on Banipal's list of the 100 best Arabic novels, with 61 nominations, is on the Arab Writers Union's list of the 105 best of the 20th century (24th), and in 2001 a panel of Arab writers and critics chose it as the most important Arabic novel of the century; it was banned in Sudan from 1983. The Wedding of Zein (1966) is set in the same village. Wad Hamid is not on the map, so the pin is the author's village; Karmakol has no coordinates of its own in the sources used, so it is placed at nearby Al Dabbah. The photo shows Al Dabbah. The pin is Al Dabbah",
        "苏丹最北部、阿德达巴附近尼罗河边的村子。塔伊卜·萨利赫 1929 年生在这里，后来在伦敦的 BBC 阿拉伯语部工作，又在联合国教科文组织任职；2009 年他在伦敦去世，葬回苏丹。他的小说都放在瓦德哈米德，一个虚构的苏丹北部尼罗河边的村子，取材于他少年时的乡村生活。《移居北方的时节》（1966）以 61 票排在 Banipal 杂志“100 部最佳阿拉伯语小说”第 1 名，也进了阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”（第 24）；2001 年一批阿拉伯作家和评论家评它为 20 世纪最重要的阿拉伯语小说；1983 年起它在苏丹被禁。《宰因的婚礼》（1966）也发生在这个村子。地图上没有瓦德哈米德，所以图钉标在作者的村子；所用的资料里查不到卡尔马库勒本身的坐标，就标在附近的阿德达巴。照片是阿德达巴。图钉标在阿德达巴",
        ["season-of-migration-to-the-north", "the-wedding-of-zein"]),
    b.ORIG("sd-omdurman", "Omdurman", "恩图曼", *C("sd-omdurman"),
        "City on the west bank of the Nile across from Khartoum, made the capital of the Mahdist state after the fall of Khartoum in 1885 and taken by Kitchener's Anglo-Egyptian army after the battle of 2 September 1898. Hammour Ziada, born in Khartoum in 1977, opens The Longing of the Dervish (2014) in Omdurman as the Mahdist state falls; the novel won the Naguib Mahfouz Medal for Literature in 2014, is on Banipal's list of the 100 best Arabic novels and among The National's most important Arabic novels of the 21st century, and was translated into English by Jonathan Wright in 2016. The photo shows the tomb of the Mahdi, whose first tomb was wrecked after the battle and later rebuilt. The pin is the city",
        "尼罗河西岸、与喀土穆隔河相望的城市。1885 年喀土穆陷落之后，它成了马赫迪国家的首都；1898 年 9 月 2 日一战之后，被基奇纳率领的英埃联军攻占。1977 年生在喀土穆的哈穆尔·齐亚达，让《苦修者的思念》（2014）从马赫迪国家覆灭时的恩图曼开场；这部小说获 2014 年纳吉布·马哈福兹文学奖章，进了 Banipal 杂志“100 部最佳阿拉伯语小说”，也进了《国民报》“21 世纪最重要的阿拉伯语小说”，2016 年由乔纳森·赖特译成英文。照片是马赫迪墓；他最早的陵墓在那一战之后被毁，后来又重建。图钉标在城里"),
]

lines = [
    b.S("sd-sm-1", "season-of-migration-to-the-north", "sd-karmakol", "The novel as a whole", "全书",
        "Back from years of study in Europe, an unnamed narrator returns to Wad Hamid, his village on a bend of the Nile, and is drawn to Mustafa Sa'eed, a newcomer who turns out to have a dark past in England: affairs with English women that ended in their ruin, and the killing of his wife. After Mustafa drowns in the river, his widow Hosna is forced to marry the old Wad Rayyes, and kills him and then herself. The book ends with the narrator floating in the Nile, calling out for help.",
        "在欧洲留学多年之后，一个没有名字的叙述者回到他在尼罗河湾边的村子瓦德哈米德，被一个新来的人穆斯塔法·赛义德吸引；原来此人在英国有一段黑暗的过去：和几个英国女人的情事都以她们的毁灭告终，他还杀了自己的妻子。穆斯塔法淹死在河里之后，他的遗孀胡斯娜被逼着嫁给老头瓦德·拉耶斯，她杀了他，又自杀了。全书结尾，叙述者漂在尼罗河里，高喊着救命。",
        ["Wad Hamid"], ["瓦德哈米德"], "https://en.wikipedia.org/wiki/Season_of_Migration_to_the_North ; https://en.wikipedia.org/wiki/Tayeb_Salih"),
    b.S("sd-wz-1", "the-wedding-of-zein", "sd-karmakol", "The novella as a whole", "全书",
        "Wad Hamid is astonished by the news that Zein, the village fool, a hairless giant with an enormous appetite, is to marry. Zein has a way of falling for one village girl after another, and each time the attention he draws to her wins her a good match. After his fight with his enemy Seif ad-Din, the holy man Haneen, his close friend, blesses the village; Haneen dies the next year and a run of miracles follows, and at last Zein marries Ni'ma, the loveliest and most studious girl in Wad Hamid, who has turned down every other suitor.",
        "宰因要结婚的消息让瓦德哈米德全村都惊呆了：宰因是村里的傻子，一个光头的大个子，饭量大得惊人。他总是一个接一个地爱上村里的姑娘，每一次他把大家的眼光引到哪个姑娘身上，那个姑娘就能嫁个好人家。他和仇人赛夫丁打了一架之后，他的好友、圣人哈宁为村子祝福；第二年哈宁去世，接着便是一连串的奇迹；最后，宰因娶了尼玛——瓦德哈米德最漂亮、最爱读书、拒绝了所有求婚者的姑娘。",
        ["Wad Hamid"], ["瓦德哈米德"], "https://en.wikipedia.org/wiki/The_Wedding_of_Zein"),
    b.S("sd-ld-1", "the-longing-of-the-dervish", "sd-omdurman", "The novel as a whole", "全书",
        "As the Anglo-Egyptian army takes Omdurman in 1898, Bakhit Mandil, a freed slave who fought for the Mahdi, walks out of prison into the burning city. He is free, but bound to one purpose: to take revenge on those he holds responsible for the death of Theodora, a Greek nun born in Egypt, captured by the Mahdists and renamed Hawa, whom he loved while she longed only to serve God. In flashbacks the novel follows the rise and fall of the Mahdist state and the many longings of its people.",
        "1898 年英埃联军攻占恩图曼时，曾为马赫迪打仗的获释奴隶巴希特·曼迪勒走出监狱，走进燃烧的城市。他自由了，心里却只有一件事：向那些他认为害死了特奥多拉的人复仇。特奥多拉是生在埃及的希腊修女，被马赫迪派俘虏后改名哈娃；他爱着她，她却一心只想侍奉上帝。小说用倒叙写出马赫迪国家的兴起和覆灭，也写出那里形形色色的人各自的思念。",
        ["Omdurman"], ["恩图曼"], "https://en.wikipedia.org/wiki/The_Longing_of_the_Dervish ; https://english.ahram.org.eg/News/118838.aspx ; https://dailynewsegypt.com/2015/07/05/between-the-mystic-and-the-oppressed-hammour-ziadas-world-story-of-the-marginalised/ ; https://wawabookreview.com/?p=1451"),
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

HEAD = "// Sudan, hand-written content (tools/content/batches/add_sd1.py, 2026-12-03).\n"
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
