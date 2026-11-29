"""11-29: United States, rule-v2 re-check (tools/selection/us.md), batch 8: Kansas, Oklahoma, New Mexico, Texas and Arizona.
New books (in copyright, scene notes, no quotation):
- In Cold Blood (Truman Capote): Holcomb, Kansas. The Clutter house is a private home; the place is the town, and the photo
  shows the grain elevator and the old Santa Fe railway line, not the house;
- The Outsiders (S. E. Hinton): Tulsa, where the novel is set though the book never names it (prototype);
- Bless Me, Ultima (Rudolfo Anaya): Santa Rosa, New Mexico, which Anaya called the real setting of his Guadalupe (prototype);
- Blood Meridian (Cormac McCarthy): the Yuma Crossing of the Colorado River, where the Glanton gang seizes the ferry.
A book already in the app that had no line, now given one: All the Pretty Horses (Cormac McCarthy), a scene note at the
existing San Angelo place.
Held back (their towns are invented and no source ties them to a real place): The Corrections (St. Jude), Gone Girl (North
Carthage, Missouri; the film was shot in Cape Girardeau, a film location only), A Thousand Acres (Zebulon County, Iowa), Jesus'
Son (an unnamed small town in Iowa).
Coordinates: coords/add_us_v2_1129_8.json.
Usage: python3 -I tools/content/batches/add_us_v2_1129_8.py <app_dir> tools/content/batches/coords/add_us_v2_1129_8.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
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

def BK(id, title, zh, author, author_zh, year, aliases):
    return dict(id=id, title=title, title_zh=zh, title_orig=title, author=author, author_zh=author_zh, year=year, orig_lang="en",
                public_domain=False, source_url=None, author_orig=author, aliases=aliases)

books = [
    BK("in-cold-blood", "In Cold Blood", "冷血", "Truman Capote", "杜鲁门·卡波特", "1966",
       ["In Cold Blood", "Clutter family", "Perry Smith", "Richard Hickock", "Holcomb", "Capote"]),
    BK("the-outsiders", "The Outsiders", "局外人", "S. E. Hinton", "S. E. 欣顿", "1967",
       ["The Outsiders", "Ponyboy Curtis", "Johnny Cade", "Dallas Winston", "Sodapop Curtis", "greasers", "Socs", "Hinton"]),
    BK("bless-me-ultima", "Bless Me, Ultima", "保佑我，乌尔蒂玛", "Rudolfo Anaya", "鲁道夫·阿纳亚", "1972",
       ["Bless Me, Ultima", "Antonio Márez", "Ultima", "curandera", "Guadalupe", "Anaya"]),
    BK("blood-meridian", "Blood Meridian", "血色子午线", "Cormac McCarthy", "科马克·麦卡锡", "1985",
       ["Blood Meridian", "Blood Meridian or the Evening Redness in the West", "the Kid", "Judge Holden", "John Joel Glanton", "Glanton gang", "McCarthy"]),
]

places = [
    b.ORIG("us-holcomb", "Holcomb, Kansas", "堪萨斯 · 霍尔科姆", *C("us-holcomb"),
        "A small farming town on the High Plains of western Kansas, south of Highway 50, once a station and shipping point on the Atchison, Topeka and Santa Fe Railway. In November 1959 four members of the Clutter family were murdered in their farmhouse just outside the town by two ex-convicts; Truman Capote came here with Harper Lee to report on the crime, and In Cold Blood (1966) tells the story. The house is a private home; the photo shows the grain elevator and the railway at the edge of town",
        "堪萨斯西部高原上的一个农业小镇，在 50 号公路南边，当年是艾奇逊—托皮卡—圣菲铁路上的车站和货运点。1959 年 11 月，克拉特一家四口在镇外的农舍里被两个刚出狱的犯人杀害；杜鲁门·卡波特和哈珀·李一起来这里采访，写成了《冷血》（1966）。那座房子是私宅；照片拍的是镇边的谷仓和铁路"),
    b.PROTO("us-tulsa", "Tulsa, Oklahoma", "俄克拉何马 · 塔尔萨", *C("us-tulsa"),
        "The Oklahoma city in which S. E. Hinton's The Outsiders (1967), begun when she was fifteen and written mostly in her junior year of high school, is set, although the book never names it: the story of the working-class greasers and the rich Socs, of a drive-in, a park fountain and a rumble",
        "俄克拉何马州的城市。S. E. 欣顿十五岁动笔、高三那年写成大半的《局外人》（1967）就发生在这里，虽然书里从没点出城名：工人家庭的“油头仔”和有钱人家的“社会派”之间的对立，汽车影院、公园的喷泉和一场群架"),
    b.PROTO("us-santa-rosa-nm", "Santa Rosa, New Mexico", "新墨西哥 · 圣罗莎", *C("us-santa-rosa-nm"),
        "A small town on the Pecos River in eastern New Mexico, where Rudolfo Anaya's family moved from the llano when he was a child. Anaya said that Bless Me, Ultima (1972), set in a small town in eastern New Mexico called Guadalupe, “is really the setting of my home town Santa Rosa”, and that many of its characters were his childhood friends",
        "新墨西哥东部佩科斯河边的小镇，鲁道夫·阿纳亚小时候全家从大草原搬到这里。《保佑我，乌尔蒂玛》（1972）发生在新墨西哥东部一个叫瓜达卢佩的小镇，阿纳亚说，那其实就是他的家乡圣罗莎，书里很多人物都是他儿时的朋友"),
    b.ORIG("us-yuma-crossing", "Yuma Crossing, Colorado River", "科罗拉多河 · 尤马渡口", *C("us-yuma-crossing"),
        "The narrow crossing of the Colorado River at Yuma, in the 18th and 19th centuries the only crossing of the lower river for non-Native travellers, much used by settlers and prospectors during the California gold rush. The scalp hunter John Joel Glanton and his gang took over a ferry here, and in April 1850 were killed by the Quechan (Yuma) people; in Cormac McCarthy's Blood Meridian (1985) his gang takes the ferry by betraying the Yumas, preys on travellers and is massacred. The Ocean-to-Ocean Bridge of 1915 now spans the crossing",
        "科罗拉多河在尤马收窄形成的渡口，十八、十九世纪里，它是非原住民过下游河段唯一的渡口，加利福尼亚淘金热时，移民和淘金者大多从这里过河。剥头皮的约翰·乔尔·格兰顿一伙在这里接手了一条渡船，1850 年 4 月被克查人（尤马人）杀死；科马克·麦卡锡的《血色子午线》（1985）里，他的匪帮出卖了尤马人、夺下渡船，劫掠过往行人，最后遭到屠杀。1915 年建成的“洋到洋大桥”如今横跨在渡口上"),
]

lines = [
    b.S("incoldblood-s1", "in-cold-blood", "us-holcomb", "Throughout", "全书",
        "Holcomb, Kansas, November 1959. Herb Clutter, a prosperous and respected farmer, lives on the edge of the village with his wife Bonnie and their two younger children, Nancy, sixteen, and Kenyon, fifteen. Two recently paroled ex-convicts, Richard Hickock and Perry Smith, drive across the state on a cellmate's tip that Clutter keeps a safe full of cash; there is no safe, and they kill all four for a few dollars. Capote tells the story in alternating strands: the family and the stunned village, the killers in flight, and the detectives of the Kansas Bureau of Investigation. The two are arrested in Las Vegas six weeks later, tried in Garden City, and hanged in 1965. Capote spent six years on the book, interviewing townspeople and investigators with his friend Harper Lee; critics note that parts of it differ from the record.",
        "1959 年 11 月，堪萨斯州霍尔科姆。富裕而受人敬重的农场主赫伯·克拉特住在村边，家里有妻子邦妮和两个小孩子，十六岁的南希和十五岁的凯尼恩。两个刚假释出狱的犯人理查德·希科克和佩里·史密斯，听了狱友的话，以为克拉特家里有个装满现金的保险箱，便开车横穿全州赶来；根本没有保险箱，他们为了几块钱杀了一家四口。卡波特把故事分成几条线交替讲述：这一家人和震惊的村子，两个凶手的逃亡，还有堪萨斯调查局的探员。六个星期后两人在拉斯维加斯被捕，在花园城受审，1965 年被处以绞刑。卡波特为这本书花了六年，和朋友哈珀·李一起采访镇民和调查人员；也有评论指出，书中有些地方与事实不符。",
        ["Holcomb"], ["霍尔科姆"],
        "https://en.wikipedia.org/wiki/In_Cold_Blood; https://en.wikipedia.org/wiki/Clutter_family_murders; https://en.wikipedia.org/wiki/Holcomb,_Kansas"),
    b.S("outsiders-s1", "the-outsiders", "us-tulsa", "Throughout", "全书",
        "Ponyboy Curtis, fourteen, lives with his older brothers Darry and Sodapop after their parents' death in a car crash; they belong to the greasers, the poor boys of the East Side, always at war with the rich Socs. One night Socs try to drown Ponyboy in a park fountain, and his friend Johnny stabs one of them, Bob, to death. With the hardened Dally's help the two hide in an abandoned church in the country, where Ponyboy reads Gone with the Wind to Johnny and recites Frost's “Nothing Gold Can Stay”. When the church catches fire they rescue a group of children; Johnny's back is broken. The greasers win the rumble, but Johnny dies, and Dally, beside himself, is shot by the police. Ponyboy writes their story for an English assignment. The novel is set in Tulsa, although the book never names the city.",
        "十四岁的庞尼伯伊·柯蒂斯在父母车祸身亡后，和两个哥哥达里、索达帕普一起过日子；他们是“油头仔”，东区的穷孩子，跟西区有钱的“社会派”势不两立。一天夜里，几个“社会派”要把庞尼伯伊按进公园的喷泉里淹死，他的朋友约翰尼一刀捅死了其中的鲍勃。在老练的达利帮助下，两人躲进乡下一座废弃的教堂，庞尼伯伊给约翰尼念《飘》，背诵弗罗斯特的《美好的事物不长久》。教堂起火时，他们冲进去救出一群孩子，约翰尼的脊背被砸断了。“油头仔”们打赢了群架，约翰尼却死了，悲痛失控的达利被警察开枪打死。庞尼伯伊把他们的故事写成了英语课的作文。小说发生在塔尔萨，虽然书里从没点出城名。",
        ["greasers", "Socs"], ["油头仔", "社会派"],
        "https://en.wikipedia.org/wiki/The_Outsiders_(novel)"),
    b.S("ultima-s1", "bless-me-ultima", "us-santa-rosa-nm", "Throughout", "全书",
        "Guadalupe, a small town in eastern New Mexico, just after the Second World War. Antonio Márez, nearly seven, tells his story as remembered by his adult self. His family takes in Ultima, an elderly curandera who was the midwife at his birth. His father's people, the Márez, are restless vaqueros of the llano; his mother's, the Lunas, devout farmers who want him to become a priest. Learning herbs and the ways of the land from Ultima, Antonio witnesses violent deaths, is disappointed by his First Communion, hears the legend of the Golden Carp, and watches Ultima cure his uncle Lucas of a curse laid by the three daughters of Tenorio, whose enmity in the end leads to her death. Anaya said the town is really his home town, Santa Rosa.",
        "二战刚结束时，新墨西哥东部的小镇瓜达卢佩。快满七岁的安东尼奥·马雷斯以成年后的回忆讲述自己的故事。家里收留了乌尔蒂玛，一位上了年纪的“库兰德拉”（民间草药医），他出生时就是她接的生。父亲那边的马雷斯家是大草原上闲不住的牛仔；母亲那边的卢纳家是虔诚的农民，盼着他将来当神父。安东尼奥跟着乌尔蒂玛认识草药、了解这片土地，亲眼看见暴力的死亡，第一次领圣餐却大失所望，听说了“金鲤鱼”的传说，还看着乌尔蒂玛为舅舅卢卡斯解除特诺里奥三个女儿下的诅咒；特诺里奥的仇恨最后也夺走了乌尔蒂玛的性命。阿纳亚说，这个小镇其实就是他的家乡圣罗莎。",
        ["Guadalupe"], ["瓜达卢佩"],
        "https://en.wikipedia.org/wiki/Bless_Me,_Ultima"),
    b.S("bloodmeridian-s1", "blood-meridian", "us-yuma-crossing", "Chapters XIII–XX, the Colorado River", "第十三至二十章，科罗拉多河",
        "The borderlands of Texas and Mexico, 1849–50. A runaway boy from Tennessee, known only as the Kid, falls in with a gang of scalp hunters led by the former Texas Ranger John Joel Glanton, with the hairless, seemingly ageless Judge Holden among them. Contracted by Chihuahua to bring in Apache scalps, the gang begins killing anyone whose scalp will pass, including the people of Mexican villages, until a bounty is put on Glanton. At the Colorado River they find a ferry, seize it by conspiring with and then betraying the nearby Yumas, and settle there preying on travellers, until the Yumas fall on them and kill Glanton and most of the gang. The Kid escapes, wounded; decades later he meets the Judge again in a saloon at Fort Griffin, Texas. The novel draws on Samuel Chamberlain's memoir and the historical Glanton gang.",
        "1849 至 1850 年，得克萨斯和墨西哥的边境地带。一个从田纳西出走、只被称作“孩子”的少年，混进了前得克萨斯骑警约翰·乔尔·格兰顿带领的一伙剥头皮的人，同伙里还有浑身无毛、仿佛不会老的霍尔顿法官。他们受奇瓦瓦当局雇用，交阿帕奇人的头皮领赏，后来却见人就杀，只要头皮能蒙混过关，连墨西哥村庄的村民也不放过，直到官府悬赏捉拿格兰顿。在科罗拉多河边，他们发现一条渡船，先和附近的尤马人勾结、又出卖了他们，把渡船据为己有，盘踞在那里劫掠过往行人，直到尤马人杀上门来，格兰顿和大半帮众都死了。“孩子”负伤逃脱；几十年后，他在得克萨斯格里芬堡的一家酒馆里又遇见了法官。小说取材于塞缪尔·张伯伦的回忆录和历史上真实的格兰顿帮。",
        ["Colorado River"], ["科罗拉多河"],
        "https://en.wikipedia.org/wiki/Blood_Meridian; https://en.wikipedia.org/wiki/Yuma_Crossing; https://en.wikipedia.org/wiki/John_Joel_Glanton"),
    b.S("prettyhorses-s1", "all-pretty-horses", "us-san-angelo", "Throughout", "全书",
        "1949. When his grandfather dies and the family ranch near San Angelo, Texas, is to be sold, sixteen-year-old John Grady Cole, raised largely by the ranch's Mexican family and fluent in Spanish, rides south into Mexico with his friend Lacey Rawlins to find work as cowboys. On the way they are joined by a boy of about thirteen calling himself Jimmy Blevins, whose fine horse and pistol bring them trouble. At a great ranch in the Bolsón de Cuatro Ciénegas in Coahuila, John Grady's gift with horses makes him a trainer, and he falls in love with the owner's daughter, Alejandra. Then Mexican rangers arrest him and Rawlins; Blevins, who has killed a man, is executed before their eyes, and the two survive a brutal prison. Alejandra keeps her promise to her family and refuses to marry him, and John Grady rides back to Texas alone. The novel won the National Book Award in 1992.",
        "1949 年。外祖父去世，得克萨斯州圣安杰洛附近的家族牧场就要被卖掉，十六岁的约翰·格雷迪·科尔从小多半由牧场上的墨西哥人家带大，说得一口西班牙语；他和朋友莱西·罗林斯骑马南下进入墨西哥，想去当牛仔。路上一个十三岁上下、自称吉米·布莱文斯的男孩跟上了他们，他那匹好马和手枪给他们惹来了麻烦。在科阿韦拉州四沼盆地的一座大牧场上，约翰·格雷迪凭着驯马的本事当上了驯马师，爱上了场主的女儿阿莱杭德拉。后来墨西哥骑警抓走了他和罗林斯；杀过人的布莱文斯在他们眼前被处决，两人在残酷的监狱里活了下来。阿莱杭德拉信守对家人的承诺，拒绝嫁给他，约翰·格雷迪独自骑马回到了得克萨斯。小说获得了 1992 年美国国家图书奖。",
        ["San Angelo"], ["圣安杰洛"],
        "https://en.wikipedia.org/wiki/All_the_Pretty_Horses_(novel)"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books and "all-pretty-horses" in all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places and "us-san-angelo" in all_places
assert not {l["id"] for l in lines} & all_lines
if __name__ == "__main__":
    note = "11-29 US rule-v2 re-check, batch 8: Kansas, Oklahoma, New Mexico, Texas and Arizona (add_us_v2_1129_8.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
