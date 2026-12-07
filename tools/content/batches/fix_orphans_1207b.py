"""12-07, second part of fix_orphans_1207.py. The user's choices (12-07):
- The Sea, the Sea (Iris Murdoch, 1978): Shruff End and its northern coast are imaginary and no source names a model,
  so the book goes on Murdoch's own house: 30 Charlbury Road, Oxford, where she lived from 1989 until her death and
  which has an Oxfordshire blue plaque (en.wikipedia Iris_Murdoch). Coordinates: OpenStreetMap way 230057840 and the
  Commons photo's object location agree.
- What Has No Name (Piedad Bonnett, 2013): a new place in Bogotá. None of the reviews we read names a Colombian place in
  the memoir, so the pin is the Universidad de los Andes, where Bonnett taught from 1981 (en/es.wikipedia Piedad_Bonnett);
  the note says so. Daniel's death in New York, 14 May 2011, at 28: Semana 2013 review, El Tiempo.
- the-shipyard: a duplicate of el-astillero (same book, already on Colonia del Sacramento with a scene note), left with
  no place when South America round 2 was imported; removed from data/sa/books.js and packs/sa/books.json.
Photos are attached afterwards with tools/content/photos/attach_photos.py.
Usage: python3 -I fix_orphans_1207b.py <app_dir>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP = sys.argv[1]
W = b.W
def ids(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
M = "12-07: books that were on no place, found by the coverage audit (tools/content/batches/fix_orphans_1207b.py)"

# ---- UK: Murdoch's house
b.init(APP, "", "uk", "2026-12-07")
SRC_IM = W + "Iris_Murdoch ; " + W + "The_Sea,_the_Sea"
uk_place = b.PIL("uk-murdoch-charlbury-road", "Iris Murdoch's house, 30 Charlbury Road, Oxford", "艾丽丝·默多克故居（牛津查尔伯里路 30 号）",
    51.77199, -1.25922, "30 Charlbury Road, North Oxford", "OpenStreetMap way 230057840; Commons file 8084214, object location",
    "The North Oxford house where Iris Murdoch lived with her husband John Bayley from 1989 until her death in 1999; it carries an Oxfordshire blue plaque. Murdoch taught philosophy at St Anne's College, Oxford, from 1948 to 1963. The Sea, the Sea (1978), her Booker Prize novel, is set in an imaginary house on an unnamed stretch of coast, so the book is hung here. The photo shows the house with its plaque",
    "牛津北区的这座房子，是艾丽丝·默多克 1989 年起和丈夫约翰·贝利同住、直到 1999 年去世的家，墙上有牛津郡蓝牌。默多克 1948 至 1963 年在牛津圣安妮学院教哲学。她获布克奖的《大海啊，大海》（1978）写的是一座虚构的海边房子，海岸也没有名字，所以挂在这里。照片是这座房子和墙上的蓝牌",
    ["sea-the-sea"], fact_source=W + "Iris_Murdoch")
uk_line = b.S("uk-sts-1", "sea-the-sea", "uk-murdoch-charlbury-road", "The novel as a whole", "全书",
    "Charles Arrowby, a celebrated London theatre director, retires to Shruff End, a lonely house by the sea, to write a memoir and live simply. In the nearby village he finds Hartley, his first love, now elderly and long married, and becomes obsessed with winning her back, while the people of his past arrive one after another. The novel won the Booker Prize in 1978. Shruff End and its coast are imaginary; the pin is Murdoch's own house in Oxford.",
    "伦敦著名戏剧导演查尔斯·阿罗比退休后搬进海边一座孤零零的房子“什拉夫角”，想写回忆录、过简朴日子。他在附近村子里遇到了初恋哈特利，她已年老，早已嫁人，他却执意要把她夺回来；过去生活里的人也一个个找上门来。这部小说获 1978 年布克奖。什拉夫角和那段海岸都是虚构的，图钉标在默多克自己在牛津的家。",
    ["Shruff End"], ["什拉夫角"], SRC_IM)
assert uk_place["id"] not in ids(b.data("places.js")) and uk_line["id"] not in ids(b.data("lines.js"))
assert "sea-the-sea" in ids(b.data("books.js"))
b.append(b.data("places.js"), [uk_place], M)
b.append(b.data("lines.js"), [uk_line], M)

# ---- Colombia: Universidad de los Andes, Bogotá
b.init(APP, "", "co", "2026-12-07")
SRC_PB = ("https://es.wikipedia.org/wiki/Piedad_Bonnett ; https://www.semana.com/cultura/articulo/vivir-un-duelo/336873-3 ; "
          "https://www.eltiempo.com/lecturas-dominicales/escritora-colombiana-piedad-bonnett-352572")
co_place = b.PIL("co-uniandes", "Universidad de los Andes, Bogotá", "安第斯大学（波哥大）",
    4.601613, -74.065173, "Universidad de los Andes, Bogotá", W + "University_of_the_Andes_(Colombia)",
    "The private university at the foot of the Monserrate hills in central Bogotá, where the poet and novelist Piedad Bonnett (born in Amalfi, Antioquia, 1951) taught in the Faculty of Arts and Humanities from 1981. Her memoir What Has No Name (2013), about her son Daniel, is hung here. The photo shows the campus from above",
    "波哥大市中心蒙塞拉特山脚下的私立大学。诗人、小说家皮耶达·博内特（1951 年生于安蒂奥基亚省阿马尔菲）从 1981 年起在这里的艺术与人文学院任教。她写儿子丹尼尔的回忆录《没有名字的东西》（2013）挂在这里。照片是从高处看校园",
    ["lo-que-no-tiene-nombre"], fact_source="https://es.wikipedia.org/wiki/Piedad_Bonnett")
co_line = b.S("co-lqntn-1", "lo-que-no-tiene-nombre", "co-uniandes", "The book as a whole", "全书",
    "Piedad Bonnett's account of her son Daniel Segura Bonnett, a young artist who lived for years with mental illness and took his own life in New York, where he was studying art, on 14 May 2011, at 28. Written in the two years after, the book goes back over his life and his illness and asks what can be said about such a death. It is non-fiction; the pin is the university in Bogotá where Bonnett taught.",
    "皮耶达·博内特写儿子丹尼尔·塞古拉·博内特的书。丹尼尔是一位年轻的画家，多年受精神疾病折磨，2011 年 5 月 14 日在他学艺术的纽约结束了自己的生命，年仅 28 岁。此后两年里写成的这本书，回顾他的一生和病，追问这样的死能被怎样说出。这是一部非虚构作品，图钉标在博内特任教的波哥大大学。",
    ["New York"], ["纽约"], SRC_PB)
assert co_place["id"] not in ids(b.data("places.js")) and co_line["id"] not in ids(b.data("lines.js"))
b.append(b.data("places.js"), [co_place], M)
b.append(b.data("lines.js"), [co_line], M)

# ---- remove the duplicate the-shipyard (el-astillero stays)
sa = f"{APP}/data/sa/books.js"
s = open(sa, encoding="utf-8").read()
assert 'id: "el-astillero"' in s
s2, n = re.subn(r'\n  \{ id: "the-shipyard",[^\n]*\},?(?=\n)', "", s)
assert n == 1
open(sa, "w", encoding="utf-8").write(s2)
pk = f"{APP}/packs/sa/books.json"
d = json.load(open(pk, encoding="utf-8"))
d2 = [x for x in d if x["id"] != "the-shipyard"]
assert len(d2) == len(d) - 1   # el-astillero itself was added straight to data/sa by add_uy_v2_1127.py, not through the pack
open(pk, "w", encoding="utf-8").write(json.dumps(d2, ensure_ascii=False, indent=2) + "\n")
print("uk: 1 place, 1 note; co: 1 place, 1 note; sa: the-shipyard removed")
