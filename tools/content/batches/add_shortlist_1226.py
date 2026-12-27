"""12-26: six books from the novel-settings gap list (docs/novel-settings-gaps-uk-us-fr-1226.md), each with one place.
Ayla's rules for this batch: only a writer's most representative books; one best place a book; no pin on a whole city.

Run from the repo root:  python3 -I tools/content/batches/add_shortlist_1226.py <work_dir>
<work_dir> holds dl/<place id>__<n>.jpg (960 px thumbnails from Wikimedia Commons) and peau-fr-ch1.txt (the text of
fr.wikisource "La Peau de chagrin/1855/Chapitre 1"). Gutenberg texts 974, 5998 and 1307 are read from cache/pg.
"""
import subprocess, sys
sys.path.insert(0, "tools/content")
import batchlib as b

WORK = sys.argv[1]
DATE = "2026-12-26"
W = "https://en.wikipedia.org/wiki/"
C = "https://commons.wikimedia.org/wiki/File:"
MARK = "12-26: six books from the novel-settings gap list, one place each (tools/content/batches/add_shortlist_1226.py)"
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

# ---------------------------------------------------------------- United Kingdom
b.init(app_dir=".", tx_dir="cache/pg", country="uk", date=DATE)
uk_books = [
    {**b.B("secret-agent", "The Secret Agent", "间谍", "Joseph Conrad", "约瑟夫·康拉德", "1907", 974, form="Fiction"),
     "aliases": ["A Simple Tale", "Verloc", "密探"], "words": 90300},
    {**b.B("waverley", "Waverley", "威弗利", "Walter Scott", "司各特", "1814", 5998, form="Fiction"),
     "aliases": ["'Tis Sixty Years Since", "威弗莱"], "words": 210100, "words_est": True},
    {"id": "trainspotting", "title": "Trainspotting", "title_zh": "猜火车", "author": "Irvine Welsh", "author_zh": "欧文·威尔士",
     "year": "1993", "orig_lang": "en", "form": "Fiction", "public_domain": False, "source_url": W + "Trainspotting_(novel)",
     "aliases": ["Renton", "Begbie"]},
]
uk_places = [
    b.ORIG("uk-royal-observatory-greenwich", "Royal Observatory, Greenwich", "格林尼治皇家天文台", 51.4770, -0.0147,
           "Royal Observatory, Greenwich (Wikipedia)", W + "Royal_Observatory,_Greenwich",
           "The observatory on the hill in Greenwich Park, now kept almost wholly as a museum. On 15 February 1894 the French anarchist Martial Bourdin, aged 26, was killed in the park near the building when the bomb he was carrying went off. Joseph Conrad used the incident in The Secret Agent (1907), where Mr Vladimir orders Verloc to blow up the Observatory",
           "格林尼治公园山上的天文台，如今几乎完全作为博物馆保留。1894 年 2 月 15 日，26 岁的法国无政府主义者马夏尔·布尔丹在天文台附近的公园里被自己携带的炸弹炸死。康拉德把这件事写进了《间谍》（1907）：书中弗拉基米尔先生命令维洛克去炸天文台",
           fact_source=W + "Royal_Observatory,_Greenwich ; " + W + "The_Secret_Agent",
           photo=photo("uk-royal-observatory-greenwich", 1, "Royal observatory Greenwich.JPG", "Adusha", "CC BY-SA 3.0",
                       "https://creativecommons.org/licenses/by-sa/3.0", "The red-brick buildings and dome of the Royal Observatory, Greenwich",
                       "格林尼治皇家天文台的红砖楼和圆顶", "Royal Observatory, Greenwich")),
    b.ORIG("uk-holyrood-palace", "Holyrood Palace, Edinburgh", "爱丁堡 · 荷里路德宫", 55.9525, -3.1725,
           "Holyrood Palace (Wikipedia)", W + "Holyrood_Palace",
           "The royal palace in Edinburgh where Charles Edward Stuart set up court for six weeks in September and October 1745, during the Jacobite rising. In Waverley, Edward Waverley is brought here under guard, waits in the long gallery hung with portraits of kings, and meets the Prince",
           "爱丁堡的王宫。1745 年詹姆斯党起义期间，查理·爱德华·斯图亚特王子在这里设朝六周（9 月至 10 月）。《威弗利》里，爱德华·威弗利被押送到这里，在挂满历代国王画像的长廊里等候，随后见到了王子",
           fact_source=W + "Holyrood_Palace ; " + W + "Waverley_(novel)",
           photo=photo("uk-holyrood-palace", 0, "Holyrood Palace - aerial - 2025-04-19 01 (cropped).jpg", "瑞丽江的河水", "CC BY-SA 4.0",
                       "https://creativecommons.org/licenses/by-sa/4.0", "Holyrood Palace and its forecourt seen from the air",
                       "从空中看荷里路德宫和宫前广场", "Holyrood Palace, Edinburgh")),
    b.ORIG("uk-leith-central-station", "Leith Central station, Leith Walk", "利斯 · 利斯中央车站旧址", 55.9703, -3.1716,
           "Leith Central railway station (Wikipedia)", W + "Leith_Central_railway_station",
           "The terminal building and clock of the old Leith Central station, at the foot of Leith Walk. The station closed completely in 1972 and stood derelict; in the 1980s it was notorious as a haunt of drug addicts, which inspired a key scene of Trainspotting and gave the novel its title. The train shed has since been demolished; a supermarket and a soft-play centre stand where the platforms were",
           "利斯大道尽头的老利斯中央车站，站房和大钟还在。车站 1972 年彻底关闭，随后荒废；八十年代这里因吸毒者聚集而出名，《猜火车》里关键的一场由此而来，书名也出自这里。车棚后来拆除，原来的站台处如今是一家超市和一处儿童游乐场",
           fact_source=W + "Leith_Central_railway_station ; " + W + "Trainspotting_(novel)",
           photo=photo("uk-leith-central-station", 0, "Leith Central Station.jpg", "LHOON", "CC BY-SA 2.0",
                       "https://creativecommons.org/licenses/by-sa/2.0", "The curved terminal building and clock tower of Leith Central station",
                       "利斯中央车站的弧形站房和钟楼", "Leith Central station, Leith Walk")),
]
uk_lines = [
    b.L("uk-sa-1", "secret-agent", "uk-royal-observatory-greenwich", "Chapter 4, Ossipon reads the newspaper", "第 4 章，奥西彭读报",
        b.prose(974, '"Ah! Here it is.', 'hardly credible."'), ["Greenwich Park", "Observatory"], 974),
    b.L("uk-wav-1", "waverley", "uk-holyrood-palace", "Volume 2, Chapter 10, The Journey is Continued", "第 2 卷第 10 章《继续赶路》",
        b.paras(5998, ("Ere they approached the city", "interior of the building."),
                ("A long, low, and ill-proportioned gallery", "rapidly approaching.")), ["palace of Holyrood"], 5998),
    b.S("uk-trainspotting-s1", "trainspotting", "uk-leith-central-station", "Section 6, Home", "第 6 部分《回家》",
        "Renton comes home to Leith for Christmas and meets Begbie. In the disused Leith Central station they come across Begbie's alcoholic father, and afterwards Begbie beats up an innocent man.",
        "伦顿回利斯过圣诞，遇上了贝格比。在废弃的利斯中央车站里，两人撞见了贝格比酗酒的父亲；之后贝格比把一个无辜的路人打了一顿。",
        ["Leith Central station"], ["利斯中央车站"], W + "Trainspotting_(novel)"),
]
b.append(b.data("books.js"), uk_books, MARK)
b.append(b.data("places.js"), uk_places, MARK)
b.append(b.data("lines.js"), uk_lines, MARK)

# ---------------------------------------------------------------- United States
b.init(app_dir=".", tx_dir="cache/pg", country="us", date=DATE)
us_books = [
    {"id": "us-cuckoos-nest", "title": "One Flew Over the Cuckoo's Nest", "title_zh": "飞越疯人院", "author": "Ken Kesey", "author_zh": "肯·凯西",
     "year": "1962", "orig_lang": "en", "form": "Fiction", "public_domain": False, "source_url": W + "One_Flew_Over_the_Cuckoo%27s_Nest_(novel)",
     "aliases": ["飞越杜鹃窝", "McMurphy", "Nurse Ratched"]},
    {"id": "us-fear-and-loathing", "title": "Fear and Loathing in Las Vegas", "title_zh": "惧恨拉斯维加斯", "author": "Hunter S. Thompson",
     "author_zh": "亨特·S. 汤普森", "year": "1971", "orig_lang": "en", "form": "Fiction", "public_domain": False,
     "source_url": W + "Fear_and_Loathing_in_Las_Vegas", "aliases": ["A Savage Journey to the Heart of the American Dream", "Raoul Duke", "赌城风情画"]},
]
us_places = [
    b.P("us-oregon-state-hospital", "Oregon State Hospital, Salem", "塞勒姆 · 俄勒冈州立医院", 44.9398, -123.0035,
        "Oregon State Hospital (Wikipedia)", W + "Oregon_State_Hospital", "film_location",
        adaptation={"title": "One Flew Over the Cuckoo's Nest", "year": 1975, "kind": "电影"},
        scene="片中的精神病院：米洛斯·福尔曼的电影就在这所真实的州立精神病院里拍摄，院长准许剧组进入楼内和院区。医院 1883 年启用，是俄勒冈州仍在运作的最老的精神病院；老楼大部分已经拆除，保留下来的中央部分如今是精神健康博物馆。小说只说故事发生在俄勒冈的一所精神病院，没有写院名",
        scene_en="this is the hospital of the film. Miloš Forman shot it inside this working state psychiatric hospital and on its grounds, with the superintendent's leave. The hospital opened in 1883 and is the oldest still operating in Oregon; most of the old building has been demolished, and the central part that was kept now houses a mental health museum. The novel says only that its hospital is in Oregon and gives it no name",
        fact_source=W + "Oregon_State_Hospital ; " + W + "One_Flew_Over_the_Cuckoo%27s_Nest_(film)",
        book_ids=["us-cuckoos-nest"],
        photo=photo("us-oregon-state-hospital", 0, "OSH-JoshPartee-8840-west-facade.jpg", "Josh Partee", "CC BY-SA 2.5",
                    "https://creativecommons.org/licenses/by-sa/2.5", "The red-brick west front of the Oregon State Hospital in Salem",
                    "塞勒姆俄勒冈州立医院的红砖西立面", "Oregon State Hospital, Salem")),
    b.ORIG("us-circus-circus", "Circus Circus, Las Vegas Strip", "拉斯维加斯 · 马戏团赌场酒店（Circus Circus）", 36.1369, -115.1633,
           "Circus Circus Las Vegas (Wikipedia)", W + "Circus_Circus_Las_Vegas",
           "The hotel and casino on the northern Las Vegas Strip that Raoul Duke and Dr. Gonzo wander through in Fear and Loathing in Las Vegas. Hunter S. Thompson gave it one of the book's best-known lines, and it is still in business",
           "拉斯维加斯大道北段的赌场酒店。《惧恨拉斯维加斯》里，劳尔·杜克和贡佐医生曾在这里游荡；亨特·汤普森为它写下了全书最有名的句子之一。酒店至今仍在营业",
           fact_source=W + "Circus_Circus_Las_Vegas ; " + W + "Fear_and_Loathing_in_Las_Vegas",
           photo=photo("us-circus-circus", 0, "Las Vegas Circus Circus P4220697.jpg", "Alexander Migl", "CC BY-SA 4.0",
                       "https://creativecommons.org/licenses/by-sa/4.0", "The pink entrance canopy of Circus Circus in Las Vegas",
                       "拉斯维加斯马戏团赌场酒店的粉色入口顶棚", "Circus Circus, Las Vegas Strip")),
]
us_lines = [
    b.S("us-fear-s1", "us-fear-and-loathing", "us-circus-circus", "The first days in Las Vegas", "初到拉斯维加斯的几天",
        "Raoul Duke and his attorney, Dr. Gonzo, have driven from Los Angeles to cover the Mint 400 race. After an early look at the course they inhale ether and wander around Circus Circus in a stupor; when the mescaline Gonzo took earlier begins to work on him, the two leave.",
        "劳尔·杜克和他的律师贡佐医生从洛杉矶开车来报道 Mint 400 越野赛。提前看过赛场之后，两人吸了乙醚，昏昏沉沉地在马戏团赌场酒店里游荡；等贡佐先前吞下的麦司卡林开始发作，他们才离开。",
        ["Circus Circus"], ["马戏团赌场酒店"], W + "Fear_and_Loathing_in_Las_Vegas"),
]
b.append(b.data("books.js"), us_books, MARK)
b.append(b.data("places.js"), us_places, MARK)
b.append(b.data("lines.js"), us_lines, MARK)

# ---------------------------------------------------------------- France
b.init(app_dir=".", tx_dir="cache/pg", country="fr", date=DATE)
fr = open(f"{WORK}/peau-fr-ch1.txt", encoding="utf-8").read().replace("\xa0", " ")
i, end = fr.index("Vers la fin du mois d’octobre"), "sous le nom de numéro 36."
orig = fr[i:fr.index(end, i) + len(end)]
assert "\n" not in orig
en = b.prose(1307, "Towards the end of the month of October 1829", "without too much deliberation.")
zh = "去年十月底，一个年轻人走进王宫，正是各家赌场开门的时候：法律保护这种本质上可以课税的嗜好，准许它们按时营业。他没怎么犹豫，就登上了那家人称“36 号”的赌馆的楼梯。"
fr_books = [
    {"id": "fr-peau-de-chagrin", "title": "The Magic Skin", "title_zh": "驴皮记", "title_orig": "La Peau de chagrin", "author": "Honoré de Balzac",
     "author_zh": "奥诺雷·德·巴尔扎克", "author_orig": "Honoré de Balzac", "year": "1831", "orig_lang": "fr", "form": "Fiction", "public_domain": True,
     "source_url": "https://fr.wikisource.org/wiki/La_Peau_de_chagrin/1855", "aliases": ["The Wild Ass's Skin", "Raphaël de Valentin"],
     "words": 96800, "words_est": True},
]
fr_places = [
    b.ORIG("fr-palais-royal", "Palais-Royal, Paris", "巴黎 · 王宫（Palais-Royal）", 48.8633, 2.3369,
           "Palais-Royal (Wikipedia)", W + "Palais-Royal",
           "The palace, garden and arcaded galleries where La Peau de chagrin opens: Raphaël de Valentin climbs the stairs of gaming-house number 36 and loses his last coin, then walks out towards the Pont Royal meaning to drown himself. The galleries once had gambling rooms on their upper floors",
           "《驴皮记》开场的地方：王宫连同它的花园和拱廊。拉法埃尔·德·瓦朗坦登上 36 号赌馆的楼梯，输掉了最后一枚金币，然后朝皇家桥走去，打算投河。当年拱廊的楼上开着赌场",
           fact_source=W + "La_Peau_de_chagrin ; " + W + "Palais-Royal",
           photo=photo("fr-palais-royal", 0, "Jardin du Palais-Royal, 30 August 2013.jpg", "Beata Poznań", "CC BY-SA 3.0",
                       "https://creativecommons.org/licenses/by-sa/3.0", "The garden front and arcades of the Palais-Royal in Paris",
                       "巴黎王宫朝向花园的一面和拱廊", "Palais-Royal, Paris")),
]
for h, t in (("Palais-Royal", orig), ("Palais-Royal", en), ("王宫", zh)):
    assert h in t
fr_lines = [
    {"id": "fr-pdc-1", "book_id": "fr-peau-de-chagrin", "place_ids": ["fr-palais-royal"], "location": "Part 1, The Talisman, opening",
     "location_zh": "第一部《护符》开篇", "text_zh": zh, "status": "draft", "translation": "Ellen Marriage", "text_orig": orig,
     "highlight_orig": ["Palais-Royal"], "highlight_en": ["Palais-Royal"], "highlight_zh": ["王宫"], "text_en": en,
     "checked": f"fr.wikisource, La Peau de chagrin/1855/Chapitre 1, and Project Gutenberg #1307, {DATE}; the 1855 text has \"octobre dernier\" where the translation, made from another edition, has \"October 1829\""},
]
b.append(b.data("books.js"), fr_books, MARK)
b.append(b.data("places.js"), fr_places, MARK)
b.append(b.data("lines.js"), fr_lines, MARK)

with open("docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.write("\n".join(credits) + "\n")
print("books 6, places 6, lines 5, photos", len(credits))
