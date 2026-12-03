"""12-02: Pakistan (tools/selection/pk.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). Two lists from Dawn: Rauf Parekh's 100 best Urdu books (2015, not ranked) and
the 10 best Urdu novels (2014, ten picks in date order, so every one of them is in the top ten). The six Pakistani
novels on the second list qualify; Aangan has no place we could confirm and waits. Kipling's Kim, which qualifies in
the India table, belongs here: it opens on the Zam-Zammah gun in Lahore. All given as scene notes. Places:
- Karachi: the 1950s slums of Khuda Ki Basti.
- Lyari, Karachi: Chakiwara, the neighbourhood of Chakiwara mein Visaal.
- Lahore: Zakir, the history professor of Basti, lives here.
- Bagh-e-Jinnah, Lahore: the park whose 1970s life Raja Gidh recalls.
- Qissa Khwani Bazaar, Peshawar: the 1930 massacre in Udaas Naslain.
- Zamzama gun, Lahore: the opening of Kim.
The map (data/pk/geo.js) is Natural Earth admin-1, which matches Pakistan's outline in the China view exactly; the
Federally Administered Tribal Areas are merged into Khyber Pakhtunkhwa, as they were in 2018.
Usage: python3 -I tools/content/batches/add_pk1.py <app_dir> tools/content/batches/coords/add_pk1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "pk", DATE)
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
    BK("khuda-ki-basti", "God's Own Land", "真主之城", "Khuda Ki Basti", "Shaukat Siddiqui", "绍卡特·西迪基", "1957", "ur", False, ["Khuda Ki Basti", "Sultana", "Annu"]),
    BK("basti-intizar-husain", "Basti", "巴斯蒂", None, "Intizar Husain", "因提扎尔·侯赛因", "1979", "ur", False, ["Zakir", "Rupnagar"]),
    BK("udaas-naslain", "The Weary Generations", "疲惫的一代", "Udaas Naslain", "Abdullah Hussain", "阿卜杜拉·侯赛因", "1963", "ur", False, ["Udaas Naslain", "Udaas Naslen", "Naeem", "Roshanpur"]),
    BK("raja-gidh", "Raja Gidh", "秃鹫王", None, "Bano Qudsia", "巴诺·古德西娅", "1981", "ur", False, ["King Vulture"]),
    BK("chakiwara-mein-visaal", "Love in Chakiwara", "恰基瓦拉的约会", "Chakiwara mein Visaal", "Muhammad Khalid Akhtar", "穆罕默德·哈立德·阿赫塔尔", "1964", "ur", False, ["Chakiwara mein Visaal", "Chakiwara Main Visal", "Kattar", "Changezi"]),
    BK("kim-kipling", "Kim", "基姆", None, "Rudyard Kipling", "拉迪亚德·吉卜林", "1901", "en", True, ["Zam-Zammah", "Wonder House", "the Great Game"]),
]
OLD = []

places = [
    b.ORIG("pk-karachi", "Karachi", "卡拉奇", *C("pk-karachi"),
        "Largest city of Pakistan, on the Arabian Sea, and the country's first federal capital after 1947. Shaukat Siddiqui's Khuda Ki Basti (1957), a modern classic of Urdu, is set in the slums of Karachi and Lahore built after independence; Pakistan Television adapted it as a serial in 1969 and again in 1974. The photo shows Saddar Bazaar in about 1890. The pin is the city",
        "巴基斯坦第一大城，濒临阿拉伯海，1947 年建国后的第一个首都。绍卡特·西迪基的《真主之城》（1957）是乌尔都语的现代经典，写的是建国后在卡拉奇和拉合尔出现的贫民窟；巴基斯坦电视台 1969 年、1974 年两度把它拍成电视剧。照片是约 1890 年的萨达尔集市。图钉标在城里"),
    b.ORIG("pk-lyari", "Lyari, Karachi", "卡拉奇利亚里", *C("pk-lyari"),
        "One of the oldest and most densely populated parts of Karachi, by the Lyari River. Its neighbourhood of Chakiwara, named after the Chakee, a community of Gujarati Muslims, is the scene of Muhammad Khalid Akhtar's comic novel Chakiwara mein Visaal (1964, Adamjee Literary Award). Akhtar spent a couple of bohemian years there, and his tombstone calls him the Dervish of Chakiwara. The photo shows the Lyari Expressway. The pin is the district",
        "卡拉奇最古老、人口最稠密的城区之一，在利亚里河边。区里的恰基瓦拉街区因古吉拉特穆斯林的“恰基”群体得名，是穆罕默德·哈立德·阿赫塔尔的喜剧小说《恰基瓦拉的约会》（1964，阿达姆吉文学奖）的舞台。阿赫塔尔在那里度过了几年放浪的日子，他的墓碑上刻着“恰基瓦拉的苦行僧”。照片是利亚里高速路。图钉标在区里"),
    b.ORIG("pk-lahore", "Lahore", "拉合尔", *C("pk-lahore"),
        "Capital of Punjab and the second city of Pakistan. Intizar Husain's Basti (1979), first published in Lahore, follows Zakir, a professor of history here, whose family left the village of Rupnagar in India at Partition; the novel maps what Partition in 1947 and the creation of Bangladesh in 1971 did to people's minds. The photo shows the Badshahi Mosque. The pin is the city",
        "旁遮普省首府，巴基斯坦第二大城。因提扎尔·侯赛因的《巴斯蒂》（1979）首版在拉合尔出版，主人公扎基尔是这里的历史教授，印巴分治时一家人离开了印度的鲁普纳加村；小说写的是 1947 年分治和 1971 年孟加拉国独立在人们心里留下的痕迹。照片是巴德沙希清真寺。图钉标在城里"),
    b.ORIG("pk-bagh-e-jinnah", "Bagh-e-Jinnah, Lahore", "拉合尔真纳花园", *C("pk-bagh-e-jinnah"),
        "Historic park in Lahore, formerly the Lawrence Gardens, with a botanical garden, the Masjid Dar-ul-Islam and the Quaid-e-Azam Library. Bano Qudsia's Raja Gidh (1981), one of the most widely read Urdu novels, with a new edition about every year, recalls life in the park in the 1970s and 1980s. The photo shows the park. The pin is the park",
        "拉合尔的历史公园，旧称劳伦斯花园，园里有植物园、伊斯兰之家清真寺和真纳图书馆。巴诺·古德西娅的《秃鹫王》（1981）是读者最多的乌尔都语小说之一，几乎每年都出新版，书里怀念了 1970、80 年代公园里的生活。照片是公园。图钉标在公园"),
    b.ORIG("pk-qissa-khwani", "Qissa Khwani Bazaar, Peshawar", "白沙瓦说书人集市", *C("pk-qissa-khwani"),
        "The 'storytellers' market' of Peshawar, capital of Khyber Pakhtunkhwa. On 23 April 1930 British Indian troops fired on anti-colonial protesters here; the number killed is still disputed. The massacre is one of the events in Abdullah Hussain's Udaas Naslain (1963, Adamjee Literary Award), which covers the thirty-five years from the First World War to Partition. The photo shows the bazaar in 2006. The pin is the bazaar",
        "开伯尔-普赫图赫瓦省首府白沙瓦的“说书人集市”。1930 年 4 月 23 日，英印军队在这里向反殖民的示威者开枪，死亡人数至今仍有争议。这场屠杀是阿卜杜拉·侯赛因《疲惫的一代》（1963，阿达姆吉文学奖）里写到的事件之一，全书跨越从第一次世界大战到印巴分治的三十五年。照片是 2006 年的集市。图钉标在集市"),
    b.ORIG("pk-zamzama", "The Zamzama gun, Lahore", "拉合尔赞赞玛大炮", *C("pk-zamzama"),
        "Huge cannon cast in Lahore in about 1757, one of the largest pre-modern guns in the world, now in front of the Lahore Museum, which Lahoris called the Wonder House (Ajaib Ghar). It is also known as Kim's Gun: Rudyard Kipling's Kim (1901) opens with the boy sitting astride it. The photo shows the gun today. The pin is the museum",
        "约 1757 年在拉合尔铸造的巨炮，是世界上最大的前现代火炮之一，如今陈列在拉合尔博物馆门前；当地人把博物馆叫作“奇珍馆”。它又叫“基姆的大炮”：拉迪亚德·吉卜林的《基姆》（1901）开篇，男孩基姆就骑在这门炮上。照片是大炮如今的样子。图钉标在博物馆"),
]

lines = [
    b.S("pk-kb-1", "khuda-ki-basti", "pk-karachi", "The novel as a whole", "全书",
        "In the new slums of Karachi and Lahore in the 1950s live Sultana and her younger brother Annu. Their widowed mother is courted by a scheming man from the neighbourhood who says he wants to marry her; what he really wants is her pretty daughter.",
        "1950 年代，卡拉奇和拉合尔新起的贫民窟里，住着苏尔塔娜和她的弟弟安努。他们守寡的母亲被街坊一个心怀叵测的男人追求，他口口声声说要娶她，真正图的却是她漂亮的女儿。",
        ["Sultana"], ["苏尔塔娜"], W + "Khuda_Ki_Basti_(novel)"),
    b.S("pk-ck-1", "chakiwara-mein-visaal", "pk-lyari", "The novel as a whole", "全书",
        "In Chakiwara, a run-down quarter by the Lyari River, Kattar sets out to win his lady love, and the mission meets one complication after another, among gentle Changezi, the bully Seth Tanwari and the neighbourhood's other oddballs. Faiz Ahmed Faiz called the book the greatest novel in Urdu; Manto told Akhtar it was utter rubbish.",
        "在利亚里河边破旧的恰基瓦拉街区，卡塔尔一心要赢得意中人，这番行动却枝节横生，身边是心软的昌格齐、恶霸塞特·坦瓦里和街区里其他怪人。费兹·艾哈迈德·费兹称这本书是乌尔都语最伟大的小说；曼托却当面对阿赫塔尔说它一文不值。",
        ["Chakiwara"], ["恰基瓦拉"], "https://scroll.in/article/828995 ; https://amp.scroll.in/article/1090854/scroll_in ; https://newslinemagazine.com/?p=22911"),
    b.S("pk-bs-1", "basti-intizar-husain", "pk-lahore", "The novel as a whole", "全书",
        "Zakir, a professor of history in Lahore, remembers his happy childhood in Rupnagar, a village in Uttar Pradesh, which his family left for Pakistan at Partition. As the country breaks apart again in 1971, his memories of the old village and its people press on the present.",
        "扎基尔是拉合尔的历史教授，他回忆起在北方邦鲁普纳加村度过的快乐童年，分治时一家人离开那里去了巴基斯坦。1971 年国家再度分裂，他对故乡村子和村里人的记忆，压在了眼前的日子上。",
        ["Rupnagar"], ["鲁普纳加"], W + "Basti_(novel)"),
    b.S("pk-rg-1", "raja-gidh", "pk-bagh-e-jinnah", "The novel as a whole", "全书",
        "Alongside its main story, the novel tells an allegory of a kingdom of vultures: the vulture, which lives off carrion, stands for people who cross the limits set by society or religion, and the novel suggests that such corruption in any form can lead to madness.",
        "在主线故事之外，小说还讲了一个秃鹫王国的寓言：以腐肉为食的秃鹫，象征越过社会或宗教所设界限的人；小说的看法是，任何形式的腐化都可能让人发疯。",
        ["vultures"], ["秃鹫王国"], W + "Raja_Gidh ; https://pakistanpressfoundation.org/the-10-best-urdu-novels-and-a-runner-up/"),
    b.S("pk-un-1", "udaas-naslain", "pk-qissa-khwani", "The novel as a whole", "全书",
        "Naeem, who won the Victoria Cross for his courage in Belgium and France in the First World War, comes home to his village of Roshanpur. The book follows him and his world for some thirty-five years, through trench warfare, village life, the Jallianwala Bagh and Qissa Khwani massacres, up to Independence and Partition.",
        "纳伊姆在第一次世界大战中因在比利时和法国作战英勇获得维多利亚十字勋章，回到故乡罗山普尔村。全书跟着他和他的世界走过约三十五年：堑壕战、乡村生活、阿姆利则惨案和说书人集市惨案，一直到独立和分治。",
        ["Qissa Khwani"], ["说书人集市"], W + "Udaas_Naslain ; " + W + "Qissa_Khwani_massacre"),
    b.S("pk-km-1", "kim-kipling", "pk-zamzama", "Chapter one", "第一章",
        "Kim, an orphaned boy who lives by begging and running errands in the streets of Lahore, sits astride the great gun Zam-Zammah outside the Wonder House, the Lahore Museum. There he meets an old Tibetan lama in search of the River of the Arrow and becomes his disciple, and the two set off on the road together.",
        "孤儿基姆在拉合尔街头靠乞讨、跑腿过活，他骑在“奇珍馆”——拉合尔博物馆——门前的赞赞玛大炮上。就在那里，他遇见一位寻找“箭河”的西藏老喇嘛，做了他的弟子，两人一同上路。",
        ["Zam-Zammah"], ["赞赞玛"], W + "Kim_(novel) ; " + W + "Zamzama"),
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

HEAD = "// Pakistan, hand-written content (tools/content/batches/add_pk1.py, 2026-12-02).\n"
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
