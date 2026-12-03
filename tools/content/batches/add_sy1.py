"""12-03: Syria (tools/selection/sy.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). No Syrian national list was found; as for Egypt, Lebanon and Iraq, the Arab
Writers Union's 105 best Arabic novels of the 20th century (A1) and Banipal's 100 best Arabic novels (A2) count as A
lists, and so do The National's lists of the most important Arabic novels of the 20th and 21st centuries (A3, as in the
Algerian table); the Naguib Mahfouz Medal and the Sheikh Zayed Book Award count as C, as the Mahfouz Medal and the
International Prize for Arabic Fiction do in the Algerian and Egyptian tables. Five books qualify: The Desolate Time
(top ten of A1), No Knives in the Kitchens of This City (A3, Mahfouz Medal), The Epidemic and The Vortex (A1, A3),
Remorse Test (A3, Zayed Award). The Sail and the Storm (A1 only) is taken as a classic under the 12-02 rule for
countries without a national list. All given as scene notes. Places, with the reason for each:
- Mount Qasioun: The Desolate Time's Damascus.  - Citadel of Aleppo: No Knives in the Kitchens of This City.
- Damascus: Remorse Test.  - Latakia: The Sail and the Storm; Hanna Mina's city.
- Quneitra: The Vortex ends with its fall in 1967.
- Mashqita (pilgrimage): Hani al-Rahib's village; the novel's village of al-Shir is not on the map.
The map (data/sy/geo.js) is Natural Earth admin-1 clipped to Syria's outline in the China view by tools/sy_admin1.py:
the Golan, which Natural Earth puts in Israel's Northern District, and the UN buffer zone go to Quneitra; 14
governorates.
Usage: python3 -I tools/content/batches/add_sy1.py <app_dir> tools/content/batches/coords/add_sy1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "sy", DATE)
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
    BK("the-desolate-time", "The Desolate Time", "荒凉的时代", "الزمن الموحش", "Haidar Haidar", "海德尔·海德尔", "1973", "ar", False, ["Az-Zaman al-Muwhish", "al-Zaman al-Muhish"]),
    BK("no-knives-in-the-kitchens", "No Knives in the Kitchens of This City", "这座城市的厨房里没有刀", "لا سكاكين في مطابخ هذه المدينة", "Khaled Khalifa", "哈立德·哈利法", "2013", "ar", False, ["La sakakin fi matabikh hadhihi al-madina", "Sawsan", "Rashid", "Nizar"]),
    BK("the-sail-and-the-storm", "The Sail and the Storm", "帆与风暴", "الشراع والعاصفة", "Hanna Mina", "哈纳·米纳", "1966", "ar", False, ["Sail and Storm", "al-Shira' wa-l-'Asifa", "al-Tarousi"]),
    BK("the-epidemic-rahib", "The Epidemic", "瘟疫", "الوباء", "Hani al-Rahib", "哈尼·拉希卜", "1981", "ar", False, ["al-Waba'", "al-Shir"]),
    BK("the-vortex-kilani", "The Vortex", "漩涡", "الدوامة", "Qamar Kilani", "盖麦尔·基拉尼", "1981", "ar", False, ["al-Dawwama", "The Whirlpool", "Haniyeh", "Samia"]),
    BK("remorse-test", "Remorse Test", "悔恨测试", "اختبار الندم", "Khalil Sweileh", "哈利勒·苏韦利赫", "2017", "ar", False, ["Ikhtibar al-Nadam"]),
]
OLD = []

places = [
    b.ORIG("sy-qasioun", "Mount Qasioun, Damascus", "大马士革卡西永山", *C("sy-qasioun"),
        "Mountain that rises over Damascus to the north-west. Haidar Haidar's The Desolate Time, written after the Arab defeat of June 1967 and published in Beirut in 1973, is seventh on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century; its narrator's memories wander the streets of Damascus in the shadow of Qasioun. Haidar lived from 1936 to 2023. The photo shows Damascus from Mount Qasioun. The pin is the mountain",
        "在大马士革西北耸立的一座山。海德尔·海德尔的《荒凉的时代》写于 1967 年 6 月阿拉伯战败之后，1973 年在贝鲁特出版，在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 7；叙述者的回忆在卡西永山影子下的大马士革街道里游荡。海德尔生于 1936 年，2023 年去世。照片是从卡西永山望见的大马士革。图钉标在山上"),
    b.ORIG("sy-aleppo-citadel", "Citadel of Aleppo", "阿勒颇城堡", *C("sy-aleppo-citadel"),
        "Medieval fortress on a mound at the heart of Aleppo's old city. Khaled Khalifa's No Knives in the Kitchens of This City (2013), which won the Naguib Mahfouz Medal for Literature in 2013 and was shortlisted for the International Prize for Arabic Fiction, is among The National's most important Arabic novels of the 21st century. It follows one Aleppo family from the 1960s to the 2000s, as fear and the ruling party take hold of the city; the narrator's sister Sawsan watches the sunset from the Citadel, which in the civil war became a garrison. Khalifa was born near Aleppo in 1964 and died in Damascus in 2023. The photo shows the Citadel. The pin is the Citadel",
        "阿勒颇老城中心一座土丘上的中世纪城堡。哈立德·哈利法的《这座城市的厨房里没有刀》（2013）获 2013 年纳吉布·马哈福兹文学奖章，入围阿拉伯小说国际奖决选，进了《国民报》“21 世纪最重要的阿拉伯语小说”。小说写阿勒颇一户人家从 20 世纪 60 年代到 21 世纪头十年的经历，恐惧和执政党一点点攫住了这座城；叙述者的姐姐苏珊会在城堡上看日落，内战中城堡成了兵营。哈利法 1964 年生在阿勒颇附近，2023 年在大马士革去世。照片是阿勒颇城堡。图钉标在城堡"),
    b.ORIG("sy-damascus", "Damascus", "大马士革", *C("sy-damascus"),
        "Capital of Syria. Khalil Sweileh's Remorse Test (2017), which won the Sheikh Zayed Book Award for Literature in 2018 and is among The National's most important Arabic novels of the 21st century, takes the reader on a journey around Damascus in the civil war, through ruined streets, memory and the inner damage of the war. Sweileh was born in 1959 in Hasakah, in north-eastern Syria, and studied literature at Damascus University. The photo shows a street in the old city of Damascus. The pin is the city",
        "叙利亚首都。哈利勒·苏韦利赫的《悔恨测试》（2017）获 2018 年谢赫·扎耶德图书奖文学奖，进了《国民报》“21 世纪最重要的阿拉伯语小说”，带读者在内战中的大马士革走一圈，穿过残破的街道、回忆和战争在人心里留下的伤。苏韦利赫 1959 年生在叙利亚东北部的哈塞克，在大马士革大学读文学。照片是大马士革老城的一条街。图钉标在城里"),
    b.ORIG("sy-latakia", "Latakia", "拉塔基亚", *C("sy-latakia"),
        "Syria's main port, on the Mediterranean. Hanna Mina (1924–2018), described as Syria's most prominent writer, was born here, spent his childhood in a village near Iskenderun and came back with his family when Turkey took over the Hatay; he worked as a barber before he was a writer. His second novel, The Sail and the Storm (1966), 14th on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century, is the story of a coastal Syrian city, Latakia, under French rule during the Second World War, and of its seamen; Ghassan Shmeit made it into a film. The photo shows the harbour of Latakia. The pin is the city",
        "叙利亚的主要港口，在地中海边。哈纳·米纳（1924—2018）被称为叙利亚最重要的作家，他生在这里，童年在伊斯肯德伦附近的村子度过，土耳其占了哈塔伊后随家人回到拉塔基亚；当作家之前他做过理发师。他的第二部小说《帆与风暴》（1966）在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 14，写的是二战期间法国统治下的叙利亚海滨城市拉塔基亚和城里的海员；加桑·什米特把它拍成了电影。照片是拉塔基亚港。图钉标在城里"),
    b.ORIG("sy-quneitra", "Quneitra", "库奈特拉", *C("sy-quneitra"),
        "Ruined city in a high valley of the Golan Heights. Founded in Ottoman times as a stop on the caravan road to Damascus, it came under Israeli control on the last day of the Six-Day War, 10 June 1967, and was almost completely destroyed before Israel withdrew in 1974; it now lies in the UN buffer zone and is largely abandoned. Qamar Kilani's The Vortex (1981), on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century and on The National's list of the most important Arabic novels of that century, is set around the 1967 war and reaches its climax with the fall of Quneitra. The photo shows a war-damaged church near the town's central square. The pin is the city",
        "戈兰高地一处高谷里的废城。它建于奥斯曼时代，是去大马士革的商道上的一站；1967 年 6 月 10 日，六日战争的最后一天，落入以色列控制，1974 年以色列撤出前几乎被夷为平地；如今在联合国缓冲区里，基本荒弃。盖麦尔·基拉尼的《漩涡》（1981）进了阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”，也进了《国民报》“20 世纪最重要的阿拉伯语小说”名单，写的是 1967 年战争前后，高潮是库奈特拉的陷落。照片是城中心广场附近一座毁于战火的教堂。图钉标在城里"),
    b.PIL("sy-mashqita", "Mashqita, Latakia: Hani al-Rahib's village", "拉塔基亚省马什基塔：哈尼·拉希卜的村子", *C("sy-mashqita"),
        "Village in the mountains of Latakia province. Hani al-Rahib (1939–2000) was born here to a poor farming family, studied English at Damascus University, took a doctorate at Exeter and taught at Damascus University. His novel The Epidemic (1981), on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century and on The National's list of the most important Arabic novels of that century, follows a hundred years in a village called al-Shir in the countryside of Latakia, where fear passes from generation to generation and military rule grows out of village society. Al-Shir is not on the map, so the pin is the author's village. The photo shows Mashqita Lake and the wooded hills around it",
        "拉塔基亚省山里的一个村子。哈尼·拉希卜（1939—2000）生在这里一户贫苦的农民家，在大马士革大学读英语，在埃克塞特大学读了博士，后来在大马士革大学任教。他的小说《瘟疫》（1981）进了阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”，也进了《国民报》“20 世纪最重要的阿拉伯语小说”名单，写拉塔基亚乡间一个叫希尔的村子一百年的变迁：恐惧一代代传下去，军人统治就从这样的村庄社会里长了出来。地图上找不到希尔，所以图钉标在作者的村子。照片是马什基塔湖和周围的林木山丘",
        ["the-epidemic-rahib"]),
]

lines = [
    b.S("sy-dt-1", "the-desolate-time", "sy-qasioun", "The novel as a whole", "全书",
        "In the years after the defeat of June 1967, the narrator drifts through the streets of Damascus under Mount Qasioun and, in a stream of memories and dreams, goes back over the lives of a circle of secular intellectuals who have turned their backs on tradition and now swing between political theory, drink and love affairs, as the hopes of their generation fall apart.",
        "1967 年 6 月战败后的那几年，叙述者在卡西永山下的大马士革街头游荡，在一串串回忆和梦境里，重新走过一群世俗派知识分子的生活：他们背弃了传统，如今在政治理论、酒和情事之间摇摆，眼看着这一代人的希望一点点破灭。",
        ["Damascus"], ["大马士革"], "https://en.wikipedia.org/wiki/The_Desolate_Time ; https://www.aljazeera.net/blogs/2018/3/27/الزمن-الموحش ; https://www.vetogate.com/5634964"),
    b.S("sy-nk-1", "no-knives-in-the-kitchens", "sy-aleppo-citadel", "The novel as a whole", "全书",
        "An unnamed narrator tells the decline of his family in Aleppo over half a century: a mother sunk in melancholy and regret; his sister Sawsan, who as a student joins a regime militia and informs on her friends, and later turns to religion; his brother Rashid, a violinist who goes to Baghdad during the Iraq War; and their uncle Nizar, a gay musician scorned by half the family. Around them the city they love sinks into fear and decay.",
        "一个没有名字的叙述者讲他家在阿勒颇半个世纪里的衰败：母亲沉浸在忧郁和悔恨里；姐姐苏珊上大学时加入政权的民兵，告发自己的朋友，后来又转向宗教；弟弟拉希德是小提琴手，伊拉克战争时跑去了巴格达；舅舅尼扎尔是同性恋音乐家，被半个家族看不起。他们周围，这座他们深爱的城市沉进了恐惧和腐朽。",
        ["Aleppo"], ["阿勒颇"], "https://www.themodernnovel.org/asia/arab/syria/khaled-khalifa/no-knives-in-the-kitchens-of-this-city ; https://gulfnews.com/entertainment/books/rage-and-shame-in-syria-1.1922870 ; https://glli-us.org/2018/02/02/no-knives-in-the-kitchens-of-this-city/ ; https://csmonitor.com/Books/Book-Reviews/2017/0224/No-Knives-in-the-Kitchen-of-this-City-tells-the-heartbreaking-story-of-Aleppo"),
    b.S("sy-rt-1", "remorse-test", "sy-damascus", "The novel as a whole", "全书",
        "A journalist rides a bus back into Damascus during the civil war and makes his way around the city, past looting, mass graves and one funeral after another, with the Mexican novelist Juan Rulfo, whose Pedro Páramo he has read, imagined in the seat beside him. Online messages with an actress turn into a love that is never returned.",
        "内战中，一个记者坐大巴回到大马士革，在城里四处走动，经过劫掠、乱葬坑和一场接一场的葬礼；他想象读过的《佩德罗·巴拉莫》的作者、墨西哥小说家胡安·鲁尔福就坐在他身边。他和一位女演员在网上往来的消息，变成了一段得不到回应的爱。",
        ["Damascus"], ["大马士革"], "https://en.majalla.com/node/319751/culture-social-affairs/khalil-swaileh-even-when-i-write-love-war-haunts-me ; https://www.thenationalnews.com/arts-culture/books/2026/04/17/syria-independence-day-nine-novels-that-chart-a-nations-modern-history/ ; https://www.zayedaward.ae/previouseditions/winners/sampleuser4/?year=2007"),
    b.S("sy-ss-1", "the-sail-and-the-storm", "sy-latakia", "The novel as a whole", "全书",
        "Muhammad al-Tarousi, a sea captain whose boat has gone down, is stranded on shore in Latakia and opens a café there while he waits for a chance to go back to sea. The Second World War and French rule press on the town; one of his regulars sits up every night to listen to Radio Berlin and swears by Hitler. In the end it is a story of seamen and of the will to beat the sea.",
        "穆罕默德·塔鲁西是个船长，他的船沉了，他被困在拉塔基亚的岸上，开了一家咖啡馆，等着回海上的机会。第二次世界大战和法国统治压在这座城上；他的一个常客每晚都守着听柏林电台，对希特勒深信不疑。说到底，这是海员的故事，是人要战胜大海的意志的故事。",
        ["Latakia"], ["拉塔基亚"], "https://en.wikipedia.org/wiki/Sail_and_Storm ; https://abjjad.com/review/1974337561 ; https://abjjad.com/review/2141356042"),
    b.S("sy-vx-1", "the-vortex-kilani", "sy-quneitra", "The novel as a whole", "全书",
        "The war of 1967 is foretold in a dream of Haniyeh's, which her daughter turns into a painting of a whirlpool with a headless woman circling in it. Through the daily round and the customs of their community, Haniyeh and her daughter Samia each try to find a way to assert themselves, until Quneitra falls, the house is set alight and they leave.",
        "1967 年的战争先是出现在哈尼娅的一个梦里，她女儿把梦画成了一幅画：一个漩涡，一个没有头的女人在里面打转。哈尼娅和女儿萨米娅在日常琐事和乡里的习俗中，各自寻找肯定自我的出路，直到库奈特拉陷落，房子被点着，她们离开了。",
        ["Quneitra"], ["库奈特拉"], "https://foulabook.com/ar/book/الدوامة-pdf-1 ; https://www.thenationalnews.com/arts-culture/books/2026/04/17/syria-independence-day-nine-novels-that-chart-a-nations-modern-history/"),
    b.S("sy-ep-1", "the-epidemic-rahib", "sy-mashqita", "The novel as a whole", "全书",
        "The novel opens with Sheikh Abd al-Jawad al-Khayyat forced to flee with his family in hard times, leaving his baby son Dawud under a broken bridge because he cannot carry him any further. From there it follows the generations of the village of al-Shir over a hundred years, as losses and fear are handed down and, out of village society itself, the military rule that will later govern Syria takes shape.",
        "小说开头，谢赫阿卜杜·贾瓦德·哈亚特在艰难的年月被迫带着全家逃难，因为再也抱不动，把襁褓中的儿子达乌德留在一座断桥下。此后小说跟着希尔村几代人走过一百年：失去和恐惧一代代传下去，日后统治叙利亚的军人政权，就从这样的乡村社会里长了出来。",
        ["al-Shir"], ["希尔村"], "https://sana.sy/culture-and-arts/2613006/ ; https://www.enabbaladi.net/487690/ ; https://www.banipal.co.uk/resources/files/b9-pp32-35_hani_al-raheb_epidemic.pdf"),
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

HEAD = "// Syria, hand-written content (tools/content/batches/add_sy1.py, 2026-12-03).\n"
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
