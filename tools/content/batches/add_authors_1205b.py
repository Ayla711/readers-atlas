"""12-05: two more writers the reader named (12-05: "also add Nguyễn Du", "Saadat Hasan Manto"). Both were in the
selection tables and not taken (Kiều as verse outside the novel lists; Manto's collected stories with one list); the
reader's choice overrides, recorded as 破例收 in tools/selection/spec_vn.py and spec_pk.py.

- Nguyễn Du, The Tale of Kiều (Truyện Kiều; public domain). Two quotations from the text on Vietnamese Wikisource
  (Truyện Kiều, the edition on the page of that name, read 12-05), English and Chinese our own:
  lines 1-4, the opening, at Tiên Điền, his home village (pilgrimage, the Nguyễn Du memorial site);
  lines 2619-2622, Kiều at the Qiantang River (original, on the Chinese map: the poem keeps the Chinese setting of
  its source novel).
- Saadat Hasan Manto, "Toba Tek Singh" (1955, in copyright: scene note only), at the town of Toba Tek Singh (original),
  and his grave in the Miani Sahib graveyard, Lahore (pilgrimage).

Coordinates: Chinese Wikipedia (盐官镇, on the Qiantang), Wikipedia (Toba Tek Singh, Miani Sahib Graveyard) and Vietnamese Wikipedia (Tiên Điền).
Photos: Wikimedia Commons, credits in docs/photo-credits.md.

Usage: python3 -I tools/content/batches/add_authors_1205b.py <app_dir>"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP = sys.argv[1]
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
VW = "https://vi.wikipedia.org/wiki/"
C = "https://commons.wikimedia.org/wiki/File:"
WS = "https://vi.wikisource.org/wiki/Truy%E1%BB%87n_Ki%E1%BB%81u"
LIC = {"CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0",
       "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0", "Public domain": "https://creativecommons.org/publicdomain/mark/1.0/"}

def PH(pid, w, h, author, lic, file, alt_en, alt_zh):
    return {"file": f"images/places/{pid}.jpg", "width": w, "height": h, "author": author, "license": lic,
            "license_url": LIC[lic], "source": C + file.replace(" ", "_"), "alt_en": alt_en, "alt_zh": alt_zh}

def Q(id, place, loc, loc_zh, orig, hl_orig, en, hl_en, zh, hl_zh):
    for text, hls in ((orig, hl_orig), (en, hl_en), (zh, hl_zh)):
        for h in hls: assert h in text, (id, h)
    return dict(id=id, book_id="tale-of-kieu", place_ids=[place], location=loc, location_zh=loc_zh,
                text_orig=orig, highlight_orig=hl_orig, text_en=en, highlight_en=hl_en, text_zh=zh, highlight_zh=hl_zh,
                translation="own", status="draft", checked=f"Vietnamese Wikisource, Truyện Kiều, {DATE}")

MARK = "12-05: Nguyễn Du and Manto (tools/content/batches/add_authors_1205b.py)"

# ---------------------------------------------------------------- Vietnam
VN_BOOKS = [dict(id="tale-of-kieu", title="The Tale of Kiều", title_zh="金云翘传", title_orig="Truyện Kiều", author="Nguyễn Du",
                 author_zh="阮攸", year="early 19th century", orig_lang="vi", public_domain=True, source_url=WS,
                 aliases=["Truyện Kiều", "Đoạn trường tân thanh", "Kim Vân Kiều", "Thúy Kiều", "Kieu", "翘传", "断肠新声"])]
VN_PLACES = [
    b.PIL("vn-tien-dien", "Tiên Điền, Nguyễn Du's home village", "仙田 · 阮攸故乡", 18.66583333, 105.75722222,
          "Tiên Điền (Vietnamese Wikipedia coordinates)", VW + "Ti%C3%AAn_%C4%90i%E1%BB%81n",
          "Nguyễn Du (1766-1820), the poet of The Tale of Kiều, came from the Nguyễn clan of Tiên Điền, a village on the Lam "
          "(Cả) River in Nghi Xuân, Hà Tĩnh; his father, the chief minister Nguyễn Nghiễm, was born here, and so, by the family "
          "genealogy, was the poet. The Nguyễn Du memorial site grew out of the clan's old buildings and graves here and was "
          "made a special national monument in 2012. The photo shows the Lam River where it passes Nghi Xuân. The pin is the village",
          "写《金云翘传》的诗人阮攸（1766-1820）出自河静省宜春县仙田的阮氏家族，村子在蓝江（又称个江）边；他父亲、做过宰相的阮俨生在这里，"
          "据家谱，诗人自己也生在这里。阮攸纪念区就在阮氏家族的老祠堂和墓地上建起来，2012 年定为国家特别级遗迹。照片是流经宜春的蓝江。图钉标在村子",
          ["tale-of-kieu"],
          fact_source=VW + "Nguy%E1%BB%85n_Du ; " + VW + "Ti%C3%AAn_%C4%90i%E1%BB%81n ; " + W + "Nguy%E1%BB%85n_Du",
          photo=PH("vn-tien-dien", 800, 600, "NDS at Vietnamese Wikipedia", "CC BY-SA 3.0", "Sông Lam, đoạn qua Nghi Xuân, Hà Tĩnh.JPG",
                   "The Lam River where it passes Nghi Xuân, Hà Tĩnh", "流经河静省宜春的蓝江")),
]
VN_LINES = [
    Q("kieu-1", "vn-tien-dien", "Lines 1-4, the opening", "第 1-4 句，开篇",
      "Trăm năm trong cõi người ta,\nChữ tài chữ mệnh khéo là ghét nhau.\nTrải qua một cuộc bể dâu,\nNhững điều trông thấy mà đau đớn lòng.",
      ["Chữ tài chữ mệnh"],
      "A hundred years, our span in this human world:\nhow talent and destiny love to quarrel!\nLiving through a time when seas turn into mulberry fields,\nthe things one sees are enough to wrench the heart.",
      ["talent and destiny"],
      "人生在世百年间，\n才与命偏偏相妒。\n历经一场沧海桑田，\n所见所闻，令人心痛。",
      ["才与命"]),
]

# ---------------------------------------------------------------- China
CN_PLACES = [
    b.ORIG("cn-qiantang-kieu", "Qiantang River at Yanguan, Haining (The Tale of Kiều)", "海宁盐官 · 钱塘江（《金云翘传》）", 30.45408, 120.55448,
           "盐官镇 (海宁市) (Chinese Wikipedia coordinates)", "https://zh.wikipedia.org/wiki/%E7%9B%90%E5%AE%98%E9%95%87_(%E6%B5%B7%E5%AE%81%E5%B8%82)",
           "Nguyễn Du took the story of The Tale of Kiều from a seventeenth-century Chinese novel set under the Ming, and kept its "
           "Chinese places. Near the end, after the rebel Từ Hải, whom she had persuaded to surrender, has been tricked and killed, "
           "Kiều is handed to a local chief as a wife. On the way she hears a tide roaring, learns that it is the Qiantang River, "
           "the place foretold in a dream, and throws herself in; the nun Giác Duyên, waiting on the bank with a raft, pulls her "
           "out. The river is known for its tidal bore; the photo shows it at Yanguan, Haining, the best-known place to watch it. The pin is Yanguan, on the north bank",
           "阮攸把十七世纪中国小说《金云翘传》的故事改写成越南诗体长篇，书中的中国地名都保留下来。故事临近结尾，翠翘劝起义的徐海归降，徐海却中计被杀，"
           "翠翘被转手许给一个土官。路上她听见潮声轰鸣，一问正是梦中预言的钱塘江，便投身江中；早在岸边备好竹筏的觉缘师太把她救了起来。"
           "钱塘江以涌潮闻名，照片是观潮最有名的海宁盐官的一线潮。图钉标在江北岸的盐官",
           fact_source=W + "The_Tale_of_Kieu ; " + WS + " ; " + W + "Qiantang_River",
           photo=PH("cn-qiantang-kieu", 800, 532, "三猎", "CC BY-SA 4.0", "盐官一线潮5.jpg",
                    "The tidal bore of the Qiantang River at Yanguan, Haining", "海宁盐官的钱塘江一线潮")),
]
CN_LINES = [
    Q("kieu-2", "cn-qiantang-kieu", "Lines 2619-2622", "第 2619-2622 句",
      "Triều đâu nổi tiếng đùng đùng,\nHỏi ra mới biết rằng sông Tiền Đường.\nNhớ lời thần mộng rõ ràng,\nNày thôi hết kiếp đoạn trường là đây!",
      ["sông Tiền Đường"],
      "Where does it come from, this tide that roars like thunder?\nShe asks, and learns it is the Qiantang River.\nShe remembers clearly the words of her dream:\nso here, at last, her heartbroken life will end!",
      ["the Qiantang River"],
      "何处潮声轰轰作响？\n一问才知是钱塘江。\n梦中神语记得分明：\n断肠一世，就在此了结！",
      ["钱塘江"]),
]

# ---------------------------------------------------------------- Pakistan
PK_BOOKS = [dict(id="toba-tek-singh", title="Toba Tek Singh", title_zh="托巴·特克·辛格", title_orig="ٹوبہ ٹیک سنگھ",
                 author="Saadat Hasan Manto", author_zh="萨达特·哈桑·曼托", year="1955", orig_lang="ur", public_domain=False,
                 source_url=None, aliases=["Manto", "Bishan Singh", "Toba Tek Singh (short story)"])]
PK_PLACES = [
    b.ORIG("pk-toba-tek-singh", "Toba Tek Singh", "托巴·特克·辛格", 30.97111111, 72.4825,
           "Toba Tek Singh (Wikipedia coordinates)", W + "Toba_Tek_Singh",
           "A town in the Punjab that went to Pakistan at Partition in 1947. In Saadat Hasan Manto's story of that name it is the "
           "home of Bishan Singh, a Sikh inmate of the asylum in Lahore, who wants to know only one thing: whether Toba Tek Singh "
           "is now in India or in Pakistan. The photo shows the town's railway station. The pin is the town",
           "旁遮普的一座小城，1947 年分治时划给了巴基斯坦。在萨达特·哈桑·曼托同名小说里，这是拉合尔疯人院里锡克教病人比尚·辛格的家乡；"
           "他只想弄清楚一件事：托巴·特克·辛格现在到底属于印度还是巴基斯坦。照片是小城的火车站。图钉标在城里",
           fact_source=W + "Toba_Tek_Singh ; " + W + "Toba_Tek_Singh_(short_story)",
           photo=PH("pk-toba-tek-singh", 800, 421, "Hwt4321 at English Wikipedia", "Public domain", "Toba Tek Singh Train Station.jpg",
                    "The arched front of Toba Tek Singh railway station", "托巴·特克·辛格火车站的拱门立面")),
    b.PIL("pk-manto-grave", "Manto's grave, Miani Sahib Graveyard, Lahore", "拉合尔 · 米亚尼萨希卜墓园（曼托墓）", 31.5498, 74.317,
          "Miani Sahib Graveyard (Wikipedia coordinates)", W + "Miani_Sahib_Graveyard",
          "Saadat Hasan Manto (1912-1955), the master of the Urdu short story, worked in Bombay before Partition and spent his last "
          "years in Lahore, where he died in January 1955, aged 42. He was tried six times for obscenity and never convicted. He "
          "is buried in Miani Sahib, Lahore's largest and oldest graveyard. He had written himself a defiant epitaph, wondering "
          "whether he or God was the greater short-story writer; at his family's wish the stone carries another he also wrote, "
          "after a couplet of Ghalib. The pin is the graveyard",
          "萨达特·哈桑·曼托（1912-1955），乌尔都语短篇小说大家，分治前在孟买工作，最后几年住在拉合尔，1955 年 1 月在那里去世，年仅 42 岁。"
          "他六次因“淫秽”受审，从未被定罪。他葬在拉合尔最大、最古老的米亚尼萨希卜墓园。他生前给自己写过一段桀骜的墓志铭，琢磨自己和上帝谁才是更伟大的短篇作家；"
          "家人坚持换上了他写的另一段，化用了迦利布的诗句，就是照片里碑上的字。图钉标在墓园",
          ["toba-tek-singh"],
          fact_source=W + "Saadat_Hasan_Manto ; " + W + "Miani_Sahib_Graveyard",
          photo=PH("pk-manto-grave", 800, 600, "Muhammad Imran Saeed", "CC BY 2.0", "Sa'adat Hasan Manto (8325397649).jpg",
                   "Manto's marble headstone in Urdu at Miani Sahib", "米亚尼萨希卜墓园里曼托的乌尔都文大理石墓碑")),
]
PK_LINES = [
    b.S("toba-tek-singh-s1", "toba-tek-singh", "pk-toba-tek-singh", "The story", "全篇",
        "Two or three years after Partition, India and Pakistan agree to exchange the inmates of their asylums: Muslims to "
        "Pakistan, Hindus and Sikhs to India. In the asylum at Lahore the news sets off a comic, desperate confusion over where "
        "Pakistan is. Bishan Singh asks everyone where his home town, Toba Tek Singh, now lies, and no one can say. Taken to the "
        "border and told at last that it is in Pakistan, he refuses to cross, and the story ends with him lying in the nameless "
        "strip of ground between the two barbed-wire fences.",
        "分治两三年后，印度和巴基斯坦商定交换疯人院里的病人：穆斯林去巴基斯坦，印度教徒和锡克教徒去印度。消息在拉合尔疯人院里引起一场又好笑又绝望的混乱："
        "巴基斯坦到底在哪儿？比尚·辛格逢人就问，他的家乡托巴·特克·辛格现在在哪边，谁也说不清。被押到边境时，他终于得知家乡在巴基斯坦，便不肯再走；"
        "故事结尾，他躺在两道铁丝网之间那片没有名字的土地上。",
        ["Toba Tek Singh"], ["托巴·特克·辛格"], W + "Toba_Tek_Singh_(short_story) ; " + W + "Toba_Tek_Singh"),
]


def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books, all_places, all_lines = set(), set(), set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
for f in glob.glob(os.path.join(APP, "data", "*", "places.js")): all_places |= ids_in(f)
for f in glob.glob(os.path.join(APP, "data", "*", "lines.js")): all_lines |= ids_in(f)
books = VN_BOOKS + PK_BOOKS; places = VN_PLACES + CN_PLACES + PK_PLACES; lines = VN_LINES + CN_LINES + PK_LINES
assert not {x["id"] for x in books} & all_books
assert not {x["id"] for x in places} & all_places
assert not {x["id"] for x in lines} & all_lines
for p in places:
    assert os.path.exists(os.path.join(APP, p["photo"]["file"])), p["photo"]["file"]

for cc, bk, pl, li in (("vn", VN_BOOKS, VN_PLACES, VN_LINES), ("cn", [], CN_PLACES, CN_LINES), ("pk", PK_BOOKS, PK_PLACES, PK_LINES)):
    b.init(APP, "", cc, DATE)
    for p in pl: p["country"] = cc
    if bk: b.append(b.data("books.js"), bk, MARK)
    b.append(b.data("places.js"), pl, MARK)
    b.append(b.data("lines.js"), li, MARK)

NAMES = {"vn-tien-dien": "Tiên Điền, Nguyễn Du's home village", "cn-qiantang-kieu": "Qiantang River at Yanguan, Haining",
         "pk-toba-tek-singh": "Toba Tek Singh railway station", "pk-manto-grave": "Manto's grave, Miani Sahib, Lahore"}
c = os.path.join(APP, "docs/photo-credits.md"); t = open(c, encoding="utf-8").read().rstrip("\n").split("\n")
for p in places:
    ph = p["photo"]
    t.append(f"| {NAMES[p['id']]} | {ph['author']} | [{ph['license']}]({ph['license_url']}) | [Commons]({ph['source']}) |")
open(c, "w", encoding="utf-8").write("\n".join(t) + "\n")

# the selection tables: the reader's choice
for spec, old_dec_row, new_row in (
    ("tools/selection/spec_vn.py",
     "('The Tale of Kiều (Truyện Kiều)','Nguyễn Du',\"本国（诗）\",{},'',",
     "('The Tale of Kiều (Truyện Kiều)','Nguyễn Du',\"本国（诗）\",{},'破例收：12-05 用户点名补（诗体长篇也收）',"),
    ("tools/selection/spec_pk.py",
     "('Manto ke afsaane','Saadat Hasan Manto',\"本国（乌尔都文，短篇）\",{'A1': 3},'',",
     "('Manto ke afsaane (Toba Tek Singh)','Saadat Hasan Manto',\"本国（乌尔都文，短篇）\",{'A1': 3},'破例收：12-05 用户点名补，收短篇《托巴·特克·辛格》',")):
    p = os.path.join(APP, spec); s = open(p, encoding="utf-8").read()
    assert s.count(old_dec_row) == 1, spec
    open(p, "w", encoding="utf-8").write(s.replace(old_dec_row, new_row))
print(len(books), "books,", len(places), "places,", len(lines), "lines")
