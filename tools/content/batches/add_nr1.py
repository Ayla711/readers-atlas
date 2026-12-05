"""12-05: Nauru (tools/selection/nr.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable national list was found, so E. Lily Yu's On Fragile Waves is taken as
recognised classics or, where the country has very few books, under the 12-04 allowance. Places, with the reason for each:
- Nauru Regional Processing Centre: the detention camp of the novel's middle part (in the book).
Mark Isaacs's The Undesirables and Nauru Burning are reportage, which the atlas does not take.
The map (data/nr/geo.js) is Natural Earth admin-1: fourteen districts.
Usage: python3 -I tools/content/batches/add_nr1.py <app_dir> tools/content/batches/coords/add_nr1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "nr", DATE)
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
    BK("on-fragile-waves", "On Fragile Waves", "脆弱的波浪上", None, "E. Lily Yu", "余丽莉", "2021", "en", False),
]
OLD = []

places = [
    b.ORIG("nr-rpc", "Nauru Regional Processing Centre", "瑙鲁地区处理中心", *C("nr-rpc"),
        "Australian offshore immigration detention facility on Nauru, in the island's mined-out interior, first opened in 2001 under the policy known as the Pacific Solution and in use again from 2012. Asylum seekers who tried to reach Australia by boat were held here, some for years. The American writer E. Lily Yu set the middle of her first novel, On Fragile Waves (2021), in the camp; the novel won the Washington State Book Award for fiction. Nauru has no national list that can be used, so it is taken under the rule for countries with few books. The photo shows the whole island of Nauru from the air. The pin is the centre",
        "澳大利亚设在瑙鲁的离岸移民拘留设施，位于岛上被采空的内陆，2001 年根据所谓“太平洋方案”首次启用，2012 年起再度使用。试图乘船前往澳大利亚的寻求庇护者被关在这里，有的一关就是好几年。美国作家余丽莉把第一部小说《脆弱的波浪上》（2021）的中段放在这座营地里；这部小说获得华盛顿州图书奖小说奖。瑙鲁没有可用的本国名单，按“书少的国家”的办法破例收入。照片是从空中看到的瑙鲁全岛。图钉标在处理中心"),
]

lines = [
    b.S("nr-fragile-1", "on-fragile-waves", "nr-rpc", "The novel as a whole", "全书",
        "Firuzeh and her younger brother Nour leave Kabul with their parents, who tell them fairy tales to ease the road through Pakistan and Indonesia and the crossing in an overloaded boat. Instead of Australia they are taken to Nauru, to a camp of canvas tents, where the waiting is harder than the journey. Even when the family at last reaches Melbourne, it does not know whether it will be allowed to stay. The story is told in spare, lyrical prose with touches of the fabulous, and Firuzeh holds on by telling stories to herself and to her brother.",
        "菲鲁泽和弟弟努尔跟着父母离开喀布尔；一路经过巴基斯坦和印度尼西亚，再挤上一条超载的船渡海，父母给他们讲童话故事，好让路途不那么难熬。他们没有到达澳大利亚，而是被送到瑙鲁，住进一片帆布帐篷的营地，在那里的等待比旅途更难熬。即便一家人最后到了墨尔本，也不知道能不能留下来。小说的文字简净而有诗意，带着一点奇幻色彩；菲鲁泽靠给自己和弟弟讲故事撑下去。",
        ["Nauru"], ["瑙鲁"], W + "E._Lily_Yu ; " + W + "Nauru_Regional_Processing_Centre ; https://libraryjournal.com/review/on-fragile-waves ; https://www.washingtonindependentreviewofbooks.com/bookreview/on-fragile-waves ; https://www.librarything.com/work/24905540 ; https://www.cascadiadaily.com/2022/nov/12/review-on-fragile-waves-by-e-lily-yu/"),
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

HEAD = "// Nauru, hand-written content (tools/content/batches/add_nr1.py, 2026-12-05).\n"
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
