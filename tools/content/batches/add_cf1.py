"""12-05: Central African Republic (tools/selection/cf.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so René Maran's Batouala and Étienne Goyémidé's Le Silence de la forêt are taken as
recognised classics (the 12-02 rule). Places, with the reason for each:
- Grimari: the Banda village of Batouala (in the book).
- Bangui: where Gonaba is school inspector before leaving for the forest (in the book).
The map (data/cf/geo.js) is Natural Earth admin-1: sixteen prefectures and the commune of Bangui.
Usage: python3 -I tools/content/batches/add_cf1.py <app_dir> tools/content/batches/coords/add_cf1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "cf", DATE)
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
    BK("batouala", "Batouala", "巴杜亚拉", "Batouala", "René Maran", "勒内·马朗", "1921", "fr", False),
    BK("le-silence-de-la-foret", "The Silence of the Forest", "森林的寂静", "Le Silence de la forêt", "Étienne Goyémidé", "艾蒂安·戈耶米德", "1984", "fr", False),
]
OLD = []

places = [
    b.ORIG("cf-grimari", "Grimari", "格里马里", *C("cf-grimari"),
        "Town in the Ouaka prefecture, about 220 km from Bangui, in a country of hills, grassland and forest. René Maran, a poet from French Guiana who worked as a colonial official in Ubangi-Shari, set Batouala (1921) in a Banda village at Grimari, with every scene within thirty miles of it. It won the Prix Goncourt, making Maran the first black writer to receive it; its preface attacked the abuses of French colonial rule, and in 1928 the book was banned in the colonies. The Central African Republic has no national list that can be used, so it is taken as a recognised classic. An old photograph shows the cotton station at Grimari. The pin is the town",
        "瓦卡省的一座小城，离班吉约 220 公里，四周是丘陵、草地和森林。来自法属圭亚那、曾在乌班吉沙立当殖民官员的诗人勒内·马朗，把《巴杜亚拉》（1921）放在格里马里的一个班达人村子，书中每一幕都发生在离村子三十英里以内。这部小说获龚古尔奖，马朗由此成为第一位获此奖的黑人作家；它的序言抨击法国殖民统治的种种劣迹，1928 年这本书在各殖民地遭禁。中非没有可用的本国名单，所以作为公认的经典破例收入。老照片上是格里马里的棉花站。图钉标在城里"),
    b.ORIG("cf-bangui", "Bangui", "班吉", *C("cf-bangui"),
        "Capital of the Central African Republic, on the Ubangi river. Étienne Goyémidé (1942–1997), born in Ippy, headed the teachers' training school in Bangui and later the national theatre troupe. His novel Le Silence de la forêt (1984) begins with a school inspector in Bangui who leaves everything behind for the forest; in 2003 it became a film, the first feature shot in the country, shown in the Directors' Fortnight at Cannes. The Central African Republic has no national list that can be used, so it is taken as a recognised classic. The photo shows the centre of Bangui from above. The pin is the city",
        "中非共和国首都，在乌班吉河畔。生于伊皮的艾蒂安·戈耶米德（1942–1997）曾任班吉师范学校校长，后来又领导国家剧团。他的小说《森林的寂静》（1984）从班吉的一位督学写起，他抛下一切走进了森林；2003 年小说被拍成电影，这是第一部在中非拍摄的故事片，入选戛纳导演双周。中非没有可用的本国名单，所以作为公认的经典破例收入。照片是从高处看到的班吉市中心。图钉标在城里"),
]

lines = [
    b.S("cf-batouala-1", "batouala", "cf-grimari", "The novel as a whole", "全书",
        "Over a few days in the life of Batouala, a Banda chief in a village near Grimari, the novel follows his jealous struggle with Bissibingui, a young man who has won the affection of eight of his nine wives and is courting the ninth, his favourite, Yassiguindja. Around this rivalry it sketches the life of the Banda, their food, feasts and hunts, lived in a cycle with nature, and the poverty brought by the French, who force them to work on railways and rubber plantations so that they have no time for their crops. In the end Batouala dies after an attack by a panther.",
        "小说写格里马里附近一个村子里的班达人酋长巴杜亚拉生活中的几天：年轻人比西宾吉已经赢得他九个妻子中八个的好感，又在追求第九个、他最宠爱的亚西金贾，巴杜亚拉妒火中烧，与他明争暗斗。围绕这场争斗，小说描绘了班达人随自然循环的生活——饮食、节庆和狩猎——也写出法国人带来的贫困：他们强迫班达人去修铁路、割橡胶，让他们无暇照料庄稼。最后，巴杜亚拉被一头豹子袭击后死去。",
        ["Grimari"], ["格里马里"], W + "Batouala_(novel)"),
    b.S("cf-silence-foret-1", "le-silence-de-la-foret", "cf-bangui", "The novel as a whole", "全书",
        "Gonaba, back from his studies in France and appointed inspector of schools in Bangui, suddenly decides to drop everything and go to live in the heart of the equatorial forest among the Babinga Pygmies. The novel follows this civil servant as he gives up his position and his comforts to share their life in the forest.",
        "在法国念完书回来、被任命为班吉督学的戈纳巴，突然决定抛下一切，到赤道森林深处去和巴宾加俾格米人一起生活。小说讲述这位公务员如何放弃职位和安逸，与他们一起过森林里的生活。",
        ["Bangui"], ["班吉"], W + "%C3%89tienne_Goy%C3%A9mid%C3%A9 ; " + W + "Le_silence_de_la_for%C3%AAt ; https://africultures.com/?p=13705"),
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

HEAD = "// Central African Republic, hand-written content (tools/content/batches/add_cf1.py, 2026-12-05).\n"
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
