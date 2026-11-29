"""11-29: United States, rule-v2 re-check (tools/selection/us.md), batch 13: the seven books of the fictional-place and
no-single-place groups that the user, reviewing them one by one on 11-29, chose to take, each with the place agreed. All seven are
in copyright, so each gets a scene note (no quotation) or, for Lolita, a writer's place.
- Lolita (Vladimir Nabokov, 1955): its places are fictional, so at the user's request it hangs on a place of the author:
  Goldwin Smith Hall, Cornell, where Nabokov had his office in the years he wrote the book (pilgrimage place, no line); the rented
  house on East Seneca Street where much of it was written is private and is not pinned;
- Tobacco Road (Erskine Caldwell, 1932): Augusta, Georgia, the city near the Lesters' land; scene note;
- The Hunt for Red October (Tom Clancy, 1984): Norfolk, Virginia, where the submarine is brought in at the end; scene note;
- Interpreter of Maladies (Jhumpa Lahiri, 1999): MIT, Cambridge, Massachusetts, for "The Third and Final Continent"; scene note;
- The Hours (Michael Cunningham, 1998): the Virginia Woolf strand, Richmond 1923, at the existing UK place Hogarth House; the
  scene note goes in data/uk/lines.js, the book in data/us/books.js;
- Barbarian Days (William Finnegan, 2015): Ocean Beach, San Francisco; scene note;
- The Collected Poems of Wallace Stevens (1954): Casa Marina, Key West, where Stevens usually stayed (pilgrimage place), with a
  scene note on "The Idea of Order at Key West".
Coordinates: coords/add_us_v2_1129_13.json.
Usage: python3 -I tools/content/batches/add_us_v2_1129_13.py <app_dir> tools/content/batches/coords/add_us_v2_1129_13.json"""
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
    BK("lolita", "Lolita", "洛丽塔", "Vladimir Nabokov", "弗拉基米尔·纳博科夫", "1955",
       ["Lolita", "Humbert Humbert", "Dolores Haze", "Nabokov"]),
    BK("tobacco-road", "Tobacco Road", "烟草路", "Erskine Caldwell", "厄斯金·考德威尔", "1932",
       ["Tobacco Road", "Jeeter Lester", "Erskine Caldwell", "Caldwell"]),
    BK("hunt-red-october", "The Hunt for Red October", "猎杀红色十月号", "Tom Clancy", "汤姆·克兰西", "1984",
       ["The Hunt for Red October", "Red October", "Jack Ryan", "Marko Ramius", "Tom Clancy", "Clancy"]),
    BK("interpreter-of-maladies", "Interpreter of Maladies", "解说疾病的人", "Jhumpa Lahiri", "裘帕·拉希莉", "1999",
       ["Interpreter of Maladies", "The Third and Final Continent", "Mrs. Croft", "Jhumpa Lahiri", "Lahiri"]),
    BK("the-hours", "The Hours", "时时刻刻", "Michael Cunningham", "迈克尔·坎宁安", "1998",
       ["The Hours", "Clarissa Vaughan", "Laura Brown", "Virginia Woolf", "Michael Cunningham", "Cunningham"]),
    BK("barbarian-days", "Barbarian Days: A Surfing Life", "野蛮人的日子", "William Finnegan", "威廉·芬尼根", "2015",
       ["Barbarian Days", "Barbarian Days: A Surfing Life", "William Finnegan", "Finnegan"]),
    BK("stevens-collected-poems", "The Collected Poems of Wallace Stevens", "华莱士·史蒂文斯诗集", "Wallace Stevens", "华莱士·史蒂文斯", "1954",
       ["The Collected Poems of Wallace Stevens", "Collected Poems", "The Idea of Order at Key West", "Harmonium", "Ideas of Order", "Wallace Stevens", "Stevens"]),
]

places = [
    b.PIL("us-goldwin-smith-hall", "Goldwin Smith Hall, Cornell University, Ithaca", "伊萨卡 · 康奈尔大学戈德温·史密斯楼", *C("us-goldwin-smith-hall"),
        "The Cornell building where Vladimir Nabokov had his office (room 278) while he taught Russian and European literature at the university, from July 1948 to February 1959. Lolita was written in these Ithaca years, much of it in a rented house on East Seneca Street, and by his own account finished in Ithaca at the end of 1953. He then spent more than a year failing to find an American publisher; in June 1955 he wrote from Goldwin Smith Hall that he was ready to sign the contract for it. The novel came out in Paris that September",
        "康奈尔大学的这座楼里有弗拉基米尔·纳博科夫的办公室（278 室）。1948 年 7 月到 1959 年 2 月，他在康奈尔教俄国文学和欧洲文学。《洛丽塔》就是在伊萨卡的这些年里写成的，大部分写在东塞尼卡街一座租来的房子里；按他自己的说法，书在 1953 年底于伊萨卡完稿。此后他找不到愿意出版的美国出版社；1955 年 6 月，他从戈德温·史密斯楼写信，表示愿意签下这本书的出版合同。小说同年 9 月在巴黎出版",
        ["lolita"]),
    b.ORIG("us-augusta-ga", "Augusta, Georgia", "佐治亚 · 奥古斯塔", *C("us-augusta-ga"),
        "The seat of Richmond County, on the Savannah River at the head of its navigable stretch. Erskine Caldwell's Tobacco Road (1932) is set in the worn-out farm country near it: the novel places the Lesters' land close to the Savannah River and Augusta, Jeeter Lester tries to sell a load of blackjack wood in the city, and his daughter Pearl runs away there. The photo shows the Savannah River from the Riverwalk",
        "里士满县的县城，坐落在萨凡纳河可通航河段的起点。厄斯金·考德威尔的《烟草路》（1932）就发生在城外贫瘠的农田里：小说把莱斯特一家的地写在萨凡纳河和奥古斯塔附近，吉特·莱斯特拉着一车黑杰克栎木柴进城去卖，他的女儿珀尔也逃到了这座城里。照片是从河滨步道看萨凡纳河"),
    b.ORIG("us-norfolk-va", "Norfolk, Virginia", "弗吉尼亚 · 诺福克", *C("us-norfolk-va"),
        "Port city on the Elizabeth River and Hampton Roads, home of Naval Station Norfolk, headquarters and home port of the US Navy's Fleet Forces Command. Tom Clancy's The Hunt for Red October (1984) ends here: the defecting Soviet missile submarine is escorted in and brought into a dry dock at Norfolk to be examined by American intelligence. The photo shows the naval station from the air in 2011",
        "伊丽莎白河与汉普顿锚地上的港口城市，诺福克海军基地就在这里，它是美国海军舰队司令部的总部和母港。汤姆·克兰西的《猎杀红色十月号》（1984）在这里收尾：叛逃的苏联导弹潜艇被护送进港，开进诺福克的一座干船坞，交给美国情报人员研究。照片是 2011 年航拍的诺福克海军基地"),
    b.ORIG("us-mit", "Massachusetts Institute of Technology, Cambridge", "马萨诸塞州剑桥 · 麻省理工学院", *C("us-mit"),
        "The university on the Charles River in Cambridge, Massachusetts. In “The Third and Final Continent”, the last story of Jhumpa Lahiri's Interpreter of Maladies (1999), the narrator leaves London in 1969 for a job in the processing department of a library at MIT, spends his first night at the YMCA in Central Square, within walking distance, and then rents a room in Cambridge from Mrs. Croft, a widow of 103. Lahiri modelled the narrator on her father. The photo shows the Great Dome over Killian Court",
        "坐落在马萨诸塞州剑桥查尔斯河畔的大学。裘帕·拉希莉《解说疾病的人》（1999）的最后一篇《第三块也是最后一块大陆》里，叙述者 1969 年离开伦敦，来麻省理工一座图书馆的编目部工作，第一夜住在步行可到的中央广场基督教青年会，后来在剑桥向一百零三岁的寡妇克罗夫特太太租了一个房间。拉希莉是照着父亲写这位叙述者的。照片是基利安广场和麻省理工的大穹顶"),
    b.ORIG("us-ocean-beach-sf", "Ocean Beach, San Francisco", "旧金山 · 海洋海滩", *C("us-ocean-beach-sf"),
        "A beach of three and a half miles along San Francisco's Pacific edge, known for cold water, strong currents and heavy winter surf; one of the Bay Area's top surfing spots. By the early 1980s William Finnegan was surfing here, in the Ocean Beach community around the surfer-doctor Mark Renneker, “Doc”, whom he profiled in “Playing Doc's Games” (The New Yorker, 1992); those years are among the chapters of his memoir Barbarian Days (2015)",
        "旧金山太平洋一侧长约三英里半的海滩，以海水冰冷、离岸流强、冬季浪大著称，是湾区最好的冲浪点之一。上世纪 80 年代初，威廉·芬尼根在这里冲浪，身边是以冲浪医生马克·伦内克（“医生”）为中心的海洋海滩冲浪圈；他 1992 年在《纽约客》发表长文《玩医生的游戏》写的就是此人，这段日子也是他的回忆录《野蛮人的日子》（2015）里的一章"),
    b.PIL("us-casa-marina-key-west", "Casa Marina, Key West", "基韦斯特 · 卡萨玛丽娜", *C("us-casa-marina-key-west"),
        "Henry Flagler's hotel on the Atlantic shore of Key West, which gave its name to the neighbourhood around it. Wallace Stevens visited Key West often between 1922 and 1940, usually staying at the Casa Marina; here in February 1935 he met Robert Frost, and argued with him again here in 1940. Key West marks many poems of his first two books, Harmonium and Ideas of Order, among them “The Idea of Order at Key West”. The photo shows the hotel from the sea in 1936",
        "亨利·弗拉格勒在基韦斯特大西洋岸边建的酒店，周围的街区也因它得名。1922 至 1940 年间，华莱士·史蒂文斯常来基韦斯特，通常住在卡萨玛丽娜；1935 年 2 月他在这里遇见罗伯特·弗罗斯特，1940 年两人又在这里争吵过。他头两本诗集《簧风琴》和《秩序的观念》里的许多诗都带着基韦斯特的印记，《基韦斯特的秩序观念》就是其中之一。照片是 1936 年从海上看这座酒店",
        ["stevens-collected-poems"]),
]

lines = [
    b.S("tobaccoroad-s1", "tobacco-road", "us-augusta-ga", "Throughout", "全书",
        "In rural Georgia in the worst years of the Great Depression, Jeeter Lester and his family, poor white tenant farmers, starve on worn-out land that the novel places near the Savannah River and Augusta. Their absentee landlord has given up on the land and the stores in town will give no more credit, but Jeeter will not leave for the cotton mills; he dreams of planting one more crop. Around him the family comes apart: the preacher Sister Bessie marries his sixteen-year-old son Dude, who cares more for the new car she buys than for her, Jeeter tries to sell a load of blackjack wood in Augusta, and his daughter Pearl runs away to the city. Part social realism, part black comedy, the novel caused a scandal; its stage version ran on Broadway for eight years, and the Modern Library ranked it 91st among the best English-language novels of the twentieth century.",
        "大萧条最艰难的年月，佐治亚乡下。吉特·莱斯特一家是贫穷的白人佃农，在一片地力耗尽的土地上挨饿，小说把这片地写在萨凡纳河和奥古斯塔附近。不在当地的地主早已不管这片地，城里的商店也不肯再赊账，吉特却不肯去纱厂做工，一心想再种一季庄稼。一家人在他身边四分五裂：女传道人贝茜嫁给了他十六岁的儿子杜德，杜德在乎的却是她新买的汽车；吉特拉着一车黑杰克栎木柴去奥古斯塔卖；女儿珀尔也逃进了城。小说一半是社会写实，一半是黑色喜剧，出版后引起轩然大波；改编的舞台剧在百老汇连演八年，现代文库把它列为 20 世纪最佳英语小说第 91 名。",
        ["Augusta"], ["奥古斯塔"],
        "https://en.wikipedia.org/wiki/Tobacco_Road_(novel)"),
    b.S("redoctober-s1", "hunt-red-october", "us-norfolk-va", "The ending", "结尾",
        "In the Cold War, the Soviet submarine captain Marko Ramius sets out to defect to the United States with Red October, a new ballistic-missile submarine with a nearly silent “caterpillar drive”, while the Soviet Northern Fleet sails to sink him and the CIA analyst Jack Ryan must prove that he means to defect and not to attack. After a faked reactor accident gets the crew off the boat and a firefight with a hidden GRU agent, Red October is hidden in Pamlico Sound off North Carolina; once the Soviet fleet has left, American submarines escort her to Norfolk, Virginia, and into a dry dock there for US military intelligence to examine, while Ramius and his officers are given new identities. Clancy's first novel, published by the Naval Institute Press, became a bestseller after President Reagan praised it and brought the techno-thriller into the mainstream.",
        "冷战时期，苏联潜艇艇长马尔科·拉米乌斯驾着新型弹道导弹潜艇“红色十月号”投奔美国，这艘潜艇装有几乎无声的“毛虫推进系统”；苏联北方舰队出海要击沉他，中情局分析员杰克·瑞安则要证明他是来投诚，而不是来进攻的。假装的反应堆事故让艇员撤离、又与一名藏在艇上的格鲁乌特工交火之后，“红色十月号”先藏进北卡罗来纳外的帕姆利科湾；等苏联舰队离开，美国潜艇把它护送到弗吉尼亚州诺福克，开进那里的干船坞交给美军情报部门研究，拉米乌斯和他的军官们则换上了新身份。这是克兰西的第一部小说，由海军学会出版社出版，里根总统称赞之后成了畅销书，也把“技术惊悚小说”带进了主流。",
        ["Norfolk, Virginia"], ["诺福克"],
        "https://en.wikipedia.org/wiki/The_Hunt_for_Red_October"),
    b.S("interpreter-s1", "interpreter-of-maladies", "us-mit", "“The Third and Final Continent”", "《第三块也是最后一块大陆》",
        "The last of the nine stories is the only one told in the first person. The narrator leaves Calcutta in 1964 for London, where he lives with other Bengali bachelors; in 1969 his marriage is arranged and he takes a job in a library at MIT. He arrives in Cambridge in the summer the Americans land on the moon, stays first at the YMCA in Central Square, and then rents a room from Mrs. Croft, a widow of 103 who cannot stop marvelling at the moon landing. His wife Mala joins him, and the story looks back from decades later, when he is an American citizen, on the life they have made. Lahiri drew the story from her father's life. The collection, her first book, won the Pulitzer Prize for Fiction in 2000.",
        "九篇小说的最后一篇，也是唯一用第一人称写的一篇。叙述者 1964 年离开加尔各答去伦敦，和其他孟加拉单身汉住在一起；1969 年，家里为他定了亲，他也在麻省理工的一座图书馆找到了工作。他在美国人登月的那个夏天来到剑桥，先住在中央广场的基督教青年会，后来向一百零三岁的寡妇克罗夫特太太租了一个房间，老太太对登月赞叹个不停。妻子玛拉随后也来了；故事是从几十年后回望的，那时他已入了美国籍，回顾两人在美国安下的家。拉希莉取材于父亲的经历。这部小说集是她的第一本书，获得了 2000 年普利策小说奖。",
        ["MIT", "Cambridge"], ["麻省理工", "剑桥"],
        "https://en.wikipedia.org/wiki/Interpreter_of_Maladies; https://www.ebsco.com/research-starters/literature-and-writing/third-and-final-continent-jhumpa-lahiri; https://www.litcharts.com/lit/the-third-and-final-continent/summary-and-analysis; https://www.litcharts.com/lit/the-third-and-final-continent"),
    b.S("barbarian-s1", "barbarian-days", "us-ocean-beach-sf", "The San Francisco chapter", "旧金山那一章",
        "William Finnegan's memoir of a life spent surfing runs from his boyhood in California and in Honolulu, where he surfed off Diamond Head, through years of wandering after waves across the South Pacific, Australia, Asia and Africa, to Madeira and the beaches of Long Island. In the early 1980s he lived in San Francisco and surfed the cold, heavy waves of Ocean Beach, among the local surfers around the doctor Mark Renneker, “Doc”, the subject of his New Yorker profile “Playing Doc's Games”. Finnegan, a New Yorker staff writer known for reporting on apartheid and war, treats the waves themselves as characters and reflects on fear, mortality and obsession. The book won the Pulitzer Prize for Biography or Autobiography in 2016.",
        "威廉·芬尼根写自己冲浪一生的回忆录：从在加州和檀香山度过的少年时代（他在钻石头山外冲浪），到追着浪头漂泊南太平洋、澳大利亚、亚洲和非洲的那些年，再到马德拉岛和长岛的海滩。上世纪 80 年代初他住在旧金山，在海洋海滩冰冷沉重的浪里冲浪，身边是以医生马克·伦内克（“医生”）为中心的本地冲浪者，他为此人在《纽约客》写过长文《玩医生的游戏》。芬尼根是《纽约客》的专职作者，以报道种族隔离和战争闻名；他把海浪本身写成书里的角色，思索恐惧、死亡和痴迷。这本书获得了 2016 年普利策传记奖。",
        ["Ocean Beach"], ["海洋海滩"],
        "https://www.pulitzer.org/winners/william-finnegan; https://www.npr.org/2015/07/21/424725070/each-wave-tells-a-story-in-barbarian-days; https://www.barnesandnoble.com/blog/barbarian-days-a-surfing-life; https://themillions.com/?p=77472; https://dallasnews.com/arts-entertainment/books/2015/07/18/memoir-review-barbarian-days-a-surfing-life-by-william-finnegan; https://www.mrporter.com/en-us/journal/the-read/steinbeck-of-the-swells/441"),
    b.S("stevens-s1", "stevens-collected-poems", "us-casa-marina-key-west", "“The Idea of Order at Key West” (1934)", "《基韦斯特的秩序观念》（1934）",
        "The poem takes place on the island of Key West. The speaker and his friend Ramon Fernandez walk by the sea and listen to a woman singing on the shore. Her song follows the sounds of the water, yet it is her voice they hear and not the sea's: she is the maker of the song, and of the world she sings. When she stops, the two men turn back toward the town, and its lights now seem to master and divide the night. Written in blank verse, the poem is one of Stevens's central statements about the imagination and the making of art. It appeared in Ideas of Order and in the Collected Poems of 1954, which won the National Book Award and the Pulitzer Prize for Poetry.",
        "这首诗发生在基韦斯特岛上。说话人和朋友拉蒙·费尔南德斯在海边散步，听一个女人在岸上唱歌。她的歌追随着海的声音，可他们听到的是她的嗓音，而不是海；她是这首歌的创造者，也是她所唱出的那个世界的创造者。她停下来以后，两人转身走向镇子，镇上的灯火此刻仿佛主宰并划分了夜色。这首诗用无韵诗体写成，是史蒂文斯谈想象和艺术创造的核心作品之一，收入《秩序的观念》和 1954 年的《诗集》，后者获得了美国国家图书奖和普利策诗歌奖。",
        ["Key West"], ["基韦斯特"],
        "https://en.wikipedia.org/wiki/The_Idea_of_Order_at_Key_West; https://en.wikipedia.org/wiki/Wallace_Stevens"),
]

hours_line = b.S("hours-s1", "the-hours", "hogarth-house", "The Mrs. Woolf chapters (Richmond, 1923)", "伍尔夫夫人各章（里士满，1923 年）",
    "The novel follows three women through a single day, each strand echoing Woolf's Mrs Dalloway. In 1923, in Richmond outside London, Virginia Woolf wakes with what may be the first line of a new novel, Mrs Dalloway, and spends the day writing it, fighting her illness and planning her heroine's fate; she longs to go back to London, though she knows she is more prone to madness there. In Los Angeles in 1949 the housewife Laura Brown reads Mrs Dalloway while planning a birthday party for her husband, and in New York in 1999 Clarissa Vaughan buys flowers for a party for her old friend Richard, a poet dying of an AIDS-related illness. The Hours won the Pulitzer Prize for Fiction and the PEN/Faulkner Award in 1999 and was filmed in 2002.",
    "小说写三个女人各自的一天，每条线都与伍尔夫的《达洛维夫人》相呼应。1923 年，在伦敦城外的里士满，弗吉尼亚·伍尔夫醒来时想到了一部新小说可能的第一句，这部小说就是《达洛维夫人》；这一天她写作、与疾病搏斗，琢磨女主人公的命运；她渴望回到伦敦，尽管知道自己在那里更容易发病。1949 年的洛杉矶，家庭主妇劳拉·布朗一边读《达洛维夫人》，一边为丈夫筹办生日聚会；1999 年的纽约，克拉丽莎·沃恩去买花，为老朋友、身患艾滋病相关疾病、来日无多的诗人理查德办一场聚会。《时时刻刻》获得了 1999 年普利策小说奖和笔会/福克纳奖，2002 年拍成电影。",
    ["Richmond"], ["里士满"],
    "https://en.wikipedia.org/wiki/The_Hours_(novel)")

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places and "hogarth-house" in all_places
assert not {l["id"] for l in lines + [hours_line]} & all_lines
assert {l["book_id"] for l in lines + [hours_line]} | {"lolita"} == {x["id"] for x in books}
for l in lines + [hours_line]:
    for h in l["highlight_en"]: assert h in l["text_en"], (l["id"], h)
    for h in l.get("highlight_zh", []): assert h in l["text_zh"], (l["id"], h)
if __name__ == "__main__":
    note = "11-29 US rule-v2 re-check, batch 13: books of the fictional-place and no-single-place groups taken after review (add_us_v2_1129_13.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    append(os.path.join(APP, "data", "uk", "lines.js"), [hours_line], note + "; The Hours, a US book, at Hogarth House")
    print(len(books), "books,", len(places), "places,", len(lines) + 1, "lines (1 in data/uk)")
