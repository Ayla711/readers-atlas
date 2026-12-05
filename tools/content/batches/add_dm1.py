"""12-05: Dominica (tools/selection/dm.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Jean Rhys's Wide Sargasso Sea is taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Massacre: the village where the honeymoon couple arrive on the way to Granbois (in the book).
- Roseau: Jean Rhys's birthplace (pilgrimage).
The map (data/dm/geo.js) is Natural Earth admin-1: ten parishes.
Usage: python3 -I tools/content/batches/add_dm1.py <app_dir> tools/content/batches/coords/add_dm1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "dm", DATE)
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


books = []
OLD = ["wide-sargasso-sea"]

places = [
    b.ORIG("dm-massacre", "Massacre", "马萨克", *C("dm-massacre"),
        "Village on the west coast of Dominica, in Saint Paul parish, at the mouth of the Massacre River, a few kilometres north of Roseau. The French named it after a massacre of the Kalinago, the island's Indigenous people, carried out by the English. In Jean Rhys's Wide Sargasso Sea (1966) Antoinette and her new husband stop here on the way to their honeymoon at Granbois, an estate up in the hills that had belonged to her mother's family. The novel's honeymoon house drew on a mountain house of Rhys's own family in Dominica. The photo shows the main road at Canefield, the village just south of Massacre. The pin is the village",
        "多米尼克西海岸的村子，属圣保罗堂区，在马萨克河入海口，离罗索往北几公里。法国人用英国人对岛上原住民卡利纳戈人的一场屠杀给它命名。在琼·里斯的《藻海无边》（1966）里，安托瓦妮特和新婚丈夫在去格兰布瓦度蜜月的路上在这里歇脚——格兰布瓦是山里的一处庄园，原属她母亲的家族。小说里的蜜月宅子，取材于里斯自家在多米尼克山中的一座房子。照片是马萨克南边紧邻的村子坎菲尔德的大路。图钉标在村里"),
    b.PIL("dm-roseau", "Roseau: Jean Rhys's birthplace", "罗索：琼·里斯的出生地", *C("dm-roseau"),
        "Capital of Dominica, on the southwest coast at the mouth of the Roseau River. Jean Rhys was born here in 1890 as Ella Gwendolyn Rees Williams, the daughter of a Welsh doctor and a Creole mother, and left for England at sixteen. Decades later, after years in obscurity, she returned to the island of her childhood in Wide Sargasso Sea (1966), her answer to Charlotte Brontë's Jane Eyre, which won the W. H. Smith Literary Award. The photo shows the Roseau River in the town. The pin is the city",
        "多米尼克首都，位于西南岸罗索河的入海口。琼·里斯 1890 年生在这里，原名埃拉·格温多琳·里斯·威廉斯，父亲是威尔士医生，母亲是克里奥尔人；她十六岁去了英国。几十年后，在默默无闻多年之后，她在《藻海无边》（1966）中回到了童年的岛屿——这部小说是她对夏洛蒂·勃朗特《简·爱》的回应，获得了 W. H. 史密斯文学奖。照片是流经城里的罗索河。图钉标在城里",
        ["wide-sargasso-sea"]),
]

lines = [
    b.S("dm-sargasso-1", "wide-sargasso-sea", "dm-massacre", "Part Two", "第二部",
        "The second part of the novel is told mostly by Antoinette's husband, an Englishman who is never named but whom readers of Jane Eyre recognise as Rochester. Just married in Jamaica, the couple arrive in the rain at a village called Massacre and ride up into the hills to Granbois. He is ill at ease with the island's beauty and with his wife, whom he hardly knows; a letter from a man calling himself Daniel Cosway, claiming to be her half-brother, poisons him with stories of madness in her family. Antoinette turns to her old nurse Christophine for an obeah love potion, and the marriage breaks down; he renames her Bertha and resolves to take her to England.",
        "小说第二部大部分由安托瓦妮特的丈夫讲述——一个从未被点名的英国人，读过《简·爱》的人认得出他就是罗切斯特。两人刚在牙买加成婚，冒雨来到一个叫马萨克的村子，再骑马上山去格兰布瓦。岛上的美让他不安，对这个几乎不认识的妻子他也不自在；一个自称丹尼尔·科斯韦、说是她同父异母哥哥的人写来一封信，用她家族里有疯病的说法毒害了他。安托瓦妮特去找她的老奶妈克里斯托芬，讨一剂奥比巫术的爱情药，婚姻就此破裂；他把她改名为伯莎，决意把她带回英国。",
        ["Massacre", "Granbois"], ["马萨克", "格兰布瓦"], W + "Wide_Sargasso_Sea ; " + W + "Massacre,_Dominica ; https://www.litcharts.com/lit/wide-sargasso-sea/part-2 ; https://www.sparknotes.com/lit/sargasso/section5/ ; https://journalhosting.ucalgary.ca/index.php/ariel/article/view/32208/26268"),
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

HEAD = "// Dominica, hand-written content (tools/content/batches/add_dm1.py, 2026-12-05).\n"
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
