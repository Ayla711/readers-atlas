"""12-05: China (Taiwan), Sanmao. Stories of the Sahara is on the map in Western Sahara (data/eh), but Taipei, where she
grew up, wrote her first pieces and later taught, had nothing of hers. Added: Gone with the Rainy Season (1976), the
collection of what she wrote at seventeen to twenty-two, as a recognised classic (12-03: "统一破例收经典"); two places:
- Chinese Culture University, Yangmingshan: where she studied philosophy from 1964 as a special auditing student, the
  years of the title story, and where she taught after 1981 (pilgrimage; the book's scene note is pinned here);
- Chin Pao San, Jinshan: the hillside cemetery where her ashes are kept (pilgrimage; both of her books on the map).
Facts: Chinese and English Wikipedia (三毛 (作家), Sanmao (author), Chin Pao San, 中國文化大學), Find a Grave, Douban.
Coordinates: 中國文化大學 (Chinese Wikipedia), Chin Pao San (English Wikipedia).
Photos: CCU Da Ren Building (Peter Bronski, public domain); the coast seen from Chin Pao San, 2005 (User:Jiang,
public domain).

Usage: python3 -I tools/content/batches/add_cn_sanmao.py <app_dir>"""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP = sys.argv[1]
DATE = "2026-12-05"
b.init(APP, "", "cn", DATE)
ZW = "https://zh.wikipedia.org/wiki/"
EW = "https://en.wikipedia.org/wiki/"

books = [dict(id="gone-rainy-season", title="Gone with the Rainy Season", title_zh="雨季不再来", title_orig="雨季不再來",
              author="Sanmao", author_zh="三毛", year="1976", orig_lang="zh", public_domain=False, source_url=None,
              aliases=["Rainy Season No More", "雨季不再來", "San Mao", "Echo Chen"])]

PH_CCU = {"file": "images/places/cn-pccu.jpg", "width": 800, "height": 530, "author": "Peter Bronski", "license": "Public domain",
          "license_url": "https://creativecommons.org/publicdomain/mark/1.0/", "source": "https://commons.wikimedia.org/wiki/File:CCU_Da_Ren_Building_20070814.jpg",
          "alt_en": "The green-tiled roofs of the Da Ren Building, Chinese Culture University, below the hills of Yangmingshan",
          "alt_zh": "阳明山下，中国文化大学大仁馆的绿瓦屋顶"}
PH_CPS = {"file": "images/places/cn-chin-pao-san.jpg", "width": 800, "height": 600, "author": "Jiang", "license": "Public domain",
          "license_url": "https://creativecommons.org/publicdomain/mark/1.0/", "source": "https://commons.wikimedia.org/wiki/File:Image-Chin-Pao_Mountain_Cemetery_view.jpg",
          "alt_en": "The north coast seen from Chin Pao San, with Yehliu and Keelung Islet in the distance",
          "alt_zh": "从金宝山望出去的北海岸，远处是野柳和基隆屿"}

places = [
    b.PIL("cn-pccu", "Chinese Culture University, Yangmingshan, Taipei", "台北 · 阳明山中国文化大学", 25.1366, 121.5406,
          "中國文化大學 (Chinese Wikipedia coordinates)", ZW + "%E4%B8%AD%E5%9C%8B%E6%96%87%E5%8C%96%E5%A4%A7%E5%AD%B8",
          "Sanmao (Chen Ping, 1943-1991) was born in Chongqing and came to Taipei as a small child with her family. Humiliated by a "
          "teacher in her second year of junior high, she left school and stayed at home for years, until the painter Ku Fu-sheng "
          "drew her out and passed one of her pieces to Pai Hsien-yung, who printed it in Modern Literature in 1962. In 1964 the "
          "founder of what was then the Chinese Culture College let her in without a school diploma, as an auditing student in "
          "philosophy; she did well, and fell for a drama student who wrote under the name Shu Fan. What she wrote between seventeen "
          "and twenty-two became Gone with the Rainy Season (1976); its title story, about a college girl walking to class through "
          "rain that will not stop, came out in 1966. She left for Madrid in 1967, and after coming back in 1981 taught here until "
          "1984. The campus sits high on the slopes of Yangmingshan, above the city. The photo shows the Da Ren Building. The pin is the campus",
          "三毛（陈平，1943-1991）生于重庆，幼年随家人迁到台北。初二时被老师当众羞辱，从此休学在家多年，直到画家顾福生把她带出房间，"
          "又把她的一篇文章转给白先勇，1962 年刊在《现代文学》上。1964 年，没有高中文凭的她获当时的文化学院创办人张其昀特许，进哲学系当选读生，"
          "成绩很好；在这里，她爱上了以“舒凡”为笔名写作的戏剧系学生。她 17 到 22 岁写下的文字后来结集为《雨季不再来》（1976），"
          "书名那篇 1966 年发表，写一个女大学生在下个不停的雨里赶去上学。1967 年她去了马德里；1981 年回台后在这里任教，到 1984 年。"
          "校园建在阳明山半山腰，从台北城里抬头就看得见。照片是校内的大仁馆。图钉标在校园",
          ["gone-rainy-season"],
          fact_source=ZW + "%E4%B8%89%E6%AF%9B_(%E4%BD%9C%E5%AE%B6) ; https://book.douban.com/subject/2136140/ ; " + EW + "Chinese_Culture_University",
          photo=PH_CCU),
    b.PIL("cn-chin-pao-san", "Chin Pao San, Jinshan (Sanmao's resting place)", "新北金山 · 金宝山（三毛长眠处）", 25.251, 121.604,
          "Chin Pao San (Wikipedia coordinates)", EW + "Chin_Pao_San",
          "A private cemetery on a hillside above Jinshan on Taiwan's north coast, full of modern sculpture, looking down on the Ju "
          "Ming Museum and out to the sea. Sanmao died in Taipei in January 1991, aged 47, and her ashes were placed in the cemetery's "
          "Chin Pao Pagoda; the singer Teresa Teng is buried here too. Readers come to remember the writer of Stories of the Sahara "
          "and Gone with the Rainy Season. The photo, taken from the cemetery in 2005, looks over the coast to Yehliu and Keelung "
          "Islet. The pin is the cemetery",
          "台湾北海岸金山区山坡上的私人墓园，园里遍布现代雕塑，俯看朱铭美术馆，远处就是大海。三毛 1991 年 1 月在台北去世，年仅 47 岁，"
          "骨灰安放在园内的金宝塔；歌手邓丽君也葬在这里。读者来这里纪念写《撒哈拉的故事》和《雨季不再来》的她。照片是 2005 年从墓园望出去的海岸，"
          "远处是野柳和基隆屿。图钉标在墓园",
          ["gone-rainy-season", "stories-of-the-sahara"],
          fact_source=EW + "Chin_Pao_San ; " + ZW + "%E4%B8%89%E6%AF%9B_(%E4%BD%9C%E5%AE%B6) ; https://www.findagrave.com/memorial/33052059/sanmao",
          photo=PH_CPS),
]

lines = [
    b.S("cn-rainy-1", "gone-rainy-season", "cn-pccu", "“Gone with the Rainy Season” (1966) and other pieces", "《雨季不再来》等篇",
        "These are the pieces Sanmao wrote between seventeen and twenty-two, when, as she later put it, she was still 'Ermao'. In the "
        "title story it has rained without a break since term began. With exams coming, a college girl rides a pedicab through the "
        "wet grey streets to the station and walks the twenty minutes from there to school without an umbrella, soaked through, "
        "wondering whether Pei, the boyfriend she has quarrelled with, will be waiting. Other pieces go back to the years she spent "
        "shut in at home after leaving school, the painter Ku Fu-sheng who drew her out, and her first stories.",
        "这些是三毛 17 到 22 岁写的文字，她后来说，那时她“还是二毛”。书名那篇里，雨从开学起就没停过。考试将近，一个女大学生坐三轮车穿过灰蒙蒙、"
        "湿漉漉的街道去车站，下车后不打伞走二十分钟到学校，浑身湿透，心里想着刚吵过架的男友培会不会在那儿等她。其他篇章回到她休学后关在家里的那些年、"
        "把她带出房间的画家顾福生，以及她最早的小说。",
        ["rained without a break"], ["雨从开学起就没停过"],
        "https://www.kanunu8.com/book3/7168/159018.html ; https://book.douban.com/subject/2136140/ ; " + ZW + "%E4%B8%89%E6%AF%9B_(%E4%BD%9C%E5%AE%B6)"),
]


def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books, all_places = set(), set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
for f in glob.glob(os.path.join(APP, "data", "*", "places.js")): all_places |= ids_in(f)
assert not {x["id"] for x in books} & all_books
assert not {x["id"] for x in places} & all_places
assert "stories-of-the-sahara" in all_books
lines_have = ids_in(b.data("lines.js"))
assert not {l["id"] for l in lines} & lines_have
for p in places:
    assert os.path.exists(os.path.join(APP, p["photo"]["file"])), p["photo"]["file"]

b.append(b.data("books.js"), books, "12-05: Sanmao in Taipei (tools/content/batches/add_cn_sanmao.py)")
b.append(b.data("places.js"), places, "12-05: Sanmao in Taipei (tools/content/batches/add_cn_sanmao.py)")
b.append(b.data("lines.js"), lines, "12-05: Sanmao in Taipei (tools/content/batches/add_cn_sanmao.py)")

c = os.path.join(APP, "docs/photo-credits.md"); t = open(c, encoding="utf-8").read().split("\n")
n = [x for x, l in enumerate(t) if l.startswith("| National Chengchi University, Taipei |")]; assert len(n) == 1
t[n[0] + 1:n[0] + 1] = [
    "| Chinese Culture University, Yangmingshan, Taipei | Peter Bronski | [Public domain](https://creativecommons.org/publicdomain/mark/1.0/) | [Commons](" + PH_CCU["source"] + ") |",
    "| Chin Pao San, Jinshan | Jiang | [Public domain](https://creativecommons.org/publicdomain/mark/1.0/) | [Commons](" + PH_CPS["source"] + ") |",
]
open(c, "w", encoding="utf-8").write("\n".join(t))
print(len(books), "book,", len(places), "places,", len(lines), "line")
