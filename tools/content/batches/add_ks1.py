"""12-03: Saudi Arabia (tools/selection/ks.md; the reader chose on 12-01 to open the countries not yet covered, the
great literatures first, 5 to 10 books each). The country code is "ks", not "sa": data/sa already holds the shared
South American book list, and the reader chose on 12-03 to use another two-letter code (the app's routes take two
letters). No Saudi national list was found; as for Egypt, Lebanon, Iraq, Syria and Jordan, the Arab Writers Union's
105 best Arabic novels of the 20th century (A1), Banipal's 100 best Arabic novels (A2) and The National's most
important Arabic novels of the 20th and 21st centuries (A3) count as A lists, and the International Prize for Arabic
Fiction and the Naguib Mahfouz Medal count as C. Seven books qualify: Cities of Salt (top ten of A2), The Dove's
Necklace and Throwing Sparks (A2, A3, IPAF), A Small Death (A3, IPAF, Goodreads), Voyage of the Cranes in the Cities
of Agate (A3, Mahfouz Medal), Seven Pillars of Wisdom (thegreatestbooks.org, Goodreads), and The Autobiography of
Malcolm X (already in the US pack; thegreatestbooks.org lists it as set in Saudi Arabia). All given as scene notes.
Places, with the reason for each:
- Dhahran (prototype): Harran in Cities of Salt.  - Mecca: The Dove's Necklace; Ibn Arabi's years in Mecca.
- Masjid al-Haram: Malcolm X's Hajj.  - Jeddah: Throwing Sparks.
- Al-Wajh: taken in the Arab Revolt in 1917 (Seven Pillars of Wisdom); pinned at its airport, the town's own
  coordinates fall just offshore on the map.  - Riyadh: old Hajr al-Yamama, home of the hero of Voyage of the Cranes.
The map (data/ks/geo.js) is Natural Earth admin-1 (13 provinces), which matches Saudi Arabia's outline in the China view.
Usage: python3 -I tools/content/batches/add_ks1.py <app_dir> tools/content/batches/coords/add_ks1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ks", DATE)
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
    BK("cities-of-salt", "Cities of Salt", "盐的城市", "مدن الملح", "Abdul Rahman Munif", "阿卜杜勒-拉赫曼·穆尼夫", "1984", "ar", False, ["Mudun al-Milh", "al-Tih", "Wadi al-Uyoun", "Harran", "Miteb al-Hathal"]),
    BK("the-doves-necklace", "The Dove's Necklace", "鸽子项圈", "طوق الحمام", "Raja Alem", "拉贾·阿利姆", "2010", "ar", False, ["Tawq al-Hamam", "Lane of Many Heads", "Abu al-Roos", "Nasser al-Qahtani", "Azza", "Aisha"]),
    BK("throwing-sparks", "Throwing Sparks", "抛出火星", "ترمي بشرر", "Abdo Khal", "阿卜杜·哈勒", "2009", "ar", False, ["Tarmi bi-Sharar", "Spewing Sparks as Big as Castles", "She Throws Sparks", "Tariq Fadel"]),
    BK("a-small-death", "A Small Death", "小小的死亡", "موت صغير", "Mohammed Hasan Alwan", "穆罕默德·哈桑·阿勒万", "2016", "ar", False, ["Mawt Saghir", "Ibn Arabi's Small Death", "Ibn Arabi"]),
    BK("voyage-of-the-cranes", "Voyage of the Cranes in the Cities of Agate", "鹤群飞过玛瑙之城", "مسرى الغرانيق في مدن العقيق", "Omaima Al-Khamis", "乌麦玛·哈米斯", "2017", "ar", False, ["Masra al-Gharaniq fi Mudun al-Aqiq", "The Book Smuggler", "Mazid al-Hanafi"]),
    BK("seven-pillars-of-wisdom", "Seven Pillars of Wisdom", "智慧的七柱", None, "T. E. Lawrence", "T. E. 劳伦斯", "1926", "en", True, ["Lawrence of Arabia", "Revolt in the Desert", "Arab Revolt"]),
]
OLD = ["autobiography-malcolm-x"]

places = [
    b.PROTO("ks-dhahran", "Dhahran", "宰赫兰", *C("ks-dhahran"),
        "Oil town on the Gulf coast of Saudi Arabia's Eastern Province, headquarters of the oil company Aramco. Abdul Rahman Munif's Cities of Salt (1984), the first volume of his quintet about how oil transformed Arabia, is set in an imaginary oil kingdom; after the oasis of Wadi al-Uyoun is destroyed, its people are moved to the coastal town of Harran, which critics read as Dhahran, where the company builds its port and its segregated American and Arab camps. The novel is seventh on Banipal's list of the 100 best Arabic novels (2018) and on the Arab Writers Union's list of the 105 best of the 20th century; it was banned in Saudi Arabia, and Munif, born in Amman, lost his Saudi citizenship. The photo shows Saudi Aramco's headquarters in Dhahran. The pin is the town",
        "沙特东部省海湾岸边的石油城，沙特阿美石油公司总部所在地。阿卜杜勒-拉赫曼·穆尼夫的《盐的城市》（1984）是他写石油如何改变阿拉伯半岛的五部曲的第一部，故事放在一个虚构的石油王国；乌云谷绿洲被毁之后，那里的人被迁到海边的哈兰镇，评论家认为哈兰写的就是宰赫兰：公司在这里修港口，建起美国人和阿拉伯人分开居住的营地。这部小说在 Banipal 杂志“100 部最佳阿拉伯语小说”（2018）里排第 7，也进了阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”；它在沙特被禁，生在安曼的穆尼夫也被取消了沙特国籍。照片是宰赫兰的沙特阿美总部。图钉标在城里"),
    b.ORIG("ks-mecca", "Mecca", "麦加", *C("ks-mecca"),
        "Holiest city of Islam, in the Hejaz. Raja Alem, born in Mecca, set The Dove's Necklace (2010) in a narrow alley of the old city, the Lane of Many Heads (Abu al-Roos), which narrates the novel itself; it made her in 2011 the first woman to win the International Prize for Arabic Fiction, and it is on Banipal's list of the 100 best Arabic novels (2018). Mohammed Hasan Alwan's A Small Death (2016), winner of the same prize in 2017, follows the Andalusian mystic Ibn Arabi, who made the pilgrimage and stayed in Mecca for three years on his way from Spain to his death in Damascus. The photo shows Mecca from Jabal al-Nur. The pin is the city",
        "伊斯兰教的第一圣城，在汉志地区。生在麦加的拉贾·阿利姆把《鸽子项圈》（2010）放在老城一条窄巷“多头巷”（阿布·鲁斯巷）里，由这条巷子自己来讲故事；她因此在 2011 年成为第一位获阿拉伯小说国际奖的女作家，这部书也进了 Banipal 杂志“100 部最佳阿拉伯语小说”（2018）。穆罕默德·哈桑·阿勒万的《小小的死亡》（2016）获 2017 年同一奖项，写的是安达卢斯神秘主义者伊本·阿拉比：他从西班牙出发，一路走到大马士革终老，途中朝觐，在麦加住了三年。照片是从光明山望见的麦加。图钉标在城里"),
    b.ORIG("ks-masjid-al-haram", "Masjid al-Haram, Mecca", "麦加禁寺", *C("ks-masjid-al-haram"),
        "The Great Mosque of Mecca, around the Kaaba. In April 1964 Malcolm X flew to Jeddah and, after being held there while officials questioned whether he was a Muslim, went on to Mecca and completed the rituals of the Hajj. The Autobiography of Malcolm X (1965), written with Alex Haley, tells how the sight of pilgrims of every colour, from blue-eyed blonds to black Africans, meeting as equals changed his view of race; he came home as el-Hajj Malik el-Shabazz. The photo shows the Kaaba during the Hajj in 1886. The pin is the mosque",
        "麦加大清真寺，环绕着克尔白。1964 年 4 月，马尔科姆·X 飞到吉达，官员们怀疑他是不是穆斯林，把他扣了几天，之后他前往麦加，完成了朝觐的全部仪式。他和亚历克斯·黑利合写的《马尔科姆·X 自传》（1965）讲到，眼见各种肤色的朝觐者——从蓝眼睛的金发人到黑皮肤的非洲人——彼此平等相处，改变了他对种族的看法；回国时他已是“朝觐者马利克·沙巴兹”。照片是 1886 年朝觐时的克尔白。图钉标在清真寺"),
    b.ORIG("ks-jeddah", "Jeddah", "吉达", *C("ks-jeddah"),
        "Port city on the Red Sea, the gateway to Mecca. Abdo Khal's Throwing Sparks (2009), the first Saudi novel to win the International Prize for Arabic Fiction (2010) and on Banipal's list of the 100 best Arabic novels (2018), is set here: a luxurious palace is built on the Jeddah waterfront beside a poor neighbourhood, cutting its people off from the sea. Khal was born in 1962 in a village in Jazan in the far south and moved to Jeddah as a boy. The photo shows the Jeddah waterfront. The pin is the city",
        "红海边的港口城市，去麦加的门户。阿卜杜·哈勒的《抛出火星》（2009）是第一部获阿拉伯小说国际奖（2010）的沙特小说，也进了 Banipal 杂志“100 部最佳阿拉伯语小说”（2018），故事就发生在这里：吉达海边一个贫穷的街区旁建起了一座豪华宫殿，把那里的人和大海隔开了。哈勒 1962 年生在最南边吉赞的一个村子，少年时搬到吉达。照片是吉达的海滨。图钉标在城里"),
    b.ORIG("ks-al-wajh", "Al-Wajh", "沃季赫", *C("ks-al-wajh"),
        "Red Sea port town in the north of the Hejaz. In 1917, during the Arab Revolt against the Ottomans, it was taken by the forces of Faisal, and it became the base for raids on the Hejaz railway that supplied the Ottoman garrison in Medina. T. E. Lawrence, who rode with Faisal, tells the story in Seven Pillars of Wisdom, his account of the revolt from 1916 to the fall of Damascus in October 1918, printed for subscribers in 1926 and published for general sale after his death in 1935; Churchill ranked it among the greatest books in the English language. The town's own coordinates fall just offshore on the map's coastline, so the pin is its airport. The photo shows the harbour of Al-Wajh in 1915. The pin is the town's airport",
        "汉志北部的红海港口小城。1917 年，反抗奥斯曼帝国的阿拉伯起义中，费萨尔的部队攻下这里，此后它成了袭击汉志铁路的基地，那条铁路给驻守麦地那的奥斯曼军队运补给。跟着费萨尔一起行军的 T. E. 劳伦斯在《智慧的七柱》里写了这段经过；这部书记述 1916 年起义到 1918 年 10 月攻下大马士革的始末，1926 年印给订户，1935 年他去世后才公开发行，丘吉尔说它可与英语里最伟大的书并列。小城本身的坐标在地图的海岸线外一点，所以图钉标在它的机场。照片是 1915 年的沃季赫港。图钉标在小城的机场"),
    b.ORIG("ks-riyadh", "Riyadh", "利雅得", *C("ks-riyadh"),
        "Capital of Saudi Arabia, in Najd. Before Islam the town on its site was called Hajr, founded by the tribe of Banu Hanifa, and in early Islamic times Hajr was the capital of the province of al-Yamama. Omaima Al-Khamis, born in Riyadh in 1966, gave the hero of Voyage of the Cranes in the Cities of Agate (2017), which won the Naguib Mahfouz Medal for Literature in 2018, these roots: Mazid al-Hanafi, an eleventh-century bookseller from Hajr al-Yamama, who travels from Baghdad to Jerusalem, Cairo, Kairouan and al-Andalus. The novel is among The National's most important Arabic novels of the 21st century. The photo shows the Masmak fort in old Riyadh. The pin is the city",
        "沙特阿拉伯首都，在内志地区。伊斯兰教以前，这里的城镇叫哈杰尔，相传由巴努·哈尼法部落建立；伊斯兰早期，哈杰尔是叶麻麦省的首府。1966 年生在利雅得的乌麦玛·哈米斯，让《鹤群飞过玛瑙之城》（2017）的主人公有了这样的出身：马齐德·哈纳菲是 11 世纪来自叶麻麦哈杰尔的书商，他从巴格达走到耶路撒冷、开罗、凯鲁万和安达卢斯。这部小说获 2018 年纳吉布·马哈福兹文学奖章，进了《国民报》“21 世纪最重要的阿拉伯语小说”。照片是利雅得老城的马斯马克城堡。图钉标在城里"),
]

lines = [
    b.S("ks-cs-1", "cities-of-salt", "ks-dhahran", "The novel as a whole", "全书",
        "To the oasis of Wadi al-Uyoun, where people have tended their flocks and waited for the caravans for thousands of years, come Americans looking for oil. Miteb al-Hathal, a patriarch of the Atoub tribe, opposes them and leaves the oasis in grief when it is destroyed. Its people are moved to the coastal town of Harran, where the company builds a port and a camp; they become labourers, housed apart from the Americans, while the Emir grows fond of Western gadgets and a new desert army keeps order.",
        "乌云谷绿洲的人几千年来在这里放牧，等着商队到来，后来美国人来找石油了。阿图卜部落的族长米特卜·哈泽勒反对他们，绿洲被毁时，他满怀悲痛地离开了。绿洲的人被迁到海边的哈兰镇，公司在那里修港口、建营地；他们成了劳工，和美国人分开居住，而埃米尔迷上了西方的新奇玩意儿，一支新的沙漠军队维持着秩序。",
        ["Harran"], ["哈兰"], "https://en.wikipedia.org/wiki/Cities_of_Salt ; https://www.nybooks.com/articles/1992/03/26/desert-ruritania/ ; https://www.historicalmaterialism.org/figure/abdelrahman-munif/"),
    b.S("ks-dn-1", "the-doves-necklace", "ks-mecca", "The novel as a whole", "全书",
        "The naked body of a young woman is found in the Lane of Many Heads, an alley in Mecca, and no one will claim it, ashamed of its nakedness. Detective Nasser al-Qahtani, worn out and sleepless, learns that two young women went missing that night, Azza, who fills her home with charcoal sketches, and Aisha, who may have written erotic emails to a lover, and his search through their lives uncovers the corruption, poverty and greed of the holy city, told by several voices, the lane itself among them.",
        "麦加一条叫“多头巷”的小巷里发现了一具年轻女子的裸尸，没有人肯认领，因为她赤身裸体让人蒙羞。疲惫失眠的警探纳赛尔·卡赫塔尼查到，那天夜里有两个姑娘失踪：家里贴满炭笔素描的阿扎，和也许给情人写过情色邮件的阿伊莎。他一路追查她们的生活，揭开了这座圣城的腐败、贫穷和贪婪；故事由好几个声音讲述，巷子本身也是其中之一。",
        ["Mecca"], ["麦加"], "https://en.wikipedia.org/wiki/The_Dove%27s_Necklace ; https://www.publishersweekly.com/9781590208984 ; https://nyjournalofbooks.com/book-review/doves ; https://www.abebooks.fr/9780715651759/Doves-Necklace-Alem-Raja-0715651757/plp"),
    b.S("ks-sd-1", "a-small-death", "ks-mecca", "The novel as a whole", "全书",
        "A fictional life of Muhyiddin Ibn Arabi, the twelfth-century Sufi master and poet, from his birth in Murcia in al-Andalus to his death in Damascus. Driven by a restlessness that sends him to a new place every few years, he travels through Morocco, Egypt, the Hijaz, Iraq, Anatolia and Azerbaijan; after the pilgrimage he lives three years in Mecca, against the background of a turbulent age of wars.",
        "这是 12 世纪苏菲派大师、诗人穆希丁·伊本·阿拉比的虚构一生，从他生在安达卢斯的穆尔西亚，到死在大马士革。一种不安分的心让他每隔几年就换一个地方，他走过摩洛哥、埃及、汉志、伊拉克、安纳托利亚和阿塞拜疆；朝觐之后他在麦加住了三年，背景是一个战乱频仍的动荡年代。",
        ["Mecca"], ["麦加"], "https://arablit.org/2017/04/25/mohammed-hassan-alwan-wins-2017-international-prize-for-arabic-fiction-with-a-small-death/ ; https://publishingperspectives.com/2017/04/interview-mohammed-hasan-alwan-ipaf-2017/ ; https://www.thebookseller.com/news/mohammed-hasan-alwans-small-death-wins-international-prize-arabic-fiction-542866"),
    b.S("ks-mx-1", "autobiography-malcolm-x", "ks-masjid-al-haram", "The pilgrimage to Mecca", "麦加朝觐",
        "After his break with the Nation of Islam in March 1964, Malcolm X travels to Saudi Arabia, is held up in Jeddah while officials question whether he is truly a Muslim, and then goes on to Mecca to perform the Hajj. Seeing Muslims of every colour worshipping and living together as equals, he comes to see Islam as a way past the race problem, and turns to orthodox Sunni Islam.",
        "1964 年 3 月与“伊斯兰民族”决裂之后，马尔科姆·X 来到沙特阿拉伯，在吉达被官员拦下盘问他到底是不是穆斯林，随后前往麦加完成朝觐。眼见各种肤色的穆斯林平等地一同礼拜、一同生活，他开始把伊斯兰教看作走出种族问题的一条路，转向了正统的逊尼派伊斯兰教。",
        ["Mecca"], ["麦加"], "https://en.wikipedia.org/wiki/Malcolm_X ; https://en.wikipedia.org/wiki/The_Autobiography_of_Malcolm_X"),
    b.S("ks-ts-1", "throwing-sparks", "ks-jeddah", "The novel as a whole", "全书",
        "Tariq Fadel, now fifty, looks back on the thirty years since he left his poor neighbourhood on the Jeddah waterfront, where he grew up fighting in the back streets, to serve in the palace that had been built beside it, blocking the sea. The palace's master, a rich and powerful man, makes him his hit man, and Tariq's confession becomes a portrait of what limitless wealth does to people.",
        "五十岁的塔里克·法德勒回望三十年前：他在吉达海边一个穷街区长大，从小在后街打架，后来离开那里，进了街区旁边那座挡住大海的宫殿当差。宫殿的主人是个有钱有势的人，把他变成了自己的杀手；塔里克的自白，成了一幅无尽财富如何把人毁掉的画像。",
        ["Jeddah"], ["吉达"], "https://saudipedia.com/en/article/2274/culture/literature/throwing-sparks-novel ; https://issuu.com/bloomsburypublishing/docs/throwing_sparks_online_sampler ; https://arabicfiction.org/en/node/589 ; https://literaturfestival.com/en/?p=38819"),
    b.S("ks-sp-1", "seven-pillars-of-wisdom", "ks-al-wajh", "The Arab Revolt, 1916–1918", "阿拉伯起义，1916—1918",
        "Lawrence, a young British intelligence officer in Cairo, is sent to the Hejaz, attaches himself to Faisal and rides with the Arab forces as they move north along the Red Sea coast, take Wejh and turn it into a base, blow up bridges, culverts and track on the Hejaz railway, seize Aqaba from the landward side in July 1917 and reach Damascus in October 1918, a triumph soon soured by his disillusion with the peace that followed.",
        "劳伦斯是驻开罗的一名年轻英国情报军官，被派到汉志，跟定了费萨尔，随阿拉伯部队沿红海岸北上：拿下沃季赫并把它建成基地，炸毁汉志铁路的桥梁、涵洞和铁轨，1917 年 7 月从陆路一侧攻占亚喀巴，1918 年 10 月进入大马士革；胜利很快被他对随后和约的幻灭蒙上阴影。",
        ["Wejh"], ["沃季赫"], "https://en.wikipedia.org/wiki/Seven_Pillars_of_Wisdom ; https://en.wikipedia.org/wiki/Al-Wajh"),
    b.S("ks-vc-1", "voyage-of-the-cranes", "ks-riyadh", "The novel as a whole", "全书",
        "Mazid al-Hanafi, a bookseller and scribe from Hajr al-Yamama in Najd, leaves Arabia in the early eleventh century, burdened with questions about faith, and in Baghdad joins a secret society of free thinkers. Carrying forbidden books of science and philosophy, he travels in secret to Jerusalem, Cairo, Kairouan and on to Cordoba, in an age when libraries are burned and learning is taken for heresy.",
        "马齐德·哈纳菲是来自内志叶麻麦哈杰尔的书商兼抄写员。11 世纪初，满怀信仰上的疑问的他离开阿拉伯半岛，在巴格达加入了一个自由思想者的秘密团体。他带着被禁的科学和哲学书籍，悄悄走过耶路撒冷、开罗、凯鲁万，一直到科尔多瓦；那是一个图书馆被焚、求知被当作异端的年代。",
        ["Hajr al-Yamama"], ["叶麻麦哈杰尔"], "https://arablit.org/2018/12/11/saudi-novelist-omaima-al-khamis-wins-2018-naguib-mahfouz-medal/ ; https://arab.news/w6brz ; https://www.arabicfiction.org/en/node/1421"),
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

HEAD = "// Saudi Arabia, hand-written content (tools/content/batches/add_ks1.py, 2026-12-03).\n"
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
