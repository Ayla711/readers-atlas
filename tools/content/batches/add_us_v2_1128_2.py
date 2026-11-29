"""11-28: United States, rule-v2 re-check (tools/selection/us.md), batch 2: New York and New Jersey.
New books (all in copyright, scene notes, no quotation):
- A Tree Grows in Brooklyn (Betty Smith): Williamsburg, Brooklyn, where Francie Nolan grows up;
- The Godfather (Mario Puzo): Long Beach, Long Island, where the Corleones' compound (the mall, invented) stands;
- The Year of Magical Thinking (Joan Didion): the Upper East Side, where Didion and Dunne lived on East 71st Street;
- The Power Broker (Robert A. Caro): the Robert F. Kennedy (Triborough) Bridge, Robert Moses's project and power base;
  coordinates from Wikidata, as the Wikipedia article gives none;
- The Plot Against America, American Pastoral, Portnoy's Complaint (Philip Roth): Weequahic High School, Newark;
- Independence Day (Richard Ford): the National Baseball Hall of Fame, Cooperstown, where the novel's road trip ends.
The Brief Wondrous Life of Oscar Wao, already hung on the Great Falls of the Passaic in Paterson, gets a scene note there.
Held back for now: A Visit from the Goon Squad (no single place with weight found yet) and Sabbath's Theater (Madamaska Falls
is invented, and no source names the Jersey Shore town where Sabbath grew up).
Coordinates: coords/add_us_v2_1128_2.json.
Usage: python3 -I tools/content/batches/add_us_v2_1128_2.py <app_dir> tools/content/batches/coords/add_us_v2_1128_2.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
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

def BK(id, title, zh, author, author_zh, year, aliases):
    return dict(id=id, title=title, title_zh=zh, title_orig=title, author=author, author_zh=author_zh, year=year, orig_lang="en",
                public_domain=False, source_url=None, author_orig=author, aliases=aliases)

books = [
    BK("tree-grows-brooklyn", "A Tree Grows in Brooklyn", "布鲁克林有棵树", "Betty Smith", "贝蒂·史密斯", "1943",
       ["A Tree Grows in Brooklyn", "Francie Nolan", "Neeley Nolan", "Johnny Nolan", "Katie Nolan", "Williamsburg"]),
    BK("godfather-puzo", "The Godfather", "教父", "Mario Puzo", "马里奥·普佐", "1969",
       ["The Godfather", "Vito Corleone", "Michael Corleone", "Sonny Corleone", "Tom Hagen", "Corleone family", "Puzo"]),
    BK("year-magical-thinking", "The Year of Magical Thinking", "奇想之年", "Joan Didion", "琼·狄迪恩", "2005",
       ["The Year of Magical Thinking", "John Gregory Dunne", "Quintana Roo Dunne", "Didion"]),
    BK("power-broker", "The Power Broker", "权力掮客", "Robert A. Caro", "罗伯特·A. 卡罗", "1974",
       ["The Power Broker", "The Power Broker: Robert Moses and the Fall of New York", "Robert Moses", "Triborough Bridge", "Caro"]),
    BK("plot-against-america", "The Plot Against America", "反美阴谋", "Philip Roth", "菲利普·罗斯", "2004",
       ["The Plot Against America", "Charles Lindbergh", "Herman Roth", "Bess Roth", "Weequahic", "Roth"]),
    BK("american-pastoral", "American Pastoral", "美国牧歌", "Philip Roth", "菲利普·罗斯", "1997",
       ["American Pastoral", "Seymour Levov", "the Swede", "Merry Levov", "Nathan Zuckerman", "Old Rimrock"]),
    BK("portnoys-complaint", "Portnoy's Complaint", "波特诺伊的怨诉", "Philip Roth", "菲利普·罗斯", "1969",
       ["Portnoy's Complaint", "Alexander Portnoy", "Sophie Portnoy", "Dr. Spielvogel", "Weequahic"]),
    BK("independence-day-ford", "Independence Day", "独立日", "Richard Ford", "理查德·福特", "1995",
       ["Independence Day", "Frank Bascombe", "Paul Bascombe", "Haddam", "Cooperstown", "Ford"]),
]

places = [
    b.ORIG("us-williamsburg", "Williamsburg, Brooklyn", "布鲁克林 · 威廉斯堡", *C("us-williamsburg"),
        "The Brooklyn neighbourhood on the East River across from the Lower East Side, which early in the twentieth century, after the Williamsburg Bridge opened, became the most densely populated part of New York. Betty Smith's A Tree Grows in Brooklyn (1943) follows Francie Nolan growing up in its tenements; the Leonard branch of the Brooklyn Public Library on Devoe Street, which Francie often visits in the novel, has a tribute to Smith",
        "布鲁克林的一个街区，隔着东河与下东区相望。二十世纪初威廉斯堡大桥通车后，这里一度成了纽约人口最稠密的地方。贝蒂·史密斯的《布鲁克林有棵树》（1943）写弗朗西·诺兰在这里的廉租公寓里长大；小说里弗朗西常去的布鲁克林公共图书馆伦纳德分馆就在德沃街，馆里有纪念史密斯的陈列"),
    b.ORIG("us-long-beach-ny", "Long Beach, Long Island", "长岛 · 长滩", *C("us-long-beach-ny"),
        "The seaside city on a barrier island on the south shore of Long Island. In Mario Puzo's The Godfather (1969) Don Vito Corleone's family lives in a walled compound of houses here, called the mall, where the novel opens with his daughter Connie's wedding; the compound is invented, the city is real",
        "长岛南岸一座堰洲岛上的海滨城市。马里奥·普佐的《教父》（1969）里，维托·柯里昂一家就住在这里一片围起来的宅院，叫“林荫大院”，小说从他女儿康妮在这里的婚礼开场；宅院是虚构的，城市是真实的"),
    b.ORIG("us-upper-east-side", "Upper East Side, Manhattan", "曼哈顿 · 上东区", *C("us-upper-east-side"),
        "The Manhattan neighbourhood between Central Park and the East River. Joan Didion and John Gregory Dunne lived from 1988 in an apartment on East 71st Street at Madison Avenue; there, on 30 December 2003, Dunne collapsed at the dinner table and died, and there Didion wrote The Year of Magical Thinking (2005) about the year that followed",
        "曼哈顿中央公园和东河之间的街区。琼·狄迪恩和约翰·格雷戈里·邓恩从 1988 年起住在东 71 街和麦迪逊大道路口的一套公寓里；2003 年 12 月 30 日，邓恩在这里的餐桌旁倒下去世，狄迪恩也是在这里写下了《奇想之年》（2005），写此后的那一年"),
    b.ORIG("us-rfk-bridge", "Robert F. Kennedy (Triborough) Bridge", "罗伯特·F. 肯尼迪大桥（三区大桥）", *C("us-rfk-bridge"),
        "The complex of bridges and viaducts across Randalls and Wards Islands that joins Manhattan, Queens and the Bronx, dedicated in July 1936 as the Triborough Bridge. Robert Moses drove its construction, and the authority that ran it, the Triborough Bridge and Tunnel Authority, was one of the public authorities through which he built his power; its headquarters, an Art Deco building renamed for Moses in 1989, stood beside the Manhattan span's plaza, and a room there held his models and blueprints of planned roads. Robert A. Caro's The Power Broker (1974) tells how Moses gained and used that power",
        "跨过兰德尔岛和沃兹岛、连接曼哈顿、皇后区和布朗克斯的一组桥梁和高架路，1936 年 7 月以“三区大桥”之名落成。罗伯特·摩西一手推动了它的修建，管理它的三区大桥与隧道管理局，正是他借以积聚权力的公共管理局之一；管理局的总部是一座装饰艺术风格的小楼，1989 年改以摩西命名，就在曼哈顿桥段的收费广场旁，楼里还有一间屋子专门存放他规划道路的模型和图纸。罗伯特·A. 卡罗的《权力掮客》（1974）讲的就是摩西如何得到并运用这份权力"),
    b.ORIG("us-weequahic-high", "Weequahic High School, Newark", "纽瓦克 · 威夸希克高中", *C("us-weequahic-high"),
        "The high school of the Weequahic section of Newark, then a largely Jewish neighbourhood, where Philip Roth graduated around 1950. Roth's fiction keeps coming back here: Portnoy's Complaint (1969) names the school, Alexander Portnoy and the Swede Levov of American Pastoral (1997) grow up in the neighbourhood, and The Plot Against America (2004) depicts it as it was in the early 1940s",
        "纽瓦克威夸希克区的高中。那一带当年几乎是犹太人社区，菲利普·罗斯 1950 年前后从这里毕业。罗斯的小说一再回到这里：《波特诺伊的怨诉》（1969）点了这所学校的名，亚历山大·波特诺伊和《美国牧歌》（1997）里的“瑞典佬”利沃夫都在这一带长大，《反美阴谋》（2004）写的是四十年代初的这片街区"),
    b.ORIG("us-baseball-hall-of-fame", "National Baseball Hall of Fame and Museum, Cooperstown", "库珀斯敦 · 国家棒球名人堂博物馆", *C("us-baseball-hall-of-fame"),
        "The museum and hall of fame of American baseball, founded in 1939 in the village of Cooperstown, New York. Richard Ford's Independence Day (1995) ends its Fourth of July road trip here: at a batting cage in Cooperstown, Frank Bascombe's son Paul is struck in the eye by a ball from a pitching machine",
        "美国棒球的博物馆和名人堂，1939 年建在纽约州的库珀斯敦村。理查德·福特的《独立日》（1995）里，独立日周末的公路旅行在这里收场：在库珀斯敦的一个击球笼边，弗兰克·巴斯科姆的儿子保罗被投球机射出的球打中了眼睛"),
]

lines = [
    b.S("treegrows-s1", "tree-grows-brooklyn", "us-williamsburg", "Books One to Five", "第一至五部",
        "Williamsburg, Brooklyn, from 1912. Eleven-year-old Francie Nolan lives in a tenement with her brother Neeley and their parents: Katie, who cleans apartment buildings to keep the family, and Johnny, a handsome, sentimental singing waiter whose drinking keeps him from steady work. Francie escapes the poverty through books and her imagination, and with her father's help gets herself moved to a better school in another district. Johnny dies, a new baby is born, and Francie goes to work, first in an artificial flower factory, then in a press-clipping office and as a teletype operator, while Katie sends Neeley to high school instead. In the fall of 1918, almost seventeen, Francie is about to start classes at the University of Michigan as the family prepares to leave the Brooklyn apartment. The book's emblem is the tree of heaven, which keeps growing in the city's yards.",
        "布鲁克林的威廉斯堡，故事从 1912 年开始。十一岁的弗朗西·诺兰和弟弟尼利、父母住在廉租公寓里：母亲凯蒂靠打扫公寓楼养家；父亲约翰尼英俊又多愁善感，在餐馆里一边端盘子一边唱歌，因为酗酒总找不到稳定的工作。弗朗西靠书本和想象逃离贫穷，在父亲帮助下转到了另一个学区一所更好的学校。约翰尼死了，新的小宝宝出生了，弗朗西出去做工，先在假花厂，后来在剪报社，又当了电传打字员，而凯蒂把上高中的机会给了尼利。1918 年秋天，快十七岁的弗朗西就要去密歇根大学上课了，一家人也正准备搬出布鲁克林的这套公寓。全书的象征是臭椿，“天堂树”，它在城里的院子里顽强地生长。",
        ["Williamsburg", "Brooklyn"], ["威廉斯堡", "布鲁克林"],
        "https://en.wikipedia.org/wiki/A_Tree_Grows_in_Brooklyn_(novel); https://en.wikipedia.org/wiki/Williamsburg,_Brooklyn"),
    b.S("godfather-s1", "godfather-puzo", "us-long-beach-ny", "Book I and throughout", "第一部及全书",
        "New York, 1945 to 1955. The novel opens at the wedding of Don Vito Corleone's daughter Connie at the family's compound in Long Beach, called the mall, where by tradition the Don cannot refuse a request on his daughter's wedding day. When Vito refuses to back the drug dealer Virgil Sollozzo in the narcotics trade, he is shot. His eldest son Sonny takes charge; his youngest, Michael, who has kept out of the family business, saves his father from a second attempt at the hospital, then kills Sollozzo and the corrupt police captain McCluskey and hides in Sicily. War among the Five Families follows, and Sonny is murdered. Michael comes home to lead the family and, guided by his retired father, has all its enemies killed, his brother-in-law Carlo Rizzi among them, before the Corleones move their base to Las Vegas. Puzo also tells Vito's own story, from his childhood in Corleone in Sicily.",
        "纽约，1945 到 1955 年。小说从维托·柯里昂老头子的女儿康妮的婚礼开场，婚礼在家族位于长滩的宅院“林荫大院”里举行；按老规矩，女儿出嫁那天，老头子不能拒绝任何请求。维托不肯支持毒贩维吉尔·索洛佐做毒品生意，遭到枪击。长子桑尼接管家族；一向置身家族生意之外的小儿子迈克尔，在医院里救下父亲免遭第二次暗杀，随后杀了索洛佐和受贿的警长麦克劳斯基，躲到西西里。五大家族之间的战争随之而来，桑尼被杀。迈克尔回到纽约接掌家族，在退居幕后的父亲指点下，把家族的仇敌全部除掉，连妹夫卡洛·里齐也在其中，然后把柯里昂家族的根据地迁到拉斯维加斯。普佐也写了维托本人的来历，从他在西西里柯里昂镇的童年写起。",
        ["Long Beach"], ["长滩"],
        "https://en.wikipedia.org/wiki/The_Godfather_(novel); https://www.litcharts.com/lit/the-godfather/summary; https://www.encyclopedia.com/media/encyclopedias-almanacs-transcripts-and-maps/godfather; https://godfather.fandom.com/wiki/Corleone_mall"),
    b.S("magicalthinking-s1", "year-magical-thinking", "us-upper-east-side", "Throughout", "全书",
        "On the evening of 30 December 2003 the writer John Gregory Dunne collapsed at the dinner table in the Upper East Side apartment he shared with his wife, Joan Didion, and died of a heart attack. Days earlier their daughter Quintana had been taken to hospital in New York with pneumonia that turned into septic shock; she was still unconscious. The book follows Didion through the year after: going over the night again and again, reading medical and psychological research on grief, caring for Quintana through a second collapse after a fall at Los Angeles airport, and catching herself in magical thinking, as when she cannot give away John's shoes because he will need them when he comes back. It won the National Book Award for Nonfiction in 2005.",
        "2003 年 12 月 30 日晚上，作家约翰·格雷戈里·邓恩在他和妻子琼·狄迪恩位于上东区的公寓里，倒在餐桌旁，死于心脏病。几天前，他们的女儿昆塔纳因肺炎住进纽约的医院，肺炎发展成感染性休克，她还昏迷不醒。这本书跟着狄迪恩走过此后的一年：一遍遍重温那个夜晚，翻读关于哀伤的医学和心理学研究，在昆塔纳于洛杉矶机场摔倒、再次病危时照顾她，也一次次发现自己陷入“奇想”，比如舍不得把约翰的鞋子送人，因为他回来还要穿。这本书获得了 2005 年美国国家图书奖非虚构类奖。",
        ["Upper East Side"], ["上东区"],
        "https://en.wikipedia.org/wiki/The_Year_of_Magical_Thinking; https://www.npr.org/7238689; https://www.pbs.org/newshour/arts/joan-didion-revered-author-and-essayist-dies-at-87; https://uk.finance.yahoo.com/news/joan-didion-longtime-nyc-home-203518795.html; https://news.artnet.com/art-world/joan-didion-home-for-sale-2250358"),
    b.S("powerbroker-s1", "power-broker", "us-rfk-bridge", "Throughout", "全书",
        "Robert A. Caro's biography of Robert Moses traces his strong-willed grandmother and mother, his childhood in Connecticut, his studies at Yale and Oxford and his early fight to reform New York City's corrupt civil service, and shows how working for Governor Al Smith taught him to gain and use power. By the 1930s Moses was admired as a champion of public parks, and he went on to build long-sought projects such as the Triborough Bridge, but, Caro argues, at the price of his earlier integrity. Through public authorities that he created and expanded, he often held more power than the mayor or even the governor, and he favoured the car over mass transit. The book runs to 1,336 pages, two-thirds of Caro's manuscript, and won the Pulitzer Prize for Biography in 1975.",
        "罗伯特·A. 卡罗为罗伯特·摩西写的传记，从他强势的祖母和母亲写起，写他在康涅狄格的童年、在耶鲁和牛津的求学、早年为改革纽约腐败的公务员制度所做的努力，再写为州长阿尔·史密斯工作的经历怎样教会他获取和运用权力。到三十年代，摩西已经是人人称道的公园倡导者，接着又建成了三区大桥这样盼了多年的工程；可在卡罗看来，代价是他早年的操守。凭着他一手创立、不断扩张的公共管理局，他手里的权力常常比市长甚至州长还大；他也总是偏向汽车，而不是公共交通。全书一千三百三十六页，只是卡罗原稿的三分之二，获得了 1975 年普利策传记奖。",
        ["Triborough Bridge"], ["三区大桥"],
        "https://en.wikipedia.org/wiki/The_Power_Broker; https://en.wikipedia.org/wiki/Robert_F._Kennedy_Bridge"),
    b.S("plotagainst-s1", "plot-against-america", "us-weequahic-high", "Throughout", "全书",
        "Newark from 1940, as remembered by young Philip, the younger son of Herman and Bess Roth, in the Jewish Weequahic section. In this alternative history the aviator Charles Lindbergh, spokesman of the isolationist America First movement, defeats Franklin Roosevelt in 1940 under the slogan “Vote for Lindbergh, or vote for war” and signs understandings with Nazi Germany and Japan. Antisemitism becomes respectable. Philip's cousin Alvin loses a leg fighting with the Canadian army; his brother Sandy comes back from a government “Just Folks” summer on a Kentucky farm calling his family “ghetto Jews”; a new Homestead 42 act moves Jewish families out to the South and West, and Philip's friend Seldon Wishnow and his widowed mother are sent to Danville, Kentucky. Roth drew on Lindbergh's real isolationist speeches and on his own boyhood in Weequahic.",
        "从 1940 年起的纽瓦克，由小菲利普回忆；他是赫尔曼和贝丝·罗斯的小儿子，家住犹太人聚居的威夸希克区。在这段改写的历史里，飞行英雄查尔斯·林德伯格作为孤立主义的“美国优先”运动的代言人，打着“投林德伯格，还是投战争”的口号，在 1940 年击败了富兰克林·罗斯福，又同纳粹德国和日本签下互不干涉的协定。反犹变得体面起来。菲利普的堂兄阿尔文参加加拿大军队打仗，丢了一条腿；哥哥桑迪参加政府的“乡亲”项目，在肯塔基的农场过了一个夏天，回来竟称自家人是“犹太区的犹太人”；新出台的“1942 年宅地法”把犹太家庭迁往南方和西部，菲利普的朋友塞尔登·威什诺和守寡的母亲被送到了肯塔基的丹维尔。罗斯依据的是林德伯格真实的孤立主义演说，和他自己在威夸希克的童年。",
        ["Weequahic"], ["威夸希克"],
        "https://en.wikipedia.org/wiki/The_Plot_Against_America; https://en.wikipedia.org/wiki/Weequahic_High_School"),
    b.S("americanpastoral-s1", "american-pastoral", "us-weequahic-high", "Throughout", "全书",
        "The novelist Nathan Zuckerman imagines the life of Seymour “the Swede” Levov, the blond star athlete of his schooldays in the Weequahic section of Newark. The Swede takes over his father's glove factory, marries Dawn Dwyer, a former beauty queen from nearby Elizabeth, and moves to a magnificent house in the hamlet of Old Rimrock to live what he believes is the perfect American life. As the Vietnam War and racial unrest tear the country apart and destroy inner-city Newark, his stuttering teenage daughter Merry becomes a radical; in February 1968 she plants a bomb in the Old Rimrock post office that kills a bystander, and goes into hiding. Five years later the Swede finds her living in squalor in inner-city Newark as a Jain, and learns that she has killed three more people.",
        "小说家内森·祖克曼想象“瑞典佬”西摩·利沃夫的一生，那是他在纽瓦克威夸希克区上学时的金发体育明星。瑞典佬接手了父亲的手套厂，娶了邻近伊丽莎白市的前选美皇后道恩·德怀尔，搬进旧边石村的一座大宅，过着他自以为完美的美国生活。越战和种族动荡撕裂了国家，也毁了纽瓦克的老城区；他口吃的十几岁女儿梅丽变成了激进分子，1968 年 2 月在旧边石村的邮局放了一颗炸弹，炸死一个路人，从此躲了起来。五年后，瑞典佬在纽瓦克老城区找到了她：她成了耆那教徒，过着肮脏困苦的日子；他还得知，她又害死了三个人。",
        ["Weequahic", "Newark"], ["威夸希克", "纽瓦克"],
        "https://en.wikipedia.org/wiki/American_Pastoral"),
    b.S("portnoy-s1", "portnoys-complaint", "us-weequahic-high", "Throughout", "全书",
        "Alexander Portnoy, thirty-three, New York City's Assistant Commissioner for Human Opportunity, lies on the couch of his psychoanalyst, Dr. Spielvogel, and talks: one long, funny, profane monologue about his Jewish boyhood in Newark, his overbearing mother and passive father, his adolescent sexual obsessions and the gentile women he has pursued since, and his guilt about all of it. The Portnoys move from Jersey City to the almost entirely Jewish Weequahic neighbourhood of Newark just before the Second World War, the neighbourhood where Roth himself grew up. The novel names Weequahic High School and local landmarks such as the Empire Burlesque, the Weequahic Diner and Irvington Park.",
        "三十三岁的亚历山大·波特诺伊是纽约市“人类机会事务”副专员，他躺在精神分析师施皮尔福格尔医生的长沙发上，一口气说下去：一场又长又好笑、满口粗话的独白，说他在纽瓦克的犹太童年，说专横的母亲和软弱的父亲，说少年时的性执念和后来追过的那些非犹太女人，也说他对这一切的负罪感。二战前夕，波特诺伊一家从泽西城搬进纽瓦克几乎全是犹太人的威夸希克街区，那也是罗斯自己长大的地方。小说点了威夸希克高中的名，也写到帝国滑稽剧院、威夸希克餐馆、欧文顿公园这些当地的地标。",
        ["Weequahic", "Newark"], ["威夸希克", "纽瓦克"],
        "https://en.wikipedia.org/wiki/Portnoy%27s_Complaint; https://en.wikipedia.org/wiki/Philip_Roth; https://www.ebsco.com/research-starters/literature-and-writing/portnoys-complaint-analysis-setting; https://www.theringer.com/2018/05/23/books/philip-roth-portnoys-complaint; https://www.npr.org/transcripts/88787165"),
    b.S("independenceday-s1", "independence-day-ford", "us-baseball-hall-of-fame", "Throughout, ending at Cooperstown", "全书，结尾在库珀斯敦",
        "The Fourth of July weekend, 1988. Frank Bascombe, a former sportswriter now selling real estate in Haddam, New Jersey, a fictional town reportedly modelled on Princeton, juggles difficult house-hunting clients, a tenant, his girlfriend and his ex-wife before collecting his troubled fifteen-year-old son Paul from Connecticut for a father-and-son road trip: first the Basketball Hall of Fame in Springfield, Massachusetts, then the Baseball Hall of Fame in Cooperstown, New York. At a batting cage in Cooperstown, after the two of them argue and scuffle, Paul edges into the path of the pitching machine and is struck in the eye, and the trip ends early. It was the first novel to win both the Pulitzer Prize and the PEN/Faulkner Award.",
        "1988 年的独立日周末。前体育记者弗兰克·巴斯科姆如今在新泽西的哈达姆卖房子，这个虚构的小镇据说以普林斯顿为原型。他应付完难缠的买房客户、房客、女友和前妻，就去康涅狄格接上十五岁、正闹别扭的儿子保罗，来一趟父子公路旅行：先去马萨诸塞斯普林菲尔德的篮球名人堂，再去纽约州库珀斯敦的棒球名人堂。在库珀斯敦的一个击球笼边，父子俩争吵、推搡，保罗一点点挪进投球机的弹道，被球打中了眼睛，旅行就此提前结束。这是第一部同时获得普利策奖和笔会/福克纳奖的小说。",
        ["Cooperstown"], ["库珀斯敦"],
        "https://en.wikipedia.org/wiki/Independence_Day_(Ford_novel); https://www.encyclopedia.com/defense/energy-government-and-defense-magazines/fourth-july; https://lrb.co.uk/the-paper/v28/n23/christopher-tayler/zoning-out-and-in; https://www.tvtropes.org/pmwiki/pmwiki.php/Literature/IndependenceDay1995; https://greatbooksguy.com/2026/05/02/1996-pulitzer-prize-review-independence-day-by-richard-ford/; https://POWELLS.COM/book/independence-day-9780679735182"),
    b.S("oscarwao-s1", "oscar-wao", "us-great-falls-paterson", "Throughout", "全书",
        "Oscar de León, nicknamed Oscar Wao, grows up Dominican in Paterson, New Jersey: overweight, bullied, devoted to science fiction and comic books, longing for love and afraid he will die a virgin. Much of the story is told by Yunior, the boyfriend of Oscar's sister Lola. After Rutgers, Oscar teaches as a substitute at his old high school and dreams of writing an epic of science fiction; then he goes to the Dominican Republic, falls in love with Ybon, and is beaten and finally killed in the cane fields by men sent by her boyfriend, a police captain. Interleaved are the stories of his mother Beli and her family under the dictatorship of Rafael Trujillo.",
        "奥斯卡·德莱昂，外号“奥斯卡·瓦奥”，是在新泽西帕特森长大的多米尼加裔男孩：胖，受人欺负，迷科幻和漫画，渴望爱情，最怕自己到死还是处男。故事大半由他姐姐萝拉的男友尤尼奥讲述。从罗格斯大学毕业后，奥斯卡回母校当代课老师，梦想写一部科幻史诗；后来他去了多米尼加，爱上了伊本，被她当警察上尉的男友派人打个半死，最后死在甘蔗地里。小说里穿插着他母亲贝丽一家在拉斐尔·特鲁希略独裁统治下的往事。",
        ["Paterson"], ["帕特森"],
        "https://en.wikipedia.org/wiki/The_Brief_Wondrous_Life_of_Oscar_Wao"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "books.js"))))
all_places = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "places.js"))))
all_lines = set().union(*(ids_in(f) for f in glob.glob(os.path.join(APP, "data", "*", "lines.js"))))
assert not {x["id"] for x in books} & all_books and "oscar-wao" in all_books
assert {p["id"] for p in places} == set(CO) and not set(CO) & all_places and "us-great-falls-paterson" in all_places
assert not {l["id"] for l in lines} & all_lines
if __name__ == "__main__":
    note = "11-28 US rule-v2 re-check, batch 2: New York and New Jersey (add_us_v2_1128_2.py)"
    append(b.data("books.js"), books, note)
    append(b.data("places.js"), places, note)
    append(b.data("lines.js"), lines, note)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
