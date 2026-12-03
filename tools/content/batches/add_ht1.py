"""12-03: Haiti (tools/selection/ht.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and said on 12-03 that fewer is fine where few qualify). No national list of
Haitian books was found. No book qualifies under the rules: each has at most one kind of evidence. As the reader decided
on 12-02, recognised classics are taken as exceptions: Carpentier's The Kingdom of This World, Greene's The Comedians
and Danticat's Brother, I'm Dying (National Book Critics Circle Award). Roumain's Masters of the Dew is set in an invented
village and is left out this round. All given as scene notes. Places, with the reason for each:
- Sans-Souci Palace, Milot: Henri Christophe's palace in The Kingdom of This World.
- Hotel Oloffson (prototype): the Hotel Trianon of The Comedians; burned down in July 2025.
- Bel Air, Port-au-Prince: Danticat's childhood neighbourhood and her uncle's church.
The map (data/ht/geo.js) is Natural Earth admin-1 (10 departments), which matches Haiti's outline in the China view.
Usage: python3 -I tools/content/batches/add_ht1.py <app_dir> tools/content/batches/coords/add_ht1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "ht", DATE)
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
    BK("the-kingdom-of-this-world", "The Kingdom of This World", "这个世界的王国", "El reino de este mundo", "Alejo Carpentier", "阿莱霍·卡彭铁尔", "1949", "es", False, ["Ti Noel", "Macandal", "Henri Christophe"]),
    BK("the-comedians", "The Comedians", "喜剧演员", None, "Graham Greene", "格雷厄姆·格林", "1966", "en", False, ["Hotel Trianon", "Brown", "Papa Doc"]),
    BK("brother-im-dying", "Brother, I'm Dying", "兄弟，我要死了", None, "Edwidge Danticat", "埃德维奇·丹蒂卡", "2007", "en", False, ["Joseph Dantica", "Mira Danticat", "Bel Air"]),
]
OLD = []

places = [
    b.ORIG("ht-sans-souci", "Sans-Souci Palace, Milot", "米洛的无忧宫", *C("ht-sans-souci"),
        "Ruined royal palace at Milot in the north of Haiti, built for Henri Christophe, who rose from cook to soldier to King Henry I of northern Haiti; his mountain fortress, the Citadelle Laferrière, stands on the ridge above. In Alejo Carpentier's The Kingdom of This World (1949), written after the Cuban novelist's journey to Haiti in 1943 and the book in whose preface he set out his idea of 'the marvellous real', the old slave Ti Noel is forced to labour on Christophe's buildings, and the king's reign ends with the palace overrun. The photo shows the ruins of the palace. The pin is the palace",
        "海地北部米洛的王宫遗址，为亨利·克里斯托夫所建：他从厨子当上士兵，又成了北部海地的国王亨利一世；他的山顶要塞拉费里埃城堡就在上方的山脊上。古巴作家阿莱霍·卡彭铁尔 1943 年去了一趟海地，写出《这个世界的王国》（1949），并在这本书的序言里提出了“神奇的现实”；书中年老的奴隶蒂·诺埃尔被迫为克里斯托夫的工程干苦役，国王的统治以王宫失守告终。照片是王宫的遗址。图钉标在王宫"),
    b.PROTO("ht-oloffson", "Hotel Oloffson, Port-au-Prince (Hotel Trianon)", "太子港奥洛夫森酒店（特里亚农酒店的原型）", *C("ht-oloffson"),
        "Gingerbread mansion of the late nineteenth century in central Port-au-Prince, turned into a hotel that played host to writers, actors and artists. It was the model for the Hotel Trianon in Graham Greene's The Comedians (1966), whose owner, Brown, returns to Haiti under Papa Doc Duvalier and his secret police, the Tontons Macoute; Duvalier's government attacked the book in a pamphlet. The hotel was burned down by gangs in July 2025. The photo shows the hotel before the fire. The pin is the hotel",
        "太子港市中心一座 19 世纪末的“姜饼屋”式宅邸，后来改成酒店，接待过许多作家、演员和艺术家。它是格雷厄姆·格林《喜剧演员》（1966）里特里亚农酒店的原型：酒店老板布朗回到“爸爸医生”杜瓦利埃和他的秘密警察“通顿马库特”统治下的海地；杜瓦利埃政府还专门印了小册子攻击这本书。2025 年 7 月，这家酒店被帮派纵火烧毁。照片是火灾之前的酒店。图钉标在酒店"),
    b.ORIG("ht-bel-air", "Bel Air, Port-au-Prince", "太子港贝莱尔区", *C("ht-bel-air"),
        "Old hillside neighbourhood of Port-au-Prince. Edwidge Danticat spent the first twelve years of her life here, from the age of four in the house of her uncle Joseph Dantica, a pastor who ran a church and a school, after her parents left for New York. Her memoir Brother, I'm Dying (2007), winner of the National Book Critics Circle Award for autobiography, tells how in 2004 her eighty-one-year-old uncle was driven out of Bel Air after his church was burned, fled to Miami and died in immigration detention. The photo shows stalls on a street in Bel Air. The pin is the neighbourhood",
        "太子港山坡上的老街区。埃德维奇·丹蒂卡人生的头十二年是在这里度过的：父母去了纽约后，她从四岁起住在伯父约瑟夫·丹蒂卡家；伯父是牧师，办了一座教堂和一所学校。她的回忆录《兄弟，我要死了》（2007）获美国国家书评人协会奖传记类奖，写的是 2004 年八十一岁的伯父在教堂被烧后被赶出贝莱尔，逃到迈阿密，死在移民拘留中。照片是贝莱尔街边的摊位。图钉标在街区"),
]

lines = [
    b.S("ht-kw-1", "the-kingdom-of-this-world", "ht-sans-souci", "Part three: the king's buildings", "第三部：国王的工程",
        "Old and back from Cuba, Ti Noel finds that the cook Henri Christophe has made himself king and is using his own people as slaves to raise statues, palaces and a vast fortress, a slavery he finds worse than any under the French. Fungi and lightning attack the Citadel before it is finished; the king is tormented by thunder and by the ghosts of those he has tortured, and in the end Sans-Souci is overrun.",
        "年老的蒂·诺埃尔从古巴回来，发现当年的厨子亨利·克里斯托夫做了国王，正驱使自己的同胞当奴隶，造雕像、宫殿和一座巨大的要塞；在他看来，这比法国人统治下的奴役还要糟。城堡还没完工，就遭霉菌和雷电侵袭；国王被雷声和受过他酷刑的人的鬼魂折磨，最后无忧宫失守。",
        ["Sans-Souci"], ["无忧宫"], "https://en.wikipedia.org/wiki/The_Kingdom_of_This_World"),
    b.S("ht-co-1", "the-comedians", "ht-oloffson", "The novel as a whole", "全书",
        "Three men meet on a ship bound for Haiti, where Papa Doc and his Tontons Macoute rule by fear: Brown, who owns a hotel in Port-au-Prince, the Trianon; Smith, an innocent American; and Jones, a confidence man. Their ordinary names suggest a curious facelessness; they are the comedians of the title, hiding behind actors' masks.",
        "三个人在开往海地的船上相遇，那里“爸爸医生”和他的通顿马库特用恐怖统治着国家：一个是在太子港开特里亚农酒店的布朗，一个是天真的美国人史密斯，一个是骗子琼斯。他们平平无奇的名字透着一种奇怪的面目模糊；他们就是书名里的“喜剧演员”，躲在演员的面具后面。",
        ["Trianon"], ["特里亚农"], "https://en.wikipedia.org/wiki/The_Comedians_(novel) ; https://www.penguin.co.uk/books/355595/the-comedians-by-graham-greene/9780099478379"),
    b.S("ht-bd-1", "brother-im-dying", "ht-bel-air", "The memoir as a whole", "全书",
        "In 2004 Danticat learns on the same day that she is pregnant with her first child and that her father, Mira, is terminally ill. That autumn, after a raid by UN troops and Haitian police in Bel Air, gangs burn her uncle Joseph's church, ransack his house and demand that he pay for their dead; he escapes to Miami to ask for asylum and dies a few days later in the custody of the immigration service.",
        "2004 年，丹蒂卡在同一天得知自己怀了第一个孩子，而父亲米拉身患绝症。那年秋天，联合国部队和海地警察在贝莱尔扫荡之后，帮派烧了伯父约瑟夫的教堂，洗劫他的家，逼他为死去的同伙付丧葬费；他逃到迈阿密申请避难，几天后死在移民局的羁押中。",
        ["Bel Air"], ["贝莱尔"], "https://en.wikipedia.org/wiki/Brother,_I%27m_Dying ; https://www.csmonitor.com/2007/0911/p13s02-bogn.html ; https://www.inquirer.com/inquirer/magazine/20070925_Memoir_of_family_tragedy.html"),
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

HEAD = "// Haiti, hand-written content (tools/content/batches/add_ht1.py, 2026-12-03).\n"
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
