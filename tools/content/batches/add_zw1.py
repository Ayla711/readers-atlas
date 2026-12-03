"""12-03: Zimbabwe (tools/selection/zw.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and said on 12-03 that fewer is fine where few qualify). Zimbabwe has a national
list: the Zimbabwe International Book Fair's 75 best Zimbabwean books of the twentieth century (2004), 25 each in English,
Shona and Ndebele, with a top five in each. The top fives count as a top ten. Of the English top five, four go in:
Nervous Conditions, The House of Hunger, Bones and Butterfly Burning; One Day Long Ago (folk tales) and the Shona and
Ndebele top fives have no real place that could be confirmed here. The Grass Is Singing also qualifies (thegreatestbooks,
Goodreads) but its district, Ngesi, is invented. All given as scene notes. Places, with the reason for each:
- Mutare (Umtali): Tambu's mission.  - Rusape (pilgrimage): Marechera's township.  - Harare: where Marita dies.
- Makokoba, Bulawayo: Butterfly Burning.
The map (data/zw/geo.js) is Natural Earth admin-1, which matches Zimbabwe's outline in the China view.
Usage: python3 -I tools/content/batches/add_zw1.py <app_dir> tools/content/batches/coords/add_zw1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "zw", DATE)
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
    BK("nervous-conditions", "Nervous Conditions", "紧张状况", None, "Tsitsi Dangarembga", "齐齐·丹加仁布格", "1988", "en", False, ["Tambu", "Nyasha", "Babamukuru"]),
    BK("the-house-of-hunger", "The House of Hunger", "饥饿之屋", None, "Dambudzo Marechera", "丹布佐·马雷切拉", "1978", "en", False, ["House of Hunger"]),
    BK("bones-hove", "Bones", "骨", None, "Chenjerai Hove", "琴杰拉伊·霍韦", "1988", "en", False, ["Marita", "Janifa"]),
    BK("butterfly-burning", "Butterfly Burning", "燃烧的蝴蝶", None, "Yvonne Vera", "伊冯娜·薇拉", "1998", "en", False, ["Phephelaphi", "Fumbatha", "Makokoba"]),
]
OLD = []

places = [
    b.ORIG("zw-mutare", "Mutare (Umtali)", "穆塔雷（乌姆塔利）", *C("zw-mutare"),
        "City in the eastern highlands, capital of Manicaland, called Umtali in colonial times. In Tsitsi Dangarembga's Nervous Conditions (1988), which won the Commonwealth Writers' Prize for Africa in 1989 and is one of the top five English books on the Zimbabwe International Book Fair's list of the country's 75 best books of the twentieth century, Tambu leaves her family's poor homestead to live with her uncle at the mission in Umtali and go to school there. Dangarembga herself went to a mission school in the town. The photo shows the city and its hills from Christmas Pass. The pin is the city",
        "东部高地的城市，马尼卡兰省首府，殖民时期叫乌姆塔利。齐齐·丹加仁布格的《紧张状况》（1988）获 1989 年英联邦作家奖非洲奖，也是津巴布韦国际书展评出的“二十世纪津巴布韦 75 本最佳图书”英语类前五名之一；书里的坦布离开家里贫穷的田舍，住到伯父在乌姆塔利的教会里上学。丹加仁布格自己也在这座城的教会学校读过书。照片是从圣诞山口望见的城市和群山。图钉标在城里"),
    b.PIL("zw-rusape", "Rusape: Dambudzo Marechera's township", "鲁萨佩：马雷切拉的镇区", *C("zw-rusape"),
        "Small town in Manicaland. Dambudzo Marechera was born here in 1952, in Vengere township, the son of a mortuary attendant and a maid, and grew up in poverty. His first book, The House of Hunger (1978), a novella and stories that won the Guardian Fiction Prize in 1979 and is in the top five of the 75 best books list, grew out of that township childhood. The photo shows the main street of the town. The pin is the town",
        "马尼卡兰省的小城。丹布佐·马雷切拉 1952 年生在这里的文格雷镇区，父亲是停尸房工人，母亲是女佣，他在贫困中长大。他的第一本书《饥饿之屋》（1978），一部中篇加几个短篇，获 1979 年《卫报》小说奖，也在“75 本最佳图书”的前五名里，就是从那个镇区的童年里长出来的。照片是小城的大街。图钉标在城里",
        ["the-house-of-hunger"]),
    b.ORIG("zw-harare", "Harare", "哈拉雷", *C("zw-harare"),
        "Capital of Zimbabwe, called Salisbury until 1982. In Chenjerai Hove's Bones (1988), winner of the Noma Award for Publishing in Africa in 1989 and in the top five of the 75 best books list, the farm worker Marita comes to the city to look for her son, who has gone to fight in the liberation war, and dies here without finding him. The photo shows the city's skyline. The pin is the city",
        "津巴布韦首都，1982 年以前叫索尔兹伯里。琴杰拉伊·霍韦的《骨》（1988）获 1989 年非洲出版野间奖，也在“75 本最佳图书”的前五名里：农场女工玛丽塔进城寻找去打解放战争的儿子，没有找到，就死在了这里。照片是城市的天际线。图钉标在城里"),
    b.ORIG("zw-makokoba", "Makokoba, Bulawayo", "布拉瓦约的马科科巴", *C("zw-makokoba"),
        "The oldest black township of Bulawayo, Yvonne Vera's home city. Her Butterfly Burning (1998), in the top five of the 75 best books list, is set here in the late 1940s, opening on Sidojiwe E2, the township's longest street. No photo of Makokoba itself could be found; the photo, an old postcard, shows Main Street in Bulawayo's city centre. The pin is the township",
        "布拉瓦约最老的黑人镇区，布拉瓦约是伊冯娜·薇拉的家乡。她的《燃烧的蝴蝶》（1998）也在“75 本最佳图书”的前五名里，故事发生在 20 世纪 40 年代末的这里，开篇就是镇区最长的街西多吉韦 E2。找不到马科科巴本身的照片；这张老明信片拍的是布拉瓦约市中心的大街。图钉标在镇区"),
]

lines = [
    b.S("zw-nc-1", "nervous-conditions", "zw-mutare", "The novel as a whole", "全书",
        "Tambu begins by admitting that she was not sorry when her brother Nhamo died, for his death opened the way for her to take his place at the mission school, in the house of her uncle Babamukuru, the family's educated benefactor. There she grows close to her cousin Nyasha, who has come back from England and fights her father until her body gives way, and in the end Tambu wins a scholarship to a convent school, Sacred Heart.",
        "坦布开篇就承认，哥哥纳莫死的时候她并不难过：他的死让她得以顶替他，到教会学校上学，住进伯父巴巴穆库鲁——家里那位受过教育的恩人——的家。在那里她和刚从英国回来的堂姐尼亚莎越来越亲；尼亚莎和父亲顶撞，直到身体垮掉。最后坦布拿到奖学金，进了圣心修道院学校。",
        ["Babamukuru"], ["巴巴穆库鲁"], W + "Nervous_Conditions ; https://litcharts.com/lit/nervous-conditions/summary"),
    b.S("zw-hh-1", "the-house-of-hunger", "zw-rusape", "'House of Hunger'", "《饥饿之屋》",
        "The title novella opens as its young narrator packs up and leaves the 'House of Hunger', his family's home in the township, and then turns back in memory to the poverty, the beatings, the hunger and the brutal loneliness of the life he is trying to escape.",
        "同名中篇一开头，年轻的叙述者收拾东西，离开了“饥饿之屋”——他家在镇区的房子；接着他在回忆里一次次折回去，回到他想逃离的那种生活：贫穷、殴打、饥饿和冷酷的孤独。",
        ["House of Hunger"], ["饥饿之屋"], W + "Dambudzo_Marechera ; https://d.lib.msu.edu/juz/437/FULL_TEXT/view"),
    b.S("zw-bo-1", "bones-hove", "zw-harare", "The novel as a whole", "全书",
        "Marita, an illiterate labourer on the farm of a cruel white farmer, Manyepo, has an only son who has gone to join the freedom fighters. She sets off for the city to find him and dies there, and her courage is pieced together afterwards from the memories of those who knew her, above all the young Janifa.",
        "玛丽塔是白人农场主曼耶波农场上一个不识字的女工，她唯一的儿子去参加了自由战士。她动身进城去找他，死在了那里；她的勇气，事后由认识她的人一点点回忆拼凑出来，最主要的是年轻的雅尼法。",
        ["Marita"], ["玛丽塔"], "https://www.encyclopedia.com/arts/culture-magazines/hove-chenjerai-1956 ; https://www.themodernnovel.org/?p=7044"),
    b.S("zw-bb-1", "butterfly-burning", "zw-makokoba", "The novel as a whole", "全书",
        "Fumbatha, who has spent nearly twenty years as a labourer building Bulawayo brick by brick, falls in love with Phephelaphi, a much younger woman he first sees coming out of the water in Makokoba. She lives with him but wants a life of her own, and when she finds herself pregnant she ends it herself; the novel ends in fire.",
        "富姆巴塔当了近二十年建筑工，一砖一瓦地盖起了布拉瓦约。他爱上了比他年轻得多的菲菲拉菲——他第一次见她，是她从马科科巴的水里走上岸。她和他住在一起，却想要自己的人生；发现自己怀孕后，她自己了结了这件事；小说在火中结束。",
        ["Makokoba"], ["马科科巴"], W + "Butterfly_Burning ; https://www.supersummary.com/butterfly-burning/summary/"),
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

HEAD = "// Zimbabwe, hand-written content (tools/content/batches/add_zw1.py, 2026-12-02).\n"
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
