"""12-27: five books from the novel-settings gap list for the countries other than the UK, the US and France
(docs/novel-settings-gaps-other-countries-1227.md), each with one place. The same rules as add_shortlist_1226.py:
only a writer's most representative books; one best place a book; no pin on a whole city.
Three are in copyright and have a scene note in our own words; the saga has a scene note too, as Laxdaela saga has;
the Latin play has its own lines, cut from Latin Wikisource, with our own translation.

Run from the repo root:  python3 -I tools/content/batches/add_shortlist3_1227.py <work_dir>
<work_dir> holds dl/<place id>__<n>.jpg (960 px thumbnails from Wikimedia Commons) and src/miles-la.txt
(the wikitext of la.wikisource "Miles gloriosus").
"""
import re, subprocess, sys
sys.path.insert(0, "tools/content")
import batchlib as b

WORK = sys.argv[1]
DATE = "2026-12-27"
W = "https://en.wikipedia.org/wiki/"
C = "https://commons.wikimedia.org/wiki/File:"
MARK = "12-27: five books from the novel-settings gap list for the other countries, one place each (tools/content/batches/add_shortlist3_1227.py)"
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
    if places:
        b.append(b.data("places.js"), places, MARK)
    b.append(b.data("lines.js"), lines, MARK)

# ---------------------------------------------------------------- Netherlands: the place is already in the atlas
TFS = "The_Fault_in_Our_Stars"
ini("nl")
add("nl",
    [{"id": "nl-fault-in-our-stars", "title": "The Fault in Our Stars", "title_zh": "星运里的错", "author": "John Green", "author_zh": "约翰·格林",
      "author_orig": "John Green", "year": "2012", "orig_lang": "en", "form": "Fiction", "public_domain": False, "source_url": W + TFS,
      "aliases": ["无比美妙的痛苦", "Hazel Grace Lancaster", "Augustus Waters"]}],
    [],
    [b.S("nl-tfios-s1", "nl-fault-in-our-stars", "nl-anne-frank", "The journey to Amsterdam", "阿姆斯特丹之行",
         "Hazel, sixteen and ill with thyroid cancer, flies to Amsterdam with Augustus to meet Peter van Houten, the author of the novel she loves; the meeting goes badly. His assistant Lidewij resigns and takes the two of them to the Anne Frank House, where Hazel and Augustus share their first kiss.",
         "十六岁、患甲状腺癌的黑兹尔和奥古斯塔斯飞到阿姆斯特丹，去见她心爱的那本小说的作者彼得·范·豪滕；见面很不愉快。作家的助手利德薇辞了职，带两人去了安妮之家；黑兹尔和奥古斯塔斯在那里第一次接吻。",
         ["Anne Frank House"], ["安妮之家"], W + TFS)])

# ---------------------------------------------------------------- Poland: the place is already in the atlas
BSP = "The_Boy_in_the_Striped_Pyjamas"
ini("pl")
add("pl",
    [{"id": "pl-boy-in-striped-pyjamas", "title": "The Boy in the Striped Pyjamas", "title_zh": "穿条纹睡衣的男孩", "author": "John Boyne",
      "author_zh": "约翰·博伊恩", "author_orig": "John Boyne", "year": "2006", "orig_lang": "en", "form": "Fiction", "public_domain": False,
      "source_url": W + BSP, "aliases": ["The Boy in the Striped Pajamas", "Bruno", "Shmuel", "Out-With"]}],
    [],
    [b.S("pl-bsp-s1", "pl-boy-in-striped-pyjamas", "pl-auschwitz", "The house by the camp", "营地旁的房子",
         "Bruno, nine years old, has to leave Berlin when his father is made commandant of Auschwitz, a name the boy mispronounces as \"Out-With\". From the house he sees the camp, where the prisoners' uniforms look to him like striped pyjamas. One day he explores the wire fence around it and meets Shmuel, a Jewish boy on the other side.",
         "九岁的布鲁诺不得不离开柏林：父亲升任奥斯维辛的司令官，这个地名他总是念错。从新家望出去就是营地，囚犯的衣服在他看来像条纹睡衣。有一天他沿着营地的铁丝网走，遇见了网那边的犹太男孩什穆埃尔。",
         ["Auschwitz"], ["奥斯维辛"], W + BSP)])

# ---------------------------------------------------------------- Russia
M33, VDN = "Metro_2033_(novel)", "VDNKh_(Moscow_Metro)"
ini("ru")
add("ru",
    [{"id": "ru-metro-2033", "title": "Metro 2033", "title_zh": "地铁 2033", "title_orig": "Метро 2033", "author": "Dmitry Glukhovsky",
      "author_zh": "德米特里·格鲁霍夫斯基", "year": "2002", "orig_lang": "ru", "form": "Fiction", "public_domain": False, "source_url": W + M33,
      "aliases": ["Artyom", "VDNKh", "ВДНХ"]}],
    [b.ORIG("ru-vdnkh-metro", "VDNKh metro station, Moscow", "莫斯科 · 地铁全俄展览中心站（ВДНХ）", 55.8211, 37.6411,
            "VDNKh (Moscow Metro) (Wikipedia)", W + VDN,
            "A station on the Kaluzhsko-Rizhskaya line of the Moscow Metro, opened on 1 May 1958 and named after the Exhibition of Achievements of the National Economy. It lies 53.5 metres below ground and was the deepest station in Moscow until 1979. In Metro 2033 it is the home of Artyom, and the place where the story begins",
            "莫斯科地铁卡卢加—里加线上的一站，1958 年 5 月 1 日启用，站名是“国民经济成就展览馆”的缩写。车站在地下 53.5 米，1979 年以前是莫斯科最深的一站。《地铁 2033》里，这里是主人公阿尔乔姆的家，故事从这一站开始",
            fact_source=W + VDN + " ; " + W + M33,
            photo=photo("ru-vdnkh-metro", 1, "Станция метро ВДНХ, Москва - VDNKH metro station, Moscow.jpg", "Pulux11", "CC BY-SA 4.0",
                        "https://creativecommons.org/licenses/by-sa/4.0", "The round entrance pavilion of VDNKh metro station in Moscow",
                        "莫斯科地铁全俄展览中心站的圆形地面站厅", "VDNKh metro station, Moscow"))],
    [b.S("ru-metro-s1", "ru-metro-2033", "ru-vdnkh-metro", "The beginning", "开头",
         "After a nuclear war the last survivors live in the stations of the Moscow Metro. Artyom, twenty-four, was raised at VDNKh by the officer Sukhoi; he patrols the tunnels and works in the mushroom factories. The station is under attack from creatures called the Dark Ones, and a man named Hunter asks Artyom, if he himself does not come back, to carry word of the danger to Polis at the centre of the Metro.",
         "核战之后，最后的幸存者住在莫斯科地铁的各个车站里。二十四岁的阿尔乔姆由军官苏霍伊在全俄展览中心站养大，平日在隧道里巡逻，在蘑菇工场干活。车站正不断受到“黑暗族”的袭击；一个叫猎人的人嘱咐阿尔乔姆：如果自己回不来，就由他把消息带到地铁中心的“大都会”去。",
         ["VDNKh"], ["全俄展览中心站"], W + M33)])

# ---------------------------------------------------------------- Turkey
MG = "Miles_Gloriosus_(play)"
LAS = "https://la.wikisource.org/wiki/Miles_gloriosus"
wt = open(f"{WORK}/src/miles-la.txt", encoding="utf-8").read()
i, end = wt.index("Alazon Graece huic nomen est comoediae,"), "stercoreus, plenus periuri atque adulteri."
la = re.sub(r"\{\{[^}]*\}\}", "", wt[i:wt.index(end, i) + len(end)])      # the line-number templates of the wikitext
assert la.count("\n") == 4 and "{" not in la and "'" not in la, la
en = ("In Greek the name of this comedy is Alazon;\nin Latin we call that The Braggart.\nThis town is Ephesus; that soldier is my master,\n"
      "the one who has gone off to the forum: a braggart, shameless,\nfilthy, full of perjury and adultery.")
zh = "这出喜剧，希腊文的名字叫 Alazon，\n我们拉丁文管它叫“吹牛的人”。\n这座城是以弗所；那个军人是我的主人，\n刚才往广场去的那一位：爱吹牛，不要脸，\n一身污秽，满肚子假誓和奸情。"
for h, t in (("Ephesust", la), ("Ephesus", en), ("以弗所", zh)):
    assert h in t
ini("tr")
add("tr",
    [{"id": "tr-miles-gloriosus", "title": "Miles Gloriosus", "title_zh": "吹牛军人", "title_orig": "Miles gloriosus", "author": "Plautus",
      "author_zh": "普劳图斯", "author_orig": "Titus Maccius Plautus", "year": "3rd century BC", "orig_lang": "la", "form": "Drama",
      "public_domain": True, "source_url": LAS, "aliases": ["The Swaggering Soldier", "Pyrgopolynices", "Palaestrio"]}],
    [b.ORIG("tr-ephesus", "Ephesus, Selçuk", "塞尔丘克 · 以弗所古城", 37.9411, 27.3419, "Ephesus (Wikipedia)", W + "Ephesus",
            "An ancient Greek city on the coast of Ionia, in present-day Selçuk in İzmir Province; its ruins, which include the Library of Celsus and a theatre that could hold 24,000 spectators, became a UNESCO World Heritage Site in 2015. Plautus set Miles Gloriosus here: the soldier has carried a girl off from Athens to his house in Ephesus, and her lover has come to stay next door",
            "爱奥尼亚海岸上的古希腊城市，在今天伊兹密尔省的塞尔丘克；遗址里有塞尔苏斯图书馆和一座可容 24000 人的剧场，2015 年列入世界遗产。普劳图斯把《吹牛军人》安排在这里：军人把一个姑娘从雅典带到以弗所自己家里，她的情人追来，住进了隔壁",
            fact_source=W + "Ephesus ; " + W + MG,
            photo=photo("tr-ephesus", 2, "Ephesos amphitheatre.jpg", "Jordan Klein", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0",
                        "The ancient theatre of Ephesus seen from its upper rows", "从高处的座位看以弗所的古剧场", "Ephesus, Selçuk"))],
    [{"id": "tr-mg-1", "book_id": "tr-miles-gloriosus", "place_ids": ["tr-ephesus"], "location": "Act 2, Scene 1, lines 86–90 (Palaestrio's prologue)",
      "location_zh": "第二幕第一场，第 86–90 行（帕莱斯特里奥的开场白）", "text_orig": la, "highlight_orig": ["Ephesust"], "text_en": en,
      "highlight_en": ["Ephesus"], "text_zh": zh, "highlight_zh": ["以弗所"], "translation": "own", "status": "draft",
      "checked": f"Latin Wikisource, Miles gloriosus (text from thelatinlibrary.com), lines 86–90, {DATE}"}])

# ---------------------------------------------------------------- Iceland
GS = "G%C3%ADsla_saga"
ISW = "https://is.wikipedia.org/wiki/Geir%C3%BEj%C3%B3fsfj%C3%B6r%C3%B0ur"
ini("is")
add("is",
    [{"id": "gisla-saga", "title": "Gísla saga", "title_zh": "吉斯利萨迦", "title_orig": "Gísla saga Súrssonar", "author": "Anonymous", "author_zh": "佚名",
      "author_orig": "Anonymous", "year": "13th century", "orig_lang": "non", "form": "Fiction", "public_domain": True, "source_url": W + GS,
      "aliases": ["The Saga of Gísli the Outlaw", "Gísli Súrsson", "Auður Vésteinsdóttir"]}],
    [b.ORIG("is-geirthjofsfjordur", "Geirþjófsfjörður, Arnarfjörður", "阿纳尔峡湾 · 盖尔肖夫斯峡湾（Geirþjófsfjörður）", 65.6688, -23.3402,
            "Geirþjófsfjörður (Wikidata Q1498826, coordinate location)", "https://www.wikidata.org/wiki/Q1498826",
            "A long, narrow fjord, one of the southern arms of Arnarfjörður in the Westfjords; no road leads into it and its farms are all abandoned. It is one of the main scenes of Gísla saga: ruins by the farm river are said to be those of the farm of Auður, the outlaw's wife, and by the saga Gísli was killed on the rock Einhamar, defending himself against the men of Eyjólfur the Grey. A memorial to Gísli Súrsson and Auður Vésteinsdóttir was carved into Einhamar for the Althing festival of 1930",
            "西峡湾阿纳尔峡湾南侧的一条支湾，又长又窄；没有公路通进来，湾里的农庄都已荒废。这里是《吉斯利萨迦》的主要场景之一：农庄小河边的一处废墟，相传是逃犯的妻子奥德的住处；按萨迦所说，吉斯利就是在艾因哈马尔岩（Einhamar）上抵挡“灰色的”埃约尔夫一伙人时被杀的。1930 年阿尔庭千年庆典时，人们在岩上刻了纪念吉斯利和奥德的文字",
            fact_source=ISW + " ; " + W + GS,
            photo=photo("is-geirthjofsfjordur", 0, "Iceland2008-WestFjords5.JPG", "Progresschrome", "CC BY-SA 3.0",
                        "https://creativecommons.org/licenses/by-sa/3.0", "A fjord between steep slopes in the Westfjords of Iceland, the picture Wikidata gives for Geirþjófsfjörður",
                        "冰岛西峡湾陡坡之间的一条峡湾，Wikidata 给盖尔肖夫斯峡湾配的就是这张照片", "Geirþjófsfjörður, Arnarfjörður"))],
    [b.S("is-gisla-s1", "gisla-saga", "is-geirthjofsfjordur", "Gísli's outlawry", "吉斯利的逃亡岁月",
         "Gísli, outlawed for a killing done to avenge his brother-in-law, stays on the run for thirteen years. His wife Aud lives a hard life at Geirthjofsfjord and will not say where he is, even when Eyjolf offers her three hundred pieces of silver. When Gísli is found at last, Aud and their foster-daughter Gudrid fight beside him until he is killed.",
         "吉斯利为一位姻兄弟报仇杀了人，被判为法外之人，一逃就是十三年。妻子奥德在盖尔肖夫斯峡湾过着苦日子，埃约尔夫拿出三百块银子，她也不肯说出丈夫藏在哪里。吉斯利最后还是被找到了；奥德和养女古德丽德同他并肩搏斗，直到他被杀。",
         ["Geirthjofsfjord"], ["盖尔肖夫斯峡湾"], W + GS)])

with open("docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.write("\n".join(credits) + "\n")
print("books 5, places 3, lines 5, photos", len(credits))
