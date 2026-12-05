"""12-05: Seychelles (tools/selection/sc.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so Ian Fleming's For Your Eyes Only is taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- Mahé: where Bond is waiting when 'The Hildebrand Rarity' opens (in the book).
Antoine Abel's Coco sec (1977) is not added: no specific place in it could be verified.
The map (data/sc/geo.js) is Natural Earth admin-1: four island groups, built from the 26 units of Natural Earth admin-1: Mahé, Praslin, La Digue and the Inner Islands, and the Outer Islands (the map is framed on the inner islands).
Usage: python3 -I tools/content/batches/add_sc1.py <app_dir> tools/content/batches/coords/add_sc1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sc", DATE)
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
    BK("for-your-eyes-only", "For Your Eyes Only", "最高机密", None, "Ian Fleming", "伊恩·弗莱明", "1960", "en", False, ["The Hildebrand Rarity"]),
]
OLD = []

places = [
    b.ORIG("sc-mahe", "Mahé", "马埃岛", *C("sc-mahe"),
        "Largest island of the Seychelles, a granite island ringed by coral reefs, with the capital, Victoria, on its northeast coast. In April 1958 Ian Fleming flew out to the Seychelles to report on a treasure hunt for The Sunday Times and stayed at the Northolme hotel above Beau Vallon Bay, on the northwest coast of Mahé. The hunt disappointed him, but he used the islands in 'The Hildebrand Rarity', the last of the five James Bond stories collected in For Your Eyes Only (1960), which opens with Bond on Mahé. The Seychelles have no national list that can be used, so it is taken as a recognised classic. The photo shows the beach at Beau Vallon, where Fleming stayed. The pin is Victoria",
        "塞舌尔最大的岛，一座被珊瑚礁环绕的花岗岩岛，首都维多利亚在岛的东北岸。1958 年 4 月，伊恩·弗莱明为《星期日泰晤士报》飞到塞舌尔报道一次寻宝行动，住在马埃岛西北岸博瓦隆湾上方的诺索姆旅馆。寻宝让他失望，但他把这些岛屿写进了《希尔德布兰德珍鱼》——《最高机密》（1960）所收五篇詹姆斯·邦德短篇中的最后一篇，开篇时邦德就在马埃岛。塞舌尔没有可用的本国名单，所以作为公认的经典破例收入。照片是弗莱明住过的博瓦隆的海滩。图钉标在维多利亚"),
]

lines = [
    b.S("sc-hildebrand-1", "for-your-eyes-only", "sc-mahe", "The Hildebrand Rarity", "《希尔德布兰德珍鱼》",
        "Bond is on an assignment in the Seychelles, with time on his hands, passing the days snorkelling off Mahé. Through his local friend Fidele Barbey he meets Milton Krest, a loud American millionaire who is collecting specimens and wants help finding a rare fish, the Hildebrand Rarity. Bond, Barbey, Krest and Krest's English wife Elizabeth sail on his yacht, the Wavekrest, to a small island; Krest bullies everyone on board, beats his wife, and takes the fish by poisoning the water around the reef. That night Bond finds Krest dead, the fish stuffed in his mouth. He puts the body overboard to look like an accident, never sure which of the other two did it.",
        "邦德在塞舌尔执行任务，闲来无事，每天在马埃岛外浮潜打发时间。经当地朋友菲代尔·巴尔贝介绍，他认识了米尔顿·克雷斯特——一个粗声大气的美国百万富翁，正在搜集标本，想找人帮他找一种罕见的鱼：希尔德布兰德珍鱼。邦德、巴尔贝、克雷斯特和他的英国妻子伊丽莎白乘他的游艇“波峰号”驶向一座小岛；克雷斯特欺凌船上所有人，殴打妻子，还往礁石周围的水里下毒，把那条鱼弄到手。当晚，邦德发现克雷斯特死了，嘴里塞着那条鱼。他把尸体推下海，布置成意外，却始终不确定是另外两人中的哪一个下的手。",
        ["Seychelles"], ["塞舌尔"], W + "For_Your_Eyes_Only_(short_story_collection) ; https://www.mi6-hq.com/sections/articles/literary_007world_misc ; https://warhistoryonline.com/featured/ian-flemming-seychelles.html ; https://kreolmagazine.com/?p=2101 ; https://pressandjournal.co.uk/fp/lifestyle/travel/729844/mission-accomplished-seychelles"),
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

HEAD = "// Seychelles, hand-written content (tools/content/batches/add_sc1.py, 2026-12-05).\n"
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
