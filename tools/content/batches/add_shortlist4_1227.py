"""12-27: two more books from the novel-settings gap list for the other countries
(docs/novel-settings-gaps-other-countries-1227.md), the two of the five "short of evidence" whose own text
names a place: Schiller's Don Carlos at the royal gardens of Aranjuez, and John Reed's Ten Days That Shook the
World at the Smolny Institute. One place each, by the rules of add_shortlist_1226.py.

Reed's paragraph is cut from Project Gutenberg #3076. Schiller's lines are cut from German Wikisource, which has
the play only as it was first printed, in instalments in the Thalia (1785-1787): the lines are those of that first
version, not of the book of 1787, and the line says so. English and Chinese are our own.

Run from the repo root:  python3 -I tools/content/batches/add_shortlist4_1227.py <work_dir>
<work_dir> holds dl/<place id>__<n>.jpg (960 px thumbnails from Wikimedia Commons) and de/teil1.txt
(the rendered text of de.wikisource "Dom Karlos – Teil 1", tags removed).
"""
import subprocess, sys
sys.path.insert(0, "tools/content")
import batchlib as b

WORK = sys.argv[1]
DATE = "2026-12-27"
W = "https://en.wikipedia.org/wiki/"
C = "https://commons.wikimedia.org/wiki/File:"
MARK = "12-27: Don Carlos and Ten Days That Shook the World, one place each (tools/content/batches/add_shortlist4_1227.py)"
credits = []

def photo(pid, n, commons_file, author, lic, lic_url, alt_en, alt_zh, name):
    out = f"images/places/{pid}.jpg"
    subprocess.run(["sips", "-Z", "800", "-s", "formatOptions", "82", f"{WORK}/dl/{pid}__{n}.jpg", "--out", out], check=True, capture_output=True)
    dims = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", out], check=True, capture_output=True, text=True).stdout.split()
    w, h = int(dims[dims.index("pixelWidth:") + 1]), int(dims[dims.index("pixelHeight:") + 1])
    assert w >= h, pid
    src = C + commons_file.replace(" ", "_")
    credits.append(f"| {name} | {author} | [{lic}]({lic_url}) | [Commons]({src}) |")
    return {"file": out, "width": w, "height": h, "author": author, "license": lic, "license_url": lic_url, "source": src,
            "alt_en": alt_en, "alt_zh": alt_zh}

def ini(country):
    """before a country's places are built: batchlib stamps each place with the country set here"""
    b.init(app_dir=".", tx_dir="cache/pg", country=country, date=DATE)

def add(country, books, places, lines):
    assert all(p["country"] == country for p in places), country
    b.append(b.data("books.js"), books, MARK)
    b.append(b.data("places.js"), places, MARK)
    b.append(b.data("lines.js"), lines, MARK)

# ---------------------------------------------------------------- Spain
DC, ARJ = "Don_Carlos_(play)", "Royal_Palace_of_Aranjuez"
DEWS = "https://de.wikisource.org/wiki/Dom_Karlos"
t = open(f"{WORK}/de/teil1.txt", encoding="utf-8").read()
i, end = t.index("Der schönste Frülingstag"), "sieht Karlos nichts – als seine finstre Seele."
de = "\n".join(l.strip() for l in t[i:t.index(end, i) + len(end)].split("\n") if l.strip())
assert de.count("\n") == 9 and de.split("\n")[7] == "Karlos.", de
en = ("The fairest day of spring – the cheerful gardens –\nand all around, the meadows full of flowers –\n"
      "the sky itself is vying with the country,\nand art with nature – to brighten you.\nLike a paradise, far and wide,\n"
      "splendid Aranjuez is laughing, and yet\nin your eye not one trace of joy?\nCarlos.\nIn this laughing Aranjuez\n"
      "Carlos sees nothing – but his own dark soul.")
zh = ("最美的春日——欢快的花园——\n四周是开满了花的原野——\n连天空也在同这片风景较量，\n人工也在同自然较量——都想让您开颜。\n放眼望去，像一座乐园，\n"
      "华美的阿兰胡埃斯在欢笑，可是\n您的眼里怎么没有一丝喜色？\n卡洛斯：\n在这欢笑的阿兰胡埃斯，\n卡洛斯什么也看不见——只看见自己阴暗的灵魂。")
assert en.count("\n") == 9 and zh.count("\n") == 9
for h, x in (("das prächtige Aranjuez", de), ("splendid Aranjuez", en), ("华美的阿兰胡埃斯", zh)):
    assert h in x
ini("es")
add("es",
    [{"id": "es-don-carlos", "title": "Don Carlos", "title_zh": "唐·卡洛斯", "title_orig": "Don Karlos, Infant von Spanien",
      "author": "Friedrich Schiller", "author_zh": "弗里德里希·席勒", "author_orig": "Friedrich Schiller", "year": "1787", "orig_lang": "de",
      "form": "Drama", "public_domain": True, "source_url": DEWS, "aliases": ["Don Karlos", "Dom Karlos", "Marquis of Posa", "Philip II"]}],
    [b.ORIG("es-aranjuez-palace", "Royal Palace of Aranjuez and its gardens", "阿兰胡埃斯 · 王宫与花园", 40.0364, -3.6089,
            "Royal Palace of Aranjuez (Wikipedia)", W + ARJ,
            "One of the official residences of the Spanish royal family, in the town of Aranjuez in the Community of Madrid. The palace was built by order of Philip II, under whom it became one of the seasonal seats of the court; the estate around it has landscaped gardens, among them the Jardín del Parterre and the Jardín de la Isla. It was opened to the public in 1931, and is part of the Aranjuez Cultural Landscape, a UNESCO World Heritage Site since 2001. Schiller's Don Carlos opens here, in the royal gardens, with the court of Philip II in residence",
            "西班牙王室的官方行宫之一，在马德里自治区的阿兰胡埃斯镇。王宫奉腓力二世之命修建，在他治下成为宫廷按季节轮住的驻地之一；宫殿四周是成片的园林，其中有花坛园（Jardín del Parterre）和岛园（Jardín de la Isla）。1931 年起对公众开放，2001 年作为“阿兰胡埃斯文化景观”的一部分列入世界遗产。席勒的《唐·卡洛斯》就从这里的王家花园开场，那时腓力二世的宫廷正住在这里",
            fact_source=W + ARJ + " ; " + W + DC + " ; https://www.gutenberg.org/ebooks/6789 (the scene headings of Act I)",
            photo=photo("es-aranjuez-palace", 2, "Palacio Real de Aranjuez (5).jpg", "Fernando García from Madrid, España", "CC BY 2.0",
                        "https://creativecommons.org/licenses/by/2.0", "The main front of the Royal Palace of Aranjuez across its forecourt, under a cloudy sky",
                        "隔着前庭看阿兰胡埃斯王宫的正面，天上多云", "Royal Palace of Aranjuez and its gardens"))],
    [{"id": "es-dc-1", "book_id": "es-don-carlos", "place_ids": ["es-aranjuez-palace"],
      "location": "Act I, Scene 1, as first printed in the Thalia (1785): Domingo, then Carlos",
      "location_zh": "第一幕第一场，据《塔利亚》杂志 1785 年初刊本：多明戈，然后是卡洛斯", "text_orig": de,
      "highlight_orig": ["das prächtige Aranjuez"], "text_en": en, "highlight_en": ["splendid Aranjuez"], "text_zh": zh,
      "highlight_zh": ["华美的阿兰胡埃斯"], "translation": "own", "status": "draft",
      "checked": f"German Wikisource, Dom Karlos – Teil 1 (Thalia, vol. 1, no. 1, 1785, pp. 101–102), {DATE}"}])

# ---------------------------------------------------------------- Russia
TD, SM = "Ten_Days_That_Shook_the_World", "Smolny_Institute"
ini("ru")
add("ru",
    [dict(b.B("ru-ten-days", "Ten Days That Shook the World", "震撼世界的十天", "John Reed", "约翰·里德", "1919", 3076, form="Life Writing"),
          aliases=["Ten Days that Shook the World", "October Revolution", "Smolny", "十月革命"])],
    [b.ORIG("ru-smolny", "Smolny Institute, St Petersburg", "彼得堡 · 斯莫尔尼宫", 59.9464, 30.3964, "Smolny Institute (Wikipedia)", W + SM,
            "A Palladian building by Giacomo Quarenghi, put up in 1806–08 for the Smolny Institute of Noble Maidens, Russia's first school for women, and named after the Smolny Convent beside it. In 1917 Lenin chose it as the Bolshevik headquarters immediately before and during the October Revolution, and lived here until the government moved to Moscow in March 1918. It is now the official residence of the governor of Saint Petersburg and also houses a museum, where visitors see Lenin's rooms and the assembly hall. John Reed describes it in the second chapter of Ten Days That Shook the World, when it was the headquarters of the Petrograd Soviet, and comes back to it throughout the book",
            "贾科莫·夸伦吉设计的帕拉第奥式建筑，1806 至 1808 年为斯莫尔尼贵族女子学院而建；那是俄国第一所女子学校，名字来自旁边的斯莫尔尼修道院。1917 年，列宁在十月革命前夕和革命期间选它做布尔什维克的总部，并一直住到 1918 年 3 月政府迁往莫斯科。现在这里是圣彼得堡市行政长官的官邸，楼里还有一座博物馆，可以看到列宁的房间和大礼堂。约翰·里德在《震撼世界的十天》第二章里写到它，那时它是彼得格勒苏维埃的总部；全书一再回到这里",
            fact_source=W + SM + " ; https://www.gutenberg.org/ebooks/3076",
            photo=photo("ru-smolny", 0, "RUS-2016-SPB-Smolny Institute 02.jpg", "Godot13", "CC BY-SA 4.0",
                        "https://creativecommons.org/licenses/by-sa/4.0", "The columned front of the Smolny Institute with the statue of Lenin and flower beds before it",
                        "斯莫尔尼宫带柱廊的正面，前面是列宁像和花坛", "Smolny Institute, St Petersburg"))],
    [b.L("ru-td-1", "ru-ten-days", "ru-smolny", "Chapter II", "第二章",
         b.prose("3076", "Smolny Institute, headquarters", "over the entrance…."), ["the great barracks like façade of Smolny Institute"], 3076)])

with open("docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.write("\n".join(credits) + "\n")
print("books 2, places 2, lines 2, photos", len(credits))
