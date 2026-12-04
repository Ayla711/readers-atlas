"""12-03: Israel, second pack. Doing Palestine turned up books that qualify by the rule and are set in present-day
Israel; the first Israeli table (12-02) counted only Hebrew lists and the list of books by Israeli authors.
- The Secret Life of Saeed the Pessoptimist (Emile Habiby, 1974): 6th on the Arab Writers Union list and 4th on
  Banipal's list (both top ten). Haifa, with a second scene in the tunnels under old Acre.
- Destinies: Concerto of the Holocaust and the Nakba (Rabai al-Madhoun, 2015): The National's 21st-century list and
  the International Prize for Arabic Fiction 2016. Acre.
- Exodus (Leon Uris, 1958): 1297th on thegreatestbooks.org's list of books set in Israel (D 1) and 102,251 Goodreads
  ratings (E 2); the first table left its D score unchecked. Acre, where the novel's Maccabee leader dies in the
  prison break of 1947.
- Nathan the Wise (Lessing, already in the German pack) and Ben-Hur (already in the Palestinian pack): both set in
  Jerusalem (on this map in Israel's Jerusalem district) and qualify by D and E. The Old City of Jerusalem.
Scene notes in our own words.

Usage: python3 -I tools/content/batches/add_il2.py <app_dir> tools/content/batches/coords/add_il2.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
EXT = {"nathan-the-wise", "ben-hur"}  # books already in the app (data/de, data/ps) that get lines here
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
b.init(APP, "", "il", DATE)

books = [
    dict(id="the-pessoptimist", title="The Secret Life of Saeed the Pessoptimist", title_zh="悲观的乐观主义者赛义德的秘密生活",
         title_orig="الوقائع الغريبة في اختفاء سعيد أبي النحس المتشائل", author="Emile Habiby", author_zh="埃米尔·哈比比",
         year="1974", orig_lang="ar", public_domain=False, source_url=None,
         aliases=["The Pessoptimist", "Al-Mutasha'il", "Saeed", "Yuaad", "Walaa"]),
    dict(id="destinies-madhoun", title="Destinies: Concerto of the Holocaust and the Nakba", title_zh="命运：大屠杀与浩劫协奏曲",
         title_orig="مصائر: كونشرتو الهولوكوست والنكبة", author="Rabai al-Madhoun", author_zh="拉巴伊·马德洪",
         year="2015", orig_lang="ar", public_domain=False, source_url=None,
         aliases=["Fractured Destinies", "Masa'ir", "Ivana", "Julie", "Jinin"]),
    dict(id="exodus-uris", title="Exodus", title_zh="出埃及记", author="Leon Uris", author_zh="利昂·尤里斯",
         year="1958", orig_lang="en", public_domain=False, source_url=None,
         aliases=["Ari Ben Canaan", "Kitty Fremont", "Dov Landau", "Karen Hansen Clement"]),
]

places = [
    b.ORIG("il-haifa", "Haifa", "海法", *C("il-haifa"),
        "Port city on the slopes of Mount Carmel, the third-largest city in Israel. Emile Habiby was born here in 1922 and stayed after 1948; a Communist, he sat in the Knesset for most of the years from 1951 to 1972, then resigned to write his first novel, The Secret Life of Saeed the Pessoptimist (1974), whose hero is a Palestinian of Haifa who becomes an informer for the new state. It is sixth on the Arab Writers Union's list of the 105 best Arabic novels of the 20th century and fourth on Banipal's list of the 100 best Arabic novels. Habiby received both the PLO's al-Quds Prize (1990) and the Israel Prize (1992); he asked to be buried in Haifa, and his tombstone says that he remained there. The photo shows Haifa and its bay from Mount Carmel. The pin is the city",
        "迦密山坡上的港口城市，以色列第三大城市。埃米尔·哈比比 1922 年生在这里，1948 年之后留了下来；他是共产党人，1951 到 1972 年间大部分时候是以色列议会议员，1972 年辞职去写他的第一部小说《悲观的乐观主义者赛义德的秘密生活》（1974）；主人公是海法的一个巴勒斯坦人，给新成立的国家当了线人。这部小说在阿拉伯作家联合会“20 世纪最佳阿拉伯语小说 105 部”里排第 6，在 Banipal 杂志“100 部最佳阿拉伯语小说”里排第 4。哈比比既得过巴解组织的耶路撒冷奖（1990），也得过以色列奖（1992）；他要求葬在海法，墓碑上写着他留在了海法。照片是从迦密山上望见的海法和海湾。图钉标在城里"),
    b.ORIG("il-acre-old-city", "Old City of Acre", "阿卡老城", *C("il-acre-old-city"),
        "Walled port town at the northern end of Haifa Bay, whose old city, with its Crusader halls and Ottoman walls, has been a UNESCO World Heritage Site since 2001. Rabai al-Madhoun, born in 1945 in al-Majdal near Ashkelon and raised in a refugee camp in Gaza, sends the London characters of Destinies: Concerto of the Holocaust and the Nakba (2015) here to find the houses their families left; the novel won the International Prize for Arabic Fiction in 2016 and is among The National's most important Arabic novels of the 21st century. Emile Habiby, who went to secondary school in Acre, has his Saeed lose his way in the tunnels under the old city. On 4 May 1947 the Irgun broke open the British Central Prison in the citadel, and Leon Uris wrote the break into Exodus (1958), the biggest American bestseller since Gone with the Wind. The old city's own coordinates fall just offshore on the map's coastline, so the pin is the prison in the citadel. The photo shows the sea walls in the 1930s. The pin is the citadel",
        "海法湾北端带城墙的港口小城，老城里有十字军时代的大厅和奥斯曼时代的城墙，2001 年列入联合国教科文组织世界遗产。拉巴伊·马德洪 1945 年生在阿什凯隆附近的迈季代勒，在加沙的难民营里长大；他让《命运：大屠杀与浩劫协奏曲》（2015）里住在伦敦的人物来到这里，寻找家人当年离开的房子。这部小说获 2016 年阿拉伯小说国际奖，也进了《国民报》“21 世纪最重要的阿拉伯语小说”。在阿卡读过中学的埃米尔·哈比比，让他的赛义德在老城地下的隧道里迷了路。1947 年 5 月 4 日，伊尔贡组织攻破了设在城堡里的英国中央监狱，利昂·尤里斯把这次劫狱写进了《出埃及记》（1958），这部小说是《飘》之后美国最大的畅销书。老城本身的坐标在地图的海岸线外一点，所以图钉标在城堡里的监狱。照片是 20 世纪 30 年代的海边城墙。图钉标在城堡"),
    b.ORIG("il-jerusalem-old-city", "Old City of Jerusalem", "耶路撒冷老城", *C("il-jerusalem-old-city"),
        "The walled old city of Jerusalem, holy to Jews, Christians and Muslims and divided into Muslim, Christian, Jewish and Armenian quarters. Gotthold Ephraim Lessing set his verse play Nathan the Wise (1779) here around 1192, during a truce in the Third Crusade, when Saladin held the city; it was first staged in Berlin in 1783, two years after Lessing's death. Lew Wallace made the hero of Ben-Hur (1880) a Jewish prince of Jerusalem. The photo shows the Old City's roofs, domes and bell towers. The pin is the old city",
        "耶路撒冷带城墙的老城，是犹太教、基督教和伊斯兰教共同的圣地，分为穆斯林区、基督徒区、犹太区和亚美尼亚区。戈特霍尔德·埃弗莱姆·莱辛把诗剧《智者纳旦》（1779）放在这里，时间约在 1192 年第三次十字军东征的停战期间，城由萨拉丁掌管；这部戏到 1783 年才在柏林首演，那时莱辛已经去世两年。卢·华莱士让《宾虚》（1880）的主人公成了耶路撒冷的一位犹太王子。照片是老城的屋顶、圆顶和钟楼。图钉标在老城"),
]

lines = [
    b.S("il-po-1", "the-pessoptimist", "il-haifa", "The novel as a whole", "全书",
        "Saeed tells his story in letters, claiming to write from among creatures from outer space who have taken him in. A Palestinian who fled the fighting of 1948 and came back, he becomes an informer for the new Israeli state and lives in Haifa. His one attempt at defiance fails when Yuaad, the girl he loves, is expelled from Haifa; he is jailed again and again all the same; his son Walaa takes up arms, and Walaa and Saeed's wife Baqiyya are killed. After the war of 1967, eager to show his loyalty, he raises a white flag over his house in Haifa, only to learn that a white flag there means he takes the city for occupied land.",
        "赛义德用一封封信讲他的故事，自称是在收留了他的外星人中间写信。这个巴勒斯坦人在 1948 年的战火中逃走，后来又回来了，给新成立的以色列国当了线人，住在海法。他唯一的一次反抗以失败告终：他爱的姑娘尤阿德被逐出了海法；尽管如此他还是一次次进监狱；他的儿子瓦拉拿起了枪，瓦拉和赛义德的妻子巴吉娅都被打死。1967 年战争之后，急于表忠心的他在海法的家门上挂起了白旗，却被告知在那里挂白旗，就等于把这座城市当成了被占领的土地。",
        ["Haifa"], ["海法"], "https://en.wikipedia.org/wiki/The_Secret_Life_of_Saeed:_The_Pessoptimist ; https://www.librarything.com/work/1695549 ; https://bookwyrm.social/user/d-integration/review/6572246 ; https://merip.org/1985/10/habiby-saeed-the-ill-fated-pessoptimist/"),
    b.S("il-po-2", "the-pessoptimist", "il-acre-old-city", "The tunnels of Acre", "阿卡的地道",
        "In one episode Saeed wanders lost in the old tunnels beneath Acre until the dawn shows him the way out. His old school principal, resigned to losing everything, consoles himself that it is not as bad as when the Crusaders took Acre after a three-week siege in 1104 and slaughtered its people.",
        "有一段写赛义德在阿卡地下的古老地道里迷了路，直到天亮才找到出口。他过去的校长已经认了命，丢了一切，却拿这个来安慰自己：总比 1104 年十字军围城三个星期攻下阿卡、把城里人杀光的时候强。",
        ["Acre"], ["阿卡"], "https://merip.org/1985/10/habiby-saeed-the-ill-fated-pessoptimist/ ; https://dl1.cuni.cz/mod/resource/view.php?id=521942"),
    b.S("il-de-1", "destinies-madhoun", "il-acre-old-city", "The first movement: Acre", "第一乐章：阿卡",
        "Ivana Ardakian, an Armenian-Palestinian woman from Acre who married a British veteran of the Mandate and was disowned by her family, lives in London. She calls her daughter Julie and Julie's husband Walid, a writer of Palestinian origin, to a dinner, sets out her wishes for her remains and soon dies. Julie and Walid travel to Acre, visit the house of Ivana's parents and then the house of Walid's own family, and Julie is so taken with the city that she thinks of moving there; Ivana's ashes are carried on to Jerusalem. In Jaffa, Walid's relative Jinin is writing a novel about a man who stayed in his country after the Nakba.",
        "伊万娜·阿尔达基安是阿卡的一个亚美尼亚裔巴勒斯坦女人，嫁给了一个在委任统治时期服过役的英国老兵，被家里断绝了关系，住在伦敦。她把女儿朱莉和女婿瓦利德——一个巴勒斯坦裔作家——叫来吃饭，交代了身后事该怎么办，不久就去世了。朱莉和瓦利德来到阿卡，先去了伊万娜父母的房子，又去了瓦利德自家的老房子；朱莉喜欢这座城喜欢到想搬来住。伊万娜的骨灰被带到了耶路撒冷。在雅法，瓦利德的亲戚吉宁正在写一部小说，写一个在浩劫之后留在故土的人。",
        ["Acre"], ["阿卡"], "https://themodernnovel.org/asia/arab/palestine/rabai-al-madhoun/fractured-destinies/ ; https://en.wikipedia.org/wiki/Rabai_al-Madhoun ; https://aawsat.com/node/409566"),
    b.S("il-ex-1", "exodus-uris", "il-acre-old-city", "The novel as a whole; the Acre prison break", "全书；阿卡劫狱",
        "In 1946 the American nurse Kitty Fremont volunteers at the Karaolos camp on Cyprus, where the British hold Holocaust survivors barred from Palestine. Ari Ben Canaan buys a cargo ship, renames it Exodus and loads 302 children from the camp; blockaded in Famagusta harbour, they go on hunger strike until the British let them sail. In Palestine, Ari's uncle Akiva leads the Maccabees, an underground modelled on the Irgun, and is shot by the British during the break-out from Acre prison; the young survivor Dov Landau joins them, and the story runs on to the fighting at Safed and the birth of Israel.",
        "1946 年，美国护士基蒂·弗里蒙特到塞浦路斯的卡拉奥洛斯营地做志愿者，英国人把不许去巴勒斯坦的大屠杀幸存者关在那里。阿里·本·迦南买下一艘货船，改名“出埃及号”，把营地里的 302 个孩子带上船；船在法马古斯塔港被封锁，孩子们绝食，直到英国人放行。在巴勒斯坦，阿里的叔叔阿基瓦领导着以伊尔贡为原型的地下组织“马加比”，在阿卡监狱劫狱时被英国人打死；年轻的幸存者多夫·兰道加入了他们，故事一直写到萨法德的战斗和以色列建国。",
        ["Acre"], ["阿卡"], "https://en.wikipedia.org/wiki/Exodus_(Uris_novel) ; https://en.wikipedia.org/wiki/Acre_Prison_break"),
    b.S("il-nw-1", "nathan-the-wise", "il-jerusalem-old-city", "The play as a whole; the parable of the rings", "全剧；戒指寓言",
        "Jerusalem around 1192, in a truce of the Third Crusade. A young Templar, spared by Saladin, saves Recha, the foster daughter of the rich Jewish merchant Nathan, from a fire. Saladin, short of money, asks Nathan which religion is the true one; Nathan answers with the parable of a father who had two copies made of a precious ring so that each of his three sons could have one, and a judge who tells the sons that, since no one can say which ring is genuine, each should prove his own by how he lives. Saladin asks for his friendship, and in the end the Templar and Recha turn out to be brother and sister, the children of Saladin's dead brother.",
        "1192 年前后的耶路撒冷，第三次十字军东征的停战期间。一个被萨拉丁饶了一命的年轻圣殿骑士，从大火里救出了犹太富商纳旦的养女蕾霞。手头拮据的萨拉丁问纳旦哪一种宗教才是真的；纳旦讲了一个寓言：一位父亲把一枚宝贵的戒指另仿了两枚，好让三个儿子每人一枚；法官对兄弟们说，既然没人分得清哪一枚是真的，就各自用自己的为人来证明吧。萨拉丁请求和他做朋友；最后，圣殿骑士和蕾霞原来是兄妹，是萨拉丁已故兄弟的孩子。",
        ["Jerusalem"], ["耶路撒冷"], "https://en.wikipedia.org/wiki/Nathan_the_Wise"),
    b.S("il-bh-1", "ben-hur", "il-jerusalem-old-city", "Judah Ben-Hur", "犹大·宾虚",
        "Judah Ben-Hur, a Jewish prince of Jerusalem, is falsely accused of trying to kill the Roman governor and sent into slavery. He survives to become a champion charioteer and comes back to take his revenge, but after he witnesses the Crucifixion his hatred gives way to compassion and forgiveness, and he becomes a Christian.",
        "耶路撒冷的犹太王子犹大·宾虚被诬陷谋刺罗马总督，沦为奴隶。他活了下来，成了战车竞赛的冠军，回来复仇；但在亲眼看到耶稣被钉十字架之后，仇恨化成了怜悯和宽恕，他成了基督徒。",
        ["Jerusalem"], ["耶路撒冷"], "https://en.wikipedia.org/wiki/Ben-Hur:_A_Tale_of_the_Christ"),
]

allb = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): allb |= ids_in(f)
assert EXT <= allb, EXT - allb
assert not {x["id"] for x in books} & allb
assert not {p["id"] for p in places} & ids_in(b.data("places.js")) and {p["id"] for p in places} == set(CO)
assert not {l["id"] for l in lines} & ids_in(b.data("lines.js"))
for l in lines: assert l["book_id"] in {x["id"] for x in books} | EXT and l["place_ids"][0] in set(CO), l["id"]
assert {l["book_id"] for l in lines} == {x["id"] for x in books} | EXT

if __name__ == "__main__":
    M = "12-03: second pack, Arabic novels and Jerusalem books found while doing Palestine (tools/content/batches/add_il2.py)"
    b.append(b.data("books.js"), books, M); b.append(b.data("places.js"), places, M); b.append(b.data("lines.js"), lines, M)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
