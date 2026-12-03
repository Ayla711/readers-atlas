"""12-03: Tanzania (tools/selection/tz.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and said on 12-03 that fewer is fine where few qualify). No national list of
Tanzanian books was found. Under the rules only Gurnah's Paradise qualifies (Goodreads, and the Nobel Prize counted on his
best-known book). As the reader decided on 12-02, recognised classics are taken as exceptions: Hemingway's The Snows of
Kilimanjaro and Shaaban Robert's Utenzi wa Vita vya Uhuru (on Africa's 100 Best Books of the 20th Century). All given as
scene notes. Places, with the reason for each:
- Moshi (prototype): the unnamed town under the snow-capped mountain in Paradise.
- Stone Town, Zanzibar (pilgrimage): Gurnah's island.  - Mount Kilimanjaro: The Snows of Kilimanjaro.
- Tanga (pilgrimage): Shaaban Robert's home.
The map (data/tz/geo.js) is Natural Earth admin-1 (30 regions, before Songwe was split from Mbeya in 2016), which matches
Tanzania's outline in the China view.
Usage: python3 -I tools/content/batches/add_tz1.py <app_dir> tools/content/batches/coords/add_tz1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "tz", DATE)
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
    BK("paradise-gurnah", "Paradise", "天堂", None, "Abdulrazak Gurnah", "阿卜杜勒拉扎克·古尔纳", "1994", "en", False, ["Yusuf", "Aziz", "Peponi"]),
    BK("the-snows-of-kilimanjaro", "The Snows of Kilimanjaro", "乞力马扎罗的雪", None, "Ernest Hemingway", "欧内斯特·海明威", "1936", "en", False, ["Harry", "Snows of Kilimanjaro"]),
    BK("utenzi-wa-vita-vya-uhuru", "Utenzi wa Vita vya Uhuru", "自由之战长诗", None, "Shaaban Robert", "夏班·罗伯特", "1967", "sw", False, ["Poem of the War of Freedom", "Shaaban bin Robert"]),
]
OLD = []

places = [
    b.PROTO("tz-moshi", "Moshi, under Kilimanjaro (Paradise)", "乞力马扎罗山下的莫希（《天堂》山城的原型）", *C("tz-moshi"),
        "Town at the southern foot of Mount Kilimanjaro. In Abdulrazak Gurnah's Paradise (1994), shortlisted for the Booker Prize, the boy Yusuf, handed over to the merchant Aziz to pay his father's debt, sets out with Aziz's trading caravan from the town by the sea, and the first place they reach is a small town under a huge snow-capped mountain. Gurnah leaves both towns unnamed, but Kilimanjaro is named in the novel, and readers have worked out the route as Tanga to Moshi; a reviewer who grew up in Moshi wrote that Paradise was the first novel in which they had seen the town. Gurnah won the Nobel Prize in Literature in 2021. The photo shows a street in Moshi with Kilimanjaro behind it. The pin is the town",
        "乞力马扎罗山南麓的小城。阿卜杜勒拉扎克·古尔纳的《天堂》（1994）入围布克奖：少年优素福被父亲拿去抵债，交给商人阿齐兹，跟着他的商队从“海边的小城”出发，到的第一站是“一座雪山下的小城”。两座城古尔纳都没写名字，但书里点了乞力马扎罗山的名，读者按地图推出这条路是从坦噶到莫希；一位在莫希长大的评论者说，读《天堂》是她第一次在小说里看见自己的家乡。古尔纳 2021 年获诺贝尔文学奖。照片是莫希的街道，背后就是乞力马扎罗山。图钉标在城里"),
    b.PIL("tz-stone-town", "Stone Town, Zanzibar: Abdulrazak Gurnah's island", "桑给巴尔石头城：古尔纳的岛", *C("tz-stone-town"),
        "The old town of Zanzibar City, on the island of Unguja. Abdulrazak Gurnah was born in the Sultanate of Zanzibar in 1948 and left the island at eighteen, after the revolution of 1964, arriving in England as a refugee in 1968. Much of his fiction is set on the East African coast, and many of his characters were born in Zanzibar; he won the Nobel Prize in Literature in 2021. Wikipedia says only that he was born in Zanzibar, so the pin is Stone Town, the island's old town. The photo shows the beach and waterfront of Stone Town",
        "桑给巴尔城的老城区，在温古贾岛上。阿卜杜勒拉扎克·古尔纳 1948 年生于桑给巴尔苏丹国，1964 年革命后，十八岁离开这座岛，1968 年以难民身份到了英国。他的小说大多写东非海岸，许多人物都生在桑给巴尔；2021 年他获诺贝尔文学奖。维基百科只说他生在桑给巴尔，所以图钉标在岛上的老城石头城。照片是石头城的海滩和海滨",
        ["paradise-gurnah"]),
    b.ORIG("tz-kilimanjaro", "Mount Kilimanjaro", "乞力马扎罗山", *C("tz-kilimanjaro"),
        "The highest mountain in Africa, in north-eastern Tanzania near the Kenyan border. Ernest Hemingway's story The Snows of Kilimanjaro (1936), which he considered his finest, opens with a short paragraph about the mountain: its western summit, called in Masai the House of God, and the frozen carcass of a leopard found near the top, though no one can explain what it was seeking at that height. The story grew out of Hemingway's safari in East Africa in 1933 and 1934. The photo shows the Reusch Crater on Kibo, the mountain's highest cone, in the summit snow. The pin is the mountain",
        "非洲最高的山，在坦桑尼亚东北部，靠近肯尼亚边境。欧内斯特·海明威自认最好的短篇《乞力马扎罗的雪》（1936）开头是一小段写这座山的文字：西峰在马赛语里叫“上帝之屋”，山顶附近有一具冻僵的豹子尸体，没人说得清它跑到这么高的地方来找什么。这个故事出自海明威 1933 至 1934 年在东非的狩猎旅行。照片是乞力马扎罗最高的基博峰顶上积雪里的罗伊施火山口。图钉标在山上"),
    b.PIL("tz-tanga", "Tanga: Shaaban Robert's home", "坦噶：夏班·罗伯特的家乡", *C("tz-tanga"),
        "Port city on the northern coast of Tanzania. Shaaban Robert (1909–1962), called the father of Swahili literature and honoured as Tanzania's national poet, was born in the village of Vibamba, south of the city, and worked in the Tanga District Office and then the Survey Office here from 1946 to 1960. His Utenzi wa Vita vya Uhuru, published in 1967 after his death, is on the list of Africa's 100 Best Books of the 20th Century (2002). Vibamba has no coordinates in Wikipedia, so the pin is Tanga. The photo shows the town centre",
        "坦桑尼亚北部海岸的港城。夏班·罗伯特（1909—1962）被称为斯瓦希里文学之父，也被尊为坦桑尼亚的国家诗人；他生在城南的维班巴村，1946 到 1960 年先后在这里的坦噶区公署和测绘局工作。他身后于 1967 年出版的《自由之战长诗》进了“非洲 20 世纪百佳图书”（2002）。维班巴村在维基百科里没有坐标，所以图钉标在坦噶。照片是坦噶市中心",
        ["utenzi-wa-vita-vya-uhuru"]),
]

lines = [
    b.S("tz-pa-1", "paradise-gurnah", "tz-moshi", "The mountain town", "山城",
        "Yusuf is still a boy when his father gives him to 'Uncle' Aziz to settle a debt, and he grows up working in the merchant's shop in the town by the sea. On Aziz's trading journeys inland, the first stop is the small town under the snow-capped mountain, where Yusuf listens to Hamid, a Swahili Muslim, and Kalasinga, a Sikh, argue over whose paradise it is; later the caravan goes on into the interior, beyond Lake Tanganyika.",
        "优素福还是个孩子，父亲把他交给“阿齐兹叔叔”抵债，他在商人海边小城的店里干活长大。阿齐兹往内陆做生意，第一站就是那座雪山下的小城：优素福在那里听斯瓦希里穆斯林哈米德和锡克人卡拉辛加争论天堂到底属于谁；后来商队又往内陆深处走，一直走到坦噶尼喀湖的那一边。",
        ["the small town under the snow-capped mountain"], ["雪山下的小城"], "https://en.wikipedia.org/wiki/Paradise_(Gurnah_novel) ; https://writersmosaic.org.uk/reviews/from-paradise-to-afterlives"),
    b.S("tz-sk-1", "the-snows-of-kilimanjaro", "tz-kilimanjaro", "The opening and the ending", "开头和结尾",
        "Harry, a writer, lies dying of gangrene in a safari camp on the plain, the truck broken down, quarrelling with Helen, the rich woman he lives with, and going back over the life and the stories he never wrote. At the end he dreams that a plane has come for him and is flying him up towards the square top of Kilimanjaro, white in the sun, and he knows that is where he is going.",
        "作家哈里得了坏疽，躺在平原上的狩猎营地里等死，卡车也坏了。他和跟他一起生活的富有女人海伦拌嘴，一遍遍回想自己的一生和那些从没写出来的故事。结尾他梦见一架飞机来接他，载着他朝乞力马扎罗方方的、在阳光下雪白的山顶飞去，他知道那就是他要去的地方。",
        ["Kilimanjaro"], ["乞力马扎罗"], "https://en.wikipedia.org/wiki/The_Snows_of_Kilimanjaro_(short_story) ; https://www.britannica.com/topic/The-Snows-of-Kilimanjaro-story-by-Hemingway"),
    b.S("tz-uv-1", "utenzi-wa-vita-vya-uhuru", "tz-tanga", "The poem as a whole", "全诗",
        "In some 3,000 stanzas of utenzi, the Swahili form for long narrative poems, Shaaban Robert tells the whole of the Second World War, from the German invasion of Czechoslovakia in 1939 to the defeat of the Axis in 1945, battle by battle, and calls it a war for freedom. It is thought to be the longest utenzi ever written.",
        "夏班·罗伯特用斯瓦希里长篇叙事诗的“乌田齐”体，写了约三千节，把第二次世界大战从 1939 年德国入侵捷克斯洛伐克一直讲到 1945 年轴心国战败，一场一场战役讲下来，称它为一场争取自由的战争。这大概是有史以来最长的一首乌田齐。",
        ["war for freedom"], ["争取自由的战争"], "https://exhibits.lib.ku.edu/items/show/5917 ; https://en.wikipedia.org/wiki/Shaaban_Robert"),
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

HEAD = "// Tanzania, hand-written content (tools/content/batches/add_tz1.py, 2026-12-03).\n"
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
