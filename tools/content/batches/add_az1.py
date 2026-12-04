"""12-04: Azerbaijan (tools/selection/az.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No Azerbaijani national list was found and no book set here has two lines of
evidence, so three books are taken as recognised classics (the 12-02 rule): Kurban Said's Ali and Nino (1937;
thegreatestbooks.org 4,309; about 10,000 Goodreads ratings), Banine's memoir Days in the Caucasus (1945;
thegreatestbooks.org 3,638, first of its Azerbaijan books) and Nizami Ganjavi's Layla and Majnun (1188).
Places, with the reason for each:
- Baku: the city of Ali and Nino and of Banine's childhood (one place, two lines).
- Nizami's Mausoleum, Ganja: the poet's tomb (pilgrimage); the poem itself is set in Arabia.
The map (data/az/geo.js) is Natural Earth admin-1: Azerbaijan's 78 districts and cities, merged into the ten economic
regions of Natural Earth's region field (the scheme before the 2021 reform); one Natural Earth unit labelled
Lankaran in the Kalbajar-Lachin region lies where Lachin is and is relabelled Laçın.
Usage: python3 -I tools/content/batches/add_az1.py <app_dir> tools/content/batches/coords/add_az1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "az", DATE)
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
    BK("ali-and-nino", "Ali and Nino", "阿里与尼诺", "Ali und Nino", "Kurban Said", "库尔班·赛义德", "1937", "de", False, ["Ali und Nino", "Ali Khan Shirvanshir", "Nino Kipiani"]),
    BK("days-in-the-caucasus", "Days in the Caucasus", "高加索岁月", "Jours caucasiens", "Banine", "巴尼娜", "1945", "fr", False, ["Jours caucasiens", "Caucasian Days", "Umm-El-Banine Assadoulaeff"]),
    BK("layla-and-majnun-nizami", "Layla and Majnun", "蕾莉与马杰农", "لیلی و مجنون", "Nizami Ganjavi", "尼扎米·甘贾维", "1188", "fa", True, ["Leyli and Majnun", "Leyli o Majnun", "Nizami", "Khamsa"]),
]
OLD = []

places = [
    b.ORIG("az-baku", "Baku", "巴库", *C("az-baku"),
        "Capital of Azerbaijan, on the Caspian, whose walled Old City grew into a boom town when oil was struck around it in the late nineteenth century. Two of the best-loved books about the city are set here. Ali and Nino (1937), published in Vienna under the pseudonym Kurban Said and of disputed authorship, follows a Muslim Azerbaijani and a Christian Georgian in love in Baku from 1914 to 1920; it is held to be the national novel of Azerbaijan, has appeared in more than thirty languages and is 4,309th on thegreatestbooks.org's list, with about 10,000 Goodreads ratings. Days in the Caucasus (1945), the memoir in French of Banine, granddaughter of oil millionaires, who was born in Baku in 1905 and left in 1923, is 3,638th, first among the site's books set in Azerbaijan. Azerbaijan has no national list, so both are taken as recognised classics. The photo shows the Maiden Tower in the Old City. The pin is the city",
        "阿塞拜疆首都，濒临里海；19 世纪后期周边发现石油，带城墙的老城由此变成一座新兴的石油之城。关于这座城市最受喜爱的两本书都以这里为背景。《阿里与尼诺》（1937）以“库尔班·赛义德”的笔名在维也纳出版，作者是谁至今有争议，写的是 1914 至 1920 年巴库一对相爱的穆斯林阿塞拜疆青年和基督徒格鲁吉亚姑娘；它被视为阿塞拜疆的国民小说，已有三十多种语言的译本，在 thegreatestbooks.org 排第 4309，Goodreads 上约有 1 万人评分。《高加索岁月》（1945）是巴尼娜用法语写的回忆录，她是石油富豪的孙女，1905 年生于巴库，1923 年离开；这本书排第 3638，在该网站以阿塞拜疆为背景的书里排第一。阿塞拜疆没有本国名单，所以两本都作为公认的经典破例收入。照片是老城里的少女塔。图钉标在城里"),
    b.PIL("az-ganja", "Nizami's Mausoleum, Ganja", "甘贾的尼扎米陵墓", *C("az-ganja"),
        "Tomb of the twelfth-century poet Nizami Ganjavi just outside Ganja, the city where he spent his life and wrote, in Persian, the five long narrative poems of his Khamsa. It was a place of pilgrimage for centuries; the old tomb fell into ruin, a stone mausoleum built in 1947 was damaged by fumes from a Soviet aluminium plant and collapsed, and the present granite tower was raised after Azerbaijan's independence in 1991, beside metal sculptures of scenes from his poems. Layla and Majnun (1188), the third poem of the Khamsa, spread the old Arab story of the poet who went mad for love across the Persian-speaking world, and inspired Fuzuli's Azerbaijani version and Uzeyir Hajibeyov's opera of 1908. With about 4,700 Goodreads ratings, it is taken as a recognised classic, Azerbaijan having no national list. The photo shows the mausoleum. The pin is the tomb",
        "12 世纪诗人尼扎米·甘贾维的陵墓，在甘贾城外。他一生住在甘贾，用波斯语写下了“五卷诗”这五部长篇叙事诗。几百年来这里一直是朝圣之地；旧墓年久坍塌，1947 年建起的石砌陵墓被苏联铝厂排出的废气侵蚀，后来倒塌；现在这座花岗岩高塔是 1991 年阿塞拜疆独立后建的，旁边立着表现他诗作场景的金属雕塑。《蕾莉与马杰农》（1188）是“五卷诗”的第三部，把这个为爱发狂的诗人的古老阿拉伯故事传遍了波斯语世界，后来又启发了富祖里的阿塞拜疆语版本和乌泽伊尔·哈吉别科夫 1908 年的歌剧。它在 Goodreads 上约有 4700 人评分；阿塞拜疆没有本国名单，所以作为公认的经典破例收入。照片是这座陵墓。图钉标在陵墓",
        ["layla-and-majnun-nizami"]),
]

lines = [
    b.S("az-alinino-1", "ali-and-nino", "az-baku", "The novel as a whole", "全书",
        "In Baku, between 1914 and 1920, Ali Khan Shirvanshir, a young Muslim Azerbaijani, loves Nino Kipiani, a Christian Georgian girl, and their love is tested by war, by abduction and by the upheavals that sweep the Caucasus. When Nino is carried off by Melik Nacharyan, an Armenian friend of Ali's, Ali goes after them, kills him and spares Nino. The couple hide in Dagestan, marry, and come back to Baku after the fall of the Tsar; they flee to Tehran during the fighting and return when the Azerbaijan Democratic Republic is proclaimed. When the Russians take Baku, Nino escapes to Georgia with their baby daughter, but Ali stays behind to defend Ganja and is killed.",
        "1914 至 1920 年间的巴库，年轻的穆斯林阿塞拜疆人阿里·汗·希尔万希尔爱上了信基督教的格鲁吉亚姑娘尼诺·基皮亚尼，他们的爱情经受着战争、劫持和席卷高加索的动荡的考验。尼诺被阿里的亚美尼亚朋友梅利克·纳恰良劫走，阿里追上去杀了他，放过了尼诺。两人躲进达吉斯坦，结了婚，沙皇倒台后回到巴库；战事中他们逃往德黑兰，阿塞拜疆民主共和国宣告成立后又回来。俄国人攻下巴库时，尼诺带着襁褓中的女儿逃往格鲁吉亚，阿里却留下来保卫甘贾，战死在那里。",
        ["Baku"], ["巴库"], W + "Ali_and_Nino"),
    b.S("az-banine-1", "days-in-the-caucasus", "az-baku", "The memoir as a whole", "全书",
        "Banine begins with her birth in Baku in 1905, a turbulent year across the Russian Empire, into a family made fabulously rich because her peasant great-grandfather struck oil on his land; her mother dies of fever soon after, unable to get help while ethnic violence rages in the boom town. She is brought up by a Baltic German governess and a devout Muslim grandmother who swears like a trooper, between the city and the family's country estates, and remembers her early childhood as happy. War and revolution then break over Baku; her father becomes a minister of the short-lived Azerbaijan Democratic Republic. When her grandfather Musa Naghiyev dies in 1920, his vast fortune passes to his wife and his four granddaughters, Banine among them, and a few days later she wakes at dawn to hear the Internationale sung in the streets: the Red Army has entered Baku, and her childhood is over.",
        "巴尼娜从她 1905 年在巴库出生写起，那是整个俄罗斯帝国动荡的一年。她家富得惊人，因为她那农民出身的曾祖父在自家地里挖出了石油；母亲不久死于产后热病，当时这座石油新城里民族冲突正烈，请不到人救治。她由一位波罗的海德意志家庭教师和一位满口粗话的虔诚穆斯林祖母带大，在城里和家族的乡间庄园之间度过童年，记忆中早年十分快乐。随后战争和革命席卷巴库，她父亲成了短命的阿塞拜疆民主共和国的部长。1920 年外祖父穆萨·纳吉耶夫去世，巨额财产留给了他的妻子和四个外孙女，巴尼娜也在其中；几天后的一个黎明，她醒来听见街上有人在唱《国际歌》——红军开进了巴库，她的童年就此结束。",
        ["Baku"], ["巴库"], W + "Caucasian_days ; https://theartsdesk.com/books/banine-days-caucasus-review-revolutions-pogroms-and-love ; https://www.forewordreviews.com/reviews/days-in-the-caucasus ; https://spectator.com/?edition=us&p=93284"),
    b.S("az-layla-1", "layla-and-majnun-nizami", "az-ganja", "The poem as a whole", "全诗",
        "Nizami tells the old Arab story of Qays, a young man of the desert who falls in love with Layla. Her father refuses the match and marries her to another man, and Qays, mad with love, wanders the wilderness reciting poems to her, so that people call him Majnun, the one possessed. The lovers are kept apart all their lives, and in the end Majnun dies by Layla's grave. Written in Persian in 1188 as the third of Nizami's five long poems, it carried the tale across the Persian-speaking world, where mystics came to read Layla as a figure of the divine Beloved.",
        "尼扎米讲的是一个古老的阿拉伯故事：沙漠里的青年盖斯爱上了蕾莉。她的父亲拒绝了这门亲事，把她嫁给了别人；盖斯为爱发狂，在荒野里游荡，向她吟诵诗篇，人们因此叫他“马杰农”，意思是“着了魔的人”。这对恋人终生不得相聚，最后马杰农死在蕾莉的墓旁。这部长诗 1188 年用波斯语写成，是尼扎米五部长诗中的第三部，它把这个故事传遍了波斯语世界，苏菲派神秘主义者后来把蕾莉看作神圣“所爱”的象征。",
        ["Majnun"], ["马杰农"], W + "Layla_and_Majnun ; " + W + "Nizami_Ganjavi"),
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

HEAD = "// Azerbaijan, hand-written content (tools/content/batches/add_az1.py, 2026-12-04).\n"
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
