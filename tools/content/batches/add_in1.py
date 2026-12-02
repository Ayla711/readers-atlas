"""12-02: India (tools/selection/in.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each). The national list is the Hindustan Times Brunch jury of 2014 (eight writers,
publishers and critics, ten nominations each, 54 novels in English or translation, unranked). By the rules more than
fifteen books qualify, nearly all novels in English; on 12-02 the reader chose the seven best-scoring books with a
place we can confirm, plus two exceptions so that India's other languages are there: Tagore's Gitanjali (Bengali) and
Premchand's Godaan (Hindi). Midnight's Children and A Passage to India are already in the atlas (data/uk, with no
place yet) and get their Indian places.
All given as scene notes (none of the English novels is out of copyright). Places, with the reason for each:
- Breach Candy, Mumbai: Midnight's Children, Saleem's Methwold's Estate above Warden Road.
- Aymanam, Kerala: the Ayemenem of The God of Small Things, where Arundhati Roy grew up.
- Gurgaon: The White Tiger, where Balram drives his employers.
- Jyotisar, Kurukshetra: by tradition the place of the Bhagavad Gita in the Mahabharata.
- Kalimpong: The Inheritance of Loss.
- Maharaja's College, Mysore (pilgrimage): Malgudi is invented, so The Guide goes to R. K. Narayan's college and city.
- Kolkata: The Shadow Lines.
- Jorasanko Thakur Bari (pilgrimage): Tagore's birthplace, for Gitanjali.
- Lamhi (pilgrimage): Premchand's birthplace, for Godaan.
- Barabar Caves: the real caves behind the Marabar Caves of A Passage to India.
The map of India (data/in/geo.js) follows the China view the whole atlas uses (decision A-22): tools/in_admin1.py clips
Natural Earth's Indian units to India's outline in Natural Earth's China view, so Zangnan and the pieces along the
western and middle sectors stay in Xizang, as in data/cn/geo.js.
Usage: python3 -I tools/content/batches/add_in1.py <app_dir> tools/content/batches/coords/add_in1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "in", DATE)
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
    BK("god-of-small-things", "The God of Small Things", "微物之神", None, "Arundhati Roy", "阿兰达蒂·洛伊", "1997", "en", False, ["Ayemenem", "Estha", "Rahel", "Velutha"]),
    BK("the-white-tiger-adiga", "The White Tiger", "白老虎", None, "Aravind Adiga", "阿拉文德·阿迪加", "2008", "en", False, ["Balram Halwai", "Rooster Coop"]),
    BK("mahabharata", "The Mahabharata", "摩诃婆罗多", "महाभारतम्", "Vyasa", "毗耶娑", "c. 3rd c. BC – 4th c. AD", "sa", True, ["Mahābhārata", "Bhagavad Gita", "Kurukshetra", "Arjuna", "Krishna"]),
    BK("the-inheritance-of-loss", "The Inheritance of Loss", "失落", None, "Kiran Desai", "基兰·德赛", "2006", "en", False, ["Sai", "Biju", "Jemubhai Patel"]),
    BK("the-guide-narayan", "The Guide", "向导", None, "R. K. Narayan", "R. K. 纳拉扬", "1958", "en", False, ["Malgudi", "Railway Raju", "Rosie"]),
    BK("the-shadow-lines", "The Shadow Lines", "阴影线", None, "Amitav Ghosh", "阿米塔夫·高希", "1988", "en", False, ["Tridib", "Tha'mma"]),
    BK("gitanjali", "Gitanjali", "吉檀迦利", "গীতাঞ্জলি", "Rabindranath Tagore", "罗宾德拉纳特·泰戈尔", "1910", "bn", True, ["Song Offerings", "Tagore"]),
    BK("godaan", "Godaan", "戈丹", "गोदान", "Premchand", "普列姆昌德", "1936", "hi", True, ["Godan", "The Gift of a Cow", "Hori Mahato", "Munshi Premchand"]),
]
OLD = ["midnights-children", "passage-to-india"]   # already in the atlas (data/uk)

places = [
    b.ORIG("in-breach-candy", "Breach Candy, Mumbai", "孟买布里奇坎迪", *C("in-breach-candy"),
        "Seafront neighbourhood of South Mumbai along Bhulabhai Desai Road, the old Warden Road; the Breach Candy Club here has a swimming pool in the shape of India. In Salman Rushdie's Midnight's Children (1981, Booker Prize; Booker of Bookers 1993, Best of the Booker 2008), Saleem Sinai grows up on Methwold's Estate, invented houses on a low hill looking down past Warden Road to that map-shaped pool. Rushdie, born in Bombay two months before independence, grew up in a family that lived off Warden Road. The photo shows a building in Breach Candy. The pin is the neighbourhood",
        "孟买南区沿海的街区，沿布拉巴伊·德赛路，也就是旧日的沃登路；这里的布里奇坎迪俱乐部有一个印度地图形状的泳池。萨尔曼·拉什迪的《午夜之子》（1981，布克奖；1993 年“布克中的布克”、2008 年“最佳布克”）里，萨利姆·西奈在梅斯沃尔德庄园长大：那几栋房子是虚构的，建在一座小山上，越过沃登路俯瞰那个地图形状的泳池。拉什迪本人在印度独立前两个月生于孟买，家就住在沃登路旁。照片是布里奇坎迪的一栋楼。图钉标在街区"),
    b.ORIG("in-aymanam", "Aymanam, Kerala", "喀拉拉邦阿伊马纳姆", *C("in-aymanam"),
        "Village in Kottayam district, Kerala, bounded mostly by rivers and canals near Lake Vembanad; the Meenachil River here often floods in the monsoon. Arundhati Roy grew up in the village, and it is the Ayemenem of The God of Small Things (1997, Booker Prize). The house the novel describes belongs to one of Roy's aunts. The photo shows the Meenachil River at Kottayam. The pin is the village",
        "喀拉拉邦科塔亚姆县的村子，靠近文巴纳德湖，四周大多以河流、水渠为界；这里的米纳奇尔河在雨季常发大水。阿兰达蒂·洛伊在这里长大，《微物之神》（1997，布克奖）里的“阿耶门连”就是这个村子。小说里描写的那栋房子属于洛伊的一位姨妈。照片是科塔亚姆的米纳奇尔河。图钉标在村里"),
    b.ORIG("in-gurgaon", "Gurgaon (Gurugram)", "古尔冈（古鲁格拉姆）", *C("in-gurgaon"),
        "Satellite city of Delhi in Haryana, officially named Gurugram, whose growth began in the 1970s with a Maruti Suzuki car plant. In Aravind Adiga's The White Tiger (2008, Booker Prize), Balram Halwai, a chauffeur from a village in Bihar, moves with his employers Ashok and Pinky to this suburb, which Ashok praises as the most American part of Delhi. The photo shows Cyber City. The pin is the city",
        "德里在哈里亚纳邦的卫星城，正式名称是古鲁格拉姆，1970 年代马鲁蒂铃木在这里建厂后开始兴起。阿拉文德·阿迪加的《白老虎》（2008，布克奖）里，来自比哈尔邦乡下的司机巴尔拉姆·哈尔维，跟着雇主阿肖克和平姬搬到这个郊区，阿肖克夸它是德里最像美国的地方。照片是赛博城。图钉标在城里"),
    b.ORIG("in-jyotisar", "Jyotisar, Kurukshetra", "库鲁克谢特拉的觉提萨尔", *C("in-jyotisar"),
        "Pilgrimage site by a sacred tank in Kurukshetra, Haryana, the 'field of the Kurus' where the war at the heart of the Mahabharata is fought. Hindu tradition holds that Krishna spoke the Bhagavad Gita to Arjuna here, under a banyan tree, on the eve of battle; the 8th-century philosopher Adi Shankara named it as the spot. Traditionally ascribed to the sage Vyasa, the Mahabharata runs to about 1.8 million words in its longest version, roughly ten times the Iliad and the Odyssey together. The photo shows the Gita Upadesh Sthali, the place of the sermon. The pin is the site",
        "哈里亚纳邦库鲁克谢特拉的朝圣地，在一座圣池边。库鲁克谢特拉意为“俱卢之野”，《摩诃婆罗多》的核心大战就在这里展开。按印度教传统，开战前夕黑天就在这里的一棵榕树下向阿周那讲了《薄伽梵歌》；8 世纪的哲学家商羯罗认定的就是这个地方。《摩诃婆罗多》传为仙人毗耶娑所作，最长的版本约 180 万词，大约是《伊利亚特》《奥德赛》加起来的十倍。照片是“歌者说法处”。图钉标在圣地"),
    b.ORIG("in-kalimpong", "Kalimpong", "噶伦堡", *C("in-kalimpong"),
        "Hill town in West Bengal at about 1,250 metres, once a gateway of the trade between India and Tibet. Kiran Desai's The Inheritance of Loss (2006, Booker Prize; National Book Critics Circle Award 2007) is set here in 1986, against the Gorkhaland movement. The photo shows the town with the mountains behind it. The pin is the town",
        "西孟加拉邦的山城，海拔约 1,250 米，从前是印度与西藏之间贸易的门户。基兰·德赛的《失落》（2006，布克奖；2007 年美国国家书评人协会奖）就发生在 1986 年的这里，背景是廓尔喀兰运动。照片是山城和背后的群山。图钉标在城里"),
    b.PIL("in-mysore-maharajas-college", "Maharaja's College, Mysuru: R. K. Narayan's college", "迈索尔王公学院：R. K. 纳拉扬的母校", *C("in-mysore-maharajas-college"),
        "College of the University of Mysore, whose present building was begun in 1889. R. K. Narayan moved to Mysore as a schoolboy, joined this college after passing the university entrance examination in 1926, and made his home in the city, building a house on its outskirts between 1948 and 1953. His novels are set in Malgudi, an invented town in South India that is on no map, so the atlas places The Guide (1958), which won him the first Sahitya Akademi Award for English (1960), at his college. The photo shows the college. The pin is the college",
        "迈索尔大学的学院，现在的楼 1889 年动工。R. K. 纳拉扬上中学时随家迁到迈索尔，1926 年通过大学入学考试后进了这所学院，此后在这座城市安家，1948 到 1953 年在城郊盖了一栋房子。他的小说都发生在马尔古迪，那是一个虚构的南印度小镇，地图上找不到，所以地图把《向导》（1958）放在他的学院；这本书让他得了第一届萨希提亚学院奖英语文学奖（1960）。照片是学院。图钉标在学院",
        ["the-guide-narayan"]),
    b.ORIG("in-kolkata", "Kolkata (Calcutta)", "加尔各答", *C("in-kolkata"),
        "Capital of West Bengal, on the Hooghly. Amitav Ghosh's The Shadow Lines (1988, Sahitya Akademi Award 1989) follows a boy growing up in Calcutta, his family and an English family in London over three generations, against the Swadeshi movement, the Second World War, Partition and the communal riots of 1963–64 in Calcutta and East Pakistan. The photo shows Howrah Bridge, opened in 1943. The pin is the city",
        "西孟加拉邦首府，在胡格利河边。阿米塔夫·高希的《阴影线》（1988，1989 年萨希提亚学院奖）写一个在加尔各答长大的男孩，写他的家人和伦敦一个英国家庭的三代人，背景是司瓦德希运动、第二次世界大战、印巴分治和 1963—64 年加尔各答与东巴基斯坦的宗教冲突。照片是 1943 年通车的豪拉大桥。图钉标在城里"),
    b.PIL("in-jorasanko", "Jorasanko Thakur Bari: Rabindranath Tagore's birthplace", "乔拉桑科泰戈尔故居", *C("in-jorasanko"),
        "Ancestral house of the Tagore family in north Kolkata, built in the traditional Bengali style; Rabindranath Tagore was born here on 7 May 1861, and it is now a campus of Rabindra Bharati University. His Bengali collection Gitanjali (1910) and Song Offerings (1912), his own English prose versions of 103 poems, brought him the Nobel Prize in Literature in 1913, the first awarded to a non-European. The photo shows the house. The pin is the house",
        "泰戈尔家族在加尔各答北部的祖宅，是传统孟加拉式的建筑；罗宾德拉纳特·泰戈尔 1861 年 5 月 7 日生在这里，如今这里是罗宾德拉·巴拉蒂大学的一个校区。他的孟加拉文诗集《吉檀迦利》（1910），和他自己译成英文散文诗的 103 首《献诗》（1912），让他在 1913 年获得诺贝尔文学奖，成为第一位获奖的非欧洲人。照片是故居。图钉标在故居",
        ["gitanjali"]),
    b.PIL("in-lamhi", "Lamhi: Premchand's birthplace", "拉姆希：普列姆昌德故乡", *C("in-lamhi"),
        "Village just north of Varanasi in Uttar Pradesh, where Premchand, born Dhanpat Rai Srivastava, was born on 31 July 1880; in 2016 Banaras Hindu University opened a memorial research institute and study centre in his name here. He wrote in Hindi and Urdu; Godaan (1936), the last novel he completed, follows a poor peasant family caught in debt. The photo shows Premchand's house in Lamhi. The pin is the village",
        "北方邦瓦拉纳西城北的村子，普列姆昌德（本名丹帕特·拉伊·斯里瓦斯塔瓦）1880 年 7 月 31 日生在这里；2016 年贝拿勒斯印度教大学在这里开设了以他命名的纪念研究所和研究中心。他用印地文和乌尔都文写作；《戈丹》（1936）是他写完的最后一部长篇，写一户陷在债务里的穷苦农民。照片是普列姆昌德在拉姆希的老屋。图钉标在村里",
        ["godaan"]),
    b.PROTO("in-barabar-caves", "Barabar Caves (the Marabar Caves)", "巴拉巴尔石窟（马拉巴山洞的原型）", *C("in-barabar-caves"),
        "Rock-cut caves in the Barabar Hills of Jehanabad district, Bihar, about 24 km north of Gaya: the oldest surviving in India, cut into granite in the Maurya period with polished walls that give strong echoes, and used by ascetics of the Ajivika sect. E. M. Forster modelled the fictional Marabar Caves of A Passage to India (1924) on them. The photo, from about 1870, shows the Sudama and Lomas Rishi caves. The pin is the hill",
        "比哈尔邦杰哈纳巴德县巴拉巴尔山的石窟，在伽耶以北约 24 公里，是印度现存最古老的石窟，孔雀王朝时在花岗岩里凿成，四壁打磨光亮，回声很响，曾是邪命外道苦行者的居所。E. M. 福斯特《印度之行》（1924）里虚构的马拉巴山洞，就是以这里为原型的。照片约摄于 1870 年，是苏达玛窟和洛马斯·里希窟。图钉标在山上"),
]

lines = [
    b.S("in-mc-1", "midnights-children", "in-breach-candy", "Book One", "第一部",
        "At the stroke of midnight on 15 August 1947, the moment India becomes independent, Saleem Sinai is born in a Bombay nursing home and brought up on Methwold's Estate, four houses a departing Englishman sold to Indian families on condition that they keep everything as it was until the handover. Saleem later finds that he is linked by telepathy to the other children born in India's first hour.",
        "1947 年 8 月 15 日午夜钟声响起、印度独立的那一刻，萨利姆·西奈在孟买一家产科医院出生，在梅斯沃尔德庄园长大：一个要离开的英国人把这四栋房子卖给印度人家，条件是交接之前一切照旧。后来萨利姆发现，自己能用心灵感应和印度独立头一个小时里出生的其他孩子相连。",
        ["Methwold's Estate"], ["梅斯沃尔德庄园"], W + "Midnight%27s_Children ; " + W + "Breach_Candy ; https://www.mainstreamweekly.net/article12637.html ; https://scroll.in/article/852359"),
    b.S("in-gst-1", "god-of-small-things", "in-aymanam", "The novel as a whole", "全书",
        "In 1969 the seven-year-old twins Estha and Rahel live with their divorced mother Ammu in her family's house in Ayemenem. Their English cousin Sophie Mol comes to visit, and the visit ends in disaster: a boat overturns on the river and Sophie drowns, and Velutha, the Untouchable who works at the family's pickle factory and whom Ammu loves, is falsely blamed. The twins meet again in 1993, in their thirties.",
        "1969 年，七岁的双胞胎艾斯沙和瑞海儿跟着离了婚的母亲阿慕，住在外祖家在阿耶门连的老宅里。英国表姐苏菲·莫尔来访，结局是一场灾难：小船在河上翻了，苏菲淹死，阿慕爱着的那个在家族腌菜厂干活的“不可接触者”维鲁沙被诬陷。1993 年，三十多岁的双胞胎才又重逢。",
        ["Sophie Mol"], ["苏菲·莫尔"], W + "The_God_of_Small_Things ; " + W + "Aymanam"),
    b.S("in-wt-1", "the-white-tiger-adiga", "in-gurgaon", "The novel as a whole", "全书",
        "Over seven nights Balram Halwai writes to the Chinese Premier Wen Jiabao: how a boy from a village in Gaya district, taken out of school to work in a tea shop in Dhanbad, learned to drive and became chauffeur to Ashok, a landlord's son, in Delhi and Gurgaon; how he came to see India's poor as birds in a Rooster Coop; and how he killed his master and started a taxi company in Bangalore.",
        "巴尔拉姆·哈尔维用七个夜晚给中国总理温家宝写信：一个伽耶县乡下的孩子，被迫辍学，到丹巴德的茶铺干活，学会开车后给地主的儿子阿肖克当司机，在德里和古尔冈之间来回；他怎样把印度的穷人看成鸡笼里的鸡；又怎样杀了主人，在班加罗尔开起了出租车公司。",
        ["Rooster Coop"], ["鸡笼"], W + "The_White_Tiger_(Adiga_novel) ; https://www.lrb.co.uk/the-paper/v30/n21/sanjay-subrahmanyam/diary"),
    b.S("in-mb-1", "mahabharata", "in-jyotisar", "The Bhagavad Gita", "《薄伽梵歌》",
        "On the eve of battle on the field of Kurukshetra, the Pandava prince Arjuna sees his granduncle Bhishma and his teacher Drona among the enemy and does not want to fight; his charioteer Krishna answers him with a discourse on duty and action, the Bhagavad Gita, set within the epic's account of the war between the cousins, the Pandavas and the Kauravas, for the throne of Hastinapura.",
        "俱卢之野大战前夕，般度族王子阿周那看到敌阵里有他的叔祖毗湿摩和老师德罗纳，不愿开战；为他驾车的黑天便向他讲述职责与行动之道，这就是《薄伽梵歌》。它嵌在史诗对般度族和俱卢族这两支堂兄弟为争夺象城王位而开战的叙述之中。",
        ["Bhagavad Gita"], ["薄伽梵歌"], W + "Kurukshetra_War ; " + W + "Jyotisar"),
    b.S("in-il-1", "the-inheritance-of-loss", "in-kalimpong", "The novel as a whole", "全书",
        "In 1986, as the Gorkhaland movement spreads through the hills, the orphan Sai lives in Kalimpong with her grandfather Jemubhai Patel, a retired judge so taken with English ways that he eats chapatis with a knife and fork, his cook and the dog Mutt. The cook's son Biju, meanwhile, is trying to make a life in the United States without papers.",
        "1986 年，廓尔喀兰运动在山区蔓延。孤女赛住在噶伦堡，和外祖父杰姆拜·帕特尔、厨子和一条叫马特的狗相依为命；外祖父是退休法官，英国派头重到吃印度薄饼也用刀叉。与此同时，厨子的儿子比居没有合法身份，在美国挣扎着谋生。",
        ["Gorkhaland"], ["廓尔喀兰"], W + "The_Inheritance_of_Loss ; " + W + "Kalimpong"),
    b.S("in-gd-1", "the-guide-narayan", "in-mysore-maharajas-college", "The novel as a whole", "全书",
        "Raju, known as Railway Raju, a tour guide in Malgudi, falls for Rosie, the wife of a visiting archaeologist, and makes her a famous dancer; jailed for forging her signature, he comes out, is taken for a holy man near the village of Mangal, and when drought comes the villagers ask him to fast for rain. On the eleventh morning he goes down to the river, senses rain in the distant hills and collapses into the water.",
        "人称“铁路拉朱”的拉朱是马尔古迪的导游，爱上了来访的考古学家的妻子罗茜，把她捧成了名舞者；后来他因伪造她的签名入狱，出狱后在曼加尔村附近被当成圣人，大旱时村民求他绝食祈雨。第十一天早上他走到河边，觉得远山下起了雨，随即倒在水里。",
        ["Railway Raju"], ["铁路拉朱"], W + "The_Guide ; " + W + "R._K._Narayan"),
    b.S("in-sl-1", "the-shadow-lines", "in-kolkata", "The novel as a whole", "全书",
        "The narrator, growing up in Calcutta, learns the world from the stories of his uncle Tridib. Years later he pieces together how Tridib was killed in the communal riots in Dhaka in 1964, where the family had gone with his grandmother, Tha'mma, a retired headmistress, to bring her old uncle back across the new border.",
        "叙述者在加尔各答长大，从叔叔特里迪布讲的故事里认识世界。多年以后，他一点点拼出了特里迪布的死：那年家人陪着祖母——退休的女校长——去达卡，想把她年迈的伯父接过新划的边界，特里迪布死在 1964 年达卡的骚乱里。",
        ["Tridib"], ["特里迪布"], W + "The_Shadow_Lines"),
    b.S("in-gi-1", "gitanjali", "in-jorasanko", "Song Offerings", "《献诗》",
        "Gitanjali: Song Offerings, Tagore's own English prose versions of 103 poems, 53 of them from the Bengali Gitanjali of 1910 and 50 from his other books, was published by the India Society in London in November 1912. The next year Tagore received the Nobel Prize in Literature for it, the first non-European to do so; many of the Bengali poems are sung as Rabindra Sangeet.",
        "《吉檀迦利：献诗》收泰戈尔自己译成英文散文诗的 103 首诗，其中 53 首出自 1910 年的孟加拉文《吉檀迦利》，50 首出自他的其他诗集，1912 年 11 月由伦敦的印度学会出版。第二年泰戈尔凭这部英文本获得诺贝尔文学奖，是第一位获奖的非欧洲人；其中许多孟加拉文原诗至今作为“泰戈尔歌曲”传唱。",
        ["Song Offerings"], ["献诗"], W + "Gitanjali ; " + W + "Rabindranath_Tagore"),
    b.S("in-go-1", "godaan", "in-lamhi", "The novel as a whole", "全书",
        "Hori Mahato, an old peasant caught in debt, longs to own a cow; he buys one on credit from the cowherd Bhola, but his envious younger brother Heera poisons it, and Hori borrows again to bribe the police and keep his brother's name clear. When his son runs off to the town, Hori takes in the pregnant Jhunia and is fined by the village council, and the debts keep growing.",
        "年老的农民何利·马哈托陷在债里，一心想要一头奶牛；他赊账从牧人波拉那里买来一头，眼红的弟弟希拉却把牛毒死了，何利只好再借钱贿赂警察，保住弟弟的名声。儿子跑到城里去了，何利收留了怀孕的郑妮娅，被村里的长老会罚款，债越欠越多。",
        ["cow"], ["奶牛"], W + "Godaan ; " + W + "Premchand"),
    b.S("in-pi-1", "passage-to-india", "in-barabar-caves", "Part Two: Caves", "第二部：山洞",
        "Adela Quested and Mrs Moore go with Dr Aziz to see the distant Marabar Caves. In one of the caves Adela believes she is alone with Aziz and flees in panic; he is accused of assaulting her, and his trial brings the tensions between the British and the Indians of Chandrapore to a boil.",
        "阿德拉·奎斯蒂德和穆尔太太随阿齐兹医生去看远处的马拉巴山洞。在一个山洞里，阿德拉以为只有她和阿齐兹两人，惊慌逃走；阿齐兹被控企图非礼她，他的审判让昌德拉普尔的英国人和印度人之间的矛盾激化到了顶点。",
        ["Marabar Caves"], ["马拉巴山洞"], W + "A_Passage_to_India ; " + W + "Barabar_Caves"),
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

HEAD = "// India, hand-written content (tools/content/batches/add_in1.py, 2026-12-02).\n"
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
