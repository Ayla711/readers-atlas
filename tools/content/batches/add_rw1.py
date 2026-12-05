"""12-04: Rwanda (tools/selection/rw.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Rwandan national list was found and no book qualifies on two lines of evidence. Three
books are taken as recognised classics (the 12-02 rule): Scholastique Mukasonga's memoir Cockroaches (2006; second among
books set in Rwanda on thegreatestbooks.org), Boubacar Boris Diop's Murambi, the Book of Bones (2000; third, and on the
list of Africa's 100 Best Books of the 20th Century) and Dian Fossey's memoir Gorillas in the Mist (1983; fifth, over
20,000 Goodreads ratings); Gil Courtemanche's A Sunday at the Pool in Kigali (2000) is taken under the 12-04 rule.
Places, with the reason for each:
- Hôtel des Mille Collines, Kigali: the hotel and pool of the novel (in the book).
- Karisoke Research Center: Fossey's camp (memoir).
- Murambi Genocide Memorial: the technical school of the novel (in the book).
- Nyamata: where Mukasonga's family was deported and killed (memoir).
The map (data/rw/geo.js) is Natural Earth admin-1: four provinces and the City of Kigali.
Usage: python3 -I tools/content/batches/add_rw1.py <app_dir> tools/content/batches/coords/add_rw1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "rw", DATE)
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
    BK("sunday-pool-kigali", "A Sunday at the Pool in Kigali", "基加利泳池边的星期天", "Un dimanche à la piscine à Kigali", "Gil Courtemanche", "吉尔·库尔特芒什", "2000", "fr", False, ["Un dimanche à la piscine à Kigali", "Bernard Valcourt", "Gentille"]),
    BK("gorillas-in-the-mist", "Gorillas in the Mist", "迷雾中的大猩猩", None, "Dian Fossey", "黛安·福西", "1983", "en", False, ["Karisoke", "Digit"]),
    BK("murambi-book-of-bones", "Murambi, the Book of Bones", "穆兰比：白骨之书", "Murambi, le livre des ossements", "Boubacar Boris Diop", "布巴卡尔·鲍里斯·迪奥普", "2000", "fr", False, ["Murambi", "Cornelius Uvimana"]),
    BK("cockroaches-mukasonga", "Cockroaches", "蟑螂", "Inyenzi ou les Cafards", "Scholastique Mukasonga", "斯科拉斯蒂克·穆卡松加", "2006", "fr", False, ["Inyenzi ou les Cafards", "Inyenzi"]),
]
OLD = []

places = [
    b.ORIG("rw-mille-collines", "Hôtel des Mille Collines, Kigali", "基加利的千丘酒店", *C("rw-mille-collines"),
        "Hotel in the centre of Kigali, opened in 1973; during the genocide of 1994 more than a thousand people took shelter here, the story later told in the film Hotel Rwanda. Gil Courtemanche, a Quebec journalist who made television films about Rwanda and about AIDS in Africa, set his first novel, A Sunday at the Pool in Kigali (2000), around the hotel's swimming pool in the months before and during the genocide. It was chosen for Radio-Canada's Le combat des livres in 2004, and its English translation was nominated for the Governor General's Award for translation. Rwanda has no national list, so the novel is taken under the 12-04 rule to cover the rest of the world. The photo shows the hotel's pool with Kigali beyond. The pin is the hotel",
        "基加利市中心的一家酒店，1973 年开业；1994 年种族灭绝期间，一千多人在这里避难，这段故事后来拍成了电影《卢旺达饭店》。魁北克记者吉尔·库尔特芒什拍过关于卢旺达和非洲艾滋病的电视片，他的第一部长篇《基加利泳池边的星期天》（2000）就围绕这家酒店的泳池展开，写种族灭绝前几个月和期间的事。小说 2004 年入选加拿大法语广播电台的“图书大战”，英译本获加拿大总督文学奖翻译奖提名。卢旺达没有本国名单，这部小说按 12-04 的规则（剩下的国家尽量补上）收入。照片是酒店的泳池，远处是基加利。图钉标在酒店"),
    b.ORIG("rw-karisoke", "Karisoke Research Center, Volcanoes National Park", "火山国家公园的卡里索凯研究中心", *C("rw-karisoke"),
        "Research camp that Dian Fossey set up on 24 September 1967 in the saddle between the volcanoes Karisimbi and Visoke (Bisoke), in what is now Volcanoes National Park; its name joins the names of the two mountains. Fossey studied the mountain gorillas here for most of the next eighteen years; she was murdered in her cabin in December 1985 and is buried at the camp beside her gorillas. Her memoir Gorillas in the Mist (1983), the account of thirteen years of research, was the basis of the 1988 film; it has more than 20,000 ratings on Goodreads, and thegreatestbooks.org ranks it fifth among books set in Rwanda. Rwanda has no national list, so it is taken as a recognised classic. The photo shows Mount Bisoke. The pin is the research camp",
        "黛安·福西 1967 年 9 月 24 日在卡里辛比和维索凯（比索凯）两座火山之间的鞍部建起的研究营地，如今在火山国家公园内；营地的名字由两座山名拼成。此后十八年里，福西大部分时间都在这里研究山地大猩猩；1985 年 12 月她在自己的小屋里被杀害，葬在营地，身边是她的大猩猩。她的回忆录《迷雾中的大猩猩》（1983）记述了十三年的研究，1988 年改编成电影；这本书在 Goodreads 上有两万多人评分，thegreatestbooks.org 把它排在以卢旺达为背景的书的第五位。卢旺达没有本国名单，所以作为公认的经典破例收入。照片是比索凯火山。图钉标在研究营地"),
    b.ORIG("rw-murambi", "Murambi Genocide Memorial, Nyamagabe", "尼亚马加贝的穆兰比种族灭绝纪念馆", *C("rw-murambi"),
        "Hill in Nyamagabe District, Southern Province, where a technical school was being built in 1994; tens of thousands of Tutsi who had been sent there with promises of protection were killed there in April 1994. The school became one of Rwanda's national genocide memorials, founded in 1995. The Senegalese novelist Boubacar Boris Diop came to Rwanda in 1998 with nine other African writers for the project \"Rwanda: écrire par devoir de mémoire\", and wrote Murambi, the Book of Bones (2000). It was named among Africa's 100 Best Books of the 20th Century, and thegreatestbooks.org ranks it third among books set in Rwanda (5,425th overall). Rwanda has no national list, so it is taken as a recognised classic. The photo shows the path to the memorial. The pin is the memorial",
        "南部省尼亚马加贝区的一座山丘，1994 年这里有一所正在修建的技术学校；被许诺保护、送到这里的数万名图西人，在 1994 年 4 月在这里遇害。学校后来成为卢旺达的国家种族灭绝纪念馆之一，1995 年建立。塞内加尔小说家布巴卡尔·鲍里斯·迪奥普 1998 年随“卢旺达：为记忆而写作”项目和另外九位非洲作家来到卢旺达，写出了《穆兰比：白骨之书》（2000）。这部小说入选“20 世纪非洲百部最佳图书”，thegreatestbooks.org 把它排在以卢旺达为背景的书的第三位（总榜第 5425）。卢旺达没有本国名单，所以作为公认的经典破例收入。照片是通往纪念馆的小路。图钉标在纪念馆"),
    b.ORIG("rw-nyamata", "Nyamata, Bugesera", "布格塞拉的尼亚马塔", *C("rw-nyamata"),
        "Town in Bugesera District, Eastern Province, south of Kigali. In 1960 the Tutsi family of Scholastique Mukasonga, born in 1956 in the southwest of Rwanda, was among those deported to the barely settled Bugesera; they lived at Nyamata and nearby. She left for Burundi in 1973, settled in France in 1992, and lost thirty-seven members of her family in the genocide. Her first book, the memoir Cockroaches (Inyenzi ou les Cafards, 2006), is dedicated to everyone who died at Nyamata in the genocide; thegreatestbooks.org ranks it second among books set in Rwanda (5,153rd overall), and her novel Our Lady of the Nile won the Prix Renaudot in 2012. Rwanda has no national list, so the memoir is taken as a recognised classic. The photo shows a neighbourhood of Nyamata. The pin is the town",
        "东部省布格塞拉区的一座城镇，在基加利以南。1960 年，斯科拉斯蒂克·穆卡松加的图西人家庭被流放到当时几乎无人定居的布格塞拉——她 1956 年生于卢旺达西南部——一家人就住在尼亚马塔一带。她 1973 年逃往布隆迪，1992 年定居法国，家里三十七口人死于种族灭绝。她的第一本书、回忆录《蟑螂》（2006）题献给“所有在尼亚马塔死于种族灭绝的人”；thegreatestbooks.org 把它排在以卢旺达为背景的书的第二位（总榜第 5153），她的小说《尼罗河圣母》获 2012 年勒诺多奖。卢旺达没有本国名单，所以这本回忆录作为公认的经典破例收入。照片是尼亚马塔的一片街区。图钉标在城里"),
]

lines = [
    b.S("rw-sunday-1", "sunday-pool-kigali", "rw-mille-collines", "The novel as a whole", "全书",
        "In the middle of Kigali, around the swimming pool of the Hôtel des Mille-Collines, gather aid workers and experts, middle-class Rwandans, melancholy expatriates and prostitutes. Bernard Valcourt, a documentary filmmaker from Quebec who has come to set up a television station and is making a film about AIDS, watches the country from the terrace and falls in love with Gentille, a Hutu waitress at the hotel who is often taken for a Tutsi. They marry by the pool on a Sunday afternoon among a crowd of well-wishers, while the preparations for the genocide gather pace around the hotel; when the killing begins they lose each other, and it is months before Valcourt learns what became of her.",
        "基加利城中心，千丘酒店的泳池边，聚着援助人员和专家、卢旺达中产、郁郁寡欢的外国人和妓女。贝尔纳·瓦尔古尔是来自魁北克的纪录片导演，来这里筹建电视台，正在拍一部关于艾滋病的片子；他在泳池平台上观望这个国家，爱上了酒店的女招待让蒂伊——一个常被当成图西人的胡图姑娘。一个星期天下午，他们在泳池边、在一大群祝福的人中间结了婚，而酒店四周，种族灭绝的准备正在加紧；屠杀开始后，两人失散了，几个月后瓦尔古尔才得知她的下落。",
        ["Hôtel des Mille-Collines"], ["千丘酒店"], W + "A_Sunday_at_the_Pool_in_Kigali ; https://publishersweekly.com/9781400041077 ; https://www.wsws.org/en/articles/2003/11/rwan-n04.pdf ; https://dublinliteraryaward.ie/?p=20611 ; https://cbra.library.utoronto.ca/items/show/17644"),
    b.S("rw-gorillas-1", "gorillas-in-the-mist", "rw-karisoke", "The book as a whole", "全书",
        "In 1967 a rebellion drove Dian Fossey out of her first camp in the Virunga Mountains on the Zaire side; after escaping to Uganda, she moved to Rwanda and on 24 September set up Karisoke, a camp in the saddle between Mount Karisimbi and Mount Visoke. Over thirteen years she lived among four families of mountain gorillas until they accepted her, and the book records their lives: their family bonds, the silverbacks who lead them, the males who kill the infants of a newly taken female. She describes the animal and human visitors to Karisoke and her bond with Digit, a young male who lived near the camp and was killed by poachers, and ends with a plea for the protection of wild places.",
        "1967 年，一场叛乱把黛安·福西赶出了她在维龙加山脉扎伊尔一侧的第一个营地；她逃到乌干达，随后转往卢旺达，9 月 24 日在卡里辛比山和维索凯山之间的鞍部建起营地卡里索凯。十三年里，她在四个山地大猩猩家族中间生活，直到它们接纳了她；书里记下了它们的生活：家族之间的纽带，带领族群的银背，雄猩猩杀死新抢来的雌猩猩的幼崽。她写到来卡里索凯的动物和人，写到她和住在营地附近的年轻雄猩猩迪吉特的感情——迪吉特后来被偷猎者杀死；全书以呼吁保护荒野作结。",
        ["Karisoke"], ["卡里索凯"], W + "Gorillas_in_the_Mist_(book) ; https://www.ebsco.com/research-starters/literature-and-writing/gorillas-mist-dian-fossey ; https://ebsco.com/research-starters/biography/dian-fossey ; https://kids.britannica.com/students/article/Dian-Fossey/311307"),
    b.S("rw-murambi-1", "murambi-book-of-bones", "rw-murambi", "Part 2, \"The Return of Cornelius\", and Part 4, \"Murambi\"", "第二部“科尔内留斯归来”与第四部“穆兰比”",
        "Cornelius Uvimana, a history teacher born in Murambi, was living in exile in Djibouti when the genocide happened. In 1998, four years later, he comes home meaning to write a play about it, believing that his only surviving relative is a beloved uncle. He learns that his Tutsi mother and his brothers and sisters died at the technical school at Murambi, where tens of thousands were killed, and that the massacre was organised by his own father, a Hutu doctor he had thought dead, who has since fled the country. Around his return the novel gathers the voices of victims, killers and witnesses of 1994, and it ends at the school, now a memorial where the bones of the dead are kept.",
        "历史教师科尔内留斯·乌维马纳生在穆兰比，种族灭绝发生时他正流亡在吉布提。四年后的 1998 年，他回到家乡，打算就此写一部戏，以为自己唯一还活着的亲人是一位亲爱的叔叔。他却得知，他的图西人母亲和兄弟姐妹都死在了穆兰比的技术学校——数万人在那里被杀——而组织这场屠杀的，正是他以为早已死去的父亲，一个胡图人医生，此人后来逃出了卢旺达。小说围绕他的归来，汇集了 1994 年受害者、凶手和见证人的声音，最后停在那所学校——如今是一座存放死者遗骨的纪念馆。",
        ["Murambi"], ["穆兰比"], "https://www.kirkusreviews.com/book-reviews/boubacar-boris-diop/murambi-book-bones/ ; https://muse.jhu.edu/article/256099 ; https://iupress.org/9780253112064/murambi-the-book-of-bones/ ; https://www.newtimes.co.rw/news/genocide-book-murambi-tutsi-massacre-be-published-17-languages"),
    b.S("rw-cockroaches-1", "cockroaches-mukasonga", "rw-nyamata", "The book as a whole", "全书",
        "Mukasonga writes at her kitchen table in France. In 1960, when she was a small child, her Tutsi family was driven from their home near a high-altitude rainforest in the southwest and deported with thousands of others to Nyamata, in the barren Bugesera, where they made a life as close to normal as they could, first at Gitwe and then at Gitagata, while soldiers came into the villages without warning. In 1973 she had to flee her school in Butare for Burundi, and she saw her parents only once more, in 1986. In 1994 they were killed with five of her brothers and sisters and their children; coming back ten years later, she finds the family home cleared away and writes the names of the dead in a notebook, a \"paper grave\".",
        "穆卡松加在法国家中的厨房桌边写作。1960 年她还是个小孩，她的图西人家庭被赶出西南部高山雨林边的家，和成千上万的人一起被流放到荒瘠的布格塞拉的尼亚马塔；他们先在吉特韦、后在吉塔加塔，尽可能过着像样的日子，而士兵随时会不打招呼闯进村子。1973 年她不得不从布塔雷的学校逃往布隆迪，此后只在 1986 年见过父母一面。1994 年，父母和她的五个兄弟姐妹以及他们的孩子都被杀害；十年后她回来，发现老家已被夷平，便把死者的名字写进一个本子里——一座“纸做的坟墓”。",
        ["Nyamata"], ["尼亚马塔"], W + "Cockroaches_(memoir) ; https://dev.lareviewofbooks.org/article/sitting-up-with-the-dead ; https://lrb.co.uk/the-paper/v45/n24/kevin-okoth/paper-grave ; https://www.goodreads.com/book/show/28503823 ; https://www.supersummary.com/cockroaches/summary"),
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

HEAD = "// Rwanda, hand-written content (tools/content/batches/add_rw1.py, 2026-12-04).\n"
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
