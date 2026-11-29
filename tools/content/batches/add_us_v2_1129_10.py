"""11-29: United States, rule-v2 re-check (tools/selection/us.md), batch 10: the mountain states and Hawaii.
New books:
- Red Harvest (Dashiell Hammett, 1929, in the US public domain since 1 January 2025): Butte, Montana; en.wikipedia says some of
  the novel was inspired by the Anaconda Road massacre in Butte, and its first sentence is set there; the opening and the
  first sight of Personville, verbatim from English Wikisource ("Red Harvest (1929)/Chapter 1");
- Housekeeping (Marilynne Robinson): Sandpoint, Idaho, on Lake Pend Oreille, which Fingerbone somewhat resembles; scene note.
Books already in the app that had no line, now given one (user 11-28: the house-only books on an A list get their story place
and a passage), scene notes at the existing places:
- The Stand (Stephen King) at Boulder; From Here to Eternity (James Jones) at Schofield Barracks.
Held back: Riders of the Purple Sage (Zane Grey); its Cottonwoods, Utah is invented and no source ties it to a real place.
Coordinates: coords/add_us_v2_1129_10.json.
Usage: python3 -I tools/content/batches/add_us_v2_1129_10.py <app_dir> tools/content/batches/coords/add_us_v2_1129_10.json <wikisource_dir>"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
import wikisource as ws

APP, CO, WS = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8")), sys.argv[3]
DATE = "2026-11-29"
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

def part(title, start, end):
    """from `start` to the end of `end`, inside one line of the page"""
    t = ws.text(WS, title)
    i = t.find(start); assert i >= 0, (title, start)
    assert t.find(start, i + 1) < 0, (title, start, "not unique")
    j = t.find(end, i); assert j >= 0, (title, start, end)
    s = t[i:j + len(end)]
    assert "\n" not in s and "  " not in s and "\xa0" not in s and "[" not in s and "&#" not in s, (title, start)
    return s

RH = "Red Harvest (1929)/Chapter 1"

books = [
    BK("red-harvest", "Red Harvest", "红色收获", "Dashiell Hammett", "达希尔·哈米特", "1929",
       ["Red Harvest", "the Continental Op", "Personville", "Poisonville", "Elihu Willsson", "Dinah Brand", "Hammett"],
       public_domain=True, source_url="https://en.wikisource.org/wiki/Red_Harvest_(1929)"),
    BK("housekeeping-robinson", "Housekeeping", "管家", "Marilynne Robinson", "玛丽莲·罗宾逊", "1980",
       ["Housekeeping", "Ruth", "Ruthie", "Lucille", "Sylvie Fisher", "Fingerbone", "Robinson"]),
]

places = [
    b.PROTO("us-butte", "Butte, Montana", "蒙大拿 · 比尤特", *C("us-butte"),
        "The copper-mining city of southwest Montana. Dashiell Hammett, who had worked as a Pinkerton detective, drew part of Red Harvest (1929) from the Anaconda Road massacre, a labour dispute in Butte in 1920; the novel's ugly mining town of Personville, which its people call Poisonville, is taken over by gangs after a strike, and its very first sentence is set in Butte",
        "蒙大拿西南部的铜矿城。当过平克顿侦探的达希尔·哈米特，写《红色收获》（1929）时部分取材于 1920 年比尤特的一场劳资冲突，即“阿纳康达路屠杀”；小说里那座丑陋的矿城珀森维尔，被当地人叫作“毒维尔”，一场罢工之后落进了几帮匪徒手里，而全书的第一句话就发生在比尤特"),
    b.PROTO("us-sandpoint", "Sandpoint, Idaho", "爱达荷 · 桑德波因特", *C("us-sandpoint"),
        "Marilynne Robinson's home town, on the shore of Lake Pend Oreille, Idaho's largest lake, crossed by a long railway bridge on the line to Spokane and Montana. The town of Fingerbone in Housekeeping (1980), on its lake with its railway bridge, from which a passenger train plunges early in the novel, somewhat resembles Sandpoint",
        "玛丽莲·罗宾逊的家乡，在爱达荷最大的湖彭德奥雷利湖边，一座长长的铁路桥横跨湖面，通往斯波坎和蒙大拿。《管家》（1980）里的芬格博恩镇也在湖边，也有一座铁路桥，小说开头不久，一列客车就从这座桥上冲进了湖里；芬格博恩有几分像桑德波因特"),
]

lines = [
    dict(id="redharvest-q1", book_id="red-harvest", place_ids=["us-butte"], location="Chapter I, opening", location_zh="第一章开头",
         text_en="\n".join([
             part(RH, "I first heard Personville called Poisonville", "went to Personville and learned better."),
             part(RH, "The city wasn't pretty.", "come out of the smelters' stacks.")]),
         highlight_en=["Butte", "Poisonville"],
         text_zh="我第一次听人把珀森维尔叫成“毒维尔”，是在比尤特的“大船”，说这话的是个红头发的铲矿工，叫希基·杜威。他把 shirt（衬衫）也念成 shoit。他把城名念成那样，我没多想。后来我听见那些 r 音念得很准的人也这么念，我还是只当它是那种没什么意思的俏皮话，就像贼把 dictionary（字典）叫成 richardsnary 一样。几年以后我去了珀森维尔，才明白过来。\n这座城不好看。盖城的人大多喜欢俗艳。也许起初还算成功。可后来，冶炼厂的砖烟囱高高地立在南边一座阴沉的山前，把一切都熏成了一色的黄灰。结果就是一座四万人的丑城，夹在两座丑山之间一道丑陋的山口里，两座山都让采矿弄得脏兮兮的。上面罩着一片灰暗的天，像是从冶炼厂的烟囱里冒出来的。",
         highlight_zh=["比尤特", "毒维尔"], translation="original", status="draft", checked=f"English Wikisource, {RH}, {DATE}"),
    b.S("housekeeping-s1", "housekeeping-robinson", "us-sandpoint", "Throughout", "全书",
        "Ruth, called Ruthie, tells how she and her younger sister Lucille were raised by a succession of relatives in Fingerbone, Idaho, a town on a lake, after their mother Helen left them with her own mother and then took her own life. Early in the novel a passenger train plunges from the railway bridge into the lake. After their grandmother dies, two great-aunts, Lily and Nona, try to look after them; then their aunt Sylvie, who has been living as a transient, comes home to keep house. At first the three are close, but Lucille comes to dislike their eccentric way of life and moves in with her home-economics teacher, Miss Royce. When the courts question whether Ruthie is being properly cared for, Sylvie goes back to life on the road and takes Ruthie with her. The novel is about housekeeping in its larger sense: keeping a home for oneself and one's family in the face of loss.",
        "露丝，小名露西，讲述她和妹妹卢西尔怎样在爱达荷湖边的小镇芬格博恩，由一个又一个亲戚带大：母亲海伦把她们丢给外婆，随后自尽了。小说开头不久，一列客车从铁路桥上冲进了湖里。外婆死后，两位姑婆莉莉和诺娜试着照看她们；后来，一直四处漂泊的姨妈西尔维回来持家。起初三人相依为命，可卢西尔渐渐受不了她们古怪的过法，搬去和家政课老师罗伊斯小姐同住。法院开始过问露西有没有得到妥善照顾时，西尔维重新踏上流浪的路，把露西也带走了。书名的“管家”不只是打扫屋子，更是在失去面前，为自己和家人守住一个家。",
        ["Fingerbone"], ["芬格博恩"],
        "https://en.wikipedia.org/wiki/Housekeeping_(novel)"),
    b.S("stand-s1", "stand-king", "us-boulder", "Throughout", "全书",
        "A weaponised strain of influenza escapes from a secret military laboratory in the Mojave Desert, and the “superflu”, or Captain Trips, kills some 99 per cent of the world's people within a month. Survivors across America, among them Stu Redman from Texas, the pregnant college student Frannie Goldsmith, the singer Larry Underwood and the deaf-mute Nick Andros, are drawn by dreams to Mother Abagail, a 108-year-old woman in Nebraska, who leads them to Boulder, Colorado. There they found the Free Zone, organise burial brigades and restore the electricity, while in Las Vegas the demonic Randall Flagg, the dark man, builds a cruel rival society. After a bombing in Boulder, Mother Abagail sends four men to Las Vegas to stand against Flagg; in the end a nuclear warhead destroys the city and Flagg's followers, and Stu makes his way back to Boulder and Frannie.",
        "一种武器化的流感病毒从莫哈韦沙漠的一座秘密军事实验室泄漏出来，这场“超级流感”，又叫“特里普斯船长”，一个月内杀死了世界上约百分之九十九的人。美国各地的幸存者，得克萨斯来的斯图·雷德曼、怀孕的大学生弗兰妮·戈德史密斯、歌手拉里·安德伍德、聋哑的尼克·安德罗斯等人，被梦境引到内布拉斯加一位一百零八岁的老妇人阿巴盖尔大妈身边，又跟着她来到科罗拉多的博尔德。他们在这里建立“自由区”，组织埋尸队，恢复供电；而在拉斯维加斯，魔鬼般的“黑衣人”兰德尔·弗拉格建起了一个残酷的对立社会。博尔德发生一场爆炸之后，阿巴盖尔大妈派四个男人去拉斯维加斯对抗弗拉格；最后一枚核弹头摧毁了那座城和弗拉格的追随者，斯图一路辗转回到博尔德，回到弗兰妮身边。",
        ["Boulder"], ["博尔德"],
        "https://en.wikipedia.org/wiki/The_Stand"),
    b.S("eternity-s1", "from-here-eternity", "us-schofield", "Throughout", "全书",
        "Schofield Barracks, Hawaii, 1941. Private Robert E. Lee Prewitt, a career soldier and a gifted bugler, transfers to G Company, whose captain, Dana Holmes, coaches the regimental boxing team and wants Prew, once a fine welterweight, to box for him. Prew has sworn off boxing after blinding a sparring partner and refuses, and is given “the Treatment”, daily hazing meant to break him. First Sergeant Milt Warden, who runs the company, comes to respect him, and begins a dangerous affair with Holmes's wife, Karen. Prew falls in love with Lorene, a prostitute who plans to go home to Oregon and marry respectably; after a fight he is sent to the stockade, where he sees prisoners beaten, and on his release he kills the brutal guard Judson in a knife fight and hides with Lorene. When the Japanese attack Pearl Harbor on 7 December, Prew tries to rejoin his unit, runs from guards who stop him and is shot dead.",
        "1941 年，夏威夷斯科菲尔德兵营。职业军人、出色的号手、二等兵罗伯特·E. 李·普鲁伊特调到 G 连，连长达纳·霍姆斯是团里拳击队的教练，想让当年拳打得很好的普鲁伊特替他上场。普鲁伊特打拳时误伤一个陪练、弄瞎了对方的眼睛，从此发誓不再上拳台，便一口回绝，于是被施以“特殊待遇”，天天受折磨，要把他整垮。实际掌管连队的上士米尔特·沃登渐渐敬重他，自己则和霍姆斯的妻子卡伦开始了一段危险的私情。普鲁伊特爱上了妓女洛琳，她打算攒够钱回俄勒冈老家，体体面面地嫁人；一场斗殴后，他被关进禁闭营，亲眼看见犯人遭毒打，出来后在一场刀斗中杀了残暴的看守贾德森，躲到洛琳那里。12 月 7 日日军偷袭珍珠港，普鲁伊特想回连队，路上被卫兵拦下，他转身就跑，被开枪打死。",
        ["Schofield Barracks"], ["斯科菲尔德兵营"],
        "https://en.wikipedia.org/wiki/From_Here_to_Eternity_(novel)"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books and {"stand-king", "from-here-eternity"} <= all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places
assert {"us-boulder", "us-schofield"} <= all_places
assert not {l["id"] for l in lines} & all_lines
for l in lines:
    for h in l["highlight_en"]: assert h in l["text_en"], (l["id"], h)
    for h in l.get("highlight_zh", []): assert h in l["text_zh"], (l["id"], h)
if __name__ == "__main__":
    note = "11-29 US rule-v2 re-check, batch 10: the mountain states and Hawaii (add_us_v2_1129_10.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
