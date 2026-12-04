"""12-03: Palestine (tools/selection/ps.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Palestinian national
list was found; as for Egypt, Lebanon, Iraq, Syria, Jordan and Saudi Arabia, the Arab Writers Union's 105 best Arabic
novels of the 20th century (A1), Banipal's 100 best Arabic novels (A2) and The National's most important Arabic novels
of the 20th and 21st centuries (A3) count as A lists, and the International Prize for Arabic Fiction, the Naguib Mahfouz
Medal and the Sheikh Zayed Book Award count as C. Five books qualify and are set in the West Bank: Passage to the Plaza
(A1, A2), I Saw Ramallah (Mahfouz Medal, Goodreads), A Mask, the Colour of the Sky (A3, IPAF), The Madmen of Bethlehem
(A3, Sheikh Zayed Award) and Ben-Hur (thegreatestbooks.org, Goodreads). Leaves of Olives, Mahmoud Darwish's collection
with Identity Card, is taken as a recognised classic (no national list, so the 12-02 rule on classics applies).
Places, with the reason for each:
- Old City of Nablus: Bab al-Saha.  - Ramallah: I Saw Ramallah; the hero of A Mask, the Colour of the Sky.
- Deir Ghassana: Barghouti's village, pinned at the municipality of Bani Zeid (no coordinates of its own).
- Bethlehem Psychiatric Hospital: The Madmen of Bethlehem.  - Church of the Nativity: Book First of Ben-Hur.
- Mahmoud Darwish's tomb, Ramallah (author's place): the poem names no place.
Books set in present-day Israel (The Pessoptimist, Destinies) and Jerusalem (Nathan the Wise) are left for Israel.
The map (data/ps/geo.js) is Natural Earth admin-1 (West Bank, Gaza Strip), which matches the outline in the China view.
Usage: python3 -I tools/content/batches/add_ps1.py <app_dir> tools/content/batches/coords/add_ps1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ps", DATE)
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
    BK("passage-to-the-plaza", "Passage to the Plaza", "广场之门", "باب الساحة", "Sahar Khalifeh", "萨哈尔·哈利法", "1990", "ar", False, ["Bab al-Saha", "Door to the Courtyard", "Nuzha", "Samar", "Sitt Zakia"]),
    BK("i-saw-ramallah", "I Saw Ramallah", "我看见了拉姆安拉", "رأيت رام الله", "Mourid Barghouti", "穆里德·巴尔古提", "1997", "ar", False, ["Ra'aytu Ram Allah", "Deir Ghassana"]),
    BK("a-mask-the-colour-of-the-sky", "A Mask, the Colour of the Sky", "天空色的面具", "قناع بلون السماء", "Basim Khandaqji", "巴西姆·汉达克吉", "2023", "ar", False, ["A Mask the Color of the Sky", "Qina' bi-Lawn al-Sama'", "Nur al-Shahdi", "Or Shapira"]),
    BK("madmen-of-bethlehem", "The Madmen of Bethlehem", "伯利恒的疯子们", "مجانين بيت لحم", "Osama Alaysa", "乌萨马·伊萨", "2013", "ar", False, ["The Fools of Bethlehem", "Majaneen Beit Lahem", "Dheisheh"]),
    BK("ben-hur", "Ben-Hur: A Tale of the Christ", "宾虚", None, "Lew Wallace", "卢·华莱士", "1880", "en", True, ["Ben-Hur", "Judah Ben-Hur"]),
    BK("leaves-of-olives", "Leaves of Olives", "橄榄叶", "أوراق الزيتون", "Mahmoud Darwish", "马哈茂德·达尔维什", "1964", "ar", False, ["Awraq al-Zaytun", "Olive Leaves", "Identity Card", "Bitaqat Huwiyya"]),
]
OLD = []

places = [
    b.ORIG("ps-nablus-old-city", "Old City of Nablus", "纳布卢斯老城", *C("ps-nablus-old-city"),
        "The old quarters of Nablus, the largest city of the northern West Bank, with markets, mosques, soap factories and vaulted lanes. Sahar Khalifeh was born in Nablus in 1941; she came back to the city in 1988, after the First Intifada had begun, founded a women's centre there and wrote Bab al-Saha (1990), named after an old quarter of the city. The novel is on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century (70th) and on Banipal's list of the 100 best Arabic novels (91st); Sawad Hussain's English translation, Passage to the Plaza, came out in 2020. The photo shows a street in the old city. The pin is the old city",
        "纳布卢斯是约旦河西岸北部最大的城市，老城里有集市、清真寺、肥皂作坊和带拱顶的小巷。萨哈尔·哈利法 1941 年生在纳布卢斯；第一次起义爆发后，她于 1988 年回到这座城市，在这里创办了一个妇女中心，写出了以老城一个街区命名的《广场之门》（1990）。这部小说在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 70，在 Banipal 杂志“100 部最佳阿拉伯语小说”里排第 91；萨瓦德·侯赛因的英译本 2020 年出版。照片是老城的一条街。图钉标在老城"),
    b.ORIG("ps-ramallah", "Ramallah", "拉姆安拉", *C("ps-ramallah"),
        "City in the hills north of Jerusalem, where most of the Palestinian Authority's offices sit. Mourid Barghouti grew up here; barred from returning after the war of 1967, he came back in 1996 after thirty years and wrote about it in I Saw Ramallah (1997), which won the Naguib Mahfouz Medal for Literature in 1997 and was translated into English by Ahdaf Soueif in 2000. Basim Khandaqji, born in Nablus in 1983, wrote A Mask, the Colour of the Sky (2023) in an Israeli prison; its hero is an archaeologist from a refugee camp in Ramallah, and it won the International Prize for Arabic Fiction in 2024 and is among The National's most important Arabic novels of the 21st century. Khandaqji was released in a prisoner exchange in 2025. The photo shows Ramallah from a hillside. The pin is the city",
        "耶路撒冷以北山间的城市，巴勒斯坦民族权力机构的大多数机关设在这里。穆里德·巴尔古提在这里长大；1967 年战争之后他被挡在外面不能回来，三十年后的 1996 年才回到这里，写成《我看见了拉姆安拉》（1997），这本书获 1997 年纳吉布·马哈福兹文学奖章，2000 年由阿赫达芙·苏伊夫译成英文。1983 年生在纳布卢斯的巴西姆·汉达克吉在以色列的监狱里写出了《天空色的面具》（2023），主人公是拉姆安拉一个难民营里的考古学者；这部小说获 2024 年阿拉伯小说国际奖，也进了《国民报》“21 世纪最重要的阿拉伯语小说”。汉达克吉在 2025 年的换俘中获释。照片是从山坡上望见的拉姆安拉。图钉标在城里"),
    b.ORIG("ps-deir-ghassana", "Deir Ghassana (Bani Zeid)", "代尔加萨奈（巴尼宰德）", *C("ps-deir-ghassana"),
        "Hill village north-west of Ramallah, home of the Barghouti clan; in 1966 it was joined with neighbouring Beit Rima into the municipality of Bani Zeid. Mourid Barghouti was born here in 1944, and his return journey in I Saw Ramallah (1997) takes him back to the village of his birth after thirty years of exile. Deir Ghassana has no coordinates of its own in the sources used, so the pin is the municipality of Bani Zeid. The photo shows the mosque of Bani Zeid. The pin is the municipality",
        "拉姆安拉西北山上的村子，是巴尔古提家族的故乡；1966 年它和邻村贝特里马合并为巴尼宰德市镇。穆里德·巴尔古提 1944 年生在这里，《我看见了拉姆安拉》（1997）里，流亡三十年后的归途也把他带回了这个出生的村子。所用的资料里查不到代尔加萨奈本身的坐标，所以图钉标在巴尼宰德市镇。照片是巴尼宰德的清真寺。图钉标在市镇"),
    b.ORIG("ps-bethlehem-psychiatric-hospital", "Bethlehem Psychiatric Hospital", "伯利恒精神病院", *C("ps-bethlehem-psychiatric-hospital"),
        "Hospital on the south-western edge of Bethlehem, next to Dheisheh refugee camp. Its main building went up in 1898 as an orphanage; the British Mandate authorities turned it into a hospital for mentally ill men in 1922, and under Jordanian rule it became a psychiatric hospital for men and women in 1957. Osama Alaysa, born in 1963 and raised in Dheisheh, wrote The Madmen of Bethlehem (2013) about the people he knew inside and outside its walls; the book won the Sheikh Zayed Book Award for literature in 2015 and is among The National's most important Arabic novels of the 21st century. The photo shows the main building. The pin is the hospital",
        "伯利恒西南边上的医院，紧挨着德海舍难民营。它的主楼 1898 年建成，最初是一所孤儿院；1922 年英国委任统治当局把它改成男性精神病人的医院，1957 年约旦治下又改为收治男女病人的精神病院。1963 年出生、在德海舍长大的乌萨马·伊萨，把他在院墙内外认识的人写进了《伯利恒的疯子们》（2013）；这本书获 2015 年谢赫·扎耶德图书奖文学奖，也进了《国民报》“21 世纪最重要的阿拉伯语小说”。照片是医院主楼。图钉标在医院"),
    b.ORIG("ps-church-of-the-nativity", "Church of the Nativity, Bethlehem", "伯利恒圣诞教堂", *C("ps-church-of-the-nativity"),
        "Basilica built over the grotto that Christian tradition holds to be the birthplace of Jesus; the first church on the site dates from the fourth century, and in 2012 it became the first Palestinian site on UNESCO's World Heritage List. The first book of Lew Wallace's Ben-Hur: A Tale of the Christ (1880) follows the three Magi to Bethlehem, where Mary, finding no room at the inn, gives birth in a cave on a hillside. Wallace finished the novel in Santa Fe while governor of New Mexico Territory; it outsold Uncle Tom's Cabin to become the best-selling American novel of the 19th century, and stayed top of the American list until Gone with the Wind. The photo shows Manger Square and the church. The pin is the church",
        "建在一座岩洞之上的大教堂，基督教传统认为耶稣就降生在这座岩洞里；这里的第一座教堂建于 4 世纪，2012 年它成为第一处列入联合国教科文组织世界遗产名录的巴勒斯坦遗址。卢·华莱士的《宾虚》（1880）第一卷跟着三位博士来到伯利恒：玛利亚在客店找不到住处，在山坡上的一个洞里生下了孩子。华莱士是在新墨西哥领地总督任上，在圣菲写完这部小说的；它的销量超过了《汤姆叔叔的小屋》，成为 19 世纪最畅销的美国小说，一直到《飘》出版才被超过。照片是马槽广场和教堂。图钉标在教堂"),
    b.PIL("ps-darwish-museum", "Ramallah: Mahmoud Darwish's tomb", "拉姆安拉：马哈茂德·达尔维什墓", *C("ps-darwish-museum"),
        "Mahmoud Darwish (1941–2008), regarded as Palestine's national poet, was born in al-Birwa in Galilee, a village destroyed in 1948, and grew up in what became Israel. His second collection, Leaves of Olives (Haifa, 1964), contains Identity Card; when he read it to a crowd in a Nazareth cinema on 1 May 1965, it spread across Israel and the Arab world within days. He later joined the PLO, wrote the Palestinian Declaration of Independence of 1988 and settled in Ramallah. He died in Houston in August 2008 and was buried beside Ramallah's Palace of Culture, on a hill facing Jerusalem; the museum around his tomb opened on the fourth anniversary of his death. The poem names no place, so the pin is the poet's tomb. The photo shows the tomb",
        "马哈茂德·达尔维什（1941—2008）被看作巴勒斯坦的民族诗人，生在加利利的比尔瓦村，那个村子在 1948 年被毁，他是在后来成为以色列的土地上长大的。他的第二部诗集《橄榄叶》（1964 年在海法出版）收有《身份证》；1965 年 5 月 1 日他在拿撒勒一家电影院里对着人群朗读这首诗，几天之内它就传遍了以色列和阿拉伯世界。他后来加入巴解组织，起草了 1988 年的《巴勒斯坦独立宣言》，晚年定居拉姆安拉。2008 年 8 月他在休斯敦去世，葬在拉姆安拉文化宫旁一座面朝耶路撒冷的山上；围着墓建起的纪念馆在他去世四周年那天开放。诗里没有点出地名，所以图钉标在诗人的墓。照片是诗人的墓",
        ["leaves-of-olives"]),
]

lines = [
    b.S("ps-pp-1", "passage-to-the-plaza", "ps-nablus-old-city", "The novel as a whole", "全书",
        "In the first years of the Intifada, Bab al-Saha, an old quarter of Nablus, lives under curfews and night raids. Nuzha, a young woman shunned by her neighbours, lives alone in a house the quarter calls disreputable; Samar, a hopeful young graduate, goes round with a questionnaire on how the uprising has changed women's lives; Sitt Zakia, the pious midwife, has little interest in it. As the uprising goes on, Nuzha's house becomes a refuge, and the three women's lives cross.",
        "第一次起义的头几年，纳布卢斯的老街区“广场之门”生活在宵禁和夜间搜捕之中。被街坊排斥的年轻女子努兹哈一个人住在一栋街区里人人说名声不好的房子里；满怀希望的大学毕业生萨马尔拿着问卷四处走访，想知道起义给女人的生活带来了什么变化；虔诚的接生婆扎基娅大婶却对此没什么兴趣。随着起义持续下去，努兹哈的房子成了避难之所，三个女人的命运交织在一起。",
        ["Bab al-Saha"], ["广场之门"], "https://www.arabnews.com/node/1676326/lifestyle ; https://qantara.de/en/article/book-review-sahar-khalifehs-passage-plaza-its-all-question-timing ; https://www.middleeasteye.net/discover/passage-plaza-sahar-khalifeh-palestinian-women ; https://caravanmagazine.in/bookshelf/passage-to-the-plaza"),
    b.S("ps-isr-1", "i-saw-ramallah", "ps-ramallah", "The book as a whole", "全书",
        "In 1966 Barghouti leaves to study at Cairo University; after the war of 1967 he is refused entry home, and thirty years of exile follow, including his expulsion from Egypt under Sadat and years in Budapest. In 1996 he is at last allowed to cross the Allenby Bridge to Ramallah, where he grew up. His account of the return is also a record of what permits, closures, long detentions and the spread of settlements have done to Palestinian life.",
        "1966 年巴尔古提离家去开罗大学读书；1967 年战争之后他回不了家，此后是三十年的流亡，其间他在萨达特时代被逐出埃及，又在布达佩斯住了多年。1996 年他终于获准走过艾伦比桥，回到他长大的拉姆安拉。他写这次归来，也记下了通行证、封锁、长时间的扣留和不断扩张的定居点给巴勒斯坦人的生活带来了什么。",
        ["Ramallah"], ["拉姆安拉"], "https://en.wikipedia.org/wiki/I_Saw_Ramallah"),
    b.S("ps-isr-2", "i-saw-ramallah", "ps-deir-ghassana", "The village of his birth", "出生的村子",
        "From Ramallah the returning poet goes on to Deir Ghassana, the village where he was born, the last stage of a journey home after thirty years in which his country has gone on living without him.",
        "从拉姆安拉出发，归来的诗人又去了他出生的村子代尔加萨奈；这是他三十年后回家之旅的又一站，而这三十年里，故乡在没有他的日子里照样过了下去。",
        ["Deir Ghassana"], ["代尔加萨奈"], "https://en.wikipedia.org/wiki/I_Saw_Ramallah ; https://en.wikipedia.org/wiki/Bani_Zeid_al-Gharbia"),
    b.S("ps-mask-1", "a-mask-the-colour-of-the-sky", "ps-ramallah", "The novel as a whole", "全书",
        "Nur al-Shahdi, an archaeology graduate living in a refugee camp in Ramallah, light-featured and fluent in Hebrew, dreams of writing a novel about Mary Magdalene. In the pocket of a second-hand coat he finds the blue Israeli identity card of an Ashkenazi man, Or Shapira, and slips into his identity: as Or he works in Jerusalem and then joins an archaeological dig near Megiddo, at the kibbutz of Mishmar HaEmek; the deeper he goes into the mask, the wider the rift between Nur and Or.",
        "努尔·沙赫迪是住在拉姆安拉一个难民营里的考古系毕业生，长相偏白，希伯来语流利，梦想写一部关于抹大拉的玛利亚的小说。他在一件二手外套的口袋里发现了一个阿什肯纳兹犹太人奥尔·沙皮拉的蓝色以色列身份证，便顶替了这个身份：他以奥尔的名字在耶路撒冷做事，后来加入了米吉多附近米什马尔埃梅克基布兹的一处考古发掘；面具戴得越深，努尔和奥尔之间的裂缝就越大。",
        ["Ramallah"], ["拉姆安拉"], "https://arabicfiction.org/en/node/2240 ; https://en.wikipedia.org/wiki/A_Mask,_the_Colour_of_the_Sky ; https://arablit.org/2026/04/02/in-the-details-masks-memory-and-narrative-defiance/ ; https://english.ahram.org.eg/NewsContentMulti/566877/Multimedia.aspx ; https://themarkaz.org/bassem-khandaqjis-prize-winning-novel-of-palestinian-resistance/"),
    b.S("ps-mb-1", "madmen-of-bethlehem", "ps-bethlehem-psychiatric-hospital", "The book as a whole", "全书",
        "Not a novel in the usual shape: Alaysa mixes reportage, memoir, history and tales to tell of the people he met inside and outside the walls of the mental hospital beside Dheisheh camp, where he was born, setting folk legend beside the bitter facts of Palestinian life, and asking who in this land is truly mad and who only claims to be sane.",
        "这不是通常样子的小说：伊萨把新闻报道、回忆、历史和传说揉在一起，讲他在德海舍难民营旁那座精神病院的院墙内外遇到的人；他生在这个难民营。民间传说和巴勒斯坦生活的苦涩现实被放在一起，他追问的是：在这片土地上，谁才是真正的疯子，谁只是自称清醒。",
        ["Dheisheh"], ["德海舍"], "https://diwanalarab.com/%D9%85%D8%AC%D8%A7%D9%86%D9%8A%D9%86-%D8%A3%D8%B3%D8%A7%D9%85%D8%A9.html ; https://aawsat.com/node/335061 ; https://www.jarir.com/sa-en/arabic-books-jrb5000006552.html"),
    b.S("ps-bh-1", "ben-hur", "ps-church-of-the-nativity", "Book First: the Nativity", "第一卷：降生",
        "The novel opens with the three Magi, guided to Bethlehem to hear of the birth of Christ. Joseph and Mary find no room at the inn, and the child is born in a cave on the hillside, where shepherds come to see him. Years later Judah Ben-Hur, a Jewish prince of Jerusalem, is falsely accused of trying to kill the Roman governor and sent into slavery; he becomes a champion charioteer, and his hunger for revenge gives way to faith after he witnesses the Crucifixion.",
        "小说从三位博士开篇，他们被引到伯利恒，得知基督降生的消息。约瑟和玛利亚在客店找不到住处，孩子生在山坡上的一个洞里，牧羊人赶来看他。多年以后，耶路撒冷的犹太王子犹大·宾虚被诬陷谋刺罗马总督，沦为奴隶；他成了战车竞赛的冠军，而在亲眼看到耶稣被钉十字架之后，复仇之心化成了信仰。",
        ["Bethlehem"], ["伯利恒"], "https://en.wikipedia.org/wiki/Ben-Hur:_A_Tale_of_the_Christ"),
    b.S("ps-lo-1", "leaves-of-olives", "ps-darwish-museum", "Identity Card", "《身份证》",
        "The speaker, an Arab labourer who works in a quarry and has eight children with a ninth on the way, stands before an official filling in his identity card and keeps telling him to record that he is an Arab. He has no title, only roots older than the state; the orchards of his ancestors have been taken, leaving the family only rocks. He hates no one, he says, but the official should beware his hunger and his anger.",
        "诗中说话的人是一个在采石场做工的阿拉伯劳工，有八个孩子，第九个也快出生了。他站在一个替他填身份证的官员面前，一遍遍地要对方记下：他是阿拉伯人。他没有头衔，只有比这个国家更古老的根；祖辈的果园被夺走了，一家人只剩下石头。他说他不恨任何人，但那个官员该当心他的饥饿和愤怒。",
        ["identity card"], ["身份证"], "https://en.wikipedia.org/wiki/Mahmoud_Darwish ; https://www.nybooks.com/articles/2020/02/27/mahmoud-darwish-this-land-is-mine/ ; https://greenleft.org.au/node/45818"),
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

HEAD = "// Palestine, hand-written content (tools/content/batches/add_ps1.py, 2026-12-03).\n"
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
