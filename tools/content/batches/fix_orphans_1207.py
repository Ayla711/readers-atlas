"""12-07: books that were in data/*/books.js but on no place and in no excerpt, so no map or book page reached them
(found by the coverage audit, docs/coverage-audit-1207.md). This batch hangs two UK books on places already in the
app, each with one scene note in our own words (both in copyright, so no quotation); facts from the pages in fact_source.
- The Sense of an Ending (Julian Barnes, 2011): Tony Webster studies history at Bristol University, where he and his
  friends stay up to watch the Severn Bore. Pinned on the existing Bristol harbour place, the city's heart; the
  university is not a place in the app yet.
- The Satanic Verses (Salman Rushdie, 1988): the London half of the novel. Pinned on the existing London place.
Usage: python3 -I fix_orphans_1207.py <app_dir>"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP = sys.argv[1]
b.init(APP, "", "uk", "2026-12-07")
W = b.W

def ids(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))

lines = [
    b.S("uk-soe-1", "sense-of-an-ending", "bristol-harbour", "Part One: Tony's student years at Bristol", "第一部：托尼在布里斯托尔的大学时光",
        "Tony Webster, retired and living alone, looks back on the 1960s: his clever school friend Adrian went to Cambridge, Tony to Bristol University to read history. At Bristol he goes out with Veronica, and one night he and his friends stay up to watch the Severn Bore, the tidal wave that pushes the river backwards upstream. Decades later a small bequest from Veronica's mother and a diary he is not allowed to read make him doubt the story he has told himself. The novel won the 2011 Booker Prize. The pin is Bristol's harbour, at the heart of the city where Tony studied.",
        "退休独居的托尼·韦伯斯特回想 20 世纪 60 年代：聪明的中学好友艾德里安去了剑桥，托尼去布里斯托尔大学读历史。在布里斯托尔，他和维罗妮卡交往；有一夜他和朋友们熬夜去看塞文河涌潮，潮水把河水往上游倒推回去。几十年后，维罗妮卡的母亲留给他一小笔遗赠和一本不许他读的日记，让他怀疑起自己讲了一辈子的那个故事。这部小说获 2011 年布克奖。图钉标在托尼读书的布里斯托尔城中心的港口。",
        ["Bristol University", "Severn Bore"], ["布里斯托尔大学", "塞文河涌潮"],
        W + "The_Sense_of_an_Ending ; https://www.litcharts.com/lit/the-sense-of-an-ending/summary"),
    b.S("uk-sv-1", "satanic-verses", "london", "The London chapters", "伦敦各章",
        "A hijacked jet explodes over the English Channel, and two Indian actors fall from it and survive: Gibreel Farishta, a Bombay film star, and Saladin Chamcha, a voice actor who has made himself an Englishman. Gibreel begins to turn into an angel and Saladin into a goat-legged devil. The novel follows them into London, a city of migrants that Rushdie set against Bombay, and between its London chapters come Gibreel's dreams of a prophet in the desert city of Jahilia. The book was banned in many countries, and in 1989 Ayatollah Khomeini issued a fatwa calling for Rushdie's death.",
        "一架被劫持的客机在英吉利海峡上空爆炸，两个印度演员从空中坠落却活了下来：孟买电影明星吉布列尔·法里什塔，和把自己活成英国人的配音演员萨拉丁·查姆查。吉布列尔渐渐变成天使，萨拉丁长出山羊腿，成了魔鬼。小说跟着他们进入伦敦，这座移民之城和孟买互为对照；伦敦各章之间，穿插着吉布列尔梦见的沙漠城市贾希利亚和那里的先知。此书在许多国家被禁，1989 年霍梅尼发布追杀拉什迪的教令。",
        ["English Channel"], ["英吉利海峡"],
        W + "The_Satanic_Verses"),
]

have_lines = ids(b.data("lines.js"))
have_places = ids(b.data("places.js"))
have_books = ids(b.data("books.js"))
for l in lines:
    assert l["id"] not in have_lines, l["id"]
    assert l["place_ids"][0] in have_places, l["place_ids"]
    assert l["book_id"] in have_books, l["book_id"]
M = "12-07: two UK books that were on no place, found by the coverage audit (tools/content/batches/fix_orphans_1207.py)"
b.append(b.data("lines.js"), lines, M)
print("uk: 2 scene notes on existing places")
