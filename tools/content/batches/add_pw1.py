"""12-05: Palau (tools/selection/pw.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so E. B. Sledge's With the Old Breed is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Peleliu: the airfield the Marines landed to take (memoir).
The map (data/pw/geo.js) is Natural Earth admin-1: sixteen states (the map is framed on the main islands from Babeldaob to Peleliu).
Usage: python3 -I tools/content/batches/add_pw1.py <app_dir> tools/content/batches/coords/add_pw1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "pw", DATE)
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
    BK("with-the-old-breed", "With the Old Breed", "与老兵同在", None, "E. B. Sledge", "尤金·斯莱奇", "1981", "en", False, ["With the Old Breed: At Peleliu and Okinawa"]),
]
OLD = []

places = [
    b.ORIG("pw-peleliu", "Peleliu", "佩莱利乌", *C("pw-peleliu"),
        "Island in the south of the Palau archipelago. On 15 September 1944 the 1st Marine Division landed here to take the Japanese airfield, expecting a few days' fighting; the island was declared secure only on 27 November, after the Marines had fought for weeks through the caves and limestone ridges of the Umurbrogol, which they called Bloody Nose Ridge, and the division had lost more than a third of its men. Eugene Sledge, a mortarman in K Company, 3rd Battalion, 5th Marines, landed on the first day; his memoir With the Old Breed (1981) became one of the best-known accounts of the war in the Pacific and was drawn on for the television series The Pacific (2010). Palau has no national list that can be used, so it is taken as a recognised classic. The photo shows Orange Beach, where the Marines landed. The pin is the airfield",
        "帕劳群岛南部的岛屿。1944 年 9 月 15 日，美国海军陆战队第一师在这里登陆，要夺取日军机场，原以为几天就能打完；结果陆战队员在乌穆尔布罗戈尔山的洞穴和石灰岩山脊间苦战数周——他们管那里叫“血鼻岭”——全师伤亡超过三分之一，直到 11 月 27 日岛上才宣告肃清。第五陆战团三营 K 连的迫击炮手尤金·斯莱奇在登陆首日上岛；他的回忆录《与老兵同在》（1981）成了太平洋战争最著名的亲历记述之一，2010 年的电视剧《血战太平洋》也取材于它。帕劳没有可用的本国名单，所以作为公认的经典破例收入。照片是陆战队登陆的橙色海滩。图钉标在机场"),
]

lines = [
    b.S("pw-old-breed-1", "with-the-old-breed", "pw-peleliu", "Part One: Peleliu", "第一部：佩莱利乌",
        "Sledge describes his training as a young recruit from Alabama, the voyage to Palau and the landing under fire on the beach beside the airfield, then the long weeks of fighting in heat and thirst through the coral ridges, where the Japanese held hundreds of caves. He writes plainly of fear, exhaustion and the deaths of his friends, and of the cruelty the battle bred on both sides. Sent back to rest with the division, he fought again on Okinawa in 1945, which forms the second part of the book.",
        "斯莱奇写自己这个阿拉巴马来的年轻新兵如何受训，如何渡海到帕劳，如何在机场旁的海滩上冒着炮火登陆，然后是在炎热和干渴中穿过珊瑚山脊的漫长数周苦战——日军守着那里的几百个洞穴。他平实地写恐惧、疲惫和朋友们的死，也写这场战斗在双方身上催生的残忍。他随全师撤下休整，1945 年又在冲绳作战，那是本书的第二部。",
        ["coral ridges"], ["珊瑚山脊"], W + "With_the_Old_Breed ; " + W + "Battle_of_Peleliu ; " + W + "Eugene_Sledge"),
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

HEAD = "// Palau, hand-written content (tools/content/batches/add_pw1.py, 2026-12-05).\n"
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
