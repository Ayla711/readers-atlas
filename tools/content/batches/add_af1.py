"""12-03: Afghanistan (tools/selection/af.md; the reader chose on 12-01 to open the countries not yet covered, the
great literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Afghan
national list was found, so the table uses thegreatestbooks.org's list of books set in Afghanistan (D) and Goodreads (E).
Three books qualify: The Kite Runner (D 884, Goodreads), The Far Pavilions (D 764, Goodreads) and A Study in Scarlet
(D 959, Goodreads; already in the UK pack). The Great Railway Bazaar also qualifies, but Theroux only crosses
Afghanistan by bus and no place in it could be confirmed, so it is left out. The Baburnama is taken as a recognised
classic (no national list, so the 12-02 rule on classics applies). New language: Chagatai (chg).
Places, with the reason for each:
- Wazir Akbar Khan, Kabul: Amir's home in The Kite Runner.
- Bala Hissar, Kabul: the British envoy killed in the fort in September 1879, the siege The Far Pavilions ends with.
- Maiwand: where Watson was wounded in A Study in Scarlet.
- Gardens of Babur, Kabul: the garden described in the Baburnama, and Babur's tomb.
The map (data/af/geo.js) is Natural Earth admin-1 with Panjshir and Daykundi given their own codes (tools/af_admin1.py);
Afghanistan's outline already matches the China view.
Usage: python3 -I tools/content/batches/add_af1.py <app_dir> tools/content/batches/coords/add_af1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "af", DATE)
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
    BK("the-kite-runner", "The Kite Runner", "追风筝的人", None, "Khaled Hosseini", "卡勒德·胡赛尼", "2003", "en", False, ["Amir", "Hassan", "Baba", "Sohrab"]),
    BK("the-far-pavilions", "The Far Pavilions", "远方的阁楼", None, "M. M. Kaye", "M. M. 凯", "1978", "en", False, ["Ashton Pelham-Martyn", "Ash", "Anjuli", "Wally Hamilton"]),
    BK("baburnama", "Baburnama", "巴布尔回忆录", "بابر نامه", "Babur", "巴布尔", "1530", "chg", True, ["The Baburnama", "Memoirs of Babur", "Tuzk-e Babri"]),
]
OLD = ["study-in-scarlet"]

places = [
    b.ORIG("af-wazir-akbar-khan", "Wazir Akbar Khan, Kabul", "喀布尔瓦齐尔·阿克巴尔汗区", *C("af-wazir-akbar-khan"),
        "Well-to-do district of Kabul, north-east of the old centre. Khaled Hosseini was born in Kabul in 1965; in his first novel, The Kite Runner (2003), the narrator Amir, son of a rich Pashtun, grows up here in his father's house, with Hassan, the Hazara son of the family's servant, as his closest friend and kite runner. The book stayed on The New York Times bestseller list for about two years, had sold more than seven million copies in the United States by 2013, and is 884th on thegreatestbooks.org's list of books set in Afghanistan. The photo shows houses on a hillside in Kabul's Karte Sakhi area. The pin is the district",
        "喀布尔老城区东北边的富人区。卡勒德·胡赛尼 1965 年生在喀布尔；他的第一部小说《追风筝的人》（2003）里，叙述者阿米尔是一个富有的普什图人的儿子，在这里父亲的大宅子里长大，家里仆人的儿子、哈扎拉人哈桑是他最好的朋友，也是替他追风筝的人。这本书在《纽约时报》畅销书榜上停留了大约两年，到 2013 年在美国卖出七百多万册，在 thegreatestbooks.org“以阿富汗为背景”的书里排第 884。照片是喀布尔卡尔特萨希区山坡上的房屋。图钉标在这个区"),
    b.ORIG("af-bala-hissar", "Bala Hissar, Kabul", "喀布尔巴拉希萨尔城堡", *C("af-bala-hissar"),
        "Old citadel on a ridge at the southern edge of Kabul, at the end of the Sher Darwaza mountain. In September 1879 the British envoy Sir Louis Cavagnari was killed inside the fort, which set off a general uprising and the second phase of the Second Anglo-Afghan War. M. M. Kaye's The Far Pavilions (1978) builds up to that September 1879 siege of the British Residency in Kabul: its hero Ash, an officer of the Corps of Guides raised as an Indian, is sent into Afghanistan as a spy, and much of the end is seen through the eyes of his friend Walter 'Wally' Hamilton. The novel has sold millions of copies and became a television miniseries in 1984. Much of the fort was wrecked in the fighting of 1994. The photo shows the south wall of the Bala Hissar and the Residency in 1879. The pin is the fort",
        "喀布尔南缘山脊上的老城堡，在谢尔达尔瓦扎山的尽头。1879 年 9 月，英国使节路易·卡瓦格纳里爵士在城堡里被杀，引发了一场全面起义，第二次英阿战争由此进入第二阶段。M. M. 凯的《远方的阁楼》（1978）一路写到 1879 年 9 月喀布尔英国使馆被围：主人公阿什是在印度人中间长大的向导团军官，被派进阿富汗当密探；结尾很多部分是透过他的朋友沃尔特·“沃利”·汉密尔顿的眼睛来写的。这部小说卖出了几百万册，1984 年拍成了电视迷你剧。城堡的大部分在 1994 年的战火中被毁。照片是 1879 年巴拉希萨尔的南墙和使馆。图钉标在城堡"),
    b.ORIG("af-maiwand", "Maiwand, Kandahar", "坎大哈省迈万德", *C("af-maiwand"),
        "Village in the plains west of Kandahar. On 27 July 1880 an Afghan army under Ayub Khan routed a British brigade near here, in the Second Anglo-Afghan War; Afghan tradition remembers Malalai, a young woman who rallied the wavering fighters with her veil as a standard. In the opening chapter of Arthur Conan Doyle's A Study in Scarlet (1887), the first Sherlock Holmes story, Dr John Watson tells how he was struck by a jezail bullet at Maiwand while serving as an army surgeon. The photo shows fields and hills in Maiwand district in 2013. The pin is the village",
        "坎大哈以西平原上的村子。1880 年 7 月 27 日，第二次英阿战争中，阿尤布汗率领的阿富汗军队在这附近击溃了一个英国旅；阿富汗民间传说记着一个叫马拉莱的年轻女子，她举起自己的面纱当旗帜，让动摇的战士们重新振作起来。阿瑟·柯南·道尔的第一个福尔摩斯故事《血字的研究》（1887）开头一章里，约翰·华生医生讲到自己当军医时在迈万德中了一颗杰扎伊尔长枪的子弹。照片是 2013 年迈万德县的田地和山丘。图钉标在村里"),
    b.ORIG("af-gardens-of-babur", "Gardens of Babur, Kabul", "喀布尔巴布尔花园", *C("af-gardens-of-babur"),
        "Terraced garden in Kabul where Babur (1483–1530), the founder of the Mughal Empire, lies buried. Babur moved to Kabul in 1504 and launched his invasion of north-western India from it; his memoir, the Baburnama, written in Chagatai Turkic, tells of the garden he ordered laid out here. Shah Jahan added a marble screen round the tomb in 1638; wrecked in the civil war, the garden was restored from 2002 with the Aga Khan Trust for Culture. Afghanistan has no national list, so the Baburnama is taken as a recognised classic. The photo shows the garden's central water channel. The pin is the garden",
        "喀布尔的一座阶梯式花园，莫卧儿帝国的开创者巴布尔（1483—1530）就葬在这里。巴布尔 1504 年来到喀布尔，又从这里出兵进攻印度西北部；他用察合台突厥语写的回忆录《巴布尔回忆录》写到了他下令在这里修建的花园。沙贾汗在 1638 年给陵墓加了一圈大理石屏栏；花园在内战中被毁，2002 年起在阿迦汗文化信托的帮助下修复。阿富汗没有本国名单，所以《巴布尔回忆录》作为公认的经典破例收入。照片是花园中央的水渠。图钉标在花园"),
]

lines = [
    b.S("af-kr-1", "the-kite-runner", "af-wazir-akbar-khan", "The novel as a whole", "全书",
        "Amir, the son of a wealthy Pashtun in Wazir Akbar Khan, wins the neighbourhood kite tournament, the first thing that has ever earned his father's praise; Hassan, the Hazara servant's son who always runs down his kites, chases the last one and is cornered and raped in an alley by the bully Assef, while Amir watches and does nothing. Eaten by guilt, Amir drives Hassan away. Years later, after flight to Pakistan and a new life in California, he learns that Hassan was his half-brother and has been killed by the Taliban, and he goes back to a Taliban-ruled Kabul to find Hassan's son Sohrab.",
        "瓦齐尔·阿克巴尔汗区一个富有的普什图人的儿子阿米尔赢下了街区的风筝比赛，第一次得到父亲的夸奖；总是替他追风筝的哈扎拉仆人之子哈桑去追最后一只风筝，在一条小巷里被恶霸阿塞夫堵住强暴，阿米尔看在眼里，却什么也没做。被愧疚吞噬的阿米尔把哈桑赶走了。多年以后，在逃到巴基斯坦、又在加利福尼亚开始新生活之后，他得知哈桑是他同父异母的兄弟，已经被塔利班杀害，于是回到塔利班统治下的喀布尔，去寻找哈桑的儿子索拉博。",
        ["Wazir Akbar Khan"], ["瓦齐尔·阿克巴尔汗区"], "https://en.wikipedia.org/wiki/The_Kite_Runner"),
    b.S("af-fp-1", "the-far-pavilions", "af-bala-hissar", "The siege of the Residency, 1879", "使馆之围，1879",
        "Born in India in 1852 and raised as Ashok by his Hindu nurse, Ash returns to British India as an officer of the Corps of Guides, torn between his two identities. After rescuing his love Anjuli from a suttee and marrying her, he is sent into Afghanistan as a spy. The last part of the novel follows the first phase of the Second Anglo-Afghan War to the September 1879 siege of the British Residency in Kabul, told largely through his friend Wally Hamilton; after the uprising Ash and Anjuli set out for a Himalayan refuge they call the far pavilions.",
        "阿什 1852 年生在印度，由印度教保姆抚养长大，名叫阿肖克；后来他以向导团军官的身份回到英属印度，在两种身份之间左右为难。他从殉夫火刑中救出心上人安朱丽，娶了她，随后被派进阿富汗当密探。小说最后一部分跟着第二次英阿战争的第一阶段，一直写到 1879 年 9 月喀布尔英国使馆被围，很大部分是透过他的朋友沃利·汉密尔顿来讲的；起义之后，阿什和安朱丽动身去往喜马拉雅山中一处他们称为“远方的阁楼”的避难所。",
        ["Residency in Kabul"], ["喀布尔英国使馆"], "https://en.wikipedia.org/wiki/The_Far_Pavilions ; https://en.wikipedia.org/wiki/Bala_Hissar,_Kabul"),
    b.S("af-ss-1", "study-in-scarlet", "af-maiwand", "Mr Sherlock Holmes (chapter 1)", "歇洛克·福尔摩斯先生（第一章）",
        "Watson takes his medical degree in London in 1878 and joins a regiment in India as an assistant surgeon just as the Second Afghan War breaks out. At the fatal battle of Maiwand he is struck by a jezail bullet and saved only by his orderly, who throws him across a pack-horse and gets him back to the British lines. Weakened further by enteric fever, he is shipped home with his health ruined, drifts to London on a small pension, and there meets the man looking for someone to share rooms in Baker Street.",
        "华生 1878 年在伦敦拿到医学学位，刚以助理军医的身份加入驻印度的一个团，第二次阿富汗战争就爆发了。在不幸的迈万德之战中，他被一颗杰扎伊尔长枪的子弹击中，全靠勤务兵把他甩上一匹驮马，才逃回英军阵地。之后又染上伤寒，身体垮了，被送回英国，靠一点微薄的津贴流落到伦敦，在那里遇见了那个正在找人合租贝克街住处的人。",
        ["Maiwand"], ["迈万德"], "https://en.wikipedia.org/wiki/John_Watson_(Sherlock_Holmes) ; https://en.wikipedia.org/wiki/Battle_of_Maiwand ; https://www.gutenberg.org/ebooks/244"),
    b.S("af-bn-1", "baburnama", "af-gardens-of-babur", "Kabul", "喀布尔",
        "Babur's memoir runs from 1494, when at twelve he became ruler of Farghana, to his last years in India. Driven out of his homeland, he moves to Kabul in 1504 and makes it his base for the next two decades; from Kabul he leads his armies into north-western India, and among the things he records there is the avenue garden he has laid out in the city, where he would later be buried.",
        "巴布尔的回忆录从 1494 年写起，那年他十二岁，成了费尔干纳的君主，一直写到他在印度的最后几年。被赶出故土之后，他在 1504 年来到喀布尔，此后二十年把这里当作根据地；他从喀布尔率军进入印度西北部，在书里记下的事情中，就有他在城里修建的那座林荫花园，后来他也葬在了那里。",
        ["Kabul"], ["喀布尔"], "https://en.wikipedia.org/wiki/Baburnama ; https://en.wikipedia.org/wiki/Gardens_of_Babur"),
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

HEAD = "// Afghanistan, hand-written content (tools/content/batches/add_af1.py, 2026-12-03).\n"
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
