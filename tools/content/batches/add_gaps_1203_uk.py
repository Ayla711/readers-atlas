"""12-03: The Lonely Londoners (Sam Selvon, 1956), found missing while Trinidad and Tobago was chosen (tools/selection/tt.md:
thegreatestbooks 970, Goodreads 14,885, so it qualifies; it is set in London, so it goes into the UK pack). The reader:
a book found missing is added at once. One new place, Notting Hill Gate, between "the Gate" (Notting Hill) and
"the Water" (Bayswater) of the novel, and one scene note. All in our own words; facts from the pages in fact_source.
Usage: python3 -I add_gaps_1203_uk.py <app_dir> <coords.json>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = b.W
SRC = W + "The_Lonely_Londoners"

def ids(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
known = set()
for f in glob.glob(f"{APP}/data/*/books.js"): known |= ids(f)
ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), m.group(3))
b.init(APP, "", "uk", DATE)
c = CO["notting-hill-gate-lonely-londoners"]
book = dict(id="the-lonely-londoners", title="The Lonely Londoners", title_zh="孤独的伦敦人", author="Sam Selvon",
            author_zh=ALL.get("Sam Selvon", "萨姆·塞尔文"), year="1956", orig_lang="en", public_domain=False, source_url=None,
            aliases=["Moses Aloetta", "the Water", "the Gate"])
place = b.ORIG("notting-hill-gate-lonely-londoners", "Notting Hill and Bayswater: 'the Gate' and 'the Water'", "诺丁山与贝斯沃特：“门”和“水”",
    c["lat"], c["lon"], c["st"], c["su"],
    "Two neighbouring districts of west London that the West Indians of Sam Selvon's The Lonely Londoners (1956) call 'the Gate' (Notting Hill) and 'the Water' (Bayswater). In the 1950s Notting Hill was a run-down area of cheap lodgings, where Caribbean newcomers could find rooms more easily but were also open to exploitation by landlords. The pin is Notting Hill Gate, between the two. The photo shows Notting Hill Gate",
    "伦敦西部两个相邻的街区，萨姆·塞尔文《孤独的伦敦人》（1956）里的西印度人管它们叫“门”（诺丁山）和“水”（贝斯沃特）。20 世纪 50 年代的诺丁山破旧，满是廉价出租屋，加勒比新移民在这里比较容易租到房，也容易受房东盘剥。图钉标在两者之间的诺丁山门。照片是诺丁山门大街",
    book_ids=["the-lonely-londoners"], fact_source=SRC)
line = b.S("uk-ll-1", "the-lonely-londoners", "notting-hill-gate-lonely-londoners", "The novel as a whole", "全书",
    "Over about three years, a handful of West Indian 'boys' of the Windrush years scrape by in London: poor jobs or the search for one, landlords who fleece them, love that is often little more than sex. At the centre is Moses Aloetta, a Trinidadian who has been in London more than ten years without getting anywhere and grows more homesick; every Sunday morning the boys crowd into his rented room to swap news and stories.",
    "大约三年间，几个温德拉什一代的西印度“哥们儿”在伦敦勉强过活：干差活或者找活干，被房东宰，爱情常常不过是上床。故事的中心是特立尼达人摩西·阿洛埃塔，他在伦敦待了十多年仍一事无成，越来越想家；每个星期天早上，哥们儿都挤进他租的房间里交换消息、讲故事。",
    ["Moses Aloetta"], ["摩西·阿洛埃塔"], SRC)
assert book["id"] not in known
assert place["id"] not in ids(b.data("places.js")) and line["id"] not in ids(b.data("lines.js"))
M = "12-03: The Lonely Londoners, found missing while Trinidad and Tobago was chosen (tools/content/batches/add_gaps_1203_uk.py)"
b.append(b.data("books.js"), [book], M)
b.append(b.data("places.js"), [place], M)
b.append(b.data("lines.js"), [line], M)
print("uk: 1 book, 1 place, 1 line")
