"""12-04: Tajikistan (tools/selection/tj.md; on 12-04 the reader asked to cover the rest of the world, two or three
books a country where few qualify). No Tajik national list was found and no book set here has two lines of evidence,
so two books are taken as recognised classics (the 12-02 rule): Andrei Volos's Hurramabad (2000; State Prize of the
Russian Federation; the only book thegreatestbooks.org sets in Tajikistan, 5,676th) and the surviving poems of Rudaki
(10th century), honoured in Tajikistan as the father of Tajik literature.
Places, with the reason for each:
- Dushanbe: the model for the novel's city of Hurramabad (real-life model).
- Rudaki's Mausoleum, Panjrud: the poet's birthplace and tomb (pilgrimage).
The map (data/tj/geo.js) is Natural Earth admin-1: Sughd, Khatlon, Gorno-Badakhshan, the Districts of Republican
Subordination and Dushanbe (Natural Earth's own names Leninabad and "Tadzhikistan Territories" are replaced).
Usage: python3 -I tools/content/batches/add_tj1.py <app_dir> tools/content/batches/coords/add_tj1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "tj", DATE)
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
    BK("hurramabad-volos", "Hurramabad", "胡拉马巴德", "Хуррамабад", "Andrei Volos", "安德烈·沃洛斯", "2000", "ru", False, ["Khurramabad", "Xurramobod", "Хуррамабад"]),
    BK("rudaki-poems", "The Poems of Rudaki", "鲁达基诗集", "اشعار رودکی", "Rudaki", "鲁达基", "10th century", "fa", True, ["Rudaki", "Rudagi", "Divan of Rudaki"]),
]
OLD = []

places = [
    b.PROTO("tj-dushanbe", "Dushanbe", "杜尚别", *C("tj-dushanbe"),
        "Capital of Tajikistan, in the Hisar Valley; called Stalinabad from 1929 to 1961. Andrei Volos, a Russian writer born here in 1955 into a family settled in Tajikistan since the 1920s, named the city of his first novel Hurramabad, after a mythical city of joy, shade and running water, and his Hurramabad alludes to Dushanbe. The book, built from linked stories about the Russians of the city when civil war broke out after the Soviet collapse, won the Anti-Booker Prize as a manuscript in 1998 and the State Prize of the Russian Federation; Arch Tait's English translation appeared in 2001. It is the only book thegreatestbooks.org lists as set in Tajikistan (5,676th overall); Tajikistan has no national list, so it is taken as a prize-winning modern classic. The photo shows a tree-lined street in central Dushanbe. The pin is the city",
        "塔吉克斯坦首都，位于希萨尔河谷，1929 至 1961 年叫斯大林纳巴德。俄罗斯作家安德烈·沃洛斯 1955 年生于此地，他家从 20 世纪 20 年代起就定居塔吉克斯坦。他给第一部长篇小说里的城市取名“胡拉马巴德”——传说中一座欢乐、浓荫、流水不断的城——而书中的胡拉马巴德影射的正是杜尚别。这本书由一组相互关联的故事构成，写苏联解体后内战爆发时城里的俄罗斯人，1998 年还是手稿时就获得反布克奖，后来又获得俄罗斯联邦国家奖；阿奇·泰特的英译本 2001 年出版。它是 thegreatestbooks.org 上唯一一本以塔吉克斯坦为背景的书（总榜第 5676）；塔吉克斯坦没有本国名单，所以作为获奖的现代经典破例收入。照片是杜尚别市中心一条林荫街。图钉标在城里" ),
    b.PIL("tj-rudaki", "Rudaki's Mausoleum, Panjrud", "潘吉鲁德的鲁达基陵墓", *C("tj-rudaki"),
        "Tomb of the poet Rudaki on a low hill in Panjrud, a village in the Fann Mountains of Sughd, near Panjakent. Rudaki, born here around 858, was a poet and singer at the court of the Samanids in Bukhara and is generally counted the first great poet of New Persian; Iran calls him the founder of New Persian poetry and Tajikistan the father of Tajik literature. He lost favour in 937 and died, blind and poor, in his home village in 940 or 941. His grave was identified in 1956 by the anthropologist Mikhail Gerasimov, and the brick mausoleum with its blue dome was opened in 1958 and restored in 2008; a small museum and a library of his works stand at the foot of the hill. Tajikistan has no national list, so his poems are taken as a recognised classic. The photo shows the mausoleum. The pin is the tomb",
        "诗人鲁达基的陵墓，在粟特州法恩山区潘吉鲁德村的一座小山上，靠近彭吉肯特。鲁达基约 858 年生于此地，曾是布哈拉萨曼王朝宫廷的诗人和歌手，被普遍视为新波斯语的第一位大诗人：伊朗称他为新波斯语诗歌的奠基人，塔吉克斯坦称他为塔吉克文学之父。937 年他失宠，940 或 941 年在家乡的村子里失明、贫困地死去。1956 年人类学家米哈伊尔·格拉西莫夫确认了他的墓，这座蓝色圆顶的砖砌陵墓 1958 年落成，2008 年重修；山脚下有一座介绍他的小博物馆和一座收藏他作品的图书馆。塔吉克斯坦没有本国名单，所以他的诗作为公认的经典破例收入。照片是这座陵墓。图钉标在陵墓",
        ["rudaki-poems"]),
]

lines = [
    b.S("tj-hurramabad-1", "hurramabad-volos", "tj-dushanbe", "The book as a whole", "全书",
        "Hurramabad, named after a mythical city of joy where there is always plenty of fresh water and shade, is the novel's name for the capital of Tajikistan, where Russians have lived for generations. When the Soviet Union falls apart and civil war breaks out, many of them are reluctant at first to leave; but normal life gradually vanishes, replaced by atrocity and death, the Tajiks no longer accept the Russians and blame them for their troubles, and the city they thought of as home becomes unbearable for \"foreigners\". In a series of linked stories built from street scenes, snatches of talk at the bazaar, the sayings of wise old men and the lives of ordinary Russians and Tajiks, the book follows them as they are driven out, only to find that in Russia, too, they are strangers.",
        "“胡拉马巴德”得名于传说中一座永远有清水和树荫的欢乐之城，是小说给塔吉克斯坦首都起的名字；世世代代都有俄罗斯人住在这里。苏联解体、内战爆发时，他们中许多人起初不愿离开；但正常的生活一点点消失，取而代之的是暴行与死亡，塔吉克人不再接纳俄罗斯人，把自己的苦难归咎于他们，这座他们视为家园的城市对“外人”来说变得无法忍受。这本书由一组相互关联的故事构成，写街头的情景、集市上的只言片语、睿智老人的话和普通俄罗斯人、塔吉克人的人生，跟随这些俄罗斯人被逐出家园，却发现到了俄罗斯，他们同样是外人。",
        ["Hurramabad"], ["胡拉马巴德"], "https://www.buybook.tw/book-F010170854.htm ; https://www.tripfiction.com/books/hurramabad/ ; https://goodreads.com/book/show/29933925.__________ ; https://ayearofreadingtheworld.com/2012/02/17/tajikistan-imagine ; " + W + "Andrei_Volos"),
    b.S("tj-rudaki-1", "rudaki-poems", "tj-rudaki", "The surviving poems", "传世诗作",
        "Rudaki is said to have written more than 180,000 verses, but only a small part of his work has come down to us. The best known of his surviving works is a verse version of the animal fables of Kalila wa Dimna, which he composed when he was already blind, listening as the prose was read aloud to him. Small as it is, this body of verse stands at the beginning of poetry in New Persian, and in Tajikistan its author is honoured as the father of Tajik literature.",
        "据说鲁达基写过十八万多行诗，但流传下来的只是很小一部分。他传世作品中最有名的，是用诗体改写的动物寓言《卡里来和笛木乃》——那时他已经失明，是听人朗读散文原文写成的。这些诗篇虽然不多，却站在新波斯语诗歌的起点上，在塔吉克斯坦，它们的作者被尊为塔吉克文学之父。",
        ["Kalila wa Dimna"], ["卡里来和笛木乃"], W + "Rudaki"),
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

HEAD = "// Tajikistan, hand-written content (tools/content/batches/add_tj1.py, 2026-12-04).\n"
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
