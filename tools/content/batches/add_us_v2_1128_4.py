"""11-28: United States, rule-v2 re-check (tools/selection/us.md), batch 4: Pennsylvania, Maryland and Washington, D.C.
New books:
- The Autobiography of Benjamin Franklin (public domain): Franklin Court on Market Street, Philadelphia; his first walk up
  Market Street with three puffy rolls, verbatim from English Wikisource ("The Autobiography of Benjamin Franklin/Section
  Thirteen", which keeps the manuscript's spelling and capitals);
- The Rabbit novels (John Updike): Reading, Pennsylvania, which Brewer has much in common with (en.wikipedia "Brewer (John
  Updike)"); scene note;
- The Lovely Bones (Alice Sebold): Norristown, Pennsylvania, named in the novel; scene note;
- The Killer Angels (Michael Shaara): Little Round Top, Gettysburg; scene note.
Books already in the app that had no line, now given one (user 11-28: the house-only books on an A list get their story place
and a passage):
- Narrative of the Life of Frederick Douglass (1845): Chapter X, Gardner's shipyard on Fell's Point, verbatim from English
  Wikisource, at the existing Fell's Point place; the passage stops before the shipyard voices, which carry slurs;
- The Education of Henry Adams (1918): Chapter XXI, the house on La Fayette Square, verbatim from English Wikisource, at the
  existing Lafayette Square place; the page writes its dashes as the numeric reference &#151;, which is set here as an em dash.
Coordinates: coords/add_us_v2_1128_4.json.
Usage: python3 -I tools/content/batches/add_us_v2_1128_4.py <app_dir> tools/content/batches/coords/add_us_v2_1128_4.json <wikisource_dir>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
import wikisource as ws

APP, CO, WS = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
DATE = "2026-11-28"
b.init(APP, "", "us", DATE)
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]

def append(path, entries, marker):
    s = open(path, encoding="utf-8").read()
    i = s.rstrip().rfind("];")
    head = s[:i].rstrip()
    sep = "\n" if head.endswith("[") else ",\n"
    s = head.rstrip(",") + sep + "  // —— " + marker + " ——\n" + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n"
    open(path + ".new", "w", encoding="utf-8").write(s); os.replace(path + ".new", path)

def BK(id, title, zh, author, author_zh, year, aliases, **kw):
    d = dict(id=id, title=title, title_zh=zh, title_orig=title, author=author, author_zh=author_zh, year=year, orig_lang="en",
             public_domain=False, source_url=None, author_orig=author, aliases=aliases)
    d.update(kw); return d

def part(title, start, end, ents=()):
    """from `start` to the end of `end`, inside one line of the page; `ents`: numeric references the page leaves undecoded"""
    t = ws.text(WS, title)
    i = t.find(start); assert i >= 0, (title, start)
    assert t.find(start, i + 1) < 0, (title, start, "not unique")
    j = t.find(end, i); assert j >= 0, (title, start, end)
    s = t[i:j + len(end)]
    for e, c in ents:
        s = s.replace(e, c)
    assert "\n" not in s and "  " not in s and "\xa0" not in s and "[" not in s and "&#" not in s, (title, start)
    return s

FR = "The Autobiography of Benjamin Franklin/Section Thirteen"
DG = "Narrative of the Life of Frederick Douglass, an American Slave/Chapter 10"
HA = "The Education of Henry Adams (1918)/Chapter 21"

books = [
    BK("franklin-autobiography", "The Autobiography of Benjamin Franklin", "富兰克林自传", "Benjamin Franklin", "本杰明·富兰克林", "1791",
       ["The Autobiography of Benjamin Franklin", "Autobiography", "Memoirs", "Benjamin Franklin", "Deborah Read", "Franklin"],
       public_domain=True, source_url="https://en.wikisource.org/wiki/The_Autobiography_of_Benjamin_Franklin"),
    BK("rabbit-angstrom", "Rabbit Angstrom (Rabbit, Run and its sequels)", "兔子四部曲", "John Updike", "约翰·厄普代克", "1960–1990",
       ["Rabbit, Run", "Rabbit Redux", "Rabbit Is Rich", "Rabbit at Rest", "Rabbit Angstrom", "Harry Angstrom", "Brewer", "Mt. Judge", "Updike"]),
    BK("lovely-bones", "The Lovely Bones", "可爱的骨头", "Alice Sebold", "艾丽斯·西伯德", "2002",
       ["The Lovely Bones", "Susie Salmon", "George Harvey", "Lindsey Salmon", "Jack Salmon", "Norristown"]),
    BK("killer-angels", "The Killer Angels", "杀手天使", "Michael Shaara", "迈克尔·沙拉", "1974",
       ["The Killer Angels", "Joshua Lawrence Chamberlain", "James Longstreet", "Robert E. Lee", "John Buford", "Gettysburg", "Little Round Top"]),
]

places = [
    b.ORIG("us-franklin-court", "Franklin Court, Market Street, Philadelphia", "费城 · 市场街富兰克林庭院", *C("us-franklin-court"),
        "The courtyard off Market Street where Benjamin Franklin built his house in 1763; he settled in it for good in 1785 and died there in 1790. The house was demolished in 1812. Since 1976 a white steel “ghost” frame by Venturi and Rauch traces the outline of the house and print shop above their excavated remains, with an underground museum, and the buildings facing Market Street hold a working post office and printing shop. In his Autobiography Franklin tells of first arriving in Philadelphia, a young runaway printer from Boston, landing at the Market Street wharf and walking up Market Street eating a puffy roll",
        "市场街边的一处庭院。本杰明·富兰克林 1763 年在这里盖了房子，1785 年起长住，1790 年在这里去世。房子在 1812 年被拆。1976 年起，文丘里与劳赫设计的白色钢架“幽灵”勾出了住宅和印刷所的轮廓，下面是发掘出来的遗迹，还有一座地下博物馆；临市场街的几栋楼里，邮局和印刷铺至今照常营业。富兰克林在《自传》里写过他头一回来费城的情形：一个从波士顿出走的年轻印刷工，在市场街码头上岸，啃着松软的面包卷沿市场街往上走"),
    b.PROTO("us-reading-pa", "Reading, Pennsylvania", "宾夕法尼亚 · 雷丁", *C("us-reading-pa"),
        "The red-brick city in Berks County where John Updike was born; he grew up in Shillington, a small town just outside it. Brewer, the “flowerpot city” of red brick where Harry “Rabbit” Angstrom lives through Updike's four Rabbit novels (1960–1990), has much in common with Reading, though it is a composite of many places; Rabbit's suburb, Mt. Judge, is modelled on the borough of Mount Penn, at the foot of the ridge of the same name above the city; this photo was taken from the Pagoda on that ridge",
        "伯克斯县的一座红砖城市，约翰·厄普代克就出生在这里，在城边的小镇希灵顿长大。厄普代克四部“兔子”小说（1960–1990）里，哈里·“兔子”·安斯特朗一辈子生活的红砖“花盆城”布鲁尔，和雷丁有很多相似之处，虽然它其实糅合了好几个地方；兔子住的郊区贾奇山，原型是城边佩恩山脚下的同名小镇；这张照片就是从佩恩山上的宝塔里拍的"),
    b.ORIG("us-norristown", "Norristown, Pennsylvania", "宾夕法尼亚 · 诺里斯敦", *C("us-norristown"),
        "The county seat of Montgomery County, on the Schuylkill River northwest of Philadelphia. In Alice Sebold's The Lovely Bones (2002) fourteen-year-old Susie Salmon is murdered by a neighbour on 6 December 1973 as she takes a shortcut home from school through a cornfield in Norristown, and from heaven she watches her family in the town carry on without her",
        "蒙哥马利县的县城，在费城西北的斯库尔基尔河边。艾丽斯·西伯德的《可爱的骨头》（2002）里，1973 年 12 月 6 日，十四岁的苏茜·萨蒙放学抄近路穿过诺里斯敦的一片玉米地回家，被邻居杀害；她在天堂里看着家人在这座小城里没有她地活下去"),
    b.ORIG("us-little-round-top", "Little Round Top, Gettysburg", "葛底斯堡 · 小圆顶", *C("us-little-round-top"),
        "The smaller of the two rocky hills south of Gettysburg, at the left end of the Union line. On 2 July 1863, the second day of the battle, Union troops beat off a Confederate assault here; the 20th Maine under Colonel Joshua Chamberlain fought its most famous action on the hill, ending in a downhill bayonet charge. Chamberlain's stand is one of the central scenes of Michael Shaara's The Killer Angels (1974). The hill is part of Gettysburg National Military Park",
        "葛底斯堡南边两座岩石山丘里较小的那座，在北军防线的左端。1863 年 7 月 2 日，战役第二天，北军在这里打退了南军的进攻；约书亚·张伯伦上校率领的缅因第二十团在这座山上打了它最有名的一仗，最后端着刺刀冲下山坡。张伯伦死守小圆顶，是迈克尔·沙拉《杀手天使》（1974）的核心场面之一。山丘如今属于葛底斯堡国家军事公园"),
]

lines = [
    dict(id="franklin-q1", book_id="franklin-autobiography", place_ids=["us-franklin-court"], location="Part One, arrival in Philadelphia", location_zh="第一部分，初到费城",
         text_en=part(FR, "Then I walk’d up the Street, gazing about,", "a most awkward ridiculous Appearance."),
         highlight_en=["Market Street", "three great Puffy Rolls"],
         text_zh="然后我沿街往上走，东张西望，在市场大楼附近碰见一个拿着面包的男孩。我向来拿面包当饭吃，问明他在哪儿买的，就照他指点直奔第二街的那家面包店，要买饼干，想的是我们在波士顿吃的那种，可费城好像不做；我又要一个三便士的面包，人家说没有这种。我既不懂两地钱币的差别和这里面包便宜，也叫不出他那些面包的名字，就让他随便给我三便士的。他便给了我三个又大又松软的面包卷。我对这分量吃了一惊，还是收下了；口袋里塞不下，就两只胳膊各夹一个，嘴里啃着第三个走了。就这样，我沿着市场街一直走到第四街，经过我未来岳父里德先生的家门口；她正站在门口，看见了我，觉得我的样子十分笨拙可笑——我当时也确实如此。",
         highlight_zh=["市场街", "三个又大又松软的面包卷"], translation="original", status="draft", checked=f"English Wikisource, {FR}, {DATE}"),
    dict(id="douglass-q1", book_id="douglass-narrative", place_ids=["us-fells-point"], location="Chapter X", location_zh="第十章",
         text_en="\n".join([
             part(DG, "In a few weeks after I went to Baltimore, Master Hugh hired me", "Their word was to be my law."),
             part(DG, "This was my school for eight months;", "horribly mangled in other respects.")]),
         highlight_en=["Fell's Point", "ship-builder"],
         text_zh="我回到巴尔的摩几个星期后，休少爷把我租给费尔斯角的大造船主威廉·加德纳先生，让我去学填船缝。可那里实在不是学手艺的地方。那年春天，加德纳先生正在造两艘大型军用双桅船，据说是给墨西哥政府造的。船要在当年七月下水，要是误了期，加德纳先生就得赔一大笔钱；所以我进去的时候，处处一片忙乱，根本没有工夫学什么。每个人只能干自己会干的活。一进船厂，加德纳先生给我的吩咐就是：木匠们叫我干什么，我就干什么。这等于让我听大约七十五个人随叫随到。我得把他们都当作主人，他们的话就是我的法律。\n这就是我上了八个月的学校；我本可以在那里待得更久，要不是我和四个白人学徒打了一场可怕的架：我的左眼几乎被打出来，身上别处也被打得血肉模糊。",
         highlight_zh=["费尔斯角", "造船主"], translation="original", status="draft", checked=f"English Wikisource, {DG}, {DATE}"),
    dict(id="adams-q1", book_id="education-adams", place_ids=["us-lafayette-square"], location="Chapter XXI, Twenty Years After (1892)", location_zh="第二十一章《二十年后（1892）》",
         text_en=part(HA, "In 1884 Adams joined him in employing Richardson", "no position in the world.", ents=[("&#151;", "—")]),
         highlight_en=["La Fayette Square"],
         text_zh="1884 年，亚当斯和他一起请理查森在拉法耶特广场边盖了两座相邻的房子。亚当斯若说有个家，这就是了。他只能回到拉法耶特广场的这座房子里来，因为他别无身份——在这世上没有任何位置。",
         highlight_zh=["拉法耶特广场"], translation="original", status="draft", checked=f"English Wikisource, {HA}, {DATE}"),
    b.S("rabbit-s1", "rabbit-angstrom", "us-reading-pa", "Rabbit, Run; Rabbit Redux; Rabbit Is Rich; Rabbit at Rest", "《兔子，跑吧》《兔子归来》《兔子富了》《兔子歇了》",
        "Four novels, about a decade apart, follow Harry “Rabbit” Angstrom, a former high-school basketball star, in the Pennsylvania city of Brewer and its suburb Mt. Judge. In Rabbit, Run (1960) he is twenty-six, selling a kitchen gadget, married to the pregnant Janice; he walks out and drives south, comes back but moves in with Ruth, returns when his daughter is born, then leaves again, and Janice, drunk and distraught, accidentally drowns the baby; at the funeral Rabbit runs once more. In Rabbit Redux (1971) he works as a Linotype operator in declining Brewer, and Janice leaves him. In Rabbit Is Rich (1981) the couple live comfortably off the Toyota dealership Janice inherited from her father. In Rabbit at Rest (1990), overweight and wintering in Florida, he loses the dealership through his son Nelson's drug habit, and after winning a game of one-on-one basketball has the heart attack that kills him. The last two novels each won the Pulitzer Prize. Brewer has much in common with Reading, where Updike was born.",
        "四部小说，大约十年一部，写前高中篮球明星哈里·“兔子”·安斯特朗在宾夕法尼亚的布鲁尔市和它的郊区贾奇山度过的一生。《兔子，跑吧》（1960）里，他二十六岁，推销一种厨房小工具，妻子贾尼丝怀着孕；他一走了之，开车南下，回来后却搬去和露丝同居，女儿出生时回了家，接着又走了；贾尼丝喝醉了酒、心烦意乱，失手把婴儿淹死在浴缸里，在葬礼上，兔子又一次跑了。《兔子归来》（1971）里，贾尼丝离他而去，他在日渐衰败的布鲁尔当莱诺铸排机排字工。《兔子富了》（1981）里，夫妻俩靠贾尼丝从父亲那里继承的丰田汽车行过上了富足日子。《兔子歇了》（1990）里，他发福了，冬天住在佛罗里达，因为儿子纳尔逊吸毒败了家业，丢了车行；在一场一对一的篮球赛赢了之后，他心脏病发作，就此死去。后两部都获得了普利策小说奖。布鲁尔和厄普代克出生的雷丁有很多相似之处。",
        ["Brewer", "Mt. Judge"], ["布鲁尔", "贾奇山"],
        "https://en.wikipedia.org/wiki/Rabbit,_Run; https://en.wikipedia.org/wiki/Rabbit_Redux; https://en.wikipedia.org/wiki/Rabbit_Is_Rich; https://en.wikipedia.org/wiki/Rabbit_at_Rest; https://en.wikipedia.org/wiki/Brewer_(John_Updike); https://www.loa.org/news-and-views/1467-john-updike-pennsylvania-and-the-matter-of-america; https://en.wikipedia.org/wiki/John_Updike"),
    b.S("lovelybones-s1", "lovely-bones", "us-norristown", "Throughout", "全书",
        "On 6 December 1973 fourteen-year-old Susie Salmon takes a shortcut home from school through a cornfield in Norristown, Pennsylvania, and is lured into an underground den by her neighbour George Harvey, who murders her. From her own heaven she watches the years that follow: her father Jack, sure of Harvey's guilt, is badly hurt in the cornfield one night; her mother Abigail leaves the family for California; her sister Lindsey breaks into Harvey's house and finds a drawing of the den, and Harvey flees the town. Years later he comes back to a more built-up Norristown, where the school is spreading over the cornfield. Susie slowly lets go of the living, and Harvey dies in New Hampshire, struck by an icicle and falling into a ravine.",
        "1973 年 12 月 6 日，十四岁的苏茜·萨蒙放学后抄近路穿过宾夕法尼亚州诺里斯敦的一片玉米地回家，被邻居乔治·哈维骗进一个地下洞穴杀害。她在自己的天堂里看着此后的岁月：父亲杰克认定哈维就是凶手，一天夜里在玉米地里被打成重伤；母亲阿比盖尔离家去了加利福尼亚；妹妹林赛闯进哈维家，找到了那个洞穴的图纸，哈维逃离了小城。多年以后他回来，诺里斯敦已经盖满了房子，学校正往那片玉米地上扩建。苏茜慢慢放下了人间，而哈维死在新罕布什尔：一根冰凌砸中他，他跌进了山沟。",
        ["Norristown"], ["诺里斯敦"],
        "https://en.wikipedia.org/wiki/The_Lovely_Bones"),
    b.S("killerangels-s1", "killer-angels", "us-little-round-top", "Day 2, July 2, 1863", "第二天，1863 年 7 月 2 日",
        "Gettysburg, Pennsylvania, from 29 June to 3 July 1863, told in turn by commanders on both sides. Robert E. Lee leads the Confederate army into Pennsylvania hoping for a crushing victory that will end the war; his friend James Longstreet keeps urging him not to attack the Union army on its high ground. John Buford's Union cavalry seizes the high ground on 1 July. On 2 July Colonel Joshua Lawrence Chamberlain of the 20th Maine is told that he holds the very end of the Union line, on Little Round Top, and must hold at any cost; in a brilliant and costly action he drives the Confederate attack back. On 3 July Lee orders a frontal assault on the Union centre: Pickett's Charge is turned back with heavy losses, and Lee orders a retreat. The title comes from Chamberlain's father: if man is an angel, he is a murdering one.",
        "1863 年 6 月 29 日到 7 月 3 日的宾夕法尼亚葛底斯堡，由南北两边的指挥官轮流讲述。罗伯特·E. 李率南军开进宾夕法尼亚，想打一场大胜仗结束战争；他的朋友詹姆斯·朗斯特里特一再劝他不要去攻打占据高地的北军。7 月 1 日，约翰·布福德的北军骑兵抢先占住了高地。7 月 2 日，缅因第二十团的约书亚·劳伦斯·张伯伦上校接到命令：他守的是北军防线的最末端，在小圆顶上，无论如何都要守住；他打得漂亮，也付出了惨重代价，终于把南军的进攻打退。7 月 3 日，李下令正面强攻北军中路，皮克特冲锋损失惨重，被打了回去，李只得下令撤退。书名来自张伯伦的父亲：人要是天使，也是会杀人的天使。",
        ["Little Round Top"], ["小圆顶"],
        "https://en.wikipedia.org/wiki/The_Killer_Angels; https://en.wikipedia.org/wiki/Little_Round_Top"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books and {"douglass-narrative", "education-adams"} <= all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert {"us-fells-point", "us-lafayette-square"} <= all_places
assert not {l["id"] for l in lines} & all_lines
for l in lines:
    for h in l["highlight_en"]: assert h in l["text_en"], (l["id"], h)
    for h in l.get("highlight_zh", []): assert h in l["text_zh"], (l["id"], h)
if __name__ == "__main__":
    note = "11-28 US rule-v2 re-check, batch 4: Pennsylvania, Maryland and Washington, D.C. (add_us_v2_1128_4.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
